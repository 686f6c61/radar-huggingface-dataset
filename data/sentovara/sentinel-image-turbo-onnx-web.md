# Sentovara/Sentinel-Image-Turbo-ONNX-web

## Resumen

Sentinel-Image-Turbo-ONNX-web es la variante para navegador del modelo de generacion de imagenes Sentinel-Image-Turbo, un fine-tune de SD-Turbo desarrollado por Sentovara. El modelo original adapta SD-Turbo para mejorar el conteo de objetos y su colocacion espacial en la imagen generada, y esta version empaqueta el UNet en formato ONNX para ejecutarse en el propio navegador del usuario mediante WebGPU y ONNX Runtime Web, sin necesidad de servidor de inferencia.

El repositorio contiene unicamente el archivo `unet/model.onnx` (1,7 GB), ya que el text encoder y el VAE decoder se reutilizan sin cambios desde el repositorio `schmuell/sd-turbo-ort-web`. El modelo genera imagenes de 512x512 en un solo paso de difusion, lo que lo hace adecuado para inferencia interactiva en cliente.

Su relevancia radica en el despliegue sin backend: al ejecutarse en la GPU del visitante via WebGPU, elimina costes de servidor y permite integrar generacion de imagenes en aplicaciones web estaticas. Esta pensado para usarse dentro de Sentovara Studio. El proyecto esta liderado por Jonathan Harriss y documentado con asistencia de Claude (Anthropic).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (SD-Turbo fine-tuneado), exportado a ONNX; text encoder y VAE decoder de SD-Turbo sin cambios |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (el repo publica un unico `unet/model.onnx` de 1,7 GB) |
| Idiomas soportados | no disponible (prompts en lenguaje natural; el autor no declara lista de idiomas) |
| Licencia | Stability AI Community License (`license: other`, `license_name: stability-ai-community`) |
| Formato de pesos | ONNX (`unet/model.onnx`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de SD-Turbo, un modelo de difusion de tipo latent diffusion con UNet y destilacion para generacion en pocos pasos (aqui, un solo paso para 512x512). La innovacion de Sentovara consiste en ajustar los pesos de atencion del UNet para mejorar el conteo de objetos y su ubicacion espacial en la composicion. Para esta version web, esos pesos fine-tuneados se sustituyeron en el UNet y el resultado se exporto a ONNX.

El autor declara que la conversion se valido comparando con el modelo original: la diferencia media es de 0,0005, frente a 0,0007 de la conversion original, lo que indica una fidelidad numerica equivalente. No se especifican en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de difusion de este tipo). El text encoder y el VAE decoder no se modifican y se toman del repositorio de referencia.

## Capacidades

- Generacion de imagenes text-to-image a 512x512 en un unico paso de difusion.
- Mejora especifica en conteo de objetos y colocacion espacial respecto a SD-Turbo base.
- Ejecucion en el navegador del cliente mediante WebGPU y ONNX Runtime Web.
- Inferencia sin backend: los pesos se descargan y se ejecutan en la GPU del visitante.
- Integracion con el pipeline de `schmuell/sd-turbo-ort-web` (text encoder y VAE decoder reutilizados).
- No dispone de tool calling, function calling ni razonamiento multi-paso: es un modelo puramente generativo de imagenes.
- Capacidades multilingues de prompt: no documentadas por el autor.

## Casos de uso

- Generacion de imagenes en aplicaciones web estaticas: al ejecutarse en WebGPU, permite ofrecer text-to-image sin infraestructura de servidor ni costes por inferencia, cargando el ONNX en el cliente.
- Prototipado rapido de interfaces creativas: un equipo de producto puede integrar generacion de imagenes en una demo o herramienta interna sin desplegar GPUs.
- Generacion con requisitos de privacidad: al procesar el prompt y generar la imagen en el dispositivo del usuario, los datos no salen del navegador, lo que encaja en escenarios con datos sensibles.
- Composicion de escenas con conteo controlado: gracias al fine-tune orientado a contar objetos y colocarlos, es util para generar ilustraciones con un numero concreto de elementos (por ejemplo, "tres sillas alrededor de una mesa").
- Educacion y demostraciones tecnicas: sirve para mostrar en directo como funciona la difusion en un solo paso y el despliegue ONNX/WebGPU sin instalacion.
- Herramientas de diseno asistido en el navegador: generacion de bocetos o variaciones de imagen a 512x512 integradas en un editor web, con latencia dependiente de la GPU del cliente.
- Contenido generativo en entornos con ancho de banda limitado hacia el servidor: al no requerir subir imagenes ni prompts a un backend, reduce la dependencia de la red una vez descargados los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo aportado es la validacion de la conversion ONNX: diferencia media de 0,0005 frente al modelo original, comparable al 0,0007 de la conversion de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo ONNX del UNet ocupa 1,7 GB, por lo que se necesita al menos esa cantidad de memoria de GPU disponible en el navegador, mas la del text encoder y el VAE decoder.
- GPU recomendadas: no disponibles; al ejecutarse via WebGPU, depende de la GPU del cliente. Se requiere un navegador con soporte WebGPU (Chrome/Edge recientes, entre otros).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del UNet (1,7 GB) y la generacion en un solo paso, aunque el autor no publica requisitos minimos.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU; integrado en Sentovara Studio. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI (no aplicables a este formato).
- Latencia y throughput: no disponibles; dependen del hardware del cliente y del navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-Image-Turbo-ONNX-web | no disponible (UNet ONNX de 1,7 GB) | no aplica | Sin benchmarks publicados; diferencia 0,0005 en conversion | Stability AI Community | Hugging Face (repo de 1,7 GB) |
| schmuell/sd-turbo-ort-web | no disponible | no aplica | Conversion de referencia de SD-Turbo para web | Segun SD-Turbo (Stability AI Community) | Hugging Face |
| SD-Turbo (Stability AI) | no disponible en la informacion | no aplica | Modelo base de difusion en un paso | Stability AI Community | Hugging Face |

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo ni de calidad subjetiva para este fine-tune.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar elementos incoherentes, texto ilegible o anatomias incorrectas, especialmente con prompts complejos.
- La mejora en conteo y colocacion es un objetivo declarado del fine-tune, pero no hay metricas publicadas que la cuantifiquen.
- Resolucion fija de 512x512 y generacion en un solo paso: menor control fino que pipelines multi-paso.
- Dependencia de WebGPU: navegadores o dispositivos sin soporte no podran ejecutar el modelo.
- El repositorio solo incluye el UNet; requiere descargar text encoder y VAE decoder desde `schmuell/sd-turbo-ort-web`, lo que anade una dependencia externa.
- Licencia Stability AI Community: impone condiciones de uso comercial (umbral de ingresos y obligaciones de atribucion); revisar `LICENSE.md` y `NOTICE.txt` antes de un despliegue en produccion.
- Sin descargas ni likes en el momento de la consulta: proyecto muy reciente y con poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sentovara/Sentinel-Image-Turbo-ONNX-web
- Modelo base: https://huggingface.co/Sentovara/Sentinel-Image-Turbo
- Repositorio de referencia (text encoder y VAE): https://huggingface.co/schmuell/sd-turbo-ort-web
- Demo / aplicacion: https://studio.sentovara.com
