# paulmonday/Qwen4-35B-A3B-Twain-LoRA

## Resumen

`paulmonday/Qwen4-35B-A3B-Twain-LoRA` es un adaptador LoRA de transferencia de estilo entrenado sobre el modelo base `Qwen/Qwen4-35B-A3B`. Su objetivo es generar pasajes breves de ficcion (250-450 palabras) imitando la prosa de Mark Twain a partir de un brief estructurado con cinco etiquetas. El autor lo publica como pieza intermedia de un pipeline de tres pasos (outline, draft, refine) y advierte explicitamente de que no debe usarse de forma aislada.

El adaptador no es un modelo autonomo: requiere cargar el modelo base Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos, segun la nomenclatura del identificador) y aplicar el LoRA mediante vLLM con soporte de LoRA en expertos y modulos de embedding. El repo pesa 2,3 GB y se distribuye bajo licencia Apache 2.0. Su interes radica en demostrar un caso de uso muy concreto: especializacion estilistica de un modelo grande mediante LoRA de rango 32 entrenado con solo 3.215 pasajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre Qwen4-35B-A3B (MoE) |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | 8.192 tokens (configuracion recomendada en vLLM) |
| Tipos de cuantizacion | no disponible (el autor indica que las versiones cuantizadas no han sido probadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (LoRA adapter) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre el modelo base Qwen4-35B-A3B, que emplea una arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos. El LoRA cubre tambien los expertos compartidos y la capa de salida, lo que exige flags especificos en vLLM (`--enable-moe-shared-loras`, `--enable-lora-embedding-modules`, `--max-expert-lora-rank 32`). El modelo base incorpora una tabla de n-gramas de aproximadamente 41 GB que, segun el autor, puede mantenerse en RAM convencional mediante `--engram-config '{"cpu_offload":true,"dp_shared_memory":false}'`.

El entrenamiento se realizo con 3.215 pasajes extraidos de 16 libros de Project Gutenberg (mas 40 pasajes de validacion). Un LLM genero un brief estructurado para cada pasaje y el adaptador aprendio a reconstruir el pasaje a partir del brief. Hiperparametros: rango 32, una epoca, learning rate 1,9e-4, batch size 16, entrenado en Tinker. El prompt de entrenamiento usa las etiquetas `Setting`, `Characters`, `Narration`, `Context` y `Events` en ese orden exacto, con las etiquetas think desactivadas.

## Capacidades

- Generacion de ficcion breve en estilo Mark Twain (250-450 palabras por pasaje).
- Transferencia de estilo a partir de un brief estructurado con cinco campos.
- Redaccion de prosa con "oido" para el registro y el ritmo del autor imitado.
- Generacion de texto en ingles unicamente.
- Integracion con vLLM como modulo LoRA servido junto al modelo base.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso de forma nativa.
- No genera tramas coherentes por si solo: depende de un LLM externo para el outline y la refinacion.

## Casos de uso

- Generacion asistida de relatos cortos: el adaptador redacta cada escena a partir de un brief detallado producido por un LLM fuerte (Claude, GPT, Gemini), y un tercer paso de refinado repara coherencia y continuidad. Apropiado porque el LoRA esta entrenado especificamente para ese formato de brief.
- Prototipado de estilo en editorial: escritores o editores pueden generar borradores con voz twainiana para evaluar tono antes de reescribir manualmente.
- Experimentos academicos de style transfer: el pipeline reproducible (outline, draft, refine) sirve como banco de pruebas para estudiar hasta que punto un LoRA de rango 32 captura el estilo de un autor.
- Generacion de contenido educativo: crear pasajes de ejemplo en estilo clasico del siglo XIX para materiales de lectura o ejercicios de escritura creativa.
- Investigacion sobre pipelines multi-modelo: el caso documenta que el 89% de las palabras del texto final provienen de los borradores del adaptador (medido como secuencias compartidas de cuatro palabras), lo que permite estudiar la division de trabajo entre modelos.
- Servicio de generacion de ficcion por lotes: desplegado en vLLM con `--enable-lora`, se pueden servir multiples adaptadores estilisticos sobre el mismo modelo base compartiendo la memoria del Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una metrica interna: en sus historias de prueba, el 89% de las palabras del texto final provienen de los borradores del adaptador (contadas como secuencias compartidas de cuatro palabras).

## Requisitos de hardware

- VRAM estimada: aproximadamente 87 GB con la configuracion recomendada (RTX PRO 6000 de 96 GB), manteniendo la tabla de n-gramas del modelo base (unos 41 GB) en RAM convencional.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la unica probada por el autor. Por capacidad, encajan tambien A100 80 GB (justo) y H100 80/96 GB, aunque no estan verificadas.
- GPU de consumo: el autor indica que las tarjetas mas pequenas y las versiones cuantizadas no han sido probadas. Con 87 GB de uso, no cabe en RTX 4090 (24 GB) ni en GPU consumer actuales sin cuantizacion no validada.
- Despliegue: vLLM nightly `0.36.0rc1.dev304+g11fe12931` con transformers 5.27.1. La version estable vLLM 0.35.0 no soporta el modelo base. Requiere `--trust-remote-code`, `--language-model-only`, `--max-model-len 8192`, `--gpu-memory-utilization 0.92`, `--enable-lora`, `--max-lora-rank 128`, `--max-expert-lora-rank 32`, `--enable-moe-shared-loras`, `--enable-lora-embedding-modules` y el engram config con CPU offload.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Twain-LoRA | 35B totales / 3B activos (base) + LoRA r32 | 8.192 | LoRA de estilo sobre MoE | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | LLM general MoE | no disponible | Hugging Face |
| Adaptadores LoRA de estilo genericos | variable | depende del base | style transfer | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no debe usarse solo: pierde la coherencia de quien sabe que y las tramas no cuadran. Requiere un LLM fuerte para el outline (paso 1) y el refinado (paso 3).
- Entrenado exclusivamente en ingles; no hay soporte multilingue.
- Entrenado con un unico formato de prompt (cinco etiquetas en orden fijo). Desviarse del formato degrada la salida.
- Temperatura recomendada 0,7 y etiquetas think desactivadas; otros ajustes no estan validados.
- No se han probado versiones cuantizadas ni GPU de menos de 96 GB.
- vLLM 0.35.0 no soporta el modelo base; hace falta un build nightly concreta, lo que introduce riesgo de inestabilidad en produccion.
- `--trust-remote-code` ejecuta codigo Python del repositorio del modelo base; revisar antes de desplegar.
- Riesgo de alucinacion en detalles de trama si el brief no es lo bastante detallado; el autor recomienda briefs densos con cinco a siete eventos concretos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Twain-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ejemplo completo (elefante): https://huggingface.co/paulmonday/Qwen4-35B-A3B-Twain-LoRA/tree/main/examples/elephant
- Pipeline: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Twain-LoRA/blob/main/pipeline.py
- Prompts de outline y refine: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Twain-LoRA/tree/main/prompts
- Wheels nightly de vLLM: https://wheels.vllm.ai/nightly/cu132
