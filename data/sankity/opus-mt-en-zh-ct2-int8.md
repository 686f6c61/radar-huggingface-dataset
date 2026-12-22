# sankity/opus-mt-en-zh-ct2-int8

## Resumen

`opus-mt-en-zh-ct2-int8` es un artefacto de traduccion automatica ingles → chino mandarin en formato CTranslate2 con cuantizacion int8, publicado por el usuario sankity. No se trata de un modelo nuevo: es una conversion directa del checkpoint `Helsinki-NLP/opus-mt-en-zh` del proyecto OPUS-MT de la Universidad de Helsinki, generada con `ct2-transformers-converter` de CTranslate2 4.9.4.

El modelo emplea una arquitectura transformer de traduccion secuencia a secuencia con tokenizacion SentencePiece y prefijos de idioma destino (`>>cmn_Hans<<`). Su relevancia practica es que reduce el peso de los pesos a unos 79,6 MB en un unico fichero `model.bin`, lo que permite inferencia en CPU con latencias de decenas de milisegundos por frase, segun la validacion del autor.

El repositorio ocupa aproximadamente 0,1 GB y declara licencia Apache-2.0, aunque la model card advierte de una discrepancia con la licencia CC BY 4.0 que el proyecto OPUS-MT indica para sus modelos publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (OPUS-MT), tokenizacion SentencePiece |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | ingles → chino mandarin (prefijo `>>cmn_Hans<<`) |
| Licencia | Apache-2.0 (la model card registra discrepancia con CC BY 4.0 de OPUS-MT) |
| Formato de pesos | CTranslate2 (`model.bin`) |

## Arquitectura y entrenamiento

El modelo subyacente es el checkpoint `opus-mt-en-zh` de OPUS-MT, correspondiente al paquete `opus-2020-07-17.zip` con arquitectura `transformer` y tokenizacion SentencePiece. La conversion se realizo con el comando `ct2-transformers-converter --model Helsinki-NLP/opus-mt-en-zh --output_dir out --quantization int8 --copy_files source.spm target.spm vocab.json`, lo que produce un unico `model.bin` cuantizado a int8 junto con los ficheros de vocabulario y tokenizador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica explicitamente que no se han usado pesos de NLLB y que el artefacto es una conversion de los pesos originales, no un modelo nuevo. La model card incluye hashes SHA256 de todos los ficheros (`model.bin`, `source.spm`, `target.spm`, `shared_vocabulary.json`, `vocab.json`, `config.json`) para verificar la integridad de la conversion.

## Capacidades

- Traduccion automatica de texto de ingles a chino mandarin en escritura simplificada (prefijo `>>cmn_Hans<<`).
- Traduccion frase a frase con tokenizacion SentencePiece independiente para origen y destino.
- Inferencia en CPU: la validacion del autor reporta 43,3 ms de media por frase (p95 de 62,4 ms) con 4 hilos, beam 1 y frases terminadas en `</s>`.
- Ejemplo verificado en la model card: `Good morning, how are you today?` → `早上好,你今天好吗?`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio, al tratarse de un modelo de traduccion puro.
- No se documentan capacidades multilingues adicionales fuera del par ingles-chino.

## Casos de uso

