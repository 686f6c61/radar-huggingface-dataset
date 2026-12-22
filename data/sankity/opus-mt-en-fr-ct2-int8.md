# sankity/opus-mt-en-fr-ct2-int8

## Resumen

`sankity/opus-mt-en-fr-ct2-int8` es un artefacto de traduccion automatica ingles-frances en formato CTranslate2 con cuantizacion int8, convertido a partir del checkpoint `Helsinki-NLP/opus-mt-en-fr` del proyecto OPUS-MT de la Universidad de Helsinki. No es un modelo nuevo: es una reempaquetado de los mismos pesos en un formato optimizado para inferencia en CPU y GPU con CTranslate2 4.9.4.

El modelo resuelve traduccion unidireccional EN→FR con una arquitectura `transformer-align` y tokenizacion SentencePiece. Su relevancia practica esta en el despliegue: el fichero `model.bin` ocupa unos 76,7 MB, lo que permite ejecutar traduccion de calidad razonable en hardware modesto o en CPU, con una latencia media medida de 58,4 ms por frase en CPU con 4 hilos, beam 1 y 5 frases de validacion.

El repo tiene un tamano total de 0,1 GB, 25 descargas y 0 likes en el momento de la consulta, y la licencia declarada es Apache-2.0, con una discrepancia documentada respecto a la CC BY 4.0 que el proyecto OPUS-MT menciona para sus modelos publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con alineacion (`transformer-align`), tokenizacion SentencePiece |
| Parametros totales | no disponible (el fichero `model.bin` pesa 76.714.395 bytes en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | ingles (origen) y frances (destino) |
| Licencia | Apache-2.0 (el proyecto OPUS-MT tambien declara CC BY 4.0; discrepancia registrada por el autor) |
| Formato de pesos | CTranslate2 (`model.bin`), SentencePiece (`source.spm`, `target.spm`), `shared_vocabulary.json`, `vocab.json`, `config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-fr`, un transformer encoder-decoder con atencion alineada (`transformer-align`) y tokenizacion SentencePiece, publicado como parte del paquete `opus-2020-02-26.zip` del proyecto OPUS-MT. Los datos de entrenamiento concretos (numero de tokens, composicion del corpus, si hubo fine-tuning con tecnicas de preferencia como RLHF o DPO) no estan disponibles en la informacion proporcionada.

La aportacion de este repositorio es exclusivamente la conversion: se ejecuto `ct2-transformers-converter` de CTranslate2 4.9.4 con `--quantization int8` y se copiaron los ficheros `source.spm`, `target.spm` y `vocab.json`. El autor incluye los SHA256 de todos los ficheros para verificar la integridad del artefacto. No hay innovaciones tecnicas propias del modelo mas alla de la cuantizacion int8 para acelerar la inferencia.

## Capacidades

- Traduccion automatica unidireccional de ingles a frances.
- Generacion de texto en frances a partir de una frase o parrafo en ingles.
- Tokenizacion SentencePiece independiente para origen y destino (`source.spm`, `target.spm`).
- Inferencia optimizada con CTranslate2, con soporte de decodificacion por haz (beam search) configurable.
- Ejecucion en CPU y GPU mediante la libreria CTranslate2.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada a la pareja EN→FR; no traduce otros idiomas.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir articulos, manuales o README en ingles a frances en pipelines por lotes, aprovechando su baja huella de memoria (76,7 MB en int8) para procesar volumenes grandes en CPU.
- Localizacion de interfaces y cadenas de producto: integrado en un pipeline de CI/CD que traduzca ficheros de recursos EN→FR antes de cada release, con la ventaja de que la cuantizacion int8 reduce el coste de inferencia en servidores sin GPU.
- Traduccion de correos y mensajes de soporte: en un flujo de atencion al cliente, el modelo traduce mensajes entrantes en ingles a frances para agentes o para el usuario final, con latencias de decenas de milisegundos por frase en CPU.
- Subtitulado y transcripcion: traduccion de transcripciones en ingles a frances para generar subtitulos, donde la velocidad en CPU permite procesar horas de texto sin depender de GPU.
- Normalizacion de datos multilingues: traduccion de reseñas, comentarios o formularios en ingles a frances para unificar un corpus de analisis en un unico idioma.
- Prototipado y evaluacion de pipelines de traduccion: al ser un artefacto ligero y con hashes verificables, sirve como baseline reproducible para comparar con modelos mayores o para validar infraestructura de despliegue CTranslate2 antes de pasar a modelos mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay BLEU, MMLU, HumanEval ni metricas equivalentes). El autor solo reporta una validacion de latencia: 5 frases curadas EN→FR, CPU, 4 hilos, beam 1, tokens de origen terminados con `</s>` y sin prefijo de destino, con una media de 58,4 ms por frase y un p95 de 69,6 ms. Ejemplo incluido: `Good morning, how are you today?` → `Bonjour, comment allez-vous aujourd'hui ?`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero `model.bin` ocupa 76,7 MB en int8, por lo que la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos cientos de MB de VRAM libre; el modelo no requiere A100, H100 ni RTX 4090. En la practica esta pensado para ejecutarse en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (por ejemplo, GTX 1050 o superiores) y tambien en CPU.
- Opciones de despliegue: CTranslate2 (libreria nativa, Python, C++), con soporte de inferencia en CPU y GPU; el autor no menciona integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: 58,4 ms de media por frase en CPU con 4 hilos y beam 1 (p95 69,6 ms), segun la validacion del autor; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sankity/opus-mt-en-fr-ct2-int8` | no disponible (76,7 MB int8) | no disponible | 58,4 ms/frase en CPU (4 hilos, beam 1) | Apache-2.0 (discrepancia con CC BY 4.0 de OPUS-MT) | Hugging Face, 25 descargas |
| `Helsinki-NLP/opus-mt-en-fr` | no disponible | no disponible | no disponible en la informacion proporcionada | Apache-2.0 segun su model card | Hugging Face, checkpoint original |
| NLLB (familia) | no disponible | no disponible | no disponible | no disponible | no usado en este artefacto, segun el autor |

No se dispone de datos de benchmarks ni de parametros exactos para establecer una comparativa cuantitativa con alternativas; la unica diferencia verificable frente al checkpoint original es el formato (CTranslate2 int8 frente a pesos Transformers) y la consiguiente reduccion de tamano y latencia en CPU.

## Limitaciones y advertencias

- Es un artefacto convertido, no un modelo nuevo: cualquier limitacion del checkpoint `Helsinki-NLP/opus-mt-en-fr` se hereda integramente.
- Solo traduce EN→FR; no soporta otros pares de idiomas ni traduccion inversa.
- No hay datos publicados de calidad de traduccion (BLEU, COMET, etc.) en la informacion disponible, por lo que no se puede avalar su precision frente a alternativas.
- La validacion del autor se limita a 5 frases, lo que es una muestra demasiado pequena para extraer conclusiones robustas de calidad o latencia.
- Discrepancia de licencia: la model card de Helsinki-NLP declara Apache-2.0, mientras que el proyecto OPUS-MT describe sus modelos publicos como CC BY 4.0. El autor lo registra sin resolverlo, por lo que conviene verificar el uso comercial y la atribucion antes de desplegar en produccion.
- Requiere atribucion a OPUS-MT (Universidad de Helsinki) donde aplique la CC BY 4.0.
- No incluye funcionalidades de agente, tool calling ni razonamiento; no es adecuado para tareas generativas complejas.
- La longitud de contexto no esta documentada, lo que limita el diseno de pipelines con entradas largas sin validacion previa.
- Riesgo de alucinacion y errores de traduccion en dominios especializados (juridico, medico, tecnico) no evaluado en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sankity/opus-mt-en-fr-ct2-int8
- Checkpoint original: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- Paquete OPUS-MT: https://object.pouta.csc.fi/OPUS-MT-models/en-fr/opus-2020-02-26.zip
- Proyecto OPUS-MT (Universidad de Helsinki): no se proporciona URL directa en la informacion disponible
- CTranslate2: no se proporciona URL directa en la informacion disponible
