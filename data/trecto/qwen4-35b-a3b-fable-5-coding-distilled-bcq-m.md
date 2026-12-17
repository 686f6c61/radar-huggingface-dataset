# Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M es una cuantización en formato BCQ-M del modelo banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF, un ajuste fino LoRA de Qwen4-35B-A3B orientado a código. Lo publica el usuario Trecto y su aportación es exclusivamente el cambio de formato de pesos: todos los créditos del modelo base corresponden a su autor original.

El modelo subyacente es un transformer MoE de 35B parámetros totales con 3B activos por token, destilado para tareas de programación. Esta variante BCQ-M cuantiza los expertos enrutados a 2,836 bits por peso (bpw), ocupando 12,43 GiB de pesos residentes en GPU, y se distribuye con un head en cubetas (`q8r` para 72.700 filas calientes y `nf4b` para 175.620 filas frías).

Su relevancia es acotada pero específica: BCQ no es GGUF y solo funciona en el runtime PreonStar (`p36`), orientado a la placa AMD BC-250 con backend Vulkan. Es, por tanto, una pieza de infraestructura para despliegue en hardware AMD de gama baja, no un modelo de propósito general para ecosistemas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con GatedDeltaNet y atención; incluye head MTP |
| Parametros totales | 20.480.458.752 (según metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | No disponible (los benchmarks de velocidad cubren hasta 8K tokens) |
| Tipos de cuantizacion | BCQ-M: expertos enrutados a 2,836 bpw; head en cubetas con filas `q8r` y `nf4b`; tabla PLE en Q8_0 o q4 |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ v3 (no GGUF); requiere PreonStar `p36` commit `4882b3d` o posterior (`9c7d94e` o posterior para la tabla PLE Q8_0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que incorpora capas GatedDeltaNet y mecanismos de atención. Sobre él, el autor original aplicó un LoRA de rango 32 y alpha 32 para destilación orientada a código (Fable-5-Coding-Distilled). Según la model card, el adaptador modifica exactamente 250 tensores: expertos compartidos (40 capas), proyecciones GatedDeltaNet (30 capas) y proyecciones q/k/v/o de atención (10 capas). Los expertos enrutados, routers, `lm_head`, `embed_tokens`, las tablas PLE y el head MTP no se modifican.

Esta cuantización BCQ-M se construye desde los pesos BF16 originales de Qwen/Qwen4-35B-A3B con el adaptador fusionado a escala 1,0, en lugar de recuantizar los GGUF ya cuantizados, para evitar acumular dos errores de redondeo. El head MTP incluido es la actualización de Qwen del 2026-12-07, que aporta un +4 % de velocidad frente al head original en este paquete. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset de destilación.

## Capacidades

- Generación de texto y razonamiento en tareas de código (el ajuste fino está orientado a programación).
- Soporte de tool calling y function calling, validado en las pruebas del autor (pass@1 de 1,0 en 5 tareas de herramientas).
- Razonamiento agéntico de múltiples pasos y código agéntico, con pass@1 de 1,0 en 5 tareas de código y 0 bucles detectados.
- Capacidades matemáticas (dominio `math` evaluado con PPL 1,689 y top-1 del 95,82 %).
- Multilingüe en 8 idiomas declarados (en, zh, pt, es, ja, ko, ru, ar).
- Decodificación especulativa mediante head MTP con borrador configurable (`--mtp-draft 5 --mtp-margin 1.0`).
- No se declaran capacidades de visión ni audio en la información disponible.

## Casos de uso

- Asistente de programación en local sobre AMD BC-250: el modelo cabe en 12,43 GiB de pesos residentes en GPU y decodifica a ~99 t/s sin MTP, lo que permite autocompletado y chat de código interactivo en una placa de gama baja.
- Generación de código agéntico con tool calling: los resultados de pass@1 de 1,0 en tareas de código y herramientas lo hacen apto para pipelines donde el modelo invoca funciones y ejecuta pasos encadenados.
- Despliegue en entornos con restricciones de memoria: la cuantización a 2,836 bpw en expertos enrutados reduce el peso respecto al BF16 (el repo completo ocupa 47,3 GB) a 12,43 GiB residentes, viable en GPUs de 16 GB.
- Evaluación de cuantizaciones: con métricas KL y top-1 frente al profesor BF16 por dominio, sirve como referencia para medir el impacto de distintas recetas de cuantización en modelos MoE de código.
- Investigación en decodificación especulativa: el head MTP y los parámetros de borrador permiten estudiar la aceptación de tokens en distintos contextos (2K–8K).
- Atención al cliente técnica multilingüe: con soporte para 8 idiomas y contexto de al menos 8K tokens, puede gestionar consultas técnicas multi-turno en español, inglés, chino, portugués, japonés, coreano, ruso y árabe.
- Prototipado de asistentes de matemáticas: el dominio matemático muestra la menor pérdida de cuantización (KL 0,0400), adecuado para resolución de problemas con verificación.

## Benchmarks y rendimiento

Evaluación eval6 sobre tokens de asistente contra el profesor BF16 fusionado (top-4096, evaluador torch `bcq_eval6.py`, sin cuantización KV):

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL | Top-1 | Top-5 | KL BCQ-S |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,362 | 1,358 | 0,0164 | 97,90 % | 99,98 % | 0,0200 |
| agentic_code | 10.013 | 2,221 | 2,221 | 0,0288 | 94,12 % | 99,84 % | 0,0345 |
| math | 14.916 | 1,699 | 1,689 | 0,0400 | 95,82 % | 99,92 % | 0,0442 |
| chat | 17.080 | 2,848 | 2,868 | 0,0488 | 92,04 % | 99,88 % | 0,0631 |
| Todos los tokens de asistente | 47.398 | 2,112 | 2,113 | 0,0381 | 94,33 % | 99,89 % | 0,0462 |

Métricas agregadas: KL 0,0381 (IC 95 % de la mejora frente a BCQ-S: [+0,0069, +0,0093]); PPL de prosa 6,420 frente a 6,248 en BF16; comprobación GPTQ con KLD 0,0971 y top-1 del 89,7 % (BCQ-S: 0,1062 y 88,8 %). pass@1 de 1,0 en 6 tareas de QA, 5 de código y 5 de herramientas sobre BC-250, con 0 bucles.

Velocidad en AMD BC-250 (`p36-bench`, 128 tokens, PreonStar `b329f43`, PLE Q8_0):

| Decodificación | Qwen4-35B-A3B-BCQ-M | Fable BCQ-M |
|---|---:|---:|
| MTP off, 2K | 100,1 t/s | 98,6–99,5 t/s |
| MTP on, 2K | 124,4–125,3 t/s | 113,9–117,3 t/s |
| MTP on, media 2K/4K/6K/8K | 130,1–130,2 t/s | 113,6–116,4 t/s |
| Tokens de borrador aceptados por verificación | 2,81 | 1,97 |

No se midió eval6 en el runtime `p36` para este build ni la comprobación multilingüe del head.

## Requisitos de hardware

- VRAM estimada: 12,43 GiB (13.351.920.920 bytes) de pesos residentes en GPU para BCQ-M; la variante BCQ-S ocupa 11,81 GiB.
- GPU recomendada: placa AMD BC-250 con backend Vulkan, hardware objetivo del runtime PreonStar.
- Compatibilidad con GPU de consumo: no hay datos de ejecución en RTX 4090 u otras GPUs NVIDIA; el formato BCQ solo corre en PreonStar, por lo que la disponibilidad en otros ecosistemas no está confirmada.
- Opciones de despliegue: exclusivamente PreonStar (`p36`), commit `4882b3d` o posterior (`9c7d94e` o posterior para la tabla PLE Q8_0). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 98,6–99,5 t/s con MTP desactivado a 2K; 113,6–116,4 t/s de media con MTP activado entre 2K y 8K en BC-250.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M (este) | 20,48B (metadatos); 35B-A3B nominal | No disponible | Apache 2.0 | BCQ v3 / PreonStar | KL 0,0381, 94,33 % top-1, 12,43 GiB |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ (S, v3.0) | Igual | No disponible | Apache 2.0 | BCQ / PreonStar | 11,81 GiB, 2,670 bpw, KL 0,0462, 93,72 % top-1 |
| Qwen4-35B-A3B-BCQ-M (base sin destilar) | Igual | No disponible | Apache 2.0 | BCQ / PreonStar | 100,1–130,2 t/s según MTP; head idéntico |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | Igual | No disponible | Apache 2.0 (heredada) | GGUF | Modelo fuente con adaptador LoRA BF16 incluido |

## Limitaciones y advertencias

- El formato BCQ no es GGUF y requiere el runtime PreonStar; no puede usarse con las herramientas estándar del ecosistema (llama.cpp, vLLM, Ollama, TGI).
- La ganancia de MTP es menor que en el modelo base (1,97 frente a 2,81 tokens de borrador aceptados por verificación) porque el head MTP de Qwen no se reentrenó para el LoRA.
- No se ha medido eval6 en el runtime `p36` para este build ni la comprobación multilingüe del head, por lo que el rendimiento real en producción puede diferir del evaluado en torch.
- Los benchmarks de velocidad corresponden a un único hardware (AMD BC-250) y a un conjunto limitado de contextos (2K–8K); la aceptación del borrador depende del texto generado.
- Riesgo de alucinación no cuantificado en la información disponible; el ajuste fino está orientado a código, por lo que el comportamiento fuera de ese dominio puede degradarse.
- Discrepancia entre los parámetros declarados en el nombre (35B-A3B) y los metadatos del Hub (20,48B); conviene verificar antes de planificar recursos.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base y el adaptador provienen de terceros y sus condiciones deben verificarse en sus repositorios originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M
- Modelo base (GGUF): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BCQ-S v3.0: https://huggingface.co/Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ
- Qwen4-35B-A3B-BCQ-M (base): https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Documentación de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- Herramienta de cuantización BCQ: https://github.com/Trecto34/bcq-quant
