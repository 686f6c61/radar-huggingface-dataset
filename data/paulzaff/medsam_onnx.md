# PaulZaff/medsam_onnx

## Resumen

MedSAM ViT-B — ONNX es un artefacto de inferencia en formato ONNX que empaqueta el modelo MedSAM (Segment Anything for Medical Imaging) en su variante ViT-B, desarrollado originalmente por bowang-lab. El repositorio `PaulZaff/medsam_onnx` contiene únicamente el par de grafos ONNX exportado offline del checkpoint original `medsam_vit_b.pth` (opset 17), sin incluir el checkpoint `.pth` de origen.

El modelo resuelve la segmentacion de estructuras anatomicas y lesiones en imagenes medicas mediante indicaciones por caja (box-prompt) o puntos, siguiendo el paradigma promptable de SAM adaptado al dominio clinico. Su relevancia radica en que permite desplegar un segmentador medico en entornos de produccion sin depender de PyTorch, usando unicamente el runtime de ONNX (ONNX Runtime, TensorRT, OpenVINO), lo que facilita la integracion en pipelines hospitalarios y sistemas con requisitos estrictos de portabilidad.

El artefacto ocupa 0,4 GB en el repositorio y esta dividido en un encoder de unos 359 MB y un decoder de unos 16,5 MB, ambos con hashes SHA-256 documentados en el `MANIFEST.json` para verificacion y auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B (encoder) + decoder de mascaras tipo SAM |
| Parametros totales | no disponible (checkpoint de origen de 375 049 145 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen fija 1024x1024) |
| Tipos de cuantizacion | no disponible (el repo solo distribuye pesos en precision original exportada a ONNX) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), par encoder/decoder separado |

## Arquitectura y entrenamiento

MedSAM ViT-B emplea la arquitectura de Segment Anything (SAM) con backbone ViT-B. El encoder recibe una imagen de entrada de forma `[1, 3, 1024, 1024]` en float y produce tres salidas: `image_embed`, `high_res_0` y `high_res_1`. El decoder toma esas tres salidas junto con `point_coords [1, N, 2]` en float y `point_labels [1, N]` en int64, y devuelve `mask_logits` e `iou`, es decir, los logits de la mascara segmentada y una prediccion de calidad de la mascara.

El export a ONNX se realizo offline desde el checkpoint `medsam_vit_b.pth` con opset 17. El `MANIFEST.json` del repositorio documenta la procedencia (URL de Zenodo, tamano y SHA-256 del checkpoint original), la receta de reproduccion completa (versiones de paquetes, wrappers de encoder y decoder y parametros de exportacion) y los hashes de los ficheros. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, numero de tokens, composicion de datos ni si hubo tecnicas de ajuste como RLHF o DPO; MedSAM se entrena con pares imagen-mascara de dominio medico, pero esos datos no figuran en la model card.

## Capacidades

