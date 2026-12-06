# tkhshtsh0917/muscari-ja-310m-sae

## Resumen

muscari-ja-310m-sae es un recuperador disperso (sparse retriever) para japones construido sobre el encoder cl-nagoya/ruri-v3-pt-310m, de 315 millones de parametros. Lo desarrolla tkhshtsh0917 y se entrena con su propia herramienta, muscari. El modelo convierte una consulta o un documento en un vector disperso apto para un indice invertido, lo que permite busquedas lexicas eficientes sin renunciar al aprendizaje neuronal.

La particularidad tecnica es que las dimensiones del vector no son tokens del vocabulario, sino las 65.536 latentes de un autoencoder disperso (SAE) entrenado sobre el encoder; se excluyen 27 latentes por activarse en mas de la mitad de los documentos de entrenamiento. El modelo hermano muscari-ja-310m-vocab usa dimensiones de vocabulario con la misma perdida y pasos, lo que permite comparar ambos tipos de cabeza.

Es relevante porque ofrece recuperacion aprendida de tipo disperso en japones con licencia Apache 2.0, un contexto de hasta 8.192 tokens y pesos en safetensors compatibles con Sentence Transformers y Text Embeddings Inference, lo que facilita su integracion en motores de busqueda existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base ruri-v3-pt-310m) con cabeza de recuperacion dispersa sobre latentes de SAE |
| Parametros totales | 314.611.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por defecto; configurable hasta 8.192 via `model.max_seq_length`; entrenado a 256 tokens por texto |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte del encoder ruri-v3-pt-310m (familia ModernBERT) y anade una cabeza dispersa cuyas dimensiones son las 65.536 latentes de un SAE entrenado sobre dicho encoder (tkhshtsh0917/ruri-v3-pt-310m-sae-65k); se descartan 27 latentes demasiado frecuentes, quedando el espacio efectivo de recuperacion. La similitud es producto escalar y los vectores pueden recortarse a sus mayores pesos en tiempo de busqueda (por ejemplo 64 pesos por consulta y 256 por documento). Usa los prompts `検索クエリ: ` y `検索文書: `, registrados como `query` y `document`, heredados de los modelos ruri-v3.

El entrenamiento empleo 352.000 filas de consulta, positivo y cuatro negativos, muestreadas con semilla 42 y compuestas por cuatro partes de Wikipedia question answering, tres de FAQ web y tres de paginas web con consultas sinteticas. Tras filtrar falsos negativos con el profesor cl-nagoya/ruri-v3-reranker-310m quedaron 330.078 filas. Los negativos de Wikipedia se tomaron de ruri-v3-dataset-ft; los de mqa-ja y JFWIR se minaron con cl-nagoya/ruri-v3-310m sobre un pool de hasta 400.000 documentos. La perdida es contrastiva in-batch con los cuatro negativos por fila (puntuaciones multiplicadas por 0,2), 11.000 pasos de 32 consultas, learning rate 2e-5 con decaimiento lineal tras un 5% de warm-up, weight decay 0,01, gradientes recortados a 1 y float32. Se aplico regularizacion FLOPS sobre consultas y documentos con el SAE congelado. Los pesos publicados corresponden al paso 8.800 de 11.000.

## Capacidades

