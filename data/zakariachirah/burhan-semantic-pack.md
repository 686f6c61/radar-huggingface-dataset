# zakariachirah/burhan-semantic-pack

## Resumen

BURHAN semantic pack es un paquete de artefactos de inferencia (modelo ONNX cuantizado, vocabulario y vectores precalculados) publicado por el usuario zakariachirah para la aplicacion Android BURHAN. No es un modelo entrenado desde cero: deriva del modelo de embeddings `intfloat/multilingual-e5-small` de Microsoft, convertido a ONNX y cuantizado dinamicamente a int8 con `onnxruntime.quantization.quantize_dynamic`. Su proposito es la busqueda semantica de versetos del Coran en arabe, frances e ingles, ejecutada integramente en el dispositivo del usuario sin enviar datos a servidores.

El paquete incluye el modelo `model-int8.onnx` (384 dimensiones de embedding), el vocabulario SentencePiece extraido del `tokenizer.json` original y tres ficheros de vectores int8 precalculados (uno por idioma: arabe normalizado Tanzil, traduccion francesa de Hamidullah y traduccion inglesa Saheeh International). El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia MIT.

Su relevancia radica en que demuestra un patron de despliegue de IA en movil: cuantizacion int8 de un modelo multilingue pequeno combinada con indices vectoriales precalculados, lo que permite busqueda semantica offline con baja huella de memoria. El autor reporta metricas modestas de recuperacion (46 % de acierto en top-5 sobre 39 parafrasis), por lo que debe entenderse como complemento a la busqueda lexica, no como sustituto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de `intfloat/multilingual-e5-small`) |
| Parametros totales | no disponible (modelo base e5-small, del orden de 118 M; no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (`onnxruntime.quantization.quantize_dynamic`) |
| Idiomas soportados | arabe (ar), frances (fr), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model-int8.onnx`), vocabulario en `vocab.tsv`, vectores en formato binario BVEC v1 |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo nuevo: reutiliza el encoder multilingue `intfloat/multilingual-e5-small` de Microsoft, pensado para generar embeddings de frases de 384 dimensiones. Sobre el ONNX oficial se aplica cuantizacion dinamica a int8, lo que reduce el tamano del fichero y el coste de inferencia en CPU movil a cambio de una ligera perdida de precision numerica. El tokenizador SentencePiece se extrae del `tokenizer.json` del modelo original y se publica como `vocab.tsv`.

Los vectores de versetos se calcularon ejecutando el modelo sobre el texto arabe normalizado de Tanzil y sobre dos traducciones (Hamidullah en frances y Saheeh International en ingles, via QuranEnc). El formato binario BVEC v1 se define con cabecera "BVEC", version, dimension, numero de vectores (uint32 little-endian), seguido de identificadores int32, escalas float32 y valores int8. La reproducibilidad se documenta mediante el script `tools/build_semantic.py` del repositorio de la aplicacion. No se detallan datos de entrenamiento adicionales, fine-tuning ni tecnicas de RLHF, ya que el modelo base es un encoder de embeddings y no un modelo generativo.

## Capacidades

- Generacion de embeddings de frases multilingues (arabe, frances, ingles) con dimension 384.
- Busqueda semantica por similitud vectorial sobre versetos del Coran, incluso sin coincidencia lexica.
- Ejecucion completamente local en dispositivo Android mediante ONNX Runtime, sin envio de datos de usuario.
- Indexacion precalculada en tres idiomas (arabe, frances, ingles) mediante vectores int8.
- Recuperacion top-k de versetos candidatos para una consulta dada.
- No incluye generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales (vision, audio).

## Casos de uso

- Busqueda semantica offline en la app BURHAN: el modelo genera el embedding de la consulta del usuario en el telefono y lo compara con los vectores int8 precalculados para devolver los versetos mas cercanos, sin conexion y sin salida de datos.
- Recuperacion multilingue de versetos: una consulta en frances o ingles puede recuperar versetos indexados en arabe (y viceversa) gracias al encoder multilingue compartido, util para usuarios no araboparlantes.
- Complemento a la busqueda lexica: el pack se usa junto a la busqueda por palabras clave para ampliar resultados en consultas parafraseadas, aprovechando que el propio autor lo presenta como complemento, no sustituto.
- Indexacion local de corpus religiosos en apps moviles: el patron (modelo int8 + vectores BVEC) es replicable para otros corpus pequenos que deban funcionar sin red.
- Prototipado de sistemas RAG ligeros en dispositivo: sirve como capa de recuperacion de bajo coste en pipelines donde el texto se muestra desde fuentes locales y solo se almacenan vectores.
- Evaluacion de cuantizacion int8 en encoders multilingues: el repositorio permite medir el impacto de la cuantizacion dinamica sobre la calidad de recuperacion en un caso real (46 % top-5 sobre 39 parafrasis).

## Benchmarks y rendimiento

El autor reporta una unica metrica de recuperacion en la model card: sobre 39 parafrasis del Coran, el verseto correcto aparece entre los 5 primeros en el 46 % de los casos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la informacion disponible.

| Metrica | Valor | Contexto |
|---|---|---|
| Recall@5 | 46 % | 39 parafrasis del Coran (medicion del autor) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio completo ocupa 0,1 GB; el modelo int8 es del orden de decenas de MB, apto para memoria de telefono movil (no se da cifra exacta en la informacion).
- GPU recomendadas: no aplica; el despliegue objetivo es CPU movil con ONNX Runtime. En escritorio funcionaria en cualquier CPU sin GPU.
- Cabe en GPU consumer: si, aunque su uso previsto es CPU; cualquier GPU consumer podria ejecutarlo, pero no es el escenario disenado.
- Opciones de despliegue: ONNX Runtime (integrado en la app Android), con posibilidad de ejecutarse en Python mediante `onnxruntime` para reproducir los vectores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| BURHAN semantic pack (este) | no disponible (base e5-small) | no disponible | ar, fr, en | MIT | ONNX int8 + BVEC | Incluye vectores precalculados del Coran; Recall@5 46 % en 39 parafrasis |
| intfloat/multilingual-e5-small | ~118 M (segun modelo base, no confirmado aqui) | no disponible | multilingue | MIT | safetensors / ONNX | Modelo base sin cuantizar ni vectores; requiere indexacion propia |
| Otros encoders multilingues (p. ej. LaBSE, paraphrase-multilingual-MiniLM) | no disponible | no disponible | multilingue | variable | safetensors / ONNX | No incluyen indice del Coran ni formato BVEC; comparacion no disponible en detalle |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento de recuperacion modesto: Recall@5 del 46 % sobre 39 parafrasis; el autor advierte explicitamente que no sustituye a la busqueda por palabras.
- No es un modelo generativo: no produce texto, solo embeddings; no sirve para chat, razonamiento ni codigo.
- Cobertura linguistica limitada a arabe, frances e ingles; otras lenguas no estan soportadas.
- Los vectores publicados no contienen texto, pero derivan de traducciones con derechos de sus editores (Hamidullah, Saheeh International); el texto debe mostrarse siempre desde las fuentes originales.
- La cuantizacion int8 puede introducir perdida de precision frente al modelo base en float32; no se documenta la degradacion exacta.
- El autor indica que el pack "no es un aviso religioso"; el uso debe respetar esa advertencia y no presentar resultados como interpretacion autorizada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni mantenimiento demostrado.
- No se especifican datos sobre sesgos, alucinacion (no aplica al ser encoder) ni restricciones adicionales de uso comercial mas alla de la licencia MIT.

## Enlaces

- Hugging Face: https://huggingface.co/zakariachirah/burhan-semantic-pack
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Texto arabe Tanzil (CC BY 3.0): https://tanzil.net
- Traducciones QuranEnc: https://quranenc.com