- Segmentacion de imagenes medicas asistida por indicaciones: acepta cajas delimitadoras o puntos como prompt para generar la mascara de la region de interes.
- Prediccion de calidad de mascara: el decoder devuelve un valor `iou` junto con los logits, util para filtrar segmentaciones de baja confianza.
- Segmentacion multi-punto: el decoder admite N puntos con etiquetas (`point_labels`), permitiendo prompts positivos y negativos.
- Ejecucion portable sin PyTorch: al estar en ONNX, puede ejecutarse en ONNX Runtime, TensorRT, OpenVINO o cualquier runtime compatible con ONNX.
- Separacion encoder/decoder: permite cachear el embedding de imagen y reutilizarlo para multiples prompts sobre la misma imagen.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues; es exclusivamente un modelo de vision para segmentacion.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Segmentacion de lesiones en radiologia: el modelo recibe una imagen de 1024x1024 y una caja delimitadora alrededor de la lesion; el encoder genera el embedding y el decoder produce la mascara, permitiendo medir area y volumen de forma reproducible en flujos de lectura asistida.
- Delimitacion de organos en TC y RM: usando cajas o puntos como prompt, se obtiene la mascara del organo para planificacion quirurgica o radioterapia, con la ventaja de que el par ONNX se despliega en el propio hospital sin dependencias de PyTorch.
- Preprocesado para pipelines de IA clinica: el modelo actua como primer paso de segmentacion para extraer regiones de interes antes de clasificadores o modelos de deteccion, aprovechando la separacion encoder/decoder para reutilizar embeddings.
- Anotacion asistida de datasets medicos: investigadores pueden generar mascaras iniciales a partir de cajas dibujadas por el anotador y revisar el `iou` predicho para priorizar las mascaras dudosas, acelerando la creacion de conjuntos etiquetados.
- Despliegue en dispositivos con runtime ONNX: al no requerir PyTorch, el modelo puede integrarse en aplicaciones de escritorio, contenedores ligeros o entornos con TensorRT u OpenVINO, reduciendo el tamano de la imagen de despliegue.
- Verificacion de integridad en entornos regulados: el `MANIFEST.json` con SHA-256 de cada fichero y la receta de reproduccion permiten auditar que el artefacto desplegado coincide con el checkpoint de origen, requisito habitual en validacion de software medico.
- Segmentacion interactiva en herramientas de visualizacion: el decoder admite N puntos con etiquetas, por lo que una interfaz puede enviar prompts positivos y negativos sucesivos sobre el mismo embedding de imagen hasta refinar la mascara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el encoder procesa una imagen de 1024x1024 con un backbone ViT-B; el par ONNX ocupa unos 375 MB en disco, por lo que se estima un consumo de VRAM en el orden de 1 a 2 GB en precision original, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo, cabe en GPUs consumer de gama media y alta (por ejemplo, RTX 3060 en adelante) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libres, aunque no hay datos oficiales de consumo.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), TensorRT, OpenVINO y cualquier runtime compatible con ONNX opset 17. No se distribuyen pesos en GGUF ni safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedSAM ViT-B — ONNX (este repo) | no disponible (checkpoint de 375 MB) | imagen 1024x1024 | ONNX opset 17 | Apache-2.0 | Hugging Face (PaulZaff/medsam_onnx) |
| MedSAM ViT-B original (bowang-lab/MedSAM) | no disponible en la informacion | imagen 1024x1024 | PyTorch `.pth` | Apache-2.0 | Zenodo y GitHub de bowang-lab |
| SAM ViT-B (Meta) | no disponible en la informacion | imagen 1024x1024 | PyTorch | Apache-2.0 | Repositorio oficial de Meta |

La diferencia principal frente a MedSAM original es el formato: este repositorio ofrece el par ONNX listo para runtime, mientras que el original requiere PyTorch. Frente a SAM ViT-B de Meta, MedSAM esta ajustado al dominio medico, aunque no se aportan metricas comparativas en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no contiene el checkpoint `.pth` de origen; solo el par ONNX exportado. Para reproducir el export hay que acudir al Zenodo referenciado en el `MANIFEST.json`.
- No se documentan datos de entrenamiento, sesgos ni evaluacion clinica en la model card; no debe asumirse validez diagnostica sin validacion propia.
- Riesgo de alucinacion de mascaras: como todo segmentador promptable, puede producir segmentaciones plausibles pero incorrectas ante prompts ambiguos; el valor `iou` predicho ayuda a filtrar pero no garantiza correccion clinica.
- Entrada fija de 1024x1024: las imagenes deben redimensionarse, lo que puede degradar la segmentacion de estructuras pequenas.
- No es un modelo de lenguaje: no soporta texto, codigo ni capacidades multilingues; las etiquetas de idioma del repo no aplican.
- Licencia Apache-2.0 permite uso comercial, pero el uso en contexto medico puede estar sujeto a regulacion adicional (por ejemplo, marcado CE o validacion clinica) que no cubre la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha; se trata de un artefacto reciente sin validacion comunitaria.
- El `MANIFEST.json` no se lee en runtime; su funcion es de auditoria y verificacion, no de ejecucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PaulZaff/medsam_onnx
- Checkpoint de origen en Zenodo: https://zenodo.org/records/10689643
- Repositorio original de MedSAM (bowang-lab): https://github.com/bowang-lab/MedSAM
- Modelo original en Hugging Face: https://huggingface.co/bowang-lab/MedSAM
