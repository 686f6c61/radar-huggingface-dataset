# shafire/ZBA-1.7B-GGUF

## Resumen

ZBA 1.7B-GGUF es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-1.7B publicado por Shafaet Brady Hussain bajo el sello TalkToAI Research. El modelo aplica el marco experimental "Zero Boundary Algebra" (ZBA), un conjunto de reglas simbólicas para operaciones de espejo (mirror) y reinicio (reset) sobre estados etiquetados como positive, negative o neutral, además de una tarea de enrutamiento (route) que clasifica evidencias en STOP, RESET, LOCAL o SYNC. Se distribuye únicamente en formato GGUF cuantizado Q4_K_M (1.107,4 MB) para inferencia local con llama.cpp.

El modelo está orientado a investigación y a tareas sintéticas muy acotadas: manipulación determinista de estados ZBA, predicción de etiquetas a partir de contexto y recuperación de factores de productos de enteros. No es un modelo de propósito general; sus métricas publicadas (120/120 en prompts de estado y 158/160 en prompts de contexto con el formato exacto) miden exclusivamente el rendimiento en esos formatos y reglas, y el propio autor advierte de que el razonamiento general, la seguridad y cualquier ventaja cuántica no han sido establecidas.

Su relevancia actual es como ejemplo de ajuste fino de bajo coste (LoRA de rango 16 sobre 28 capas, entrenado en una Kaggle Tesla T4) que demuestra cómo un modelo base de 1,7B parámetros puede especializarse en un dominio simbólico concreto y distribuirse como un único archivo GGUF listo para ejecutarse en local sin adaptadores ni conexión de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B) con ajuste LoRA de rango 16 en proyecciones query, value, attention output y MLP down de 28 capas |
| Parametros totales | 1.720.574.976 (1,72B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens recomendados en el ejemplo de uso (el modelo base Qwen3-1.7B soporta ventanas mayores; no se especifica el máximo efectivo del fine-tune) |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo ZBA-1.7B-Q4_K_M.gguf de 1.107,4 MB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B (revisión 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) y aplica actualizaciones LoRA de rango 16 sobre las proyecciones query, value, attention output y MLP down en las 28 capas, con 8.716.288 parámetros entrenables. El entrenamiento consistió en tres pasadas supervisadas sobre 4.032 ejemplos generados, con 244 prompts de desarrollo separados, ejecutado en una Kaggle Tesla T4. Se usaron las etiquetas objetivo originales y, según el autor, se motivó por un estudio previo (SpectraMind Q) que justificaba retener todas las respuestas válidas en lugar de una única etiqueta.

La innovación técnica no está en la arquitectura (que es la de Qwen3 sin modificaciones estructurales), sino en el dominio: el modelo aprende a aplicar reglas simbólicas de ZBA 1.1 (mirror intercambia positive/negative y deja neutral intacto; reset fija un límite neutral, preserva la profundidad y marca la evidencia como checked salvo que haya sido rechazada; las operaciones se aplican de izquierda a derecha) y una regla de enrutamiento experimental basada en el rango de evidencia (claimed < checked < sealed), el límite y el mínimo de evidencia. El autor indica que el modelo solo lee los campos que se le proporcionan y no puede inspeccionar dispositivos, ejecutar sincronizaciones, aplicar control de acceso ni certificar decisiones.

## Capacidades

- Aplicación de operaciones mirror y reset sobre estados ZBA etiquetados (positive, negative, neutral) con salida en formato de polaridad, fase, profundidad y evidencia.
- Predicción de etiquetas de enrutamiento (STOP, RESET, LOCAL, SYNC) a partir de campos de contexto como evidence, depth, limit, minimum y mode.
- Recuperación de posibles factores de productos de dos enteros (tarea "product problem", con enteros en el rango 1 a ...; el rango completo no está disponible en la información proporcionada).
- Respuesta directa mediante plantilla de chat embebida en el GGUF, sin necesidad de mensaje de sistema personalizado en los ejemplos publicados.
- Soporte de conversación de un solo turno o multi-turno básico (tag "conversational"), aunque el benchmark se realizó con límite de 24 tokens de salida y temperatura 0.
- Capacidad multilingüe: no disponible; solo inglés declarado.
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Modo de razonamiento extendido (etiquetas think): no disponible; el modelo base Qwen3 las usa, pero la model card no documenta su comportamiento en el fine-tune.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Evaluación de investigación sobre álgebra simbólica: el modelo sirve como banco de pruebas para estudiar cómo un LLM pequeño aprende reglas deterministas de reescritura de estados (mirror/reset) y si generaliza a reformulaciones del enunciado. Es adecuado porque el autor publica el conjunto de evaluación (824 prompts) y los resultados exactos por formato.
- Enrutamiento de evidencias en prototipos de flujos de decisión: se puede usar para clasificar casos sintéticos en STOP, RESET, LOCAL o SYNC a partir de campos estructurados (evidence, depth, limit, minimum, mode). Es adecuado para experimentos controlados, no para decisiones reales, ya que el propio autor advierte de que el modelo no certifica decisiones ni aplica control de acceso.
- Inferencia local en equipos sin GPU dedicada: al ser un GGUF Q4_K_M de 1,1 GB, puede ejecutarse con llama.cpp en CPU o en GPU de gama baja, lo que lo hace útil para demostraciones offline y entornos air-gapped.
- Docencia y divulgación sobre fine-tuning de LLM: el caso ilustra un pipeline completo (LoRA rango 16, 4.032 ejemplos, T4) reproducible con recursos modestos, útil para explicar cómo se especializa un modelo base en un dominio simbólico.
- Recuperación de factores de productos de enteros en tareas de juguete: el modelo aborda una tarea aritmética acotada (product problem) que puede integrarse en ejercicios de evaluación de razonamiento numérico en modelos pequeños, siempre que se respete el formato de prompt entrenado.
- Comparación de robustez ante reformulación de prompts: el autor documenta la caída de rendimiento al cambiar la redacción (de 120/120 a 88/120 en estado y de 158/160 a 75/160 en ruta), lo que convierte al modelo en un caso de estudio sobre sensibilidad al formato en modelos ajustados.
- Integración en clientes de chat compatibles con Qwen3 en llama.cpp: para pruebas de conversación con contexto de 2.048 tokens, temperatura 0 y conversación nueva, tal como recomienda el autor.

## Benchmarks y rendimiento

Los datos provienen de una evaluación interna sintética del autor (824 prompts, con reformulaciones repetidas de 280 casos, por lo que las cifras están correlacionadas). Se miden respuestas exactas en formato corto con límite de 24 tokens de salida.

| Metrica | Q4_K_M | Reformulado |
|---|---:|---:|
| Prompts de estado (state) | 120/120 | 88/120 |
| Prompts de ruta (route) | 158/160 | 75/160 |
| Pares elegibles con ambos modos correctos | 13/13 | 0/13 |
| Recall de STOP (52 casos con evidencia rechazada) | 50/52 | 0/52 |
| Todas las Q válidas | 37/40 | no disponible |
| Fracciones "born" | 26/60 | no disponible |

Control separado con instrucciones completas y gramática de salida restringida:

| Modelo | State | Route |
|---|---:|---:|
| Qwen3-1.7B stock | 13/120 | 82/160 |
| ZBA 1.7B Q4 ajustado | 89/120 | 141/160 |

El autor advierte explícitamente de que estas puntuaciones miden el rendimiento en esos formatos y reglas concretos, y que no se ha establecido el razonamiento general, la seguridad ni ninguna ventaja cuántica. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 1.107,4 MB; el autor indica que la memoria en tiempo de ejecución supera el tamaño del archivo, por lo que conviene reservar aproximadamente 1,5-2 GB de RAM/VRAM para el modelo más la caché KV con contexto de 2.048 tokens (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no se especifican modelos concretos; el entrenamiento se realizó en una Kaggle Tesla T4, y las pruebas de chat se verificaron en un PC Windows con backends de GPU y CPU.
- Cabe en GPU de consumo: sí, por tamaño (1,1 GB en Q4_K_M) es apto para GPUs de consumo con 4 GB o más de VRAM; no se publican mediciones por modelo concreto.
- Opciones de despliegue: llama.cpp con un cliente de chat compatible con Qwen3 (el autor recomienda contexto de 2.048 tokens, temperatura 0 y conversación nueva, dejando la plantilla embebida y sin mensaje de sistema personalizado). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor indica que el uso en móvil (el objetivo de tamaño "Mobile") no ha sido medido en cuanto a RAM de teléfono, latencia, consumo energético ni compatibilidad de aplicaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea ZBA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZBA 1.7B-GGUF (Q4_K_M) | 1,72B | 2.048 recomendados | 120/120 state, 158/160 route (formato exacto); 89/120 y 141/160 en control | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,72B | no disponible en la ficha | 13/120 state, 82/160 route en el control del autor | Apache 2.0 | Pesos completos en Hugging Face |
| ZBA-Mobile-0.6B-GGUF | 0,6B (aprox.) | no disponible | no disponible | no disponible | GGUF en Hugging Face (enlace en la model card) |
| SpectraMind Q (estudio previo) | no disponible | no disponible | no disponible | no disponible | Referencia Zenodo (DOI 10.5281/zenodo.25304887) |

La comparativa directa más relevante es contra el Qwen3-1.7B original: el ajuste LoRA mejora de forma sustancial las tareas ZBA en el control con instrucciones completas (de 13/120 a 89/120 en state y de 82/160 a 141/160 en route), a costa de especializarse y perder generalidad fuera del dominio. El modelo hermano ZBA-Mobile-0.6B-GGUF se ofrece como alternativa de menor tamaño, pero no hay datos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Sensibilidad extrema al formato del prompt: al reformular el enunciado, el rendimiento cae de 120/120 a 88/120 en state y de 158/160 a 75/160 en route, y el recall de STOP pasa de 50/52 a 0/52. En producción, cualquier cambio de redacción puede degradar gravemente los resultados.
- Evaluación sintética y correlacionada: los 824 prompts incluyen reformulaciones repetidas de 280 casos, por lo que las métricas no equivalen a una evaluación independiente.
- El autor declara que no se ha establecido el razonamiento general, la seguridad ni ninguna ventaja cuántica; el modelo no debe usarse como sistema de razonamiento general.
- El modelo solo lee los campos proporcionados: no inspecciona dispositivos, no ejecuta sincronizaciones, no aplica control de acceso ni certifica decisiones. La regla de enrutamiento es una extensión experimental.
- Riesgo de alucinación en prompts fuera de distribución: al ser un fine-tune muy especializado sobre Qwen3-1.7B, es previsible que genere salidas plausibles pero incorrectas ante entradas que no sigan el formato entrenado (no cuantificado en la información disponible).
- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está evaluado.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no obstante, la naturaleza experimental del modelo y las advertencias del autor desaconsejan su uso en producción para decisiones reales.
- Memoria en tiempo de ejecución superior al tamaño del archivo: hay que dimensionar el despliegue con margen sobre los 1.107,4 MB del GGUF.
- Comportamiento en móvil no medido: el objetivo "Mobile" del tamaño no va acompañado de mediciones de RAM, latencia, energía ni compatibilidad de apps.
- No hay datos publicados sobre tool calling, modo de razonamiento extendido ni contexto máximo efectivo del fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/ZBA-1.7B-GGUF
- Archivo GGUF directo: https://huggingface.co/shafire/ZBA-1.7B-GGUF/resolve/main/ZBA-1.7B-Q4_K_M.gguf?download=true
- Torrent del GGUF: https://huggingface.co/shafire/ZBA-1.7B-GGUF/resolve/main/ZBA-1.7B-Q4_K_M.gguf.torrent?download=true
- Magnet URI: https://huggingface.co/shafire/ZBA-1.7B-GGUF/raw/main/ZBA-1.7B-Q4_K_M.magnet.txt
- Sumas SHA-256: https://huggingface.co/shafire/ZBA-1.7B-GGUF/blob/main/SHA256SUMS
- Documento de trabajo (PDF): https://huggingface.co/shafire/ZBA-1.7B-GGUF/resolve/main/zero-boundary-algebra-small-language-models.pdf
- Materiales de evaluación (ZIP): https://huggingface.co/shafire/ZBA-1.7B-GGUF/resolve/main/ZBA-evaluation.zip
- Modelo hermano ZBA-Mobile-0.6B-GGUF: https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- TalkToAI Research: https://talktoai.org/research/
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
- Referencia ZBA 1.1 (GitHub): https://github.com/ResearchForumOnline/research/tree/main/artifacts/zba-1.1
- Estudio SpectraMind Q (Zenodo): https://doi.org/10.5281/zenodo.25304887
- Product problem (Zenodo): https://doi.org/10.5281/zenodo.25303251
