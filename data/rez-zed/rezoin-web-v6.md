# rez-zed/rezoin-web-v6

## Resumen

Rezoin web v6 es un modelo de vision por computador publicado por Reza Ramji (rez-zed) para la identificacion de tipos de monedas romanas antiguas a partir de fotografias. El modelo recibe una cara de moneda de 512 x 512 pixeles y devuelve las probabilidades de multiples cabeceras de salida que se mapean a 127.691 tipos de catalogo (RIC y RPC) mediante los ficheros auxiliares del repositorio.

Se trata de una red de arquitectura Vision Transformer (ViT-B/14), heredera del modelo "roman-coin-vit v6" y del que deriva una version destilada mas pequena (ViT-B/14, "b12") incluida junto a la pagina web. El paquete se distribuye en formato ONNX con pesos en float16, pensado para ejecutarse integramente en el navegador, lo que permite su uso sin conexion a servidores externos.

Su relevancia practica reside en que ataca un problema de clasificacion numismatica de gran granularidad (mas de 120.000 clases) en un entorno de despliegue muy ligero y orientado a cliente web. La licencia es restrictiva: solo admite investigacion, sin publicacion ni monetizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/14) segun la model card; no se detallan cabeceras ni capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | float16 en los pesos ONNX; no se indican otros |
| Idiomas soportados | no disponible |
| Licencia | research-use-only (etiqueta "other" en Hugging Face) |
| Formato de pesos | ONNX (v6.onnx y b12.onnx) con ficheros auxiliares JSON, NPZ, BIN y PKL.GZ |

## Arquitectura y entrenamiento

La model card indica que el modelo es un Vision Transformer ViT-B/14, heredado de "roman-coin-vit v6", y que la variante `b12.onnx` es una destilacion mas pequena (viT-B/14 destilada a partir de roman-coin-vit v7) pensada para la pagina web. La entrada es una cara de moneda de 512 x 512 sobre fondo plano; la propia pagina web se encarga de centrar la cara antes de pasarla al modelo.

El modelo devuelve las probabilidades de todas las cabeceras de salida, cuya ubicacion se describe en `heads.json`. Los ficheros auxiliares (`types.npz`, `cat.pkl.gz`, `rows.bin`) contienen los 127.691 tipos de catalogo como se puntuan en la busqueda, el texto del catalogo por tipo, las etiquetas y los enlaces a fotos de referencia, y el registro del catalogo de cada tipo. No se proporciona informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF/DPO u otra tecnica de refinado.

## Capacidades

- Clasificacion de monedas romanas: acepta una cara de moneda centrada sobre fondo plano a 512 x 512 y produce probabilidades sobre multiples cabeceras.
- Sugerencia de tipos de catalogo: los resultados se interpretan como tipos de los catalogos RIC y RPC mediante `types.npz` y `heads.json`.
- Ejecucion en navegador: el paquete ONNX esta disenado para ejecutarse en el cliente, sin servidor externo.
- Compatibilidad con la version destilada `b12.onnx`, mas ligera, para el mismo caso de uso.
- No se documentan en la informacion disponible capacidades de generacion de texto, tool calling, agentes, multi-step reasoning ni multilingue.

## Casos de uso

- Identificacion asistida de monedas en un sitio web: la pagina de rezaramji.com/rezoin-web usa el modelo ONNX directamente en el navegador del usuario para sugerir tipos RIC/RPC a partir de una fotografia subida.
- Herramienta de investigacion numismatica: un investigador puede procesar lotes de fotografias de monedas y obtener los tipos candidatos como punto de partida para su revision manual contra el catalogo.
- Catalogacion en museos o colecciones: el modelo puede proponer tipos de catalogo para piezas fotografiadas, con la condicion de que cada atribucion se verifique contra el catalogo (la propia licencia lo exige).
- Proyectos de aprendizaje o demostracion tecnicas: al ejecutarse en el navegador con ONNX, sirve como ejemplo reproducible de clasificacion de imagenes de alta granularidad en cliente.
- Aplicaciones de comercio o subastas que quieran pre-clasificar monedas antiguas, siempre que el uso cumpla la licencia research-use-only (conviene revisar antes cualquier explotacion comercial).
- Tareas de preetiquetado en datasets numismaticos: el modelo propone tipos candidatos que luego se validan manualmente, acelerando la anotacion de colecciones fotograficas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0.5 GB y el modelo principal `v6.onnx` se almacena en float16; la variante `b12.onnx` es una destilacion mas ligera, por lo que el uso de memoria en inferencia sera menor que el del modelo v6.
- GPU recomendadas: no especificadas. El diseno esta pensado para ejecutarse en el navegador, lo que sugiere que no requiere GPU dedicada en cliente.
- Cabe en GPU de consumo: el modelo esta pensado para inferencia en cliente web; no hay datos de requisitos de GPU dedicada en la informacion disponible.
- Opciones de despliegue: ONNX (clientes web/moviles y runtimes ONNX como onnxruntime); no se indican opciones de despliegue en servidor como vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de identificacion numismatica publicados en la busqueda proporcionada. No disponible.

## Limitaciones y advertencias

- Licencia restrictiva: uso exclusivo para investigacion; la model card prohibe expresamente publicar o monetizar el software, sus datos y el modelo.
- Las coincidencias son sugerencias del modelo, no identificaciones: la propia model card exige verificar cada atribucion contra el catalogo.
- Se distribuye "como esta", sin garantia de ningun tipo.
- La entrada debe ser una cara de moneda centrada sobre fondo plano a 512 x 512; la model card indica que la pagina web realiza ese centrado antes de inferir.
- Riesgo de alucinacion/clasificacion erronea: al elegir entre 127.691 tipos de catalogo, la granularidad alta incrementa la probabilidad de atribuciones incorrectas; se recomienda revision humana.
- No se dispone de informacion sobre sesgos, cobertura por epoca o ceca, ni sobre rendimiento fuera de la distribucion de fotografias del catalogo.
- No hay informacion sobre idiomas soportados ni sobre metadatos de contexto; no es un modelo de texto.

## Enlaces

- https://huggingface.co/rez-zed/rezoin-web-v6
- https://rezaramji.com/rezoin-web/ (pagina web que usa el modelo)
- Cita: Ramji, Reza (ORCID 0009-0007-1469-0670). 2026. Rezoin: identification of ancient coin types from photographs. Unpublished software, Princeton University.
- Contacto para correcciones: Rezoin@rezaramji.com
