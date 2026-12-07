# SylvJalb/piecespot-flexglue-onnx

## Resumen

PieceSpot · FlexGlue ONNX es un paquete de dos exportaciones ONNX cuantizadas derivadas de FlexGlue v0.1, un modelo de emparejamiento de imagenes (image matching) desarrollado en el laboratorio CVG. Lo publica el usuario SylvJalb como componente de inferencia para PieceSpot, una aplicacion web que localiza una pieza de puzzle dentro de una imagen de referencia. No se trata de un modelo de lenguaje ni de un modelo generativo: es un pipeline de descriptores visuales y matching pensado para ejecutarse en el navegador mediante ONNX Runtime Web.

El repositorio incluye un descriptor basado en el backbone ConvNeXt-B de DINOv3 (pesos INT4 en las proyecciones lineales) y una red de emparejamiento con convoluciones en INT8; las activaciones se mantienen en FP32. El perfil de ejecucion usa entradas de 224 × 224 y tres capas del modelo de matching. Es relevante por su enfoque de despliegue en cliente: inferencia visual sin backend, con un peso combinado de unos 69 MB y verificacion de integridad mediante SHA-256.

La ficha se elabora a partir de la informacion publica disponible en Hugging Face y en los repositorios enlazados. No hay datos de benchmarks, idiomas ni pipeline declarados, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: descriptor visual con backbone ConvNeXt-B (DINOv3) + red de emparejamiento FlexGlue |
| Parametros totales | no disponible (el descriptor ocupa 58 929 317 bytes y el matcher 10 345 950 bytes en ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 224 × 224) |
| Tipos de cuantizacion | Pesos INT4 en proyecciones lineales, INT8 en convoluciones, activaciones FP32 |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | dinov3-and-mit (componentes DINOv3 bajo licencia DINOv3; cabezas y matcher bajo MIT) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El paquete combina dos redes. El descriptor `flexglue_descriptor_d480fa5eb66bcfc4.onnx` incorpora el backbone ConvNeXt-B de DINOv3, redistribuido bajo la licencia DINOv3, junto con cabezas de descriptor propias de FlexGlue. El matcher `flexglue_matcher_6225d04ab15fdb6b.onnx` implementa la red de correspondencia de FlexGlue. La exportacion usa un perfil de entrada de 224 × 224 y solo tres capas del modelo de matching, lo que reduce el coste computacional para el caso de uso de PieceSpot.

La cuantizacion es mixta: pesos INT4 en las proyecciones lineales y INT8 en las convoluciones, con activaciones en FP32. El codigo de conversion y las comprobaciones estan publicados en el repositorio GitHub de PieceSpot. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO; esos detalles corresponden al modelo original FlexGlue v0.1 y no se recogen en la model card.

## Capacidades

- Extraccion de descriptores visuales densos a partir de imagenes de 224 × 224.
- Emparejamiento de imagenes (image matching) para localizar una pieza de puzzle dentro de una imagen de referencia.
- Inferencia en el navegador mediante ONNX Runtime Web, sin servicio de procesamiento en servidor.
- Ejecucion con pesos cuantizados para reducir el tamano del modelo y el coste de computo en cliente.
- Verificacion de integridad de los artefactos mediante hashes SHA-256 publicados.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Localizacion de piezas de puzzle en una imagen de referencia: el descriptor genera representaciones de la pieza y de la imagen, y el matcher estima la correspondencia; es el caso de uso principal de PieceSpot.
- Aplicaciones web de vision sin backend: al ejecutarse con ONNX Runtime Web, permite procesar imagenes en el propio navegador del usuario sin enviar datos a un servidor.
- Verificacion visual en tiempo real en entornos con recursos limitados: el perfil de 224 × 224 y la cuantizacion mixta reducen la carga frente al modelo completo.
- Prototipado de pipelines de image matching en cliente: sirve como referencia para integrar descriptores DINOv3 y matchers FlexGlue en aplicaciones JavaScript.
- Auditoria de integridad de artefactos: los hashes SHA-256 permiten validar que los ficheros ONNX no han sido alterados antes de desplegarlos.
- Educacion y experimentacion: el codigo de conversion publicado en GitHub facilita reproducir el proceso de cuantizacion y exportacion a ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ejecutarse en navegador mediante ONNX Runtime Web, el consumo depende del backend (WebGPU o WebAssembly) y del dispositivo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el diseno apunta a ejecucion en cliente, pero no se especifican requisitos minimos.
- Opciones de despliegue: ONNX Runtime Web (navegador); otros runtimes ONNX no estan documentados en la model card.
- Latencia y throughput: no disponibles.
- Tamano de los artefactos: descriptor de 58 929 317 bytes y matcher de 10 345 950 bytes; repositorio de 0,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PieceSpot · FlexGlue ONNX | no disponible (69 MB en ONNX) | 224 × 224 | no disponible | dinov3-and-mit | Hugging Face |
| FlexGlue v0.1 (original) | no disponible | no disponible | no disponible | MIT (segun repositorio CVG) | GitHub |
| DINOv3 ConvNeXt-B (backbone) | no disponible | no disponible | no disponible | licencia DINOv3 | GitHub / Meta |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision especializado en image matching; no es un modelo de lenguaje y no admite prompts de texto.
- La model card no documenta sesgos, tasas de error ni dominios de imagenes fuera del caso de puzzle.
- Riesgo de fallo en emparejamientos con imagenes de baja calidad, rotaciones extremas o piezas ambiguas; no cuantificado.
- La licencia es compuesta: el backbone DINOv3 se rige por la licencia DINOv3 y las cabezas y el matcher por MIT; es necesario revisar ambas antes de un uso comercial.
- El perfil reducido a tres capas del matcher puede limitar la precision frente al modelo FlexGlue completo.
- El repositorio no contiene fotos ni ejecuta servicios de procesamiento; la responsabilidad sobre los datos procesados recae en la aplicacion que integra los modelos.
- No hay informacion sobre idiomas ni soporte multilingue porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/SylvJalb/piecespot-flexglue-onnx
- Repositorio GitHub de PieceSpot: https://github.com/SylvJalb/puzzle-cheat
- FlexGlue v0.1: https://github.com/cvg/FlexGlue/tree/99920296d082c9405ebfd612d674efe288e74881
- DINOv3: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Aplicacion PieceSpot: https://piecespot.com
