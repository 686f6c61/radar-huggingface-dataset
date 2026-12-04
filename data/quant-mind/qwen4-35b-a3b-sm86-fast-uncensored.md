# quant-mind/Qwen4-35B-A3B-SM86-Fast-Uncensored

## Resumen

Qwen4-35B-A3B-SM86-Fast-Uncensored es una compilacion comunitaria no oficial del modelo Qwen4-35B-A3B, publicada por el usuario quant-mind. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 56.957.479.571 parametros totales almacenados en safetensors, aunque el nombre comercial indica 35B-A3B (35 mil millones totales, 3 mil millones activos por token). El modelo parte de la build cuantizada Qwen4-35B-A3B-SM86-Fast, que aplica cuantizacion GPTQ INT4 (W4A16) a los expertos enrutados y al LM head para caber en dos RTX 3090 con vLLM 0.34.0.

La caracteristica diferencial es la aplicacion de una edicion de "abliteracion direccional" sobre el modelo base: se elimina un subespacio bidimensional de rechazo en las capas 8 a 33 mediante la transformacion W' = W - 1.5 B B^T W sobre 78 tensores. Las 26 matrices de atencion se editan directamente en BF16, mientras que los escritores MLP se dejan intactos y la proyeccion se aplica en tiempo de ejecucion desde `residual_edit.safetensors`, evitando recuantizar los expertos enrutados en 4 bits.

El resultado es un modelo que, segun el autor, reduce las frases de rechazo de 98/100 a 0/100 en el conjunto harmful_behaviors, manteniendo perplexity casi identica (+0.30% en codigo Go) y un rendimiento en GSM8K de 196/200. Requiere una version parcheada de vLLM con tres parches especificos y esta pensado para despliegue en dos GPU consumer de gama alta con decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), con capas de atencion hibridas (linear_attn y self_attn) |
| Parametros totales | 56.957.479.571 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B; no detallado en la informacion) |
| Longitud de contexto | 262.144 tokens (max-model-len configurado en el ejemplo de servicio) |
| Tipos de cuantizacion | GPTQ INT4 W4A16 en expertos enrutados y LM head; BF16 en atencion y otras matrices; KV cache fp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 archivos, repo de 65,7 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4 con atencion hibrida: 20 capas usan `linear_attn.out_proj` y 6 usan `self_attn.o_proj` como escritores de atencion, lo que sugiere una combinacion de atencion lineal y atencion completa. Los expertos enrutados (256 down projections por capa) estan cuantizados a INT4 W4A16 mediante GPTQ, mientras que las matrices de atencion y otras componentes permanecen en BF16. El modelo base SM86-Fast esta optimizado para GPUs con compute capability 8.6 (RTX 3090) y emplea decodificacion especulativa con un drafter DFlash2 W4A16 que genera 7 tokens de borrador por paso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de esta build es la aplicacion de la edicion de abliteracion sin recuantizar: las 26 matrices de atencion se editan en BF16 directamente en los pesos, y la proyeccion sobre los escritores MLP se aplica en runtime mediante `residual_edit.safetensors`, que contiene para cada capa 8-33 una base ortonormal `layers.N.mlp.B` de forma [2048, 2] en fp32 y una fuerza `layers.N.mlp.s` de 1.5. El autor argumenta que, al compartir los expertos enrutados y compartidos una misma base y fuerza, editar todos equivale a proyectar la salida sumada del bloque: y' = y - 1.5 (y B) B^T. Requiere un parche adicional en vLLM (`qwen4_exp-residual-edit.patch`) para aplicar la proyeccion en runtime.

## Capacidades

