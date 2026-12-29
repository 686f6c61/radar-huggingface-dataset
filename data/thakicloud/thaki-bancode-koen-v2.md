# ThakiCloud/Thaki-BanCode-KoEn-v2

## Resumen

Thaki-BanCode-KoEn-v2 es un clasificador de texto bilingüe coreano-inglés desarrollado por ThakiCloud que determina si un prompt o una salida de un modelo de lenguaje contiene un bloque de código de programa. Está diseñado como el motor detrás de un escáner de tipo BanCode para guardrails de LLM (estilo LLM Guard), y se construye mediante fine-tuning de jhu-clsp/mmBERT-small, un modelo ModernBERT de aproximadamente 140 millones de parámetros.

El modelo resuelve el problema de detectar código en entradas y salidas de LLM para aplicar políticas de seguridad (por ejemplo, bloquear la ejecución de código generado en ciertos flujos). Frente al BanCode original de LLM Guard (vishnun/codenlbert-sm), reduce drásticamente los falsos positivos en prosa normal corta en coreano e inglés, manteniendo tasas de detección superiores al 99% en documentación pública no vista durante el entrenamiento.

Es relevante ahora porque los guardrails de LLM necesitan clasificadores precisos y ligeros que puedan ejecutarse en CPU con baja latencia. Sin embargo, el propio autor advierte de un fallo conocido grave: en pruebas posteriores el modelo marcó como código el 96,5% de extractos de logs normales y el 100% de textos coreanos de varios párrafos, por lo que decidieron no usarlo como reemplazo de su escáner de producción (NO-GO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuning de jhu-clsp/mmBERT-small |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de operación; tokens posteriores se descartan) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16 según repo; no se documentan cuantizaciones) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | cc-by-sa-4.0-weights-mit-code (pesos y config CC BY-SA 4.0; código wrapper MIT) |
| Formato de pesos | safetensors |
| Pipeline | text-classification (2 clases: `code`, `no_code`) |
| Modelo base | jhu-clsp/mmBERT-small (revisión pineada abc32620dd4f6ab06f5fbe905dc25f310618e09f para el tokenizer) |
| Tamano del repo | 0,6 GB |
| Libreria | transformers (requiere transformers 5.x; 4.x no carga la config ModernBERT) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en ModernBERT, concretamente un fine-tuning de jhu-clsp/mmBERT-small con 140,6 millones de parámetros. La tarea es binaria: predecir si el texto contiene un bloque de código (`code`) o no (`no_code`). El tokenizer no está incluido en el repositorio y debe cargarse desde jhu-clsp/mmBERT-small en la revisión pineada; por ello el widget de inferencia alojado no funciona.

El entrenamiento combinó datos sintéticos y datos reales de documentación pública (Kubernetes, React, FastAPI, es-toolkit, Docker, corpus de chatbot coreano y corpus de oraciones UD Korean-Kaist y English-EWT), con exclusión a nivel de fuente para la evaluación independiente. La etiqueta se define por una regla determinista de marcado: un bloque cercado con etiqueta de lenguaje es código; los párrafos fuera de bloques, incluida prosa con fragmentos de código en línea, no son código. No se documentan detalles de RLHF/DPO ni número exacto de tokens de entrenamiento. La innovación principal es el uso de texto crudo sin preprocesado (la valla markdown es la señal) y un perfil de operación congelado (umbral 0,5, max_length 256, sin redondeo).

## Capacidades

- Clasificación binaria de texto: detecta si un prompt o salida contiene un bloque de código de programa.
- Soporte bilingüe coreano e inglés.
- Integración como escáner BanCode en pipelines de guardrails tipo LLM Guard mediante el wrapper incluido.
- Contrato de escáner `(sanitized_prompt, is_valid, risk_score)` con la regla `calculate_risk_score(score, 0.5)`.
- Funciona sobre texto crudo sin preprocesado (no elimina vallas markdown ni dígitos).
- Ejecutable en CPU (probado con torch 2.9.0 en CPU).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un clasificador, no un modelo generativo.

