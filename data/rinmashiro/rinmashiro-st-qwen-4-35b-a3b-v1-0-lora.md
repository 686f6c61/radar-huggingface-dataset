# RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA

## Resumen

RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA es un adaptador PEFT LoRA de rango 16 publicado por RINMASHIRO, diseñado para acoplarse estrictamente al checkpoint base ScarletKc/ScarletKc-3.0-Flash en la revision 285da6f2bc911611fe8e7c8340108943a0381420. El adaptador forma parte de una familia de publicaciones del mismo autor que incluye el modelo fusionado en BF16 y un kit de cuantizaciones GGUF generadas con imatrix.

El modelo base pertenece a la familia Qwen4 MoE (etiquetado como qwen4_moe) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, segun la nomenclatura 35B-A3B. La arquitectura combina atencion completa con capas de atencion lineal Gated DeltaNet y expertos MoE con un experto compartido, ademas de un codificador visual y una cabeza MTP. El adaptador ajusta 220 matrices (16,22 millones de parametros entrenables, el 0,0290 % del total) sin tocar los expertos enrutados, las tablas PLE, el codificador visual ni la cabeza MTP.

El proposito declarado es el ajuste fino para roleplay literario en chino orientado a SillyTavern, con datos de conversaciones seleccionadas destiladas de un modelo profesor y corpus estructurados de accion, trama y dialogo de contenido para adultos (18+). Es relevante como ejemplo de adaptacion ligera sobre un modelo MoE hibrido multimodal de gran tamano, aunque su alcance es experimental y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion completa y atencion lineal Gated DeltaNet, codificador visual y cabeza MTP (heredada del base Qwen4 MoE) |
| Parametros totales | 35B en el modelo base; el adaptador LoRA contiene 16,22M parametros entrenables (0,0290 % del total) |
| Parametros activos | ~3B (nomenclatura A3B del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix en repositorio separado; el adaptador se distribuye en safetensors (PEFT) |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA, r=16, lora_alpha=32, lora_dropout=0.0, ~65 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base Qwen4 MoE de 35B totales y ~3B activos. La arquitectura del base combina capas de atencion completa con capas de atencion lineal Gated DeltaNet, un bloque MoE con experto compartido, un codificador visual (pipeline image-text-to-text) y una cabeza MTP. El LoRA incide exclusivamente en las proyecciones q_proj, k_proj, v_proj y o_proj de la atencion completa, en in_proj_qkv y out_proj de Gated DeltaNet, y en gate_proj, up_proj y down_proj del experto compartido del MoE. No modifica los expertos enrutados, las tablas PLE, el codificador visual ni la cabeza MTP.

El entrenamiento descrito por el autor es un experimento personal de ajuste fino para roleplay literario en chino en SillyTavern, usando conversaciones seleccionadas destiladas de un modelo profesor y corpus estructurados de accion, trama y dialogo de contenido 18+. La model card menciona DPO entre las etiquetas, pero no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni la receta de optimizacion. El adaptador esta fijado a una revision concreta del base (285da6f2bc911611fe8e7c8340108943a0381420), lo que implica que cargarlo sobre otra revision puede producir incompatibilidades.

## Capacidades

- Generacion de texto creativo y narrativo en chino, con foco en roleplay literario y conversaciones multi-turno estilo SillyTavern.
- Capacidad multimodal imagen-texto a texto heredada del modelo base (pipeline image-text-to-text), aunque el adaptador no modifica el codificador visual.
- Razonamiento y generacion de codigo heredados del base Qwen4 MoE; el adaptador no los refuerza ni los degrada de forma declarada.
- Soporte multilingue en zh, en y ja, con especializacion clara en chino.
- Compatibilidad con flujos de SillyTavern y presets de muestreo recomendados por el autor en la model card principal.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Roleplay literario en SillyTavern: el adaptador esta entrenado especificamente para conversaciones multi-turno con personajes en chino, por lo que es adecuado para sesiones de escritura colaborativa y narrativa interactiva con presets de muestreo recomendados por el autor.
- Generacion de ficcion para adultos: el corpus de entrenamiento incluye material 18+ estructurado en accion, trama y dialogo, lo que lo hace util para proyectos de ficcion adulta consentida y etiquetada.
- Prototipado de personajes conversacionales: al ser un LoRA de ~65 MB sobre un base de 35B, permite iterar estilos narrativos sin redistribuir pesos completos, util en entornos de investigacion sobre estilizacion de modelos.
- Investigacion sobre adaptacion ligera de MoE: el adaptador sirve como caso de estudio de ajuste de bajo rango sobre un MoE hibrido con atencion lineal, mostrando que se pueden modificar 220 matrices sin tocar expertos enrutados.
- Despliegue en local con cuantizacion GGUF: el repositorio hermano con cuantizaciones imatrix permite ejecutar el modelo fusionado en entornos con VRAM limitada usando llama.cpp u Ollama, aunque el adaptador en si requiere el base en BF16 o su version fusionada.
- Evaluacion de tecnicas de destilacion: el autor menciona datos destilados de un modelo profesor, por lo que el adaptador puede usarse como referencia en estudios sobre destilacion aplicada a roleplay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa ~65 MB, pero requiere cargar el modelo base ScarletKc/ScarletKc-3.0-Flash en BF16 para inferencia con transformers + peft, lo que implica del orden de 70 GB de VRAM o descarga en CPU/offload para 35B en BF16.
- Para el modelo fusionado en BF16 se necesitan GPUs de clase A100 80GB o H100 80GB, o configuraciones multi-GPU.
- Con las cuantizaciones GGUF del repositorio hermano (imatrix) el modelo puede ejecutarse en GPUs consumer de gama alta (RTX 4090 24GB en cuantizaciones bajas, con offload a RAM para cuantizaciones mayores), aunque no se especifican tamanos exactos de cuantizacion en la informacion disponible.
- Opciones de despliegue: transformers + peft (recomendado por el autor con AutoModelForImageTextToText y trust_remote_code), llama.cpp u Ollama para las versiones GGUF, y potencialmente vLLM o TGI para el modelo fusionado aunque no se documenta compatibilidad explicita.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA | 16,22M entrenables sobre base 35B-A3B | no disponible | Apache 2.0 | Hugging Face, 14 descargas | Adaptador LoRA para roleplay en chino |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0 | 35B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face | Version fusionada BF16 del mismo ajuste |
| ScarletKc/ScarletKc-3.0-Flash | 35B totales, ~3B activos (Qwen4 MoE) | no disponible | no disponible | Hugging Face | Modelo base sin el ajuste de roleplay |
| Qwen4 MoE 35B-A3B (familia base) | 35B totales, ~3B activos | no disponible | no disponible | Hugging Face | Arquitectura original sin ajuste |

## Limitaciones y advertencias

- Contenido 18+: el adaptador esta entrenado con material para adultos y etiquetado como not-for-all-audiences y nsfw; su uso debe ser legal y conforme a las politicas de la plataforma de despliegue.
- Fijado a una revision concreta del base (285da6f2bc911611fe8e7c8340108943a0381420); cargarlo sobre otra revision puede fallar o degradar el comportamiento.
- Especializacion estrecha en roleplay en chino: el rendimiento en otras tareas (codigo, matematicas, razonamiento general) no esta evaluado y probablemente herede el del base sin mejora.
- Riesgo de alucinacion propio de modelos generativos de 35B en contextos narrativos largos; no hay evaluaciones publicadas que lo cuantifiquen.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines automatizados que requieran esas capacidades.
- El numero de descargas (14) y likes (0) indica un modelo experimental sin validacion comunitaria amplia; no hay benchmarks publicados.
- La licencia Apache 2.0 del adaptador no necesariamente cubre el modelo base ScarletKc/ScarletKc-3.0-Flash, cuya licencia no esta disponible en la informacion proporcionada; conviene verificar antes de uso comercial.

## Enlaces

- Adaptador LoRA: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA
- Modelo fusionado BF16: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0
- Cuantizaciones GGUF (imatrix): https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
