# tysirai/ABINet-STR

## Resumen

ABINet-STR es un modelo especializado en reconocimiento de texto en escena (scene text recognition, STR), publicado por el usuario tysirai en Hugging Face. Su tarea es convertir en texto la palabra o cadena de texto que aparece recortada en una imagen, un paso clave dentro de cualquier pipeline OCR moderno. El modelo se distribuye bajo la etiqueta de pipeline `image-to-text` y la librería `tysirai`, con pesos en formato safetensors y un total de 37.049.405 parámetros.

El modelo resuelve el problema de reconocer texto en condiciones dificiles: rotaciones, perspectiva, curvas, estilos artisticos y baja resolucion, escenarios habituales en fotos de calle, carteles o documentos escaneados. Por su tamano (37 millones de parametros) y su huella de repositorio (0,1 GB), es adecuado para despliegue en entornos con recursos limitados o para integrarse como modulo de reconocimiento dentro de sistemas OCR de mayor alcance.

Su relevancia actual radica en que ofrece resultados competitivos en los benchmarks estandar de STR (IIIT5K, SVT, IC03, IC13, CUTE80, entre otros) con una licencia permisiva Apache-2.0 y un peso muy reducido. La arquitectura y los detalles de entrenamiento no estan completamente documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere ABINet, pero la model card no lo detalla) |
| Parametros totales | 37.049.405 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. El nombre "ABINet" remite a la linea de trabajo de reconocimiento de texto en escena con correccion bidireccional (paper arXiv:2103.06495, citado en las etiquetas del repositorio), pero la model card no describe capas, mecanismos de atencion ni detalles del backbone visual. Tampoco se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO (poco habitual en tareas de STR).

En cuanto a los datos, las etiquetas del repositorio listan los siguientes datasets: COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO. No se indica el volumen de imagenes ni el reparto entre entrenamiento y validacion. El campo `training_data` de la model card aparece como `unknown`, por lo que la procedencia y las condiciones de uso de los datos de entrenamiento no estan confirmadas.

## Capacidades

- Reconocimiento de texto en imagenes (scene text recognition) sobre recortes de palabras o lineas cortas.
- Conversion de imagen a texto con una unica salida textual.
- Manejo de texto con rotaciones, perspectiva y deformaciones, segun se desprende de los benchmarks publicados.
- Rendimiento destacado en texto curvado, artistico y multiorientado (Unión14M-L).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento, agentes ni multi-step reasoning.
- No soporta vision general ni entendimiento de imagen completa: solo reconocimiento de texto.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede reconocer lineas de texto recortadas de facturas o formularios como paso final tras la deteccion de regiones, reduciendo el coste frente a soluciones comerciales.
- Lectura de carteles y senalizacion en imagenes de calle: adecuado para proyectos de accesibilidad o mapeo urbano por su rendimiento en SVT, IC03 y TextZoom.
- Reconocimiento de texto en matricula o identificadores cortos: la baja huella (37M de parametros) permite incrustarlo en dispositivos con recursos limitados.
- Preprocesado para sistemas RAG sobre imagenes: extraer texto de recortes de capturas o fotos para indexarlo despues en un buscador.
- Automatizacion de archivo documental: clasificacion y transcripcion de formularios historicos o documentos con texto deformado, aprovechando su tolerancia a curvatura y ruido.
- Integracion en pipelines de OCR industriales: sustituir motores propietarios en la etapa de reconocimiento manteniendo la licencia Apache-2.0 y los pesos en safetensors.
- Procesamiento batch de cupones, tickets o etiquetas: el modelo puede consumir recortes en lotes para alto rendimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (run `39309c225d43f468`, no verificados de forma independiente):

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 98,07 | 99,47 |
| SVT | 97,37 | 99,30 |
| IC03 | 97,30 | 98,66 |
| IC13 | 97,72 | 98,98 |
| IC15 | 88,49 | 95,90 |
| SVTP | 93,80 | 97,74 |
| CUTE80 | 97,22 | 99,28 |
| SVHN | 85,88 | 86,58 |
| COCO-Text-V2 | 78,78 | 89,98 |
| TextZoom | 94,14 | 97,18 |
| Unión14M-L (curva) | 88,21 | 96,73 |
| Unión14M-L (multiorientado) | 76,33 | 91,90 |
| Unión14M-L (artistico) | 77,22 | No disponible |

No se han publicado en la informacion disponible comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 37M de parametros en fp32 el modelo ronda los 150 MB de pesos, mas el buffer de activaciones, por lo que es desplegable en GPUs muy modestas.
- GPU recomendadas: no disponibles; cualquier GPU con al menos 1 GB de VRAM deberia ser suficiente.
- Cabe en GPU de consumo: previsiblemente si, aunque la informacion no lo confirma explicitamente.
- Opciones de despliegue: no se documentan; los pesos en safetensors permiten cargarlos con librerias de inferencia estandar, y la licencia Apache-2.0 y el tamano hacen viable tambien despliegue en CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se proporciona informacion suficiente para construir una tabla comparativa con alternativas de la misma categoria (mismo tamano o mismo tipo de tarea). Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Los benchmarks declarados no han sido verificados de forma independiente.
- La exactitud cae de forma notable en texto muy degradado: COCO-Text-V2 (78,78), Unión14M-L multiorientado (76,33) y artistico (77,22) estan muy por debajo de los resultados en datasets mas limpios.
- El modelo solo reconoce texto recortado; no realiza deteccion de regiones ni entendimiento de la escena completa.
- Riesgo de alucinacion textual: como todo modelo generativo aplicado a OCR, puede producir caracteres plausibles en lugar de los reales en imagenes ambiguas.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue mas alla de lo que sugieran los datasets de entrenamiento (mayoritariamente en ingles y chino, segun los nombres de los corpus).
- Uso comercial: la licencia Apache-2.0 es permisiva, pero la procedencia de los datos de entrenamiento figura como `unknown` y conviene revisarla antes de un despliegue en produccion.
- No apto para tareas fuera del reconocimiento de texto en imagen.

## Enlaces

- [Hugging Face: tysirai/ABINet-STR](https://huggingface.co/tysirai/ABINet-STR)
- [Paper arXiv:2103.06495](https://arxiv.org/abs/2103.06495)
- [Dataset de resultados: tysirai/STR-Leaderboard-results](https://huggingface.co/datasets/tysirai/STR-Leaderboard-results)