## Casos de uso

- Filtrado de prompts en guardrails de LLM: el modelo clasifica la entrada del usuario y bloquea o marca aquellos prompts que contienen bloques de código, usando el umbral 0,5 y max_length 256. Adecuado por su baja latencia en CPU y su alta detección (99,3% en coreano, 99,8% en inglés) en documentación corta.
- Moderación de salidas de modelos de código: en pipelines donde un LLM genera respuestas, el clasificador decide si la salida incluye código ejecutable antes de mostrarla o enviarla a un entorno de ejecución.
- Detección de código en documentación técnica bilingüe: clasificar páginas de documentación (Kubernetes, React, FastAPI) para separar bloques de código de prosa, con falsos positivos del 0,00% en coreano y 0,72% en inglés sobre prosa corta.
- Enrutamiento de consultas en chatbots coreano-inglés: decidir si una consulta debe ir a un asistente de código o a un asistente general, aprovechando la distinción entre prosa con código en línea y bloques cercados.
- Auditoría de corpus de entrenamiento: etiquetar automáticamente datasets para separar muestras con código de muestras de prosa, con la advertencia de revisar manualmente logs y textos multi-párrafo.
- Componente de seguridad en gateways de API: integrar el wrapper BanCodeV2 en un proxy de LLM para aplicar políticas de bloqueo de código en tiempo real, siempre que el tráfico no incluya logs ni textos largos de varios párrafos.
- Clasificación de snippets aislados: detectar fragmentos de código sin prosa circundante (95,9% de detección en coreano en el slice evaluado).

## Benchmarks y rendimiento

Evaluación independiente preregistrada sobre 13.814 ítems de documentación pública y corpus de oraciones disjuntos de entrenamiento (umbral 0,5 para este modelo):

| Idioma (código / normal) | Modelo | Falsos positivos en texto normal (cota superior 95% CP) | Tasa de detección de código | AUROC |
|---|---|---:|---:|---:|
| Coreano (2.482 / 4.200) | este modelo (0,5) | 0,00% (0 / 4.200; ≤ 0,07%) | 99,3% | 0,9999 |
| | modelo interno previo, solo datos sintéticos (0,5) | 3,45% | 93,6% | 0,9867 |
| | BanCode original LLM Guard `vishnun/codenlbert-sm` (0,97) | 91,3% | 98,2% | 0,9025 |
| Inglés (3.010 / 3.600) | este modelo (0,5) | 0,72% (26 / 3.600; ≤ 1,00%) | 99,8% | 0,9999 |
| | modelo interno previo, solo datos sintéticos (0,5) | 4,94% | 93,6% | 0,9825 |
| | BanCode original LLM Guard `vishnun/codenlbert-sm` (0,97) | 60,7% | 95,1% | 0,8445 |

Slices más débiles (n ≥ 50):

| Slice | n | Este modelo | Interno previo | Original |
|---|---:|---:|---:|---:|
| Bloques de marcado coreano (HTML/XML etc.), detección | 66 | 93,9% | 93,9% | 98,5% |
| Snippets solo de código en coreano sin prosa, detección | 340 | 95,9% | 98,2% | 87,9% |
| Oraciones generales en inglés (UD English-EWT), falsos positivos | 1.200 | 1,83% | 1,42% | 16,6% |
| Prosa coreana con código en línea, falsos positivos | 1.200 | 0,00% | 11,1% | 99,9% |

