# opencompose/render1

## Resumen

Render1 es un modelo de difusion latente de texto a imagen desarrollado por opencompose, pensado como experimento de entrenamiento desde cero a pequena escala. Se compone de una UNet de 114 millones de parametros que genera imagenes de 256x256 pixeles, combinada con el VAE `sd-vae-ft-mse` y el codificador de texto CLIP ViT-L/14, ambos congelados. La UNet se entreno desde cero durante 75 minutos en una Tesla T4, lo que se tradujo en 2333 pasos sobre 50.000 imagenes del dataset `jackyhate/text-to-image-2M`.

El modelo no busca competir con los grandes generadores de imagen, sino demostrar que es posible obtener un pipeline funcional de difusion latente con recursos minimos y en tiempo record. Su relevancia actual es didactica y de investigacion: sirve como base reproducible para estudiar el entrenamiento de difusion, para experimentar con ajuste fino y para comparar el efecto del tamano del modelo y del presupuesto de computo en la calidad final.

La licencia MIT y el formato de pesos en safetensors y ONNX facilitan su inspeccion, redistribucion e integracion en entornos de prototipado. Las imagenes resultantes son suaves y los rostros, manos, texto y prompts complejos suelen fallar, tal como advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion latente (texto a imagen) con VAE y codificador de texto congelados |
| Parametros totales | 114.015.844 (UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitado por el codificador CLIP ViT-L/14, hasta 77 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors float16/float32 y ONNX) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Resolucion de salida | 256x256 |
| VAE | `sd-vae-ft-mse` (congelado) |
| Codificador de texto | CLIP ViT-L/14 (congelado) |
| Dataset de entrenamiento | `jackyhate/text-to-image-2M` (50.000 imagenes usadas) |
| Pasos de entrenamiento | 2333 pasos, 75 minutos en Tesla T4 |

## Arquitectura y entrenamiento

Render1 sigue el esquema clasico de difusion latente: un VAE preentrenado comprime las imagenes a un espacio latente de menor dimension, un codificador de texto CLIP convierte el prompt en embeddings y una UNet aprende a eliminar ruido condicionada por esos embeddings. La innovacion aqui no esta en la arquitectura, sino en el regimen de entrenamiento: solo la UNet se entrena desde cero, mientras que VAE y CLIP permanecen congelados, lo que reduce drasticamente el coste computacional.

El entrenamiento consistio en 2333 pasos sobre 50.000 imagenes del dataset `jackyhate/text-to-image-2M`, completado en 75 minutos en una unica Tesla T4. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni se detalla la composicion exacta del subconjunto de datos empleado. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de imagenes de 256x256 a partir de prompts de texto en ingles.
- Pipeline compatible con `diffusers` mediante `DiffusionPipeline`.
- Pesos disponibles en safetensors y ONNX, lo que permite inferencia en distintos runtimes.
- Control de la generacion mediante `num_inference_steps` y `guidance_scale` (el ejemplo de la model card usa 30 pasos y escala 5.0).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues ni modos especiales como thinking, vision o audio.
- No incluye safety checker.

## Casos de uso

- Prototipado rapido de pipelines de difusion: sirve para validar infraestructura de inferencia con `diffusers` antes de migrar a modelos mayores, gracias a su reducido tamano (1,8 GB de repo).
- Docencia e investigacion sobre entrenamiento de difusion: permite reproducir un ciclo completo de entrenamiento desde cero en hardware modesto y estudiar el efecto del numero de pasos y del tamano del dataset.
- Generacion de bocetos e ideas visuales de baja fidelidad: util para explorar composiciones y paletas en fases tempranas de diseno, aceptando la suavidad de las salidas.
- Pruebas de integracion en entornos con GPU limitada: al caber en GPUs de consumo y ejecutarse en una T4, es adecuado para CI de pipelines de imagen o para demos en portatiles con GPU.
- Benchmark de referencia para modelos pequenos: como linea base de 114M parametros y 256x256, permite medir mejoras de modelos posteriores con el mismo presupuesto de computo.
- Experimentos de ajuste fino: su licencia MIT y su formato safetensors facilitan el fine-tuning sobre dominios concretos (estilos, paletas, objetos) sin restricciones de uso comercial.
- Exportacion a ONNX para despliegue en CPU o en edge: los pesos ONNX incluidos permiten ejecutar el modelo fuera de entornos CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo (UNet de 114M mas VAE y CLIP ViT-L/14) ocupa un repo de 1,8 GB; en float16 la UNet ronda los 0,23 GB y el codificador de texto CLIP ViT-L/14 es el componente mas pesado (aprox. 0,5 GB en float16). En la practica, cabe holgadamente en GPUs con 4-6 GB de VRAM.
- GPU recomendadas: Tesla T4 (fue el hardware de entrenamiento), RTX 3060, RTX 4060, RTX 4090, A100 y H100; cualquier GPU con al menos 4 GB de VRAM deberia ser suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 4 GB o mas.
- Opciones de despliegue: `diffusers` (referencia oficial), ONNX Runtime para los pesos ONNX, y potencialmente otros runtimes compatibles con safetensors. No se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo duro 75 minutos en una T4, lo que sugiere una inferencia rapida, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros (UNet) | Resolucion | Contexto de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Render1 | 114M | 256x256 | CLIP ViT-L/14 (77 tokens) | MIT | Hugging Face, ONNX |
| Stable Diffusion 1.5 | aprox. 860M | 512x512 | CLIP ViT-L/14 (77 tokens) | CreativeML OpenRAIL-M | Hugging Face, amplio ecosistema |
| Stable Diffusion 2.1 | aprox. 865M | 512x512 | OpenCLIP ViT-H/14 (77 tokens) | CreativeML OpenRAIL++-M | Hugging Face |
| Kandinsky 2.1 | no disponible | 512x512 | no disponible | Apache 2.0 | Hugging Face |

Render1 es entre 7 y 8 veces mas pequeno que las UNet de Stable Diffusion 1.5 y 2.1, y genera a la mitad de resolucion. Su ventaja es la licencia MIT sin restricciones de uso comercial y su ligereza; su desventaja es una calidad de imagen claramente inferior, segun las propias limitaciones declaradas por el autor.

## Limitaciones y advertencias

- Modelo experimental: las imagenes son suaves y de baja fidelidad; rostros, manos, texto y prompts complejos fallan con frecuencia.
- No incluye safety checker, por lo que puede generar contenido inapropiado sin filtro; el despliegue en produccion requiere moderacion externa.
- Entrenado solo con 50.000 imagenes y 2333 pasos, lo que limita la diversidad y la calidad frente a modelos entrenados con miles de millones de pares imagen-texto.
- Resolucion fija de 256x256; no se documenta soporte de otras resoluciones.
- Idiomas soportados no documentados; los ejemplos y el codificador CLIP sugieren un rendimiento optimo en ingles.
- Riesgo de alucinacion visual: al ser un modelo de difusion, puede generar elementos incoherentes o inexistentes respecto al prompt.
- No se documentan sesgos especificos, pero al derivar del dataset `text-to-image-2M` hereda los sesgos de dicha coleccion.
- Longitud de prompt limitada por el codificador CLIP (77 tokens), lo que restringe prompts largos y detallados.
- Sin garantias de rendimiento ni benchmarks publicados; no recomendado para casos de uso comerciales que exijan calidad de imagen alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencompose/render1
- Dataset de entrenamiento: https://huggingface.co/datasets/jackyhate/text-to-image-2M
- VAE utilizado: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Libreria diffusers: https://github.com/huggingface/diffusers