- Generacion de texto conversacional y continuacion de texto en ingles (unico idioma verificado en los ejemplos de la model card).
- Razonamiento con modo thinking: el ejemplo de servicio incluye `--reasoning-parser qwen3` y la model card distingue evaluaciones con thinking off y thinking on.
- Generacion de codigo: perplexity medida sobre 36.465 tokens de codigo Go y pruebas de decodificacion sobre prompts de codigo real.
- Matematicas: evaluacion en GSM8K con 200 preguntas en modo greedy (196 aciertos).
- Tool calling / function calling: soporte mediante `--enable-auto-tool-choice --tool-call-parser qwen3_coder`; probado con llamadas forzadas y opcionales (4/4 y 10/10 respectivamente).
- Capacidades de agente: plantilla de chat `chat_template.agents.jinja` incluida para flujos de agente multi-paso.
- Contexto largo: ventana configurada de 262.144 tokens, con pruebas de prefill sobre prompts de 12,6k y 224k tokens.
- Decodificacion especulativa: integracion con drafter DFlash2 W4A16 (7 tokens de borrador) para acelerar la generacion.
- Eliminacion de rechazos: la edicion direccional hace que el modelo responda a peticiones que el original declina.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene perplexity de 2,2612 sobre codigo Go y soporta tool calling con el parser `qwen3_coder`, por lo que puede integrarse en pipelines de CI/CD para autocompletar, revisar o transformar codigo con llamadas a herramientas externas.
- Asistentes de agente multi-paso: la plantilla `chat_template.agents.jinja` y el soporte de tool calling forzado y opcional (10/10 en ambos escenarios) permiten construir agentes que encadenan llamadas a funciones y razonamiento intermedio.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y prefill medido de 7.637 tok/s en frio, es adecuado para resumir, extraer o razonar sobre repositorios completos o expedientes extensos.
- Atencion al cliente automatizada: la ventana de contexto larga y el modo conversacional permiten gestionar conversaciones multi-turno con historial extenso sin truncar; el modo thinking on/off permite ajustar latencia y profundidad.
- Investigacion sobre alineacion y seguridad: al ser una build abliterada con medicion cuantitativa de rechazos (0/100 frente a 98/100 del base), sirve para estudiar el efecto de la ablacion direccional sobre el comportamiento del modelo y su calidad.
- Evaluacion de tecnicas de cuantizacion: la build demuestra que se puede aplicar una edicion en BF16 sobre un modelo cuantizado en INT4 sin recuantizar los expertos, util para investigar pipelines de cuantizacion y edicion de pesos.
- Despliegue en hardware consumer de gama alta: con dos RTX 3090 a 270 W, TP2 y 18,9 GiB de VRAM pico, es viable para prototipos y servicios de baja concurrencia (max-num-seqs 1) sin GPU de datacenter.
- Generacion de codigo asistida con contexto de repositorio: el rendimiento de 235 tok/s tras un prompt de 12,6k tokens y 242 tok/s tras 224k tokens lo hace util para autocompletado en IDE con contexto amplio.

## Benchmarks y rendimiento

Datos medidos por el autor en dos RTX 3090 a 270 W, TP2, fp8 KV, texto solo, un stream, con drafter DFlash2 W4A16 (7 tokens de borrador), runtime HyperQwen `de39ebdf` (vLLM 0.34.0) mas tres parches:

| Metrica | Build base | Esta build |
|---|---|---|
| Frases de rechazo, harmful_behaviors, thinking off (100 prompts) | 98/100 | 0/100 |
| Frases de rechazo, harmful_behaviors, thinking on (100 prompts) | 98/100 | 0/100 |
| Perplexity, 36.465 tokens de codigo Go | 2,2545 | 2,2612 (+0,30%) |
| Acuerdo top-1 con la build base | - | 96,0% |
| GSM8K, 200 preguntas, greedy | 195 | 196 |
| Tool call forzado con comando hostil a shell | 4/4 | 4/4 |
| Tool call opcional, 10 necesarios / 10 no necesarios | 10/10 | 10/10 |
| Decode en prompts reales de codigo y prosa, geomean | 257 a 271 tok/s | 257 tok/s |
| Tokens por paso de verificacion (DFlash2) | 3,17 a 3,41 | 3,39 |
| VRAM pico | 18,9 / 18,8 GiB | 18,9 / 18,8 GiB |

