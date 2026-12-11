# strangelab/docling-tableformer-fast-offline

## Resumen

Docling Fast TableFormer for offline PDF tables es un paquete de artefactos de inferencia publicado por el usuario strangelab que reúne los cinco ficheros de modelo que Docling carga en su modo Fast de extracción de tablas, pensado para su uso en sistemas sin conexión. No es un modelo entrenado desde cero, sino una selección curada de pesos upstream: el modelo de layout Heron de docling-project y el modelo TableFormer V1 Fast, ambos redistribuidos byte a byte sin modificaciones. Su valor está en reducir el peso de la descarga inicial de 530,00 MB a 317,12 MB, un 40,2 % menos, manteniendo la salida idéntica al modelo stock instalado.

El paquete resuelve un problema operativo concreto: desplegar la conversión de PDF a Markdown o JSON con Docling en entornos air-gapped, contenedores mínimos o pipelines con presupuesto de almacenamiento ajustado, sin arrastrar el conjunto completo de modelos que Docling descarga por defecto. Está limitado al modo Fast con texto embebido en el PDF y sin OCR, es decir, documentos digitales nativos y no escaneos.

La relevancia es acotada pero práctica: no aporta capacidades nuevas de reconocimiento, sino que empaqueta y verifica la ruta de inferencia exacta para un caso de uso muy extendido en extracción documental. El repositorio ocupa 0,3 GB y se distribuye bajo licencias CDLA Permissive 2.0 y Apache 2.0, heredadas de los componentes originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: modelo de layout (docling-layout-heron) y reconocedor de estructura de tablas TableFormer V1 Fast |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa paginas de PDF completas, sin ventana de tokens declarada) |
| Tipos de cuantizacion | no disponible (se distribuyen los pesos upstream en safetensors sin recuantizar) |
| Idiomas soportados | no disponible |
| Licencia | CDLA Permissive 2.0 y Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del bundle | 317,12 MB (5 ficheros) frente a 530,00 MB del cache stock |
| Libreria de inferencia | docling (probado con docling 2.154.0) |
| Pipeline en Hugging Face | image-to-text |
| Modos soportados | table-mode fast, sin OCR, PDF con texto embebido |

## Arquitectura y entrenamiento

El paquete no define arquitectura propia: agrupa dos modelos de la familia Docling. El primero es docling-layout-heron, un detector de layout de pagina que localiza regiones documentales, entre ellas las tablas. El segundo es TableFormer V1 Fast, un reconocedor de estructura tabular que, a partir del recorte de una tabla, predice la rejilla de celdas, sus spans y la asignacion de contenido. TableFormer es un transformer especifico de estructura de tablas, no un modelo generativo de lenguaje, y su variante Fast prioriza latencia sobre precision frente al modo Accurate.

No se ha publicado informacion sobre volumen de datos de entrenamiento, composicion del dataset ni procesos de alineacion como RLHF o DPO en la informacion disponible. El autor declara que los cinco ficheros conservan los bytes originales de los repositorios upstream, por lo que no hay reentrenamiento, destilacion ni ajuste fino en este paquete. La unica aportacion tecnica es la seleccion del subconjunto de artefactos que carga el modo Fast y la verificacion de equivalencia: se ejecutaron 34 paginas completas de tres informes anuales y cuatro paginas de stress de presupuestos de EE. UU. en Docling 2.154.0, comparando la salida con el modelo Fast instalado.

## Capacidades

- Deteccion de layout de pagina en PDF digitales, incluyendo localizacion de regiones de tabla.
- Reconocimiento de estructura de tablas: filas, columnas, celdas fusionadas y asignacion de contenido a celdas.
- Conversion de PDF a Markdown y a JSON mediante la CLI de Docling.
- Ejecucion completamente offline una vez descargados los artefactos, apta para entornos air-gapped.
- Procesamiento de PDF con capa de texto embebida, sin necesidad de OCR.
- No soporta tool calling ni function calling: no es un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni etiquetas think.
- No procesa vision general, audio ni imagenes fuera del dominio documental.
- Capacidades multilingues: no documentadas; el reconocimiento es estructural y depende del texto embebido en el PDF.

## Casos de uso

