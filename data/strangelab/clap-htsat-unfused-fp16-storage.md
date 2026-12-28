# strangelab/clap-htsat-unfused-fp16-storage

## Resumen

clap-htsat-unfused-fp16-storage es una versión cuantizada en FP16 del modelo CLAP (Contrastive Language-Audio Pretraining) de LAION, publicada por el usuario strangelab. Se trata de un modelo dual de codificadores de audio y texto que genera embeddings alineados en un mismo espacio vectorial, lo que permite buscar clips de audio mediante descripciones textuales o comparar grabaciones entre sí. El problema que resuelve es el coste de almacenamiento y descarga del modelo original: reduce el peso de 614,5 MB a 311,3 MB manteniendo, según las mediciones del autor, los mismos resultados de recuperación en el conjunto de prueba.

El modelo base, laion/clap-htsat-unfused, emplea una arquitectura HTSAT (Hierarchical Token-Semantic Audio Transformer) para el codificador de audio combinada con un transformer de texto, con 153.543.196 parámetros totales y un repositorio de 0,3 GB. La versión publicada mantiene la mayoría de matrices en FP16, mientras que posiciones, proyecciones y tensores de escala conservan la precisión original. Es relevante porque permite desplegar búsqueda semántica de audio en CPU con la mitad de descarga y sin pérdida medible de calidad en recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder: HTSAT (audio) + transformer de texto (CLAP, htsat-unfused) |
| Parametros totales | 153.543.196 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (matrices principales); posiciones, proyecciones y escalas en precisión original; cálculo en float32 en el loader de CPU probado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base laion/clap-htsat-unfused es un modelo contrastivo de audio y texto con dos codificadores independientes: un HTSAT para audio y un transformer para texto, entrenados para alinear ambos modalidades en un espacio de embeddings común. La variante "unfused" no fusiona las características de audio y texto en una única torre, sino que mantiene codificadores separados que producen embeddings comparables mediante similitud coseno.

Esta versión de strangelab no reentrena el modelo: aplica cuantización de almacenamiento FP16 sobre los pesos del modelo original. El proceso de entrenamiento original (datos, número de tokens, uso de RLHF/DPO) no está documentado en la información disponible. Las mediciones del autor indican que el texto y el audio se procesan con Transformers 4.44.2 y Torch 2.3.1, usando los primeros diez segundos de cada grabación a 48 kHz en la aplicación de prueba.

## Capacidades

- Generación de embeddings de audio y de texto en un espacio vectorial compartido para recuperación cruzada.
- Búsqueda de clips de audio mediante consultas en lenguaje natural (texto a audio).
- Búsqueda de audio similar a partir de otro clip (audio a audio).
- Recuperación de audio a partir de texto y viceversa (retrieval bidireccional).
- Extracción de características para indexación vectorial en bases de datos como Qdrant.
- Ejecución en CPU con cálculo en float32, según el loader probado por el autor.
- No dispone de generación de texto, tool calling, agentes, visión ni modo de razonamiento; es un modelo exclusivamente de extracción de características.

## Casos de uso

- Búsqueda semántica de audio en aplicaciones web: el modelo permite indexar grabaciones y recuperarlas mediante descripciones textuales; su reducción a 311,3 MB facilita el despliegue en contenedores Docker y entornos con almacenamiento limitado.
- Organización de archivos de sonido: generar embeddings de una biblioteca de efectos o grabaciones y agrupar o etiquetar automáticamente por similitud semántica sin intervención manual.
- Integración en pipelines de edición de audio: usar los embeddings para seleccionar clips candidatos a partir de una descripción antes de aplicar herramientas de separación o filtrado, como en el flujo probado con SAM Audio Small Q8.
- Sistemas de recomendación de contenido sonoro: comparar embeddings de clips para sugerir audios similares en plataformas de música o podcasts.
- Evaluación de modelos de separación de audio: el autor usa el modelo compacto para medir si la fuente separada está más cerca de la solicitada (SI-SDR mediana de 5,77 dB con máscara en el conjunto ESC-10 de prueba).
- Prototipado en CPU sin GPU: el modelo cabe en memoria de CPU y permite desarrollar aplicaciones de búsqueda de audio en portátiles o servidores sin acelerador dedicado.
- Indexación en bases vectoriales: exportar embeddings a Qdrant u otro motor vectorial para búsqueda de baja latencia en catálogos de audio.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros):