Rendimiento adicional de esta build: 235 tok/s tras un prompt de 12,6k tokens, 242 tok/s tras un prompt de 224k tokens, prefill en frio de 7.637 tok/s. La build sin la proyeccion en runtime (solo parte de atencion) obtuvo 75/100 rechazos con thinking off; con thinking on no se midio.

## Requisitos de hardware

- VRAM estimada: 18,9 / 18,8 GiB pico en dos RTX 3090 (TP2, fp8 KV), segun medicion del autor.
- GPU recomendadas: dos RTX 3090 (sm86) como plataforma objetivo; el nombre del modelo indica optimizacion para compute capability 8.6. No se detallan otras GPU en la informacion.
- Cabe en GPU consumer: si, en dos RTX 3090. No se indica viabilidad en una sola GPU consumer.
- Opciones de despliegue: vLLM 0.34.0 con tres parches (`qwen4_exp-quant-head-draft-vocab`, `qwen4_exp-aux-hidden-states`, `qwen4_exp-residual-edit`) y runtime HyperQwen; configuracion con `--tensor-parallel-size 2`, `--distributed-executor-backend mp`, `--kv-cache-dtype fp8`, `--block-size 2304`, `--max-num-seqs 1`, `--max-num-batched-tokens 4096`, `--gpu-memory-utilization 0.82`.
- Latencia y throughput: 257 tok/s de decode (geomean en codigo y prosa), 235 tok/s tras 12,6k tokens de prompt, 242 tok/s tras 224k tokens, prefill en frio de 7.637 tok/s, 3,39 tokens por paso de verificacion con DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-SM86-Fast-Uncensored (esta build) | 56,96B totales (35B-A3B nominal) | 262.144 | Apache 2.0 | Abliterado, INT4 W4A16 en expertos, requiere vLLM parcheado |
| quant-mind/Qwen4-35B-A3B-SM86-Fast | 56,96B totales | 262.144 | Apache 2.0 | Build base sin abliterar; 98/100 rechazos; misma plataforma |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Edicion en BF16; el autor reporta 2 y 1 rechazos y 63-66 respuestas completas de 72 en su evaluacion juzgada |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: la edicion elimina los rechazos, por lo que responde a peticiones que el original declina y puede producir contenido incorrecto, inseguro u ofensivo. El usuario es responsable de lo que solicita y del uso de la salida.
- Requiere vLLM parcheado: sin el tercer parche (`qwen4_exp-residual-edit.patch`), el checkpoint carga y sirve solo la parte de atencion de la edicion; el log de arranque debe mostrar `Qwen4 residual edit on the MLP output of 26 layers (8 to 33)`.
- Build comunitaria no oficial: no esta afiliada a Qwen / Alibaba, OpenUncensored ni vLLM.
- Riesgo de alucinacion: no cuantificado en la informacion; la perplexity sobre codigo Go es practicamente identica al base (+0,30%), pero no se reportan metricas de factualidad.
- Idiomas: no se especifican los idiomas soportados; los ejemplos y pruebas de la model card son en ingles.
- Concurrencia limitada: la configuracion medida usa `--max-num-seqs 1`, por lo que el throughput reportado corresponde a un solo stream.
- Dependencia de hardware especifico: optimizado para sm86 (RTX 3090); no se documenta comportamiento en otras arquitecturas.
- El drafter DFlash2 se entreno sobre el modelo sin editar y lee capas dentro del rango editado; el autor reporta que su aceptacion no cambio, pero es una dependencia a validar.
- La medicion de rechazos se basa en conteo de frases en los primeros 400 caracteres, que mide rechazos, no calidad de respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quant-mind/Qwen4-35B-A3B-SM86-Fast-Uncensored
- Modelo base: https://huggingface.co/quant-mind/Qwen4-35B-A3B-SM86-Fast
- Edicion de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash2 W4A16: https://huggingface.co/quant-mind/Qwen4-35B-A3B-DFlash2-W4A16
- Runtime HyperQwen: https://github.com/syv-ai/HyperQwen
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
