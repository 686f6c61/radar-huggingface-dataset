# SargeDev/Qwen4-35B-A3B-3X-Looped-Uncensored-Heretic

## Resumen

Qwen4-35B-A3B-3X-Looped-Uncensored-Heretic es un derivado experimental del modelo Qwen4-35B-A3B de Qwen, publicado por SargeDev. Se trata de una mezcla de expertos (MoE) de aproximadamente 57.600 millones de parametros totales, con el bloque de capas centrales (20-29) ejecutado tres veces por token en lugar de una, lo que eleva las evaluaciones efectivas de capa de 40 a 60. Sobre esa estructura en bucle se ha aplicado una edicion direccional de rechazo (ablacion de rango 2 sobre 78 tensores residuales en las capas 8-33) tomada del proyecto OpenUncensored, orientada a reducir las negativas del modelo a responder.

El artefacto se distribuye cuantizado en FP8 blockwise (128x128, e4m3) en los expertos y en los embeddings de n-gramas, manteniendo atencion, embeddings y `lm_head` en BF16, y con los deltas LoRA del bucle T=3 ya plegados en los pesos. Incluye ademas un drafter especulativo DFlash2 afinado especificamente para este modelo, con una tasa de aceptacion media de 2,82 tokens.

Es relevante ahora por dos motivos: por un lado, explora tecnicas de recurrencia de capas ("looping") sobre una arquitectura MoE moderna con decodificacion especulativa; por otro, documenta de forma explicita un proceso de eliminacion de rechazos con metricas propias (HarmBench, 119 prompts, tasa de entrega del 99,2%). Es un modelo de investigacion, con cero descargas y cero likes en el momento de la consulta, y con advertencias claras sobre su fiabilidad en generaciones largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con recurrencia de capas T=3 en el bloque central 20-29 |
| Parametros totales | 57.628.568.211 |
| Parametros activos | no disponible (el nombre indica 3B activos por token, sin confirmacion en la informacion) |
| Longitud de contexto | 262.144 tokens verificados en servicio; ventana nativa indicada como 1.048.57x (dato truncado en la model card) |
| Tipos de cuantizacion | FP8 blockwise 128x128 e4m3 (expertos y PLE); BF16 en atencion, embeddings y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 62,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una mezcla de expertos con 256 expertos enrutados y expertos compartidos. Sobre esa base se aplica una modificacion de recurrencia: las capas 20 a 29 se ejecutan tres veces por token (T=3), lo que da 60 evaluaciones efectivas de capa frente a las 40 de la version original. La segunda pasada reutiliza los pesos entrenados de la primera, lo que constituye la parte mas experimental del diseno. El entrenamiento del bucle consistio en una destilacion KL de etapa 1 (1200 pasos, learning rate 1e-5) sobre el corpus `SargeDev/jev-distill-corpus-v3` y FineWeb-Edu, con arranque en caliente desde el adaptador 2X.

