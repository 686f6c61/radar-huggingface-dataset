# xiang2020/RealHDR-model

## Resumen

RealHDR-model es un conjunto de pesos de inferencia publicado por el usuario xiang2020 para la restauracion de documentos historicos, en particular manuscritos chinos. No es un modelo completo, sino un adaptador LoRA sobre la base FLUX.1-dev mas un proyector de glifos (`glyph_token_projector.pt`) y los pesos de un codificador CCR-CLIP (`ccr_clip/best_model.pth`) que aportan condicionamiento por forma de caracter. El repositorio ocupa 0,4 GB y no redistribuye el modelo base.

El problema que aborda es la restauracion imagen-a-imagen de documentos degradados: el pipeline `image-to-image` de diffusers recibe una imagen de entrada y genera una version restaurada, usando la condicion de glifos para preservar la estructura de los caracteres chinos. Es relevante para proyectos de digitalizacion de archivos historicos, donde los modelos generativos generales tienden a deformar o inventar trazos.

Al ser un adaptador sobre FLUX.1-dev, hereda la arquitectura de difusion de FLUX.1-dev (transformer de flujo con rectified flow) y sus requisitos de computo, aunque la model card no detalla el tamano de los pesos LoRA ni la resolucion de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre FLUX.1-dev (modelo de difusion de flujo) + proyector de glifos + CCR-CLIP |
| Parametros totales | no disponible (el repo pesa 0,4 GB e incluye LoRA, proyector y CCR-CLIP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pt; el base FLUX.1-dev admite cuantizacion, no documentada aqui) |
| Idiomas soportados | no disponible (orientado a manuscritos chinos) |
| Licencia | other (licencia propia; requiere revisar `LICENSES.md` y las licencias de FLUX.1-dev y CCR-CLIP) |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`), PyTorch `.pt` (`glyph_token_projector.pt`) y `.pth` (`ccr_clip/best_model.pth`) |

## Arquitectura y entrenamiento

RealHDR se compone de tres piezas: un LoRA entrenado sobre FLUX.1-dev, un proyector que mapea caracteristicas de glifos de CCR-CLIP al espacio de tokens de imagen de FLUX, y los pesos de CCR-CLIP necesarios para la inferencia. La condicion de glifos se integra mediante una tecnica de integracion de tokens tipo OminiControl, que requiere el codigo de inferencia del repositorio GitHub de RealHDR; el `FluxPipeline` estandar solo carga el LoRA y no aplica esa logica de condicionamiento.

La model card no proporciona datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros de entrenamiento. El fichero `inference_config.json` del repositorio registra resolucion, pasos, guidance scale y ajustes de condicion, pero sus valores no se reproducen en la informacion disponible.

## Capacidades

- Restauracion de imagenes de documentos historicos mediante pipeline image-to-image.
- Condicionamiento por forma de caracter (glifos) para preservar la estructura de manuscritos chinos.
- Integracion de tokens de condicion mediante OminiControl (requiere codigo propio, no el pipeline estandar).
- Generacion de imagenes restauradas a partir de una entrada degradada.
- No se documentan capacidades de texto, codigo, matematicas, vision general, tool calling ni razonamiento multi-paso.

## Casos de uso

- Digitalizacion de archivos historicos: aplicar el pipeline image-to-image sobre escaneos de manuscritos chinos para obtener versiones limpias, usando la condicion de glifos para mantener la forma de los caracteres.
- Preservacion de patrimonio documental: restaurar paginas danadas o con tinta desvanecida antes de su catalogacion, reduciendo el riesgo de que el modelo invente trazos gracias al condicionamiento CCR-CLIP.
- Investigacion en vision por computador: usar el modelo como caso de estudio de condicionamiento por glifos en modelos de difusion, comparando con restauracion sin condicion.
- Pipelines de OCR aguas arriba: mejorar la legibilidad de imagenes antes de pasarlas a un OCR de chino clasico, aunque no hay datos publicados de mejora en tasas de reconocimiento.
- Prototipos de restauracion en lote: integrar el LoRA en scripts de diffusers para procesar colecciones de imagenes con una configuracion fija de `inference_config.json`.
- Evaluacion de adaptadores LoRA sobre FLUX.1-dev: servir de referencia para experimentos de fine-tuning con condicionamiento adicional en tareas de restauracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; al ejecutarse sobre FLUX.1-dev en bfloat16, los requisitos son los del modelo base completo mas el LoRA, el proyector y CCR-CLIP.
- GPU recomendadas: no disponible; depende del despliegue de FLUX.1-dev.
- Cabe en GPU consumer: no disponible; no se documenta.
- Opciones de despliegue: `FluxPipeline` de diffusers con `load_lora_weights`, mas el codigo de inferencia del repositorio GitHub de RealHDR para la condicion de glifos y la integracion OminiControl.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de este modelo para establecer una comparativa cuantitativa. Como referencia de categoria, se puede comparar con el propio FLUX.1-dev (modelo base sobre el que se aplica el LoRA, con licencia propia de Black Forest Labs) y con adaptadores LoRA de restauracion de documentos publicados en Hugging Face, pero no hay informacion suficiente en la fuente para una tabla con parametros, contexto y rendimiento.

## Limitaciones y advertencias

- La licencia es "other" y el propio autor indica que la redistribucion de datos y pesos de terceros esta pendiente de confirmacion final; revisar `LICENSES.md`, la licencia de FLUX.1-dev y la de CCR-CLIP antes de cualquier uso comercial.
- El repositorio no incluye el modelo base FLUX.1-dev; es obligatorio obtenerlo por separado bajo su licencia.
- El pipeline estandar de diffusers no aplica la condicion de glifos ni la integracion OminiControl; sin el codigo de RealHDR el modelo no funciona como se describe.
- No hay informacion sobre sesgos, tasa de alucinacion ni fidelidad de restauracion en documentos reales.
- No se documentan idiomas soportados ni evaluacion fuera de manuscritos chinos.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad ni resultados publicados.
- No se especifican requisitos de hardware ni latencia, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/xiang2020/RealHDR-model
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.1-dev
- Repositorio GitHub de RealHDR: no disponible (la model card lo menciona sin enlace)
- Paper: no disponible
- Demo: no disponible