- Conversion de informes anuales a Markdown en pipelines internos: el bundle cubre el modo Fast con texto embebido, de modo que un proceso batch puede transformar PDF corporativos en Markdown estructurado sin salida a Internet y con 317,12 MB de artefactos en la imagen de contenedor.
- Despliegue en entornos air-gapped: descarga previa de los cinco ficheros y ejecucion con `--artifacts-path` permite operar en redes aisladas, algo habitual en banca, defensa o administracion publica.
- Reduccion de tamano de imagen Docker: sustituir el cache stock de 530,00 MB por el bundle de 317,12 MB rebaja el peso de la capa de modelos un 40,2 %, lo que acelera el arranque en frio y el escalado horizontal.
- Extraccion de tablas de presupuestos y documentos financieros: el autor valido el paquete sobre paginas de presupuestos de EE. UU. y estados financieros, un dominio donde la estructura tabular es densa y las celdas fusionadas son frecuentes.
- Indexacion documental para RAG: generar JSON con la estructura de tablas preservada antes de trocear y embeder, de modo que las respuestas del sistema de recuperacion mantengan la relacion fila-columna.
- Procesamiento en el borde o en estaciones de trabajo sin GPU: el modo Fast esta pensado para latencia contenida y no requiere acelerador, lo que permite ejecutarlo en portatiles o servidores de CPU para lotes pequenos.
- Conformidad y auditoria documental: al conservar los bytes upstream y las licencias originales, el paquete simplifica la trazabilidad de componentes en revisiones de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una verificacion de consistencia sobre 34 paginas completas (tres informes anuales y cuatro paginas de stress de presupuestos de EE. UU.) ejecutadas en Docling 2.154.0, sin cifras de precision, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; el bundle no declara requisitos de GPU y el modo Fast esta disenado para ejecucion en CPU.
- GPU recomendadas: no disponible. Al no requerir acelerador, cualquier GPU compatible con PyTorch serviria, pero no hay datos publicados.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 317,12 MB de artefactos, aunque no hay confirmacion oficial.
- Almacenamiento: 317,12 MB para los cinco ficheros de modelo, mas el espacio de la instalacion de Docling y sus dependencias.
- Opciones de despliegue: CLI de Docling con `--artifacts-path`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de artefactos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/docling-tableformer-fast-offline | Bundle offline de layout y TableFormer Fast | 317,12 MB | no disponible | CDLA Permissive 2.0 y Apache 2.0 | Hugging Face |
| docling-project/docling-models (TableFormer V1 Fast) | Modelo upstream de estructura de tablas | Incluido en el cache stock de 530,00 MB | no disponible | CDLA Permissive 2.0 | Hugging Face |
| docling-project/docling-layout-heron | Modelo upstream de layout | Incluido en el cache stock de 530,00 MB | no disponible | Apache 2.0 | Hugging Face |
| Modo Accurate de Docling | Ruta de mayor precision con OCR | Superior al cache Fast | no disponible | Segun componentes | Docling |

La comparativa se limita al ecosistema Docling porque no se dispone de datos de modelos alternativos de reconocimiento de estructura tabular en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre el modo Fast con texto embebido: no sirve para PDF escaneados ni para el modo Accurate, que requiere el conjunto completo de modelos y OCR.
- No es un modelo de lenguaje: no genera texto libre, no razona y no admite tool calling ni agentes.
- Riesgo de error estructural en tablas complejas: celdas fusionadas, tablas sin bordes o layouts irregulares pueden producir rejillas incorrectas, y el modo Fast prioriza velocidad sobre precision.
- Sesgos: no documentados; al depender del texto embebido, hereda los sesgos y errores del documento original.
- Idiomas: no se declaran idiomas soportados; el rendimiento en alfabetos no latinos o en documentos multilingues no esta verificado.
- Licencias: CDLA Permissive 2.0 y Apache 2.0 permiten uso comercial, pero conviene revisar las condiciones de cada componente upstream y conservar los ficheros de licencia incluidos.
- Mantenimiento: el paquete esta vinculado a Docling 2.154.0; cambios en los artefactos que carga el modo Fast en versiones posteriores pueden invalidar la seleccion de ficheros.
- Repositorio de terceros: publicado por un usuario independiente, no por docling-project, con 57 descargas y sin likes en el momento de la consulta.
- Verificacion limitada: la equivalencia se comprobo sobre 34 paginas, una muestra reducida que no garantiza paridad en todos los dominios documentales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/strangelab/docling-tableformer-fast-offline
- Documentacion de Docling sobre prefetch y uso offline: https://docling-project.github.io/docling/usage/advanced_options/#model-prefetching-and-offline-usage
- Modelo de layout Heron (Apache 2.0): https://huggingface.co/docling-project/docling-layout-heron/tree/8f39ad3c0b4c58e9c2d2c84a38465abf757272d8
- TableFormer V1 Fast (CDLA Permissive 2.0): https://huggingface.co/docling-project/docling-models/tree/fc0f2d45e2218ea24bce5045f58a389aed16dc23/model_artifacts/tableformer/fast
