# sankity/opus-mt-es-en-ct2-int8

## Resumen

`opus-mt-es-en-ct2-int8` es un artefacto de traduccion automatica espanol-ingles en formato CTranslate2 con cuantizacion int8, obtenido a partir del checkpoint original `Helsinki-NLP/opus-mt-es-en` del proyecto OPUS-MT de la Universidad de Helsinki. No se trata de un modelo nuevo: es una conversion de los mismos pesos upstream a un formato optimizado para inferencia en CPU, con un unico fichero de pesos de aproximadamente 76 MB.

El modelo resuelve el caso de uso de traduccion neuronal directa ES→EN con un coste computacional muy bajo, lo que lo hace adecuado para despliegues en entornos sin GPU, servicios de traduccion de bajo volumen o pipelines de procesamiento por lotes. Su relevancia practica radica en la combinacion de licencia permisiva (Apache-2.0), tamano reducido y latencias del orden de decenas de milisegundos por frase en CPU.

La arquitectura subyacente es un transformer encoder-decoder estandar de OPUS-MT con tokenizacion SentencePiece, convertido con `ct2-transformers-converter` de CTranslate2 4.9.4. El repositorio ocupa aproximadamente 0,1 GB e incluye los ficheros `model.bin`, `source.spm`, `target.spm`, `shared_vocabulary.json`, `vocab.json` y `config.json`, con hashes SHA256 publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (OPUS-MT), tokenizacion SentencePiece |
| Parametros totales | no disponible (pesos int8 de 79.567.635 bytes en `model.bin`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | espanol (origen) e ingles (destino) |
| Licencia | Apache-2.0 (el proyecto OPUS-MT tambien declara CC BY 4.0; discrepancia documentada por el autor) |
| Formato de pesos | CTranslate2 (`model.bin`), con ficheros SentencePiece (`source.spm`, `target.spm`) y vocabulario JSON |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de traduccion neuronal, heredado del checkpoint `Helsinki-NLP/opus-mt-es-en` (paquete `opus-2020-08-18.zip` del proyecto OPUS-MT). La tokenizacion se realiza con SentencePiece, con modelos separados para origen y destino (`source.spm` y `target.spm`) y un vocabulario compartido en JSON. La conversion a CTranslate2 4.9.4 se ejecuto con `ct2-transformers-converter` aplicando cuantizacion int8 y copiando los ficheros auxiliares de tokenizacion.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; el autor no incluye esos datos en la model card. La innovacion tecnica del artefacto no reside en el modelo en si, sino en el proceso de conversion: reduce el peso a unos 76 MB y habilita inferencia eficiente en CPU mediante kernels optimizados de CTranslate2.

## Capacidades

- Traduccion de texto espanol a ingles, unica direccion soportada.
- Generacion de texto traducido con decodificacion por beam search (el autor valida con beam 1).
- Procesamiento de frases individuales con terminacion explicita mediante el token `</s>` en la secuencia de origen.
- Ejecucion en CPU sin necesidad de GPU, con soporte multi-hilo (validado con 4 hilos).
- No soporta tool calling ni function calling.
- No soporta modo agente ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni modo de pensamiento.
- Cobertura multilingue limitada al par espanol-ingles.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de integracion continua: el modelo puede traducir cadenas de recursos o ficheros de localizacion en cada build, ejecutandose en CPU con latencias de decenas de milisegundos por frase y sin depender de servicios externos.
- Atencion al cliente automatizada en entornos bilingues: integrado como paso previo a un sistema de gestion de tickets, traduce mensajes entrantes en espanol a ingles para que el resto del pipeline (clasificacion, enrutado, respuesta) opere en un unico idioma.
- Procesamiento por lotes de corpus en investigacion: permite traducir grandes volumenes de texto espanol a ingles en servidores sin GPU, aprovechando el bajo consumo de memoria del formato int8.
- Traduccion en el borde (edge computing): al ocupar aproximadamente 76 MB de pesos, puede desplegarse en dispositivos con recursos limitados o en contenedores ligeros para traduccion offline.
- Normalizacion de datos multilingues para entrenamiento: se puede usar para convertir datasets en espanol a ingles antes de alimentar otros modelos o indices de busqueda.
- Servicios de traduccion de bajo volumen y alta disponibilidad: al no requerir GPU, se puede escalar horizontalmente con multiples instancias en CPU para absorber picos de trafico sin coste de aceleradores.
- Traduccion de consultas en sistemas de recuperacion de informacion: convierte preguntas en espanol a ingles para consultar indices o bases de conocimiento construidos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una validacion con 5 frases ES→EN curadas, ejecutadas en CPU con 4 hilos y beam 1: latencia media de 49,7 ms por frase y p95 de 54,4 ms. Ejemplo publicado: `Buenos días, ¿cómo estás hoy?` → `Good morning, how are you today?`.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario validado (ejecucion en CPU); en GPU el peso int8 de ~76 MB requeriria menos de 1 GB de VRAM.
- GPU recomendadas: no disponible; el artefacto esta pensado para CPU.
- Cabe en cualquier GPU consumer, aunque no es su escenario principal.
- Opciones de despliegue: CTranslate2 (libreria nativa), servidor de traduccion de CTranslate2, integracion via Python con el runtime de CTranslate2; compatible con pipelines que acepten modelos CTranslate2.
- Latencia y throughput estimados: 49,7 ms de media por frase y p95 de 54,4 ms en CPU con 4 hilos y beam 1, segun la validacion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sankity/opus-mt-es-en-ct2-int8` | no disponible (peso int8 ~76 MB) | no disponible | 49,7 ms/frase en CPU (4 hilos, beam 1) | Apache-2.0 (discrepancia con CC BY 4.0 de OPUS-MT) | Hugging Face |
| `Helsinki-NLP/opus-mt-es-en` | no disponible | no disponible | no disponible en la informacion | Apache-2.0 segun model card | Hugging Face |
| Otros modelos OPUS-MT ES→EN convertidos a CTranslate2 | no disponible | no disponible | no disponible | Apache-2.0 / CC BY 4.0 | Hugging Face |

La comparativa se limita al checkpoint upstream del que deriva este artefacto; no se dispone de datos de benchmarks para comparar con alternativas como NLLB o M2M-100 en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto convertido, no un modelo nuevo: la calidad de traduccion es la del checkpoint `Helsinki-NLP/opus-mt-es-en` original.
- Solo soporta la direccion espanol→ingles; no traduce en sentido inverso.
- No se han publicado evaluaciones cuantitativas (BLEU, COMET, etc.) en la informacion disponible; la validacion se reduce a 5 frases.
- La licencia presenta una discrepancia documentada: la model card de Helsinki-NLP declara Apache-2.0, mientras que el proyecto OPUS-MT describe sus modelos publicos como CC BY 4.0. El autor recomienda atribucion a OPUS-MT (Universidad de Helsinki) donde aplique CC BY 4.0.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; al ser un modelo de traduccion, los riesgos se manifiestan como errores de fidelidad o terminologia, no como generacion libre.
- No se especifica la longitud maxima de contexto; el uso con frases largas o documentos extensos requiere troceado previo.
- El formato CTranslate2 int8 puede introducir una perdida menor de calidad frente a los pesos originales en fp32, no cuantificada por el autor.
- El modelo no incluye mecanismos de seguridad ni filtrado de contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sankity/opus-mt-es-en-ct2-int8
- Checkpoint upstream: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
- Paquete OPUS-MT original: https://object.pouta.csc.fi/Tatoeba-MT-models/spa-eng/opus-2020-08-18.zip