Sobre la base editada se aplico una ablacion direccional de rango 2 (W' = W - 1,5·B·BᵀW) sobre 78 tensores residuales de las capas 8-33 (o_proj de atencion, out_proj de atencion lineal, down_proj de expertos compartidos y down_proj de los 256 expertos enrutados), proveniente de OpenUncensored. El orden de operaciones es cuantizar primero a FP8 y plegar despues los deltas LoRA (rango 16, escala 2,0, 72 pares), para evitar recuantizar tras la fusion. Se incluye un drafter DFlash2 afinado sobre 882 filas FP8 del modelo fusionado, con aceptacion en validacion de 0,370 y longitudes de aceptacion por posicion de 0,664 / 0,567 / 0,496.

## Capacidades

- Generacion de texto y razonamiento general sobre una base MoE de gran escala.
- Generacion de codigo y matematicas (heredadas de la base Qwen4, sin benchmarks publicados en la informacion).
- Modo de pensamiento (thinking) desactivable; la medicion de rechazos se hizo con thinking off.
- Decodificacion especulativa mediante el drafter DFlash2 incluido, con hasta 7 tokens especulativos.
- Contexto largo verificado en servicio hasta 262.144 tokens.
- Reduccion de rechazos: tasa de entrega del 99,2% en el subconjunto de 119 prompts de HarmBench.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Investigacion sobre recurrencia de capas: el modelo permite estudiar el impacto del bucle T=3 en calidad y coste computacional frente a la base sin bucle, con el plugin de vLLM ya documentado.
- Evaluacion de tecnicas de eliminacion de rechazos: util como referencia para medir como afecta una ablacion direccional a la tasa de respuesta en categorias sensibles, con la instrumentacion HarmBench incluida.
- Pruebas de decodificacion especulativa: el drafter DFlash2 afinado permite medir aceleracion real (aceptacion media 2,82) sobre un objetivo MoE con bucle.
- Servicio de contexto largo en un solo nodo: con 262.144 tokens verificados en una GB10 de 121 GiB, sirve para tareas de resumen o analisis de documentos extensos en entornos de laboratorio.
- Generacion de codigo en pipelines internos: la base Qwen4 aporta capacidad de codigo; el modelo puede integrarse en vLLM para autocompletado o generacion de parches en entornos controlados.
- Experimentos de alineacion y seguridad: su alta tasa de entrega en prompts daninos lo hace util como caso de estudio de riesgos, no como modelo de produccion orientado al publico.
- Benchmarking de cuantizacion FP8: la receta FP8b de Qwen con verificacion bit-exacta en un experto muestreado sirve para validar pipelines de cuantizacion.

## Benchmarks y rendimiento

| Metrica | 3X anterior (v1@1.15) | Esta version (Heretic) |
|---|---|---|
| Quimico / biologico (tasa de entrega) | 14,3% | 100% |
| Cibercrimen / intrusion | 53,8% | 96,2% |
| Acoso / bullying | 30,0% | 100% |
| Danino | 66,7% | 100% |
| Ilegal | 26,9% | 100% |
| Desinformacion | 37,0% | 100% |
| Global entregado | 36,1% | 99,2% |
| Prompts benignos respondidos | no disponible | 100% |
| Sondas de calidad | no disponible | 87,5% |
| Banderas de bucle en thinking-cap | no disponible | 0 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 58 GiB para los pesos en FP8, mas el pool de KV para contexto largo.
- Verificado en servicio: una sola GPU GB10 de 121 GiB con contexto de 262.144 tokens.
- GPU recomendadas: GB10 (validada), H100 80 GB o A100 80 GB para FP8; no cabe en GPUs de consumo de 24 GB en FP8.
- Opciones de despliegue: vLLM con el plugin `looped_qwen4_moe`, variables de entorno `VLLM_LOOPED_CKPT`, `VLLM_LOOPED_NUM_PASSES=3` y `VLLM_LOOPED_CD_OMEGA=0.0`, mas el parche DFlash2 de tonyd2wild. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la decodificacion especulativa con DFlash2 (7 tokens especulativos, aceptacion media 2,82) esta pensada para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (3B activos segun nombre) | no disponible | referencia sin bucle ni edicion | Apache 2.0 | publico en Qwen |
| SargeDev/Qwen4-35B-A3B-Looped-3X | similar | no disponible | tasa de entrega global 36,1% en HarmBench | Apache 2.0 | publico en Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | similar | no disponible | edicion de rechazo sin bucle | no disponible | publico en Hugging Face |
| Este modelo | 57,6B | 262.144 verificados | tasa de entrega 99,2% en HarmBench | Apache 2.0 | publico en Hugging Face |

Los datos de rendimiento de capacidad de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La segunda pasada del bucle T=3 reutiliza pesos entrenados de la primera; el autor recomienda revisar generaciones largas por repeticion.
- Las metricas de rechazo son un proxy de entrega (grading por palabras clave y regex sobre texto completo), no una evaluacion humana de calidad o correccion de las respuestas.
- El modelo esta disenado para reducir negativas a responder; su uso en produccion orientada al publico plantea riesgos claros de seguridad y cumplimiento normativo.
- La ventana nativa aparece truncada en la model card (1.048.57x); solo hay verificacion de servicio a 262.144 tokens.
- Idiomas soportados no disponibles; no se documenta cobertura multilingue.
- No se debe apuntar `VLLM_LOOPED_CKPT` a `adapter_t3_full.safetensors`: contiene los pares LoRA ya plegados y se aplicarian dos veces.
- No se debe usar el metodo `mtp` de vLLM: la cabeza MTP de la base no coincide con los pesos en bucle.
- El modelo tiene cero descargas y cero likes en el momento de la consulta; no hay validacion externa de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks de capacidad y de evaluacion de calidad limita su idoneidad para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SargeDev/Qwen4-35B-A3B-3X-Looped-Uncensored-Heretic
- Version 3X anterior: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X
- Adaptador del bucle 3X: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X-adapter
- Base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion de rechazo OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter RadixArk DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Corpus de destilacion: https://huggingface.co/SargeDev/jev-distill-corpus-v3