Fallo conocido (añadido 2026-12-26): en una prueba sellada posterior el modelo marcó como código el 96,5% de extractos de logs normales (693 / 718) y el 100% de textos coreanos y el 87,9% de textos ingleses normales compuestos de varios párrafos. Las tasas casi nulas de falsos positivos de la tabla anterior solo aplican a prosa corta y documentación, no a logs, tablas ni texto multi-párrafo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 para los pesos (140,6 M de parámetros); menos de 1 GB con overhead de activaciones para lotes pequeños.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1-2 GB de VRAM es suficiente. Funciona en CPU (probado con torch 2.9.0 en CPU).
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU sin GPU.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification) con el tokenizer cargado desde jhu-clsp/mmBERT-small en la revisión pineada; wrapper BanCodeV2 incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (es un clasificador, no un modelo generativo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Requisitos de software: Python 3.11, torch 2.9.0, transformers 5.14.1, tokenizers 0.22.2; transformers 4.x no puede cargar esta combinación de config y tokenizer.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Falsos positivos (coreano / inglés) | Detección (coreano / inglés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Thaki-BanCode-KoEn-v2 | 140,6 M | 256 tokens | 0,00% / 0,72% (prosa corta) | 99,3% / 99,8% | CC BY-SA 4.0 (pesos) + MIT (código) | Hugging Face |
| Modelo interno previo (solo datos sintéticos) | no disponible | no disponible | 3,45% / 4,94% | 93,6% / 93,6% | no disponible | no disponible públicamente |
| BanCode original LLM Guard (`vishnun/codenlbert-sm`) | no disponible | no disponible | 91,3% / 60,7% | 98,2% / 95,1% | no disponible en la información | Hugging Face / llm-guard 0.3.16 |

## Limitaciones y advertencias

- Fallo conocido grave: marca como código el 96,5% de logs normales, el 100% de textos coreanos multi-párrafo y el 87,9% de textos ingleses multi-párrafo. El autor decidió no usarlo como reemplazo de su escáner de producción (NO-GO). No debe usarse solo para bloquear tráfico.
- Las tasas casi nulas de falsos positivos solo se sostienen en prosa corta y documentación; no en logs, tablas ni texto multi-párrafo.
- No es un reemplazo directo de la clase `llm_guard.input_scanners.BanCode` de llm-guard 0.3.16: esa clase elimina vallas markdown y dígitos antes de clasificar, compara con la cadena `"CODE"` (este modelo usa `code` en minúsculas) y fija transformers 4.51.3, que no puede cargar este modelo.
- El tokenizer no está en el repositorio; debe cargarse desde jhu-clsp/mmBERT-small en la revisión pineada y mantiene sus propios términos (ver NOTICE.md). El widget de inferencia alojado no funciona.
- Limitación de contexto: max_length 256; los tokens posteriores se descartan, por lo que textos largos pueden clasificarse solo por su prefijo.
- Licencia dividida: pesos y config CC BY-SA 4.0 (obliga a compartir derivados bajo la misma licencia), código wrapper MIT. Revisar LICENSE.md y NOTICE.md antes de uso comercial.
- Riesgo de alucinación no aplica como modelo generativo, pero sí el riesgo de clasificación errónea en dominios no cubiertos (logs, tablas, marcado HTML/XML con detección del 93,9% en coreano).
- Solo soporta coreano e inglés; otros idiomas no están evaluados.
- Requiere transformers 5.x; versiones 4.x fallan al cargar la configuración ModernBERT.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/ThakiCloud/Thaki-BanCode-KoEn-v2
- Modelo base (tokenizer): https://huggingface.co/jhu-clsp/mmBERT-small
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/Thaki-BanCode-KoEn-v2/blob/main/MODEL_CARD.ko.md
- Licencia: https://huggingface.co/ThakiCloud/Thaki-BanCode-KoEn-v2/blob/main/LICENSE.md
- Aviso del tokenizer: https://huggingface.co/ThakiCloud/Thaki-BanCode-KoEn-v2/blob/main/NOTICE.md
- Perfil de operación: https://huggingface.co/ThakiCloud/Thaki-BanCode-KoEn-v2/blob/main/bancode_v2_profile.json
- Artículo arXiv referenciado: https://arxiv.org/abs/2509.06888
- Modelo BanCode original de LLM Guard: https://huggingface.co/vishnun/codenlbert-sm