- Traduccion de documentacion tecnica en ingles a chino simplificado en pipelines de integracion continua: el modelo puede invocarse desde CTranslate2 en un contenedor ligero (0,1 GB de repo) para traducir ficheros Markdown o cadenas de interfaz en cada build sin depender de servicios externos.
- Localizacion de sitios web y aplicaciones: con 43,3 ms de media por frase en CPU, es viable traducir cadenas de interfaz en lote durante el proceso de despliegue, manteniendo el coste de infraestructura bajo.
- Atencion al cliente en tiempo real en entornos CPU: la latencia p95 de 62,4 ms por frase permite integraciones interactivas en entornos sin GPU, siempre que el volumen de peticiones concurrentes sea moderado.
- Traduccion de correos y mensajes en herramientas internas: al ser un modelo compacto y con licencia Apache-2.0, puede embeberse en aplicaciones de escritorio o servidores pequenos para traducir comunicaciones de ingles a chino sin enviar datos a terceros.
- Procesamiento por lotes de corpus en investigacion: el formato CTranslate2 y la cuantizacion int8 facilitan ejecutar traducciones masivas en maquinas sin acelerador grafico, con un consumo de memoria reducido.
- Generacion de subtitulos y transcripciones traducidas: combinado con un sistema de reconocimiento de voz en ingles, el modelo puede traducir segmentos cortos a chino con latencia compatible con flujos casi en tiempo real en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la validacion de latencia sobre 5 frases curadas en ingles → chino, en CPU con 4 hilos y beam 1: media de 43,3 ms por frase y p95 de 62,4 ms. No se proporcionan puntuaciones BLEU, chrF ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo CPU documentado; el fichero `model.bin` ocupa 79.567.635 bytes (aproximadamente 76 MB), por lo que el modelo cabe holgadamente en memoria RAM de cualquier maquina moderna.
- GPU recomendadas: no se especifican; CTranslate2 puede ejecutarse en GPU, pero el autor solo documenta validacion en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MB de VRAM libres, aunque no se aportan datos de rendimiento en GPU.
- Opciones de despliegue: CTranslate2 (formato nativo del artefacto); no se documentan conversiones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: 43,3 ms de media por frase y 62,4 ms en el percentil 95 con 4 hilos de CPU y beam 1; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `sankity/opus-mt-en-zh-ct2-int8` | no disponible | no disponible | CTranslate2 int8 | Apache-2.0 (discrepancia con CC BY 4.0) | Conversion del checkpoint OPUS-MT; 43,3 ms/frase en CPU |
| `Helsinki-NLP/opus-mt-en-zh` | no disponible | no disponible | Transformers (safetensors/PyTorch) | Apache-2.0 segun model card; CC BY 4.0 segun OPUS-MT | Checkpoint original sin cuantizar; requiere Transformers |
| OPUS-MT `opus-2020-07-17` (paquete original) | no disponible | no disponible | Marian/OPUS-MT | CC BY 4.0 segun proyecto OPUS-MT | Distribucion original del proyecto de la Universidad de Helsinki |

No se dispone de datos de benchmarks para establecer comparaciones de calidad entre estas variantes.

## Limitaciones y advertencias

- Es un artefacto convertido, no un modelo nuevo: la calidad de traduccion es la del checkpoint `Helsinki-NLP/opus-mt-en-zh` original, sin mejoras adicionales.
- La cuantizacion int8 puede introducir una ligera degradacion de calidad frente a los pesos en punto flotante; el autor no reporta mediciones de BLEU o chrF que lo cuantifiquen.
- La model card registra una discrepancia de licencia entre Apache-2.0 (declarada por Helsinki-NLP) y CC BY 4.0 (descrita por el proyecto OPUS-MT); conviene verificar la licencia aplicable antes de un uso comercial.
- Se recomienda atribucion a OPUS-MT (Universidad de Helsinki) donde corresponda.
- El modelo solo cubre el par ingles → chino mandarin simplificado; no se documentan otros pares ni variantes de chino.
- No se especifica la longitud maxima de contexto soportada, lo que limita la planificacion de traducciones de documentos largos sin segmentacion previa.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en dominios especializados (juridico, medico, tecnico).
- El repositorio tiene 32 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es minima.
- La validacion se limita a 5 frases curadas; no constituye una evaluacion exhaustiva de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sankity/opus-mt-en-zh-ct2-int8
- Checkpoint original: https://huggingface.co/Helsinki-NLP/opus-mt-en-zh
- Paquete OPUS-MT original: https://object.pouta.csc.fi/Tatoeba-MT-models/eng-zho/opus-2020-07-17.zip
- Herramienta de conversion: CTranslate2 4.9.4 (`ct2-transformers-converter`)
