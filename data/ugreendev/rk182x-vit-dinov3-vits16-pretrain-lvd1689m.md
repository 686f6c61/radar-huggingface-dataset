# UGREENDEV/RK182X-VIT-dinov3-vits16-pretrain-lvd1689m

## Resumen

UGREENDEV/RK182X-VIT-dinov3-vits16-pretrain-lvd1689m es una conversion cuantizada del modelo de vision facebook/dinov3-vits16-pretrain-lvd1689m (ViT-S/16 de DINOv3) al formato RKNN, orientada a la extraccion de caracteristicas de imagen en los aceleradores NPU Rockchip RK1820 y RK1828. El repositorio lo mantiene UGREENDEV y publica una unica configuracion optimizada para inferencia en hardware integrado.

El modelo original es un Vision Transformer de tipo small, con parches de 16x16 y preentrenado con el metodo DINOv3, que produce representaciones visuales densas o globales utilizables como entrada de tareas descendentes (clasificacion, recuperacion, segmentacion, deteccion). Esta variante no incluye cabecera de clasificacion: entrega directamente el embedding o mapa de caracteristicas.

Su relevancia practica es que permite llevar un backbone DINOv3 a dispositivos con NPU Rockchip de gama baja, con cuantizacion w4a16 y resolucion fija de 224x224, reduciendo el coste de memoria y computo frente a ejecutar el modelo original en CPU o GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/16) tipo DINOv3, convertida a RKNN |
| Parametros totales | no disponible (la denominacion vits16 corresponde al backbone ViT-Small con patch 16 del modelo origen) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de imagen de 224x224 |
| Tipos de cuantizacion | w4a16 (pesos a 4 bits, activaciones a 16 bits), configuracion "rescale" con 8 nucleos NPU |
| Idiomas soportados | no disponible (modelo de vision, sin salida de texto) |
| Licencia | dinov3-license (categoria "other") |
| Formato de pesos | RKNN (runtime RKNN v1.1.0), no safetensors ni GGUF |
| Modelo base | facebook/dinov3-vits16-pretrain-lvd1689m |
| Relacion con el modelo base | cuantizado / convertido |
| Chips soportados | Rockchip RK1820 y RK1828 (etiqueta RK182X) |
| Resolucion de entrada | 224x224 |
| Nucleos NPU | 8 |
| Version de runtime RKNN | v1.1.0 |
| Tamano del repositorio | 0.0 GB (el repo no expone peso binario en la ficha; el artefacto esta en el directorio de configuracion) |
| Fecha de creacion | 2026-11-20 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Vision Transformer de la familia DINOv3: divide la imagen de 224x224 en parches de 16x16, los proyecta a tokens y aplica un bloque de auto-atencion multicapa con normalizacion y MLP. DINOv3 es una familia de modelos auto-supervisados de Meta, entrenados para producir representaciones visuales transferibles a multiples tareas sin ajuste fino extensivo.

En este repositorio, el backbone se ha convertido al formato RKNN y cuantizado con esquema w4a16, mapeado sobre 8 nucleos de NPU de los chips RK1820/RK1828. No se documentan detalles adicionales sobre datos de entrenamiento, numero de tokens vistos ni proceso de destilacion o ajuste posterior: el entrenamiento es el del modelo original de Meta, no el de este artefacto, que es una conversion. No se menciona el uso de RLHF/DPO (no aplica a un modelo de vision) ni tecnicas especificas de aceleracion como decodificacion especulativa.

## Capacidades

- Extraccion de caracteristicas visuales a partir de imagenes RGB de 224x224 en formato tensorial.
- Generacion de embeddings globales y de representaciones por token o por parche, utiles para clasificacion, recuperacion, segmentacion y matching visual.
- Soporte de tareas descendentes mediante cabeceras entrenadas aparte (el repositorio no incluye cabecera de clasificacion).
- Ejecucion en NPU Rockchip RK1820 y RK1828 con el runtime RKNN v1.1.0.
- No incluye generacion de texto, razonamiento simbolico, tool calling, capacidades de agente ni procesado de audio.
- No tiene soporte multilingue porque no opera sobre texto.

## Casos de uso

