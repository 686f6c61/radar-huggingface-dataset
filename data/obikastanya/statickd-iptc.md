# obikastanya/statickd-iptc

## Resumen
StaticKD IPTC es un clasificador multilingüe de temas de noticias que asigna un artículo periodístico a una de las 17 categorías de nivel superior de la taxonomía IPTC Media Topics. Lo publica el usuario de Hugging Face `obikastanya` y se construye mediante destilación de conocimiento a partir de un profesor transformer: el clasificador `classla/multilingual-IPTC-news-topic-classifier` (XLM-RoBERTa-large, 559,9 millones de parámetros).

Su rasgo diferencial es extrema ligereza: no es una red neuronal en tiempo de inferencia, sino una tabla de logits por token construida sobre los embeddings estáticos multilingües de `minishlab/potion-multilingual-128M`. Con 5,7 millones de parámetros efectivos y 23 MiB en disco, procesa 460 artículos por segundo en un solo núcleo de CPU con 342 MiB de memoria, lo que permite clasificación de noticias a gran volumen sin GPU.

Es relevante ahora porque demuestra que una fracción del rendimiento de un transformer grande en clasificación de texto (el 90,7 % del macro-F1 del profesor en un conjunto de prueba de 12,744 artículos en 47 idiomas) es alcanzable con un modelo que cabe en memoria de un servidor pequeño y que se puede usar como primera etapa de una cascada junto al profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de logits por token (embeddings estáticos promediados + suma de sesgo y softmax sobre 17 etiquetas) |
| Parametros totales | 5.702.514 (335.441 piezas de vocabulario × 17 temas en float16, más 17 sesgos en float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens máximo de entrada (se conservan los primeros 1.024 token ids) |
| Tipos de cuantizacion | No disponible (la tabla se almacena en coma flotante de 16 bits de forma nativa) |
| Idiomas soportados | 69 idiomas listados, incluyendo af, am, ar, az, be, bg, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, kn, ko, ky, lt, lv, mk, ml, mn, mr, ms, my, ne, nl, no, or, pl, ps, pt, ro, ru, sk, sl, so, sq, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi y zh |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `tokenizer.json` y `config.json` |

## Arquitectura y entrenamiento
StaticKD destila el profesor XLM-RoBERTa-large en dos fases. La primera fase («folds the classifier head») entrena un estudiante que promedia embeddings estáticos de `potion-multilingual-128M` (256 dimensiones para 500.353 piezas inicialmente) y aplica una capa lineal que se puede multiplicar dentro de la tabla de embeddings tras el entrenamiento. El profesor proveyó logits de 17 temas para 285.999 artículos en 69 idiomas, y el estudiante los reprodujo con una pérdida de divergencia KL a temperatura 1. Se entrenaron tres estudiantes con semillas distintas y se promediaron sus tablas.

La segunda fase («folds the vocabulary») reduce el vocabulario Unigram de 500.353 a 335.441 piezas sin corpus adicional: calcula la importancia de cada pieza como probabilidad del tokenizador multiplicada por su error de retroceso (cuánto cambian los logits al segmentar un token en piezas más cortas), conserva las más importantes dentro de cada sistema de escritura, conserva todos los caracteres sueltos y realiza absorción: la diferencia de la pieza eliminada se suma a las piezas que la sustituyen. El efecto es reducción de memoria de 501 a 342 MiB con una diferencia de macro-F1 dentro de ±0,01 (0,543 frente a 0,545).

El entrenamiento usó artículos de al menos 75 palabras (o 200 caracteres en idiomas sin espacios), con título y cuerpo truncados a 512 palabras. La inferencia tokeniza sin tokens especiales, conserva los primeros 1.024 token ids, descarta los `[UNK]`, promedia las filas de la tabla de los ids restantes, suma el sesgo y aplica softmax. Si no hay ningún token conocido se usa el id 0. Solo requiere `numpy` y `tokenizers`.

## Capacidades
- Clasificación de texto multilingüe en 17 temas de nivel superior de IPTC Media Topics.
- Clasificación de artículos de noticias completos (título y cuerpo), no solo titulares.
- Distribución probabilística sobre 17 etiquetas (permite umbral y decisión por confianza).
- Uso como primera etapa de una cascada: con umbral de 0,9 se delega el resto al profesor.
- Inferencia en CPU sin GPU, con 460 artículos por segundo por núcleo.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes/multi-step reasoning.
- Compatibilidad de despliegue mínimo (Python con `numpy` y `tokenizers`).

## Casos de uso
- Clasificación masiva de archivos de noticias: procesar millones de artículos históricos en un solo servidor CPU sin GPU, a 460 artículos/s por núcleo, para etiquetar por tema en 69 idiomas.
- Primer filtro en un pipeline de dos etapas: atender con StaticKD los artículos con probabilidad máxima ≥ 0,9 y enviar solo los inseguros al profesor; según el paper, la cascada alcanza macro-F1 de 0,602 frente a 0,600 del profesor en 8 bits a 1,9 veces su rendimiento.
- Monitorización de medios y alertas temáticas: detectar en tiempo real contenido de «política» o «conflicto, guerra y paz» en múltiples idiomas sobre feeds RSS antes de aplicar filtros o notificaciones.
- Indexación temática para buscadores internos: asignar temas IPTC a documentos de una base para habilitar filtros facetados por tema sin reentrenar modelos grandes.
- Clasificación retrospectiva en servidores pequeños o entornos sin GPU: despliegue en una máquina con 342 MiB de memoria disponible y librerías ligeras (numpy y tokenizers).
- Segmentación previa de datasets: preparar un corpus etiquetado temáticamente para tareas de fine-tuning o análisis de cobertura periodística por idioma.
- Moderación y análisis editorial a gran escala: etiquetar automáticamente el corpus de una redacción para medición de sesgos de cobertura por temática.
- Análisis comparado multilingüe: clasificar artículos en 47 idiomas del conjunto de prueba y comparar la distribución temática entre idiomas.

## Benchmarks y rendimiento
Sí hay datos en la información proporcionada:

| Modelo | Macro-F1 | Condiciones |
|---|---|---|
| Profesor `classla/multilingual-IPTC-news-topic-classifier` | No disponible en la información | 559,9 millones de parámetros, XLM-RoBERTa-large |
| StaticKD (etapa 1 sola) | 0,545 | Conjunto de prueba de 12,744 artículos en 47 idiomas |
| StaticKD (etapa 2, vocabulario plegado) | 0,543 | Equivalente a etapa 1 dentro de ±0,01 |
| Cascada StaticKD + profesor 8 bits (umbral 0,9) | 0,602 | Rendimiento equivalente al profesor 8 bits (0,600) a 1,9× throughput |
| MiniLM-L6 destilado (256 tokens) | 0,566 | Recomendado para volumen moderado |
| MiniLM-L6 destilado (512 tokens) | 0,580 | Recomendado para volumen moderado |

Retención: StaticKD conserva el 90,7 % del macro-F1 del profesor.

## Requisitos de hardware
- VRAM para inferencia: 0 (no necesita GPU). Huella en memoria: 342 MiB tras la poda de vocabulario (501 MiB antes).
- GPU recomendadas: no necesaria; cualquier CPU es suficiente.
- Cabe en cualquier GPU de consumo e incluso en Raspberry Pi o servidores sin GPU.
- Opciones de despliegue: Python con `numpy` y `tokenizers`; `statickd_inference.py` implementa la inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Rendimiento estimado: 460 artículos por segundo por núcleo de CPU con 342 MiB de memoria.
- Tamaño del repositorio en disco: 23 MiB en total (`model.safetensors`, `tokenizer.json`, `config.json`).
- Aviso: 1.024 tokens máximo de entrada; truncar artículos largos puede perder información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto máx. | Macro-F1 (mismo test) | Licencia | Disponible |
|---|---|---|---|---|---|
| StaticKD IPTC (este modelo) | 5,7 M | 1.024 tokens | 0,543 | CC-BY-SA-4.0 | Hugging Face |
| Profesor `classla/multilingual-IPTC-news-topic-classifier` | 559,9 M | No disponible | No disponible (referencia) | No disponible | Hugging Face |
| MiniLM-L6 destilado | No disponible | 256 o 512 tokens | 0,566 (256) / 0,580 (512) | No disponible | No disponible |
| `minishlab/potion-multilingual-128M` (base) | 128 M | No disponible | No aplica (embeddings) | No disponible | Hugging Face |

StaticKD es menos preciso que MiniLM-L6 pero mucho más rápido y ligero (CPU, 342 MiB) y en cascada con el profesor alcanza rendimiento de nivel profesor 8 bits con 1,9× throughput.

## Limitaciones y advertencias
- Clasifica una única distribución sobre 17 temas: no devuelve varios temas por artículo ni niveles inferiores de IPTC.
- Solo apto para noticias (título y cuerpo); no entrenado para textos cortos como titulares o redes sociales ni para textos no periodísticos.
- Longitud máxima 1.024 tokens: artículos largos se truncan.
- Idiomas sin datos de entrenamiento: la precisión debe monitorizarse por idioma.
- Inferior al profesor y a MiniLM-L6 en precisión absoluta; usar como primera etapa, no como sustituto si se necesita máxima precisión.
- Riesgo de alucinación bajo (es un clasificador), pero puede confundir temas en artículos ambivalentes o de frontera.
- La licencia CC-BY-SA-4.0 impone atribución y share-alike: cualquier obra derivada debe usar la misma licencia, lo que puede ser un problema en productos comerciales propietarios.
- No usar para decisiones sobre individuos ni usos de alto riesgo sin revisión humana.
- El conjunto de test refleja 47 idiomas, no los 69 de entrenamiento: la cobertura de los 22 restantes puede ser menor.
- No hay datos de benchmarks oficiales de MMLU, GSM8K o HumanEval (no aplican a un clasificador).

## Enlaces
- Modelo en Hugging Face: [https://huggingface.co/obikastanya/statickd-iptc](https://huggingface.co/obikastanya/statickd-iptc)
- Código y reproducción: [https://github.com/obikastanya/statickd-iptc](https://github.com/obikastanya/statickd-iptc)
- Datos, anotaciones y predicciones: [https://doi.org/10.5281/zenodo.24646310](https://doi.org/10.5281/zenodo.24646310)
- Profesor (modelo base finetune): [https://huggingface.co/classla/multilingual-IPTC-news-topic-classifier](https://huggingface.co/classla/multilingual-IPTC-news-topic-classifier)
- Embeddings base: [https://huggingface.co/minishlab/potion-multilingual-128M](https://huggingface.co/minishlab/potion-multilingual-128M)