- Generacion de representaciones dispersas para recuperacion de informacion (feature-extraction), no generacion de texto.
- Codificacion asimetrica de consultas y documentos mediante prompts dedicados.
- Recuperacion lexica aprendida compatible con indices invertidos, con recorte de dimensiones activas en tiempo de busqueda.
- Manejo de contexto largo: lectura hasta 8.192 tokens (aunque el entrenamiento fue a 256 tokens por texto).
- Similitud por producto escalar entre vectores dispersos de consulta y documento.
- Integracion con Sentence Transformers y Text Embeddings Inference (endpoints compatibles).
- Capacidad multilingue limitada al japones.
- No soporta tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Busqueda documental en japones: el modelo indexa documentos como vectores dispersos en un motor invertido y recupera por producto escalar, aprovechando el recorte a 256 pesos por documento para reducir latencia.
- Preguntas sobre Wikipedia: entrenado con cuatro partes de datos de question answering de Wikipedia, es adecuado para sistemas de QA extractivo sobre articulos enciclopedicos en japones.
- Atencion al cliente sobre FAQ web: las FAQ de mqa-ja forman parte del entrenamiento, por lo que responde bien a consultas de usuarios frente a pares pregunta-respuesta de sitios corporativos.
- Busqueda en paginas web con consultas sinteticas: el uso de JFWIR permite recuperar fragmentos de paginas web a partir de consultas generadas, util para motores de busqueda vertical.
- Recuperacion en dos etapas: como primera etapa dispersa seguida de un reranker neuronal, combinando la eficiencia del indice invertido con la precision de un cross-encoder.
- Filtrado y deduplicacion de corpus japoneses: la codificacion de documentos en vectores dispersos permite agrupar y comparar textos a gran escala.
- Sistemas de recomendacion de contenido textual: similitud entre articulos o descripciones en japones para sugerir contenido relacionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las tablas de resultados se dan con 64 pesos por consulta y 256 por documento, pero no incluye cifras en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 314,6 millones de parametros; en float32 ocupa aproximadamente 1,3 GB de pesos, en float16 unos 0,65 GB y en int8 unos 0,33 GB, mas overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en precision reducida; A100, H100 o L4 para despliegues de alto throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas.
- Opciones de despliegue: Sentence Transformers (con muscari instalado), Text Embeddings Inference (endpoints compatibles) y el cargador `load_model` de muscari; no se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de recuperacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muscari-ja-310m-sae | 314,6 M | 512 por defecto, hasta 8.192 | Dispersa sobre latentes de SAE | Apache 2.0 | Hugging Face |
| muscari-ja-310m-vocab | no disponible | no disponible | Dispersa sobre vocabulario | Apache 2.0 (segun repo) | Hugging Face |
| cl-nagoya/ruri-v3-pt-310m | 315 M | no disponible | Densa (encoder base) | no disponible | Hugging Face |
| cl-nagoya/ruri-v3-310m | no disponible | no disponible | Densa | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta japones; su rendimiento en otros idiomas no esta documentado.
- Es un modelo de recuperacion, no un generador: no produce texto ni responde preguntas directamente.
- Requiere instalar muscari para cargar la cabeza; sin esa dependencia, Sentence Transformers rechaza la carpeta salvo con `trust_remote_code=True`.
- El entrenamiento se hizo a 256 tokens por texto; usar longitudes cercanas a 8.192 puede degradar la calidad aunque este permitido.
- Riesgo de sesgos heredados de los corpus de entrenamiento (Wikipedia, FAQ web, JFWIR) y de las consultas sinteticas generadas por modelos de lenguaje.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de recuperaciones irrelevantes cuando la consulta queda fuera de la distribucion de entrenamiento.
- Las licencias de mqa-ja y JFWIR son las que declaran sus editores y no constituyen cesion de derechos de las paginas originales; conviene revisar el uso comercial de los datos subyacentes.
- El modelo se entreno con un reinicio desde el checkpoint del paso 2.200, por lo que la reproducibilidad bit a bit no esta garantizada.
- Los pesos publicados son del paso 8.800 de 11.000, no del entrenamiento completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Modelo hermano con dimensiones de vocabulario: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- SAE del encoder: https://huggingface.co/tkhshtsh0917/ruri-v3-pt-310m-sae-65k
- Encoder base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Repositorio de muscari: https://github.com/tkhshtsh0917/muscari
- Documentacion de muscari: https://tkhshtsh0917.github.io/muscari/guides/search-engine/
- Dataset ruri-v3-dataset-ft: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Dataset mqa-ja: https://huggingface.co/datasets/hpprc/mqa-ja
- Dataset JFWIR: https://huggingface.co/datasets/hotchpotch/JFWIR
