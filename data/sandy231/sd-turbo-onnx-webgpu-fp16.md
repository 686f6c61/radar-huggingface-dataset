# Sandy231/sd-turbo-onnx-webgpu-fp16

## Resumen

SD-Turbo ONNX fp16 para WebGPU es una conversión del modelo de difusión texto-a-imagen stabilityai/sd-turbo a formato ONNX, optimizada para ejecutarse en el navegador mediante ONNX Runtime Web con el proveedor de ejecución WebGPU. Lo publica el usuario Sandy231 (autor de la conversión, no afiliado a Stability AI) y está pensado para inferencia local en el dispositivo, sin peticiones de red durante la generación de imágenes. El proyecto que lo utiliza es Sovereign Browser, que lo emplea para generar imágenes localmente en el navegador.

El modelo base, SD-Turbo, es un modelo de difusión latente derivado de Stable Diffusion 2.1, destilado para generar imágenes de 512 × 512 píxeles en uno o pocos pasos de inferencia. Esta conversión concreta emplea pesos en fp16 con entradas y salidas en float32, e incluye tres grafos ONNX separados: codificador de texto, UNet y decodificador VAE. El tamaño total del repositorio es de 2,5 GB.

La relevancia de esta ficha radica en que permite ejecutar generación de imágenes texto-a-imagen íntegramente en el navegador del usuario, sin backend ni GPU en la nube, lo que abre la puerta a aplicaciones web con privacidad por diseño y sin costes de infraestructura de inferencia. La licencia aplicable es la Stability AI Community License, con restricciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + codificador de texto CLIP + decodificador VAE), exportada a ONNX |
| Parametros totales | No disponible (el tamaño de los grafos se detalla por componente: text_encoder 681.265.617 bytes, unet 1.733.823.332 bytes, vae_decoder 99.138.996 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 77 tokens de prompt (longitud fija de entrada del codificador de texto) |
| Tipos de cuantizacion | fp16 en pesos, entradas y salidas en float32 |
| Idiomas soportados | No disponible (el prompt se procesa con el tokenizador CLIP del modelo base) |
| Licencia | Stability AI Community License (stabilityai-community-license), más Acceptable Use Policy de Stability AI |
| Formato de pesos | ONNX (tres grafos: text_encoder, unet, vae_decoder) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo de difusión latente clásico: un codificador de texto CLIP que transforma el prompt en embeddings de 77 × 1024, una UNet que actúa como red de predicción de ruido sobre latentes de 4 × 64 × 64 y un decodificador VAE que convierte los latentes en imágenes de 3 × 512 × 512 con rango −1 a 1. El scheduler es EulerDiscrete con betas scaled_linear y espaciado de timesteps "trailing"; la model card recomienda un único paso de inferencia. SD-Turbo es un modelo destilado (adversarial diffusion distillation) del modelo base Stable Diffusion 2.1, lo que explica que pueda generar imágenes aceptables en un solo paso.

La conversión se realizó con Python 3.12.13, torch 2.8.0, diffusers 0.35.2, transformers 4.57.1, onnx 1.19.1 y onnxruntime 1.23.2, con todas las dependencias fijadas por versión y SHA-256. La exportación usó el exportador TorchScript (`torch.onnx.export` con `dynamo=False`), opset 17, atención eager y constant folding activado. El paso a fp16 se hizo con `float16.convert_float_to_float16` de ONNX Runtime, con `keep_io_types=True` y la lista de bloqueo de operadores por defecto; los nodos constantes se movieron a inicializadores y se restauró el orden topológico. La precisión se validó comparando contra el modelo PyTorch original en float32 sobre CPU, con errores L2 relativos de 9,0e-4 (codificador de texto), 3,2e-5 (UNet) y 4,1e-5 (decodificador VAE). No se documenta el proceso de entrenamiento del modelo base en la información disponible.

## Capacidades

- Generación de imágenes texto-a-imagen a 512 × 512 píxeles a partir de un prompt de hasta 77 tokens.
- Generación en uno o pocos pasos de inferencia (la model card recomienda un paso; también reporta tiempos para cuatro pasos).
- Ejecución local en el navegador mediante ONNX Runtime Web con WebGPU, sin peticiones de red durante la generación.
- Inferencia en el dispositivo, lo que permite privacidad por diseño (los prompts no salen del cliente).
- No incluye tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No incluye capacidades de visión, audio ni modo de razonamiento.
- No incorpora el safety checker del modelo original; la model card indica que las aplicaciones deben añadir sus propias comprobaciones de seguridad.

## Casos de uso

- Generación de imágenes en aplicaciones web sin backend: el modelo se ejecuta en el navegador del usuario vía WebGPU, de modo que no hace falta desplegar GPUs en la nube ni gestionar colas de inferencia; el coste marginal por imagen es cero para el operador.
- Herramientas creativas con privacidad por diseño: al no haber peticiones de red durante la generación, los prompts y las imágenes no abandonan el dispositivo, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Maquetación y prototipado rápido de ilustraciones: con un solo paso de inferencia (unos 3,0 s en un Apple M4), sirve para generar bocetos y variaciones visuales en herramientas de diseño.
- Aplicaciones educativas y demos de IA generativa: permite mostrar el funcionamiento de un modelo de difusión en el propio navegador sin infraestructura, útil en talleres y cursos.
- Generación de imágenes offline en aplicaciones de escritorio basadas en Electron: la model card reporta pruebas con Electron 38 y ONNX Runtime Web 1.31.1, por lo que encaja en clientes de escritorio que empaquetan el runtime.
- Filtros y contenido visual generado en el cliente para juegos o experiencias interactivas: la latencia de un paso permite integrar la generación en flujos de interfaz de usuario sin bloquear la experiencia.
- Investigación sobre inferencia en el navegador: sirve como referencia para medir el rendimiento de WebGPU y comparar precisiones fp16 frente a float32 en un pipeline de difusión completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible. La model card sí aporta métricas de precisión de la conversión y de velocidad:

| Medida | Resultado |
|---|---|
| Error L2 relativo, codificador de texto | 9,0e-4 |
| Error L2 relativo, UNet | 3,2e-5 |
| Error L2 relativo, decodificador VAE | 4,1e-5 |
| Un paso de inferencia (Apple M4, Electron 38, ONNX Runtime Web 1.31.1, WebGPU, 512 × 512) | Aproximadamente 3,0 s |
| Cuatro pasos de inferencia (mismas condiciones) | Aproximadamente 6,4 s |
| Peticiones de red durante la generación | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,5 GB, y los pesos fp16 de los tres grafos suman aproximadamente 2,5 GB, por lo que se necesita memoria de GPU suficiente para cargar los grafos y los tensores intermedios.
- GPU recomendadas: cualquier GPU con soporte de WebGPU en el navegador; la model card solo documenta pruebas en un Apple M4.
- Compatibilidad con GPU de consumo: probable en GPUs de consumo recientes con WebGPU, pero no hay datos publicados de compatibilidad ni de rendimiento fuera del Apple M4.
- Opciones de despliegue: ONNX Runtime Web con el proveedor WebGPU (caso documentado); también puede ejecutarse con ONNX Runtime en CPU para validación, como se hizo en la comparación de precisión.
- Latencia y throughput: aproximadamente 3,0 s por imagen con un paso y 6,4 s con cuatro pasos en un Apple M4; no se documenta throughput para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de prompt | Resolucion | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| SD-Turbo ONNX fp16 WebGPU (esta ficha) | No disponible (repo de 2,5 GB) | 77 tokens | 512 × 512 | Stability AI Community License | Si, via ONNX Runtime Web + WebGPU |
| stabilityai/sd-turbo (original PyTorch) | No disponible en la informacion | 77 tokens | 512 × 512 | Stability AI Community License | No de forma nativa |
| Otros modelos de difusion texto-a-imagen | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada, por lo que no es posible comparar rendimiento de calidad de imagen.

## Limitaciones y advertencias

- Calidad de imagen modesta: la model card indica explícitamente que SD-Turbo genera imágenes de 512 × 512 de calidad limitada.
- Riesgo de contenido incorrecto, sesgado o inseguro: el modelo puede producir salidas inapropiadas y la aplicación debe incorporar sus propias comprobaciones de seguridad.
- Safety checker no incluido: a diferencia del modelo original, esta conversión no incorpora el filtro de seguridad, por lo que no hay protección integrada frente a prompts dañinos.
- Licencia restrictiva: se distribuye bajo la Stability AI Community License; el uso comercial está sujeto a las condiciones de dicha licencia, y el uso debe cumplir la Acceptable Use Policy de Stability AI.
- Restricción sobre las salidas: según la sección 4(b) de la licencia, las salidas no pueden usarse para crear o mejorar ningún modelo fundacional de IA generativa.
- Atribución obligatoria: el archivo NOTICE.txt recoge la atribución requerida y la descripción de los cambios realizados.
- No afiliación: la conversión no está afiliada ni respaldada por Stability AI.
- Longitud de prompt limitada a 77 tokens, lo que restringe la complejidad de las instrucciones.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del tokenizador CLIP del modelo base.
- Rendimiento medido solo en un Apple M4; no hay datos de latencia ni de estabilidad en otras GPUs o navegadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sandy231/sd-turbo-onnx-webgpu-fp16
- Modelo base: https://huggingface.co/stabilityai/sd-turbo (revisión b261bac6fd2cf515557d5d0707481eafa0485ec2)
- ONNX Runtime Web: https://onnxruntime.ai/
- Política de uso aceptable de Stability AI: https://stability.ai/use-policy
