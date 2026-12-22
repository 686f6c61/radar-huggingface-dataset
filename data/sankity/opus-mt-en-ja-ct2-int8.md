# sankity/opus-mt-en-ja-ct2-int8

## Resumen

`opus-mt-en-ja-ct2-int8` es una conversión a CTranslate2 en cuantización int8 del checkpoint `Helsinki-NLP/opus-tatoeba-en-ja`, un modelo de traducción automática inglés-japonés de la familia OPUS-MT desarrollada por la Universidad de Helsinki. No se trata de un modelo nuevo: es el mismo conjunto de pesos upstream empaquetado en un formato optimizado para inferencia en CPU con CTranslate2 4.9.4, lo que reduce el tamaño del artefacto a unos 0,2 GB y permite ejecución en hardware modesto.

El modelo resuelve traducción unidireccional EN→JA con arquitectura `transformer-align` y tokenización SentencePiece, y está pensado para escenarios donde la latencia y el coste de cómputo importan más que la calidad de traducción de última generación. El autor reporta una latencia media de 32,2 ms por frase en CPU con 4 hilos y beam 1 sobre un conjunto curado de 5 frases.

Su relevancia práctica radica en que ofrece un artefacto reproducible con hashes SHA256 verificados, licencia permisiva y despliegue trivial en entornos sin GPU, aunque con un alcance funcional limitado a la traducción de frases cortas y sin datos publicados de calidad (BLEU/COMET).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `transformer-align` (OPUS-MT), tokenizador SentencePiece |
| Parametros totales | No disponible (el fichero `model.bin` int8 ocupa 79.567.635 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (`int8_float32`) |
| Idiomas soportados | Ingles (origen) y japones (destino) |
| Licencia | Apache-2.0 (el proyecto OPUS-MT tambien declara CC BY 4.0; discrepancia registrada por el autor) |
| Formato de pesos | CTranslate2 (`model.bin`), mas `source.spm`, `target.spm`, `vocab.json`, `shared_vocabulary.json`, `config.json` |

## Arquitectura y entrenamiento

El modelo upstream es un `transformer-align` de la familia OPUS-MT, entrenado por la Universidad de Helsinki sobre datos paralelos de OPUS y Tatoeba, con el paquete de modelos `opus+bt-2021-04-10.zip` (que incluye back-translation). La tokenización se realiza con SentencePiece, con ficheros `source.spm` y `target.spm` separados y un vocabulario compartido (`shared_vocabulary.json`).

La conversión a CTranslate2 se realizó con `ct2-transformers-converter` de CTranslate2 4.9.4 usando cuantización `int8_float32` y copiando explícitamente los ficheros del tokenizador. No hay información disponible sobre número de tokens de entrenamiento, composición exacta del dataset, ni sobre si se aplicó RLHF o DPO (los modelos OPUS-MT son modelos de traducción supervisados, no ajustados por preferencias). El autor no reporta innovaciones técnicas adicionales más allá de la propia cuantización int8 y el formato CTranslate2.

## Capacidades

- Traducción automática unidireccional inglés → japonés.
- Adecuado para frases cortas y medianas; el autor valida con 5 frases curadas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento (thinking) ni capacidades de visión o audio.
- Multilingüismo limitado estrictamente al par EN→JA; no traduce otros idiomas.
- No es un modelo generativo de propósito general: no responde preguntas ni mantiene conversaciones.

## Casos de uso

- Traducción de titulares y resúmenes en agregadores de noticias: el modelo procesa frases cortas en CPU con latencia de decenas de milisegundos, adecuado para pipelines de alto volumen donde no hay GPU disponible.
- Localización de cadenas de interfaz de usuario (UI strings): al operar sobre textos cortos y con un artefacto de 0,2 GB, puede desplegarse en el mismo servidor de aplicaciones sin infraestructura adicional.
- Pretraducción asistida en herramientas de CMS: se usa como primera pasada automática que un traductor humano revisa, reduciendo el coste frente a traducción desde cero.
- Traducción en el borde (edge) o en dispositivos sin GPU: la cuantización int8 y el formato CTranslate2 permiten ejecución en CPU con 4 hilos, útil en entornos con recursos restringidos.
- Generación de subtítulos o descripciones cortas en inglés traducidas a japonés en pipelines de vídeo: la latencia de ~32 ms por frase encaja en procesamiento por lotes.
- Filtrado o enriquecimiento de datasets: traducción masiva de corpus ingleses a japonés para construir conjuntos de datos de entrenamiento o evaluación, con coste de cómputo bajo.
- Servicio de traducción bajo demanda en aplicaciones móviles o de escritorio con backend ligero: el tamaño reducido facilita el empaquetado y la distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (BLEU, chrF, COMET, MMLU u otros) en la información disponible. El único dato de rendimiento reportado por el autor es una validación de latencia:

| Metrica | Valor |
|---|---|
| Conjunto de validacion | 5 frases curadas EN→JA |
| Hardware | CPU, 4 hilos |
| Beam | 1 |
| Latencia media | 32,2 ms por frase |
| Latencia p95 | 41,1 ms por frase |
| Ejemplo | `Good morning, how are you today?` → `おはよう` |

## Requisitos de hardware

- VRAM estimada: no aplica en el modo CPU; el artefacto `model.bin` ocupa ~76 MB en disco (79.567.635 bytes) y cabe holgadamente en memoria RAM de cualquier máquina moderna.
- GPU recomendadas: no se especifican; CTranslate2 soporta ejecución en GPU (CUDA) pero el autor solo valida en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer si se ejecuta con CTranslate2 en modo CUDA, dado el tamaño reducido del modelo.
- Opciones de despliegue: CTranslate2 (formato nativo), con soporte de traducción vía `ctranslate2` / `translators`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: 32,2 ms de media y 41,1 ms p95 por frase en CPU con 4 hilos y beam 1; el throughput no se reporta explícitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sankity/opus-mt-en-ja-ct2-int8` | No disponible (model.bin int8 ~76 MB) | No disponible | Sin BLEU/COMET publicado; 32,2 ms/frase en CPU | Apache-2.0 (discrepancia con CC BY 4.0 de OPUS-MT) | Hugging Face, 35 descargas |
| `Helsinki-NLP/opus-tatoeba-en-ja` (upstream) | No disponible | No disponible | Sin datos en esta ficha | Apache-2.0 / CC BY 4.0 segun proyecto | Hugging Face |
| Otros modelos OPUS-MT EN→JA (p. ej. variantes `opus-mt-en-jap`) | No disponible | No disponible | No disponible | Apache-2.0 / CC BY 4.0 | Hugging Face |
| NLLB-200 (familia) | No disponible en esta ficha | No disponible | No disponible | CC BY-NC 4.0 (no comercial) | Hugging Face |

No se dispone de datos comparativos de calidad de traducción en la información proporcionada; la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Es un artefacto convertido, no un modelo nuevo: la calidad depende íntegramente del checkpoint upstream `Helsinki-NLP/opus-tatoeba-en-ja`.
- No hay métricas de calidad de traducción (BLEU, chrF, COMET) publicadas; la validación se limita a 5 frases, lo que es insuficiente para evaluar robustez.
- El ejemplo reportado (`Good morning, how are you today?` → `おはよう`) sugiere una traducción truncada o incompleta, lo que indica posibles limitaciones en frases con múltiples cláusulas.
- Modelo unidireccional EN→JA: no traduce JA→EN ni otros pares de idiomas.
- Sin información sobre longitud máxima de secuencia ni manejo de contextos largos; probablemente limitado a frases cortas o medianas.
- Riesgo de alucinación y de traducciones literales o incorrectas en dominios técnicos, jerga o nombres propios, dado el origen Tatoeba/OPUS.
- Discrepancia de licencia registrada por el autor entre Apache-2.0 (model card de Helsinki-NLP) y CC BY 4.0 (descripción del proyecto OPUS-MT); conviene verificar antes de uso comercial.
- No apto para tareas generativas, conversacionales ni de razonamiento; su único propósito es la traducción.
- El autor indica explícitamente que no se usan pesos de NLLB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sankity/opus-mt-en-ja-ct2-int8
- Checkpoint upstream: https://huggingface.co/Helsinki-NLP/opus-tatoeba-en-ja
- Paquete OPUS-MT de origen: https://object.pouta.csc.fi/Tatoeba-MT-models/eng-jpn/opus+bt-2021-04-10.zip
- CTranslate2 (herramienta de conversión): no se proporciona URL directa en la información disponible.
