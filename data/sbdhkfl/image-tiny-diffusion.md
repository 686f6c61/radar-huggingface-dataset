# sbdhkfl/image-tiny-diffusion

## Resumen

Image Tiny Diffusion es un modelo de difusion de generacion de imagenes entrenado desde cero, alojado en Hugging Face por el usuario sbdhkfl y presentado como parte del proyecto Laptop AI Suite. Se trata de una red UNet de tamano reducido (el autor indica "2.1M-ish" en la model card, mientras que los metadatos del Hub reportan 702.499 parametros de pesos completos) que genera muestras de 32x32 pixeles mediante un proceso de difusion DDPM/DDIM.

El modelo se ha entrenado con solo 2.048 imagenes de entrenamiento del conjunto CIFAR-10 a 32x32, durante 3 epocas y 192 pasos, con un coste total de entrenamiento de 529,7 segundos. Su propuesta principal es demostrar que es viable entrenar e inferir un modelo de difusion completo en CPU, sin GPU CUDA, en un portatil Intel i7-1260P con 16 GB de RAM.

Su relevancia es fundamentalmente educativa y de investigacion reproducible: sirve como ejemplo minimo, documentado y de codigo abierto (licencia MIT) para entender el ciclo completo de un pipeline de difusion con la libreria diffusers, no como generador de imagenes de calidad fotografica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (DDPMPipeline, diffusers) |
| Parametros totales | 702.499 (reportados en metadatos del Hub); el autor indica "2.1M-ish" |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos safetensors; el modelo es lo bastante pequeno para ejecutarse en CPU sin cuantizacion) |
| Idiomas soportados | No disponible (modelo de text-to-image; no se documenta condicionamiento por texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de difusion latente/diferencial clasica: una UNet de prediccion de ruido del tipo DDPM, integrada en el pipeline `DDPMPipeline` de diffusers. Los tags de la model card mencionan tanto DDPM como DDIM, y el ejemplo de uso invoca `num_inference_steps=30`, lo que corresponde a muestreo acelerado DDIM. No se despécifican detalles de capas, canales o atencion del bloque UNet mas alla de la referencia del autor a "tiny UNet" de aproximadamente 2,1 millones de parametros.

El entrenamiento es intencionadamente minimo: 2.048 imagenes de entrenamiento de `uoft-cs/cifar10` a 32x32, 3 epocas, batch size 32, 192 pasos totales, loss final de 0,1074 y 529,7 segundos de tiempo de entrenamiento en CPU. No se documenta uso de RLHF, DPO ni ajuste de alineacion. El codigo de entrenamiento, generadores de datos y evaluacion se publican en el repositorio GitHub del proyecto (Laptop AI Suite), lo que permite reproducir el experimento.

## Capacidades

- Generacion de imagenes de 32x32 pixeles mediante difusion (muestreo DDIM con pasos configurables, por ejemplo 30).
- Ejecucion completa en CPU sin GPU CUDA.
- Entrenamiento reproducible desde cero con dataset y metricas documentadas.
- Integracion directa con la libreria diffusers (`DDPMPipeline.from_pretrained`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documenta condicionamiento por texto de forma explicita: la model card lo etiqueta como `text-to-image` y `diffusion`, pero el ejemplo de uso no pasa prompt de texto, lo que sugiere generacion incondicional en la practica.

## Casos de uso

- Aprendizaje de difusion en CPU: usar el modelo y su codigo de entrenamiento como referencia didactica para entender el bucle de difusion (forward/reverse process), el entrenamiento de una UNet y el muestreo DDIM en un portatil sin GPU.
- Reproducibilidad de experimentos: el repositorio incluye datos, metricas y muestras de evaluacion, lo que permite replicar el entrenamiento (192 pasos, 529,7 s) y comparar resultados en entornos academicos o de formacion.
- Pruebas unitarias de pipelines diffusers: el modelo es lo bastante pequeno (702.499 parametros) para usarlo como fixture en tests de integracion de codigo que use `DDPMPipeline` sin requerir GPU ni descargas grandes.
- Prototipado rapido de interfaces de generacion: integrar el pipeline en demos educativas de text-to-image o de difusion en CPU para mostrar el flujo completo de inferencia con `num_inference_steps`.
- Investigacion de bajo coste: servir como linea base (baseline) minima de difusion a 32x32 para comparar con otros modelos desde cero en CIFAR-10 y estudiar el impacto de mas datos, epocas o capacidad de red.
- Docencia en modelos generativos: ilustrar visualmente las limitaciones de un modelo de difusion entrenado con solo 2.048 imagenes y 192 pasos frente a modelos de gran escala, con ejemplos generados reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de entrenamiento: `final_loss: 0.1074`, `steps: 192`, `epochs: 3`, `batch_size: 32`, `train_seconds: 529.7`. No hay FID, IS ni comparaciones cuantitativas con otros generadores.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para ejecutarse en CPU. Con 702.499 parametros en safetensors (el tamaño del repo se reporta como 0.0 GB redondeado) la huella en memoria es minima.
- GPU recomendadas: ninguna necesaria. El autor lo entreno en un Intel i7-1260P con 16 GB de RAM sin CUDA.
- Compatibilidad con GPU de consumo: irrelevante por tamaño; puede ejecutarse en CPU y, si se desea, en cualquier GPU.
- Opciones de despliegue: `diffusers` (`DDPMPipeline.from_pretrained`) es la via documentada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a pipelines de difusion de este tipo).
- Latencia y throughput estimados: no disponible. El unico dato temporal es el entrenamiento completo en 529,7 segundos en CPU; no se reporta tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Entrenamiento | Licencia | Uso principal |
|---|---|---|---|---|---|
| sbdhkfl/image-tiny-diffusion | 702.499 (metadatos Hub); "2.1M-ish" segun autor | 32x32 | 2.048 imagenes CIFAR-10, 192 pasos | MIT | Educativo, CPU |
| Modelos de difusion desde cero en CIFAR-10 (referencias academicas DDPM) | Orden de decenas de millones | 32x32 | CIFAR-10 completo (50.000 imagenes), cientos de miles de pasos | Variable | Investigacion |
| Stable Diffusion (SD 1.5 / SDXL) | Cientos de millones a miles de millones | 512x512 o superior | Miles de millones de imagenes | Variable | Generacion fotorrealista |

Las alternativas de referencia no estan documentadas en la informacion proporcionada; la comparativa se limita a senalar que este modelo es ordenes de magnitud menor que los generadores de difusion convencionales y esta orientado a ejecucion en CPU y reproducibilidad didactica.

## Limitaciones y advertencias

- Salida de muy baja resolucion (32x32): no es un generador fotorrealista, tal como advierte el propio autor.
- Entrenamiento extremadamente corto: 2.048 imagenes, 3 epocas y 192 pasos; las muestras tendran calidad propia de un prototipo.
- Inconsistencia en el numero de parametros: los metadatos del Hub reportan 702.499 y la model card menciona "2.1M-ish"; conviene verificar la arquitectura real antes de citar cifras.
- Etiquetado como `text-to-image`, pero el ejemplo de uso no muestra condicionamiento por prompt; no asumir generacion guiada por texto sin verificar el pipeline.
- Sin datos de sesgos, alucinacion ni evaluacion de calidad; al entrenar con CIFAR-10 hereda los sesgos de ese dataset (clases de 32x32 de baja resolucion).
- Licencia MIT: permite uso comercial y derivados, pero no hay garantia de calidad ni soporte.
- Sin descargas ni likes en el Hub en el momento de la consulta: proyecto nuevo, posiblemente sin validacion de terceros.
- El tamaño del repo aparece como 0.0 GB en el Hub, lo que puede indicar que los archivos de pesos no estan subidos o que el redondeo oculta su tamano real; verificar antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/sbdhkfl/image-tiny-diffusion
- Repositorio GitHub (Laptop AI Suite): https://github.com/sbdhkfl/laptop-ai-suite
- Dataset utilizado: uoft-cs/cifar10