- Clasificacion de imagenes en dispositivos embebidos: se extrae el embedding con el RKNN y se alimenta una cabecera ligera (SVM, MLP o regresion logistica) entrenada fuera del dispositivo; el modelo es adecuado porque la salida de caracteristicas es directamente util y el coste en 224x224 con w4a16 cabe en NPU de bajo consumo.
- Recuperacion visual por similitud: indexar los embeddings globales de un catalogo de imagenes y hacer busqueda por vecino mas cercano para recomendacion o busqueda inversa en aplicaciones de camara local.
- Segmentacion o deteccion con cabeceras ligeras: usar los mapas de caracteristicas por parche como backbone congelado de modelos tipo linear probing o mask decoder en camaras IP o dispositivos de vigilancia.
- Inspeccion industrial en linea de produccion: clasificacion de defectos superficiales con el modelo ejecutandose en placa Rockchip integrada en la propia fabrica, evitando enviar imagenes a la nube.
- Preprocesado de imagenes en pipelines de robots o drones: generar representaciones compactas para tareas de navegacion visual, localizacion o deteccion de obstaculos con latencia baja y sin GPU.
- Clustering y deduplicacion de imagenes en sistemas de gestion documental o archivo fotografico: agrupar imagenes por similitud usando los embeddings extraidos en un servidor equipado con NPU Rockchip.
- Filtrado de contenido en camaras de consumo: comparar embeddings de fotogramas contra una base de referencia para detectar escenas o personas con un modelo preentrenado y ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision tras la cuantizacion (por ejemplo, degradacion de accuracy frente al modelo original de Meta) ni valores de latencia o throughput.

## Requisitos de hardware

- NPU: Rockchip RK1820 o RK1828, obligatoriamente; el modelo es un artefacto RKNN y no ejecuta en GPU o CPU estandar sin reconversion al modelo original.
- Runtime: RKNN Runtime v1.1.0 con driver correspondiente; comprobar la version en dispositivo con `rknn-smi -v`.
- VRAM/host dedicada: no disponible; la memoria necesaria depende del runtime y del chip concreto, y el repo indica cambios en el directorio de configuracion sin exponer cifras.
- GPU consumer: no aplica; para ejecutar el backbone original en GPU habria que usar `facebook/dinov3-vits16-pretrain-lvd1689m` en PyTorch, no esta conversion.
- Despliegue: toolkit de Rockchip para carga del RKNN y ejecucion sobre 8 nucleos NPU; no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-VIT-dinov3-vits16-pretrain-lvd1689m (este) | ViT-S/16 DINOv3 cuantizado w4a16 | 224x224 | RKNN v1.1.0 | dinov3-license | Hugging Face, chip RK1820/RK1828 |
| facebook/dinov3-vits16-pretrain-lvd1689m | ViT-S/16 DINOv3 original | 224x224 | PyTorch / safetensors | dinov3-license | Hugging Face, GPU/CPU |
| Backbones ViT-S/16 tipo CLIP o DINOv2 | ViT-S/16 preentrenado auto-supervisado o contrastivo | 224x224 | PyTorch, ONNX, TFLite | variable (MIT, Apache, propia) | Multiple |

El modelo original de Meta es el punto de referencia natural; este artefacto no aporta cambios de arquitectura, solo la conversion al formato RKNN y la cuantizacion w4a16 para NPU Rockchip. No se dispone de datos comparativos de precision o latencia en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es DINOv3 License, no Apache ni MIT; antes de uso comercial hay que revisar `LICENSE` y `NOTICE` del repositorio, que incluyen restricciones y obligaciones de atribucion sobre los pesos derivados.
- El repositorio contiene derivados convertidos, no los pesos originales; el autor aclara que siguen sujetos a las restricciones del modelo fuente.
- No se documenta la perdida de precision introducida por la cuantizacion w4a16; hay que medirla sobre el conjunto de tareas objetivo antes de produccion.
- La resolucion de entrada esta fijada a 224x224; imagenes de otra relacion de aspecto o tamano requieren redimensionado y pueden degradar la calidad de las caracteristicas.
- No incluye cabecera de clasificacion: cualquier tarea supervisada exige entrenar y desplegar una cabeza adicional.
- Solo es compatible con RK1820 y RK1828 y con runtime RKNN v1.1.0; mezclar versiones de runtime, driver y ficheros de configuracion puede provocar fallos o resultados incorrectos.
- Los enlaces y checksums del repositorio deben verificarse con `sha256sum -c SHA256SUMS` antes de desplegar.
- Como cualquier modelo de vision auto-supervisado, puede heredar sesgos del conjunto de entrenamiento original (distribucion de dominios, personas, escenas), sobre los que la model card no da informacion.
- El repositorio no expone tamano ni contenido exacto de los binarios en la ficha (0.0 GB); la descarga real depende de la revision y del directorio de configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VIT-dinov3-vits16-pretrain-lvd1689m
- Modelo base: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Documentacion de la configuracion (ingles): dinov3-vits16-pretrain-lvd1689m-224x224-w4a16-8-rescale/README.md (dentro del repositorio)
- Documentacion de la configuracion (chino): dinov3-vits16-pretrain-lvd1689m-224x224-w4a16-8-rescale/README_CN.md (dentro del repositorio)
- Licencia: LICENSE (dentro del repositorio)
- Atribucion y avisos: NOTICE (dentro del repositorio)
- Checksums: dinov3-vits16-pretrain-lvd1689m-224x224-w4a16-8-rescale/SHA256SUMS (dentro del repositorio)