| Metrica | Valor | Contexto |
|---|---|---|
| Descarga de pesos (MB) | 311,3 | Modelo compacto |
| Descarga de pesos de referencia (MB) | 614,5 | Modelo original |
| Consultas de texto con el mismo primer resultado de audio | 640/640 | Subconjunto Clotho, 128 grabaciones, primeros 10 s |
| Aciertos de selección igual a CLAP original | 40/40 | 20 mezclas ESC-10, 40 peticiones |
| Victorias del objetivo SAM Audio | 29/40 | SAM Audio Small Q8 sobre Metal, CLAP en CPU |
| Victorias del objetivo sobre la mezcla | 12/40 | Más sesiones |
| SI-SDR mediana del objetivo SAM Audio | -5,56 dB | |
| Victorias del archivo más fuerte | 15/40 | |
| Victorias del archivo más fuerte sobre la mezcla | 9/40 | |
| SI-SDR mediana del archivo más fuerte | -9,74 dB | |
| Victorias del CLAP compacto | 36/40 | |
| Victorias del CLAP compacto sobre la mezcla | 17/40 | |
| SI-SDR mediana del CLAP compacto | -0,82 dB | |
| Victorias filtrado con objetivo | 28/40 | |
| Victorias filtrado sobre la mezcla | 28/40 | |
| SI-SDR mediana del filtrado con objetivo | 3,9 dB | |
| Victorias filtrado con CLAP compacto | 35/40 | |
| Victorias filtrado sobre la mezcla | 35/40 | |
| SI-SDR mediana del filtrado con CLAP compacto | 5,77 dB | |

No hay datos de benchmarks estándar como MMLU, HumanEval o GSM8K porque el modelo no es de generación de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB y el modelo puede cargarse en memoria RAM de CPU.
- GPU recomendadas: no disponible; el autor probó la inferencia en CPU con cálculo en float32.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1 GB de memoria, aunque no se documenta una prueba específica.
- Opciones de despliegue: Transformers 4.44.2 con Torch 2.3.1; el autor describe la integración en el proyecto Semantic Audio Search con Docker Compose.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en recuperación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/clap-htsat-unfused-fp16-storage | 153.543.196 | No disponible | 640/640 coincidencias con el original en Clotho | Apache-2.0 | Hugging Face |
| laion/clap-htsat-unfused | No disponible (modelo base) | No disponible | Referencia; 614,5 MB de descarga | Apache-2.0 | Hugging Face |
| No disponible | — | — | — | — | — |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor con el campo "verified": false; no han sido verificados de forma independiente.
- El modelo no es de propósito general: solo produce embeddings; no genera texto ni responde a instrucciones.
- El orden de resultados depende de la aplicación: el autor señala que el handler de búsqueda probado invierte la ordenación por similitud coseno, lo que afecta a qué resultado aparece primero.
- La pérdida de precisión por la cuantización FP16 no se ha medido en todos los conjuntos de datos; solo en los dos conjuntos de prueba descritos.
- No se documentan idiomas soportados, sesgos ni tasa de alucinación.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base laion/clap-htsat-unfused.
- La integración con Docker Compose puede requerir configuración explícita: el autor advierte de que en Docker Compose 5.8.1 una variable de entorno o un archivo .env no bastaba para seleccionar el modelo compacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/clap-htsat-unfused-fp16-storage
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/clap-htsat-unfused-fp16-storage/blob/eaf82ed279461fc81cf5ce9e0da01c946ca705e4/README.md
- Protocolo y limitaciones de Strange Lab: https://huggingface.co/strangelab/clap-htsat-unfused-fp16-storage#how-often-did-this-help
- Proyecto Semantic Audio Search: https://github.com/TaaroBravo/semantic-audio-search
- Configuración de Docker Compose del proyecto: https://github.com/TaaroBravo/semantic-audio-search/blob/8e7e525b271cce19f19ac25e5340c576107f9d04/docker-compose.yml#L12-L26
- Handler de búsqueda probado: https://github.com/TaaroBravo/semantic-audio-search/blob/8e7e525b271cce19f19ac25e5340c576107f9d04/api/main.py#L409-L429
- Modelo base laion/clap-htsat-unfused: https://huggingface.co/laion/clap-htsat-unfused
