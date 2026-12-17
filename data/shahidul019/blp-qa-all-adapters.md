# shahidul019/blp-qa-all-adapters

## Resumen

`shahidul019/blp-qa-all-adapters` es una colección de 37 adaptadores LoRA (formato PEFT) entrenados para una tarea de respuesta a preguntas (QA) multilingüe en cuatro idiomas: bengalí (`bn`), asamés (`as`), hindi (`hi`) e inglés (`en`). No es un modelo autónomo: cada adaptador debe cargarse sobre su modelo base correspondiente (`google/gemma-4-12B-it`, `unsloth/gemma-4-E2B-it`, `unsloth/gemma-4-E4B-it`, `Qwen/Qwen3.5-4B` o `Qwen/Qwen3.5-9B`), y hereda las condiciones de acceso y licencia de dicho base.

El repositorio ocupa aproximadamente 6,0 GB e incluye únicamente los directorios `adapter/` (pesos y configuración), más ficheros de tokenizador y configuración; no se distribuyen logs de entrenamiento, datasets ni predicciones. La colección cubre dos pistas de evaluación: la pista 2A (un adaptador por idioma y modelo base) y la pista 2B (un único adaptador compartido para los cuatro idiomas sobre `Qwen/Qwen3.5-9B`).

Su relevancia radica en que documenta de forma reproducible una comparativa sistemática de ajuste fino con LoRA sobre modelos base de distintos tamaños y familias para QA multilingüe de bajos recursos, con métricas de validación registradas (BERTScore F1 entre 0,51 y 0,59 según idioma e idioma/modelo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelos base transformer; arquitectura del base no disponible en la información proporcionada |
| Parametros totales | No disponible (depende del modelo base: 2B, 4B, 9B o 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud máxima de secuencia usada en entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se publican en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Bengalí, asamés, hindi e inglés |
| Licencia | No disponible (cada adaptador queda sujeto a la licencia del modelo base) |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

La colección no entrena modelos desde cero, sino que aplica ajuste fino parametrizado eficiente (PEFT) mediante LoRA sobre cinco modelos base: `google/gemma-4-12B-it`, `unsloth/gemma-4-E2B-it`, `unsloth/gemma-4-E4B-it`, `Qwen/Qwen3.5-4B` y `Qwen/Qwen3.5-9B`. El adaptador seleccionado de la pista 2B es un LoRA de rango 16, alpha 16 y dropout 0, entrenado sobre 37.301 ejemplos oficiales en los cuatro idiomas con muestreo uniforme por idioma (alpha 0), semilla 42 y 74.602 extracciones a lo largo de 4.663 pasos de optimizador. La revisión del modelo base empleada fue `c202236235762e1c871ad0ccb60c8ee5ba337b9a`.

El entrenamiento usó supervisión únicamente sobre la respuesta (answer-only supervision), tasa de aprendizaje `2e-4`, dos épocas y longitud máxima de secuencia de 1.024 tokens. La pista 2A entrena adaptadores independientes por idioma y modelo base, mientras que la pista 2B entrena un adaptador compartido para los cuatro idiomas, con variantes `conditioned`, `language_balanced_alpha0` (seleccionada) y `language_topic_balanced`. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto orientada a respuesta a preguntas (pipeline `text-generation`).
- Ajuste específico para QA en bengalí, asamés, hindi e inglés.
- Soporte multilingüe mediante dos estrategias: adaptadores por idioma (pista 2A) o un adaptador compartido (pista 2B).
- Capacidad de intercambiar adaptadores sobre el mismo modelo base para cubrir distintos idiomas sin duplicar el modelo completo.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Respuesta a preguntas en bengalí sobre documentación corporativa: cargando el adaptador `runs/2a/standard/gemma-4-12b/bn/adapter` sobre `google/gemma-4-12B-it`, el sistema responde consultas en bengalí con un ajuste específico de dominio QA.
- Atención ciudadana en hindi con recursos limitados: el adaptador `runs/2a/standard/gemma-4-e2b/hi/adapter` sobre `unsloth/gemma-4-E2B-it` permite desplegar QA en hindi sobre hardware modesto, al ser el modelo base más pequeño de la colección.
- Servicio multilingüe unificado para los cuatro idiomas: el adaptador compartido `runs/2b/language_balanced_alpha0/qwen3.5-9b/adapter` sobre `Qwen/Qwen3.5-9B` cubre bengalí, asamés, hindi e inglés con un único punto de despliegue y un F1 macro de 0,5502 en dev.
- Evaluación comparativa de modelos base para QA de bajos recursos: la colección permite reproducir la comparativa entre Gemma 4 (2B, 4B, 12B) y Qwen 3.5 (4B, 9B) usando los mismos datos y métricas.
- Investigación en adaptación multilingüe con LoRA: los adaptadores `conditioned`, `language_balanced_alpha0` y `language_topic_balanced` permiten estudiar el efecto del balanceo por idioma y por tema en el rendimiento por lengua.
- Generación de respuestas en asamés para contenidos educativos: el adaptador `runs/2a/standard/qwen3.5-9b/as/adapter` sobre `Qwen/Qwen3.5-9B` logra un F1 de 0,5342 en dev, útil para prototipos de tutoría o FAQ en asamés.
- Integración en pipelines de evaluación académica: al conservarse los adaptadores piloto y de comparación, se pueden auditar resultados intermedios sin reentrenar.

## Benchmarks y rendimiento

Los datos disponibles son métricas BERTScore F1 sobre conjuntos de desarrollo (dev) y dev-test, no benchmarks estándar como MMLU o HumanEval.

| Pista | Idioma | Modelo base | Dev F1 | Dev-test F1 |
|---|---|---|---:|---:|
| 2A | Bengalí (`bn`) | `google/gemma-4-12B-it` | 0,5328 | 0,5174 |
| 2A | Inglés (`en`) | `Qwen/Qwen3.5-9B` | 0,5828 | 0,5882 |
| 2A | Asamés (`as`) | `Qwen/Qwen3.5-9B` | 0,5342 | 0,5549 |
| 2A | Hindi (`hi`) | `unsloth/gemma-4-E2B-it` | 0,5326 | 0,5061 |
| 2B | Compartido (4 idiomas) | `Qwen/Qwen3.5-9B` | 0,5502 (macro) | 0,5332 (macro) |

Desglose dev-test del adaptador 2B seleccionado: bengalí 0,5182; inglés 0,5784; asamés 0,5281; hindi 0,5082. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende íntegramente del modelo base. Los adaptadores LoRA añaden una sobrecarga pequeña frente al base (el repositorio completo de 37 adaptadores ocupa unos 6,0 GB, es decir, del orden de decenas de MB por adaptador).
- GPU recomendadas: no disponibles en la información proporcionada. Como referencia orientativa, los modelos base de 2B a 12B requieren desde GPUs de consumo hasta A100/H100 según cuantización y longitud de contexto, pero el autor no publica requisitos.
- Cabe en GPU de consumo: previsiblemente sí para los bases de 2B y 4B en cuantizaciones de 4-8 bits, y con más margen para el de 9B; no confirmado por el autor.
- Opciones de despliegue: PEFT sobre los modelos base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento QA dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `shahidul019/blp-qa-all-adapters` (2B, compartido) | LoRA sobre Qwen 3.5 9B | Base 9B | 1.024 (entrenamiento) | F1 macro 0,5502 | Sujeta al base | Pública en HF |
| `shahidul019/blp-qa-all-adapters` (2A, inglés) | LoRA sobre Qwen 3.5 9B | Base 9B | 1.024 (entrenamiento) | F1 0,5828 | Sujeta al base | Pública en HF |
| `shahidul019/blp-qa-all-adapters` (2A, bengalí) | LoRA sobre Gemma 4 12B | Base 12B | 1.024 (entrenamiento) | F1 0,5328 | Sujeta al base | Pública en HF |
| Modelos base sin adaptar | Gemma 4 / Qwen 3.5 | 2B-12B | No disponible | No disponible | Según cada base | Públicos en HF |

No se dispone de comparativas con otros adaptadores QA multilingües de terceros en la información proporcionada.

## Limitaciones y advertencias

- Los adaptadores no son modelos autónomos: requieren el modelo base exacto y su revisión correspondiente; cargarlos sobre otro base produce resultados inválidos.
- La licencia no está declarada en el repositorio; el uso comercial queda condicionado por las licencias de los modelos base (Gemma y Qwen), que deben revisarse individualmente.
- La longitud de contexto de entrenamiento es de 1.024 tokens, lo que limita la QA sobre documentos largos.
- El rendimiento es modesto en términos absolutos (F1 BERTScore entre 0,5061 y 0,5882 en dev-test), con el hindi como idioma más débil.
- Riesgo de alucinación no evaluado en la información disponible; al ser modelos generativos de texto, existe.
- No se incluyen datasets, logs ni predicciones, lo que dificulta la auditoría completa del entrenamiento.
- Sesgos conocidos no documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shahidul019/blp-qa-all-adapters
- Modelo base Gemma 4 12B IT: https://huggingface.co/google/gemma-4-12B-it
- Modelo base Gemma 4 E2B IT: https://huggingface.co/unsloth/gemma-4-E2B-it
- Modelo base Gemma 4 E4B IT: https://huggingface.co/unsloth/gemma-4-E4B-it
- Modelo base Qwen 3.5 4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen 3.5 9B: https://huggingface.co/Qwen/Qwen3.5-9B
