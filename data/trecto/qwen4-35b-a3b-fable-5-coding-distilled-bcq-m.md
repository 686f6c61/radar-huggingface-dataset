# Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M es una cuantización de formato BCQ (versión media, "M") del modelo banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF, un fine-tune LoRA de destilación para código sobre Qwen4-35B-A3B. Lo publica el usuario Trecto, que solo modifica el formato de los pesos; el crédito del modelo base corresponde a su autor original. La arquitectura subyacente es un transformer MoE (mixture of experts) de Qwen con 35B de parámetros totales y 3B activos, y el repositorio ocupa 47,3 GB con 20.480.458.752 parámetros declarados en los metadatos del Hub.

El interés de esta ficha es que el formato BCQ no es GGUF: está pensado para ejecutarse exclusivamente en el runtime PreonStar (p36) sobre placas AMD BC-250 con backend Vulkan, lo que lo convierte en una pieza muy específica de hardware. El proceso de cuantización parte de los pesos BF16 originales de Qwen/Qwen4-35B-A3B con el adaptador LoRA integrado a escala 1.0, evitando el doble error de redondeo que implicaría recuantizar un GGUF ya cuantizado.

El modelo está pensado para tareas de código, agentes y herramientas, con soporte multilingüe en ocho idiomas declarados y licencia Apache 2.0. Las métricas publicadas por el autor (KL, top-1, perplexidad) muestran una degradación pequeña frente al profesor BF16 en los dominios evaluados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con GatedDeltaNet y atención; incluye cabeza MTP |
| Parámetros totales | 35B (20.480.458.752 parámetros en metadatos del Hub) |
| Parámetros activos | 3B (según el nombre del modelo, A3B) |
| Longitud de contexto | No disponible (se mencionan evaluaciones a 2K, 4K, 6K y 8K tokens) |
| Tipos de cuantización | BCQ-M (2.836 bpw en expertos enrutados; 12,43 GiB de pesos residentes en GPU); BCQ-S (2.670 bpw) como variante menor |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar (multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (formato propietario del runtime PreonStar, no GGUF); manifiesto `bcq.json` y `bcq.q8_0.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos. Sobre él se aplicó un adaptador LoRA de rango 32 y alpha 32 (archivo `adapter_bf16.safetensors`), destilado para código, que modifica exactamente 250 tensores: expertos compartidos (40 capas), proyecciones GatedDeltaNet (30 capas) y proyecciones q/k/v/o de atención (10 capas). Los expertos enrutados, los routers, `lm_head`, `embed_tokens`, las tablas PLE y la cabeza MTP no se modifican.

La cuantización BCQ-M se construye desde los pesos BF16 originales de Qwen/Qwen4-35B-A3B con el adaptador fusionado a escala 1.0 (ajustado contra el GGUF Q8_0 del autor). El formato asigna 2.836 bits por peso a los expertos enrutados y mantiene los pesos residentes en GPU en 12,43 GiB (13.351.920.920 bytes). La cabeza `lm_head` usa un esquema "bucketed head": 72.700 filas calientes en `q8r` (que cubren el 99,5 % de la masa de eval6 y el 99,5 % de una Wikipedia de 20 idiomas) y 175.620 filas frías en `nf4b`. Se incluye la actualización de la cabeza MTP de Qwen del 2026-12-07, que aporta un +4 % de velocidad frente a la cabeza original en este paquete.

## Capacidades

- Generación de texto y razonamiento en dominios de código, matemáticas, herramientas, agentes y chat.
- Soporte de tool calling y function calling (dominio "tools" evaluado con KL 0.0164).
- Razonamiento agéntico y multi-paso (dominio "agentic_code" evaluado con KL 0.0288).
- Capacidades multilingües en inglés, chino, portugués, español, japonés, coreano, ruso y árabe.
- Decodificación especulativa mediante cabeza MTP (multi-token prediction) con configuración `--mtp-draft 5 --mtp-margin 1.0`.
- Destilación específica para código (Fable-5-Coding-Distilled), orientada a tareas de programación y agentes.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Generación de código en producción: el modelo está destilado específicamente para código y soporta tool calling, por lo que puede integrarse en pipelines de CI/CD para autocompletar, refactorizar o generar pruebas unitarias con llamadas a herramientas.
- Agentes de código autónomos: el dominio "agentic_code" obtiene KL 0.0288 frente al profesor BF16, lo que indica que el modelo conserva el comportamiento de razonamiento multi-paso necesario para agentes que planifican y ejecutan acciones.
- Asistentes de atención al cliente multilingües: con soporte para ocho idiomas y contexto evaluado hasta 8K tokens, puede gestionar conversaciones multi-turno en español, portugués o árabe sin degradación grave.
- Automatización de tareas con herramientas: el dominio "tools" (KL 0.0164, top-1 97,90 %) lo hace adecuado para orquestación de llamadas a APIs y function calling en entornos de producción.
- Razonamiento matemático asistido: el dominio "math" (KL 0.0400, top-1 95,82 %) permite usarlo en tutores o validadores de problemas matemáticos.
- Despliegue en hardware de bajo consumo: al ocupar 12,43 GiB de pesos residentes en GPU y ejecutarse en AMD BC-250 con Vulkan, es una opción para entornos con GPU integrada o placas de bajo coste donde no cabe un modelo de 35B en BF16.
- Evaluación de cuantizaciones: sirve como referencia para comparar el impacto de BCQ-M frente a BCQ-S (KL 0.0381 frente a 0.0462 en eval6) en un mismo fine-tune.

## Benchmarks y rendimiento

Evaluación eval6 (tokens de turno de asistente, profesor BF16 Fable, top-4096, evaluador torch sin cuantización de KV):

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL | Top-1 | Top-5 | KL BCQ-S |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,362 | 1,358 | 0,0164 | 97,90 % | 99,98 % | 0,0200 |
| agentic_code | 10.013 | 2,221 | 2,221 | 0,0288 | 94,12 % | 99,84 % | 0,0345 |
| math | 14.916 | 1,699 | 1,689 | 0,0400 | 95,82 % | 99,92 % | 0,0442 |
| chat | 17.080 | 2,848 | 2,868 | 0,0488 | 92,04 % | 99,88 % | 0,0631 |
| Todos los tokens de asistente | 47.398 | 2,112 | 2,113 | 0,0381 | 94,33 % | 99,89 % | 0,0462 |

Otros datos publicados:

- eval6 prose PPL: 6,420 (BF16: 6,248).
- pass@1 en 6 tareas de QA, 5 de código y 5 de herramientas sobre BC-250: 1,0 / 1,0, sin bucles.
- Verificación GPTQ: KLD 0,0971 y top-1 89,7 % (BCQ-S: 0,1062 y 88,8 %).
- Velocidad en AMD BC-250 (128 tokens, PreonStar b329f43, PLE Q8_0): decodificación con MTP desactivado a 2K de 98,6–99,5 t/s; con MTP activado a 2K de 113,9–117,3 t/s; media con MTP en 2K/4K/6K/8K de 113,6–116,4 t/s; 1,97 tokens de borrador aceptados por verificación.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,43 GiB de pesos residentes en GPU (13.351.920.920 bytes) para BCQ-M; la variante BCQ-S ocupa 11,81 GiB.
- GPU recomendada: AMD BC-250 (placa objetivo del runtime PreonStar con backend Vulkan). No se documentan otras GPU compatibles.
- Compatibilidad con GPU de consumo: no disponible; el formato BCQ solo se ejecuta en PreonStar, por lo que no hay soporte conocido en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: exclusivamente PreonStar (p36), commit `4882b3d` o posterior (cabeza bucketizada) y `9c7d94e` o posterior para la tabla PLE Q8_0. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 98,6–99,5 t/s con MTP desactivado a 2K y 113,6–117,3 t/s con MTP activado en BC-250.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M (este) | 35B totales / 3B activos | No disponible | KL 0,0381 en eval6 | Apache 2.0 | Hugging Face, solo PreonStar |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ (BCQ-S v3.0) | 35B totales / 3B activos | No disponible | KL 0,0462 en eval6 | Apache 2.0 | Hugging Face, solo PreonStar |
| Qwen4-35B-A3B-BCQ-M (base sin fine-tune) | 35B totales / 3B activos | No disponible | 100,1 t/s a 2K sin MTP | Apache 2.0 | Hugging Face, solo PreonStar |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face, GGUF |

## Limitaciones y advertencias

- El formato BCQ no es GGUF y solo funciona en el runtime PreonStar; no puede cargarse en llama.cpp, Ollama, vLLM ni TGI.
- Requiere una placa AMD BC-250 con Vulkan; no hay evidencia de funcionamiento en otras GPU.
- La cabeza MTP no se reentrenó para el LoRA, por lo que predice peor el texto del fine-tune: la decodificación especulativa gana menos que en el modelo base (1,97 frente a 2,81 tokens aceptados por verificación).
- No se han medido eval6 en el runtime p36 para esta build ni la comprobación multilingüe de la cabeza.
- La longitud de contexto no está declarada en la información disponible; las evaluaciones solo llegan a 8K tokens.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo es un fine-tune destilado y hereda los sesgos del modelo base Qwen4-35B-A3B.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime PreonStar (repositorio de terceros) debe verificarse por separado.
- El repositorio tiene 297 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M
- Modelo base (GGUF): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BCQ-S: https://huggingface.co/Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ
- Modelo base BCQ-M sin fine-tune: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Documentación de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- Repositorio del formato BCQ: https://github.com/Trecto34/bcq-quant
