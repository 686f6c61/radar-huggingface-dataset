# skillsafeai/dreamshaper-8-lcm-onnx-webgpu

## Resumen
DreamShaper 8 LCM ONNX WebGPU es una exportación del modelo de difusión texto-a-imagen Lykon/dreamshaper-8-lcm, empaquetada específicamente para ejecutarse en el navegador mediante onnxruntime-web sobre WebGPU. No se ha reentrenado ni modificado ningún peso: el autor (skillsafeai) solo ha convertido los tres componentes del pipeline (text encoder CLIP, UNet y decoder VAE) a formato ONNX con precisión mixta fp16/fp32, opset 17 y operadores estándar `ai.onnx`. El resultado son tres ficheros independientes, cada uno por debajo de 2 GiB, que caben en un repositorio de 3,2 GB.

El modelo subyacente es un Stable Diffusion 1.5 afinado por Lykon y destilado con Latent Consistency Models (LCM), lo que permite generar imágenes de 512x512 en tan solo 4 pasos de muestreo y sin classifier-free guidance. Esta exportación conserva esa propiedad y la traslada al entorno web: según la model card, en Chrome con WebGPU sobre Apple Silicon se obtiene una imagen en aproximadamente 2,2-3,1 segundos tras construir la sesión.

La relevancia de esta ficha radica en que demuestra un caso práctico de inferencia de difusión completamente local en el navegador, sin backend ni subida de datos a servidores. Incluye además una variante int8 (carpeta `int8/`) que reduce el total de 2,16 GB a 1,03 GB con cambios de detalle menores, pensada para primeras descargas y para dispositivos con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + CLIP ViT-L/14 text encoder + VAE decoder), destilado LCM |
| Parametros totales | no disponible (el repo ocupa 3,2 GB; UNet 1,72 GB, text encoder 246 MB, VAE decoder 198 MB en fp16/fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de prompt (input_ids int64 [1,77]) |
| Tipos de cuantizacion | fp16 (UNet y text encoder), fp32 (VAE decoder); variante int8 simétrica con escala por canal de salida y nodo DequantizeLinear |
| Idiomas soportados | no disponible (el text encoder CLIP tiene cobertura multilingüe limitada; la model card no lo especifica) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | ONNX (opset 17; opset 19 en los grafos int8), ficheros únicos sin datos externos |

## Arquitectura y entrenamiento
La arquitectura es la de Stable Diffusion 1.5: un UNet que opera sobre latentes de 4x64x64, un text encoder CLIP ViT-L/14 que produce `last_hidden_state` de [1,77,768] y un VAE decoder que convierte el latente en una imagen de 512x512 en el rango [-1,1] (el decoder ya divide internamente por 0,18215). El modelo base fue entrenado por Lykon y posteriormente destilado con Latent Consistency Models, técnica que reduce el número de pasos de inferencia necesarios de decenas a cuatro.

Esta exportación no introduce entrenamiento nuevo: solo conversión de formato. El UNet usa fp16 internamente con IO en float32; el text encoder es fp16 y el VAE decoder fp32. El muestreo LCM documentado usa timesteps [999, 759, 499, 259] con `alphas_cumprod` de escala linear entre 0,00085 y 0,012, `sigma_data` 0,5 y `timestep_scaling` 10, sin guidance (guidance 1.0). La validación frente a `StableDiffusionPipeline` + `LCMScheduler` de diffusers con la misma secuencia aleatoria arroja PSNR de 60,7, 51,0 y 54,1 dB, lo que indica una fidelidad numérica alta.

La variante int8 se generó con la herramienta `wq.py` del proyecto skillsafe-app y almacena los pesos en int8 simétrico con una escala por canal de salida, seguida de un nodo `DequantizeLinear` que devuelve el tipo original (fp16 en los grafos fp16, lo que obliga a subir el opset de 17 a 19). Las matemáticas se ejecutan a la precisión original.

## Capacidades
- Generación de imágenes texto-a-imagen a 512x512 píxeles.
- Muestreo rápido LCM en 4 pasos, sin classifier-free guidance, lo que reduce el coste computacional frente a SD 1.5 estándar.
- Inferencia local en navegador mediante onnxruntime-web y WebGPU, sin backend remoto.
- Ejecución con semillas fijas y reproducibilidad del pipeline (validada por PSNR contra diffusers).
- Variante int8 para reducir el tamaño de descarga y el uso de memoria a costa de pequeños cambios de detalle.
- No soporta tool calling, agentes, visión de entrada, audio ni modos de razonamiento; es exclusivamente texto-a-imagen.

## Casos de uso
- Generación de imágenes en aplicaciones web sin backend: el pipeline ONNX se carga en el navegador y se ejecuta sobre WebGPU, de modo que los prompts y las imágenes no salen del dispositivo del usuario, lo que simplifica el cumplimiento de privacidad.
- Herramientas creativas de prototipado rápido: con 4 pasos y ~2-3 s por imagen en Apple Silicon, encaja en interfaces de exploración de ideas donde el usuario ajusta el prompt y ve resultados casi inmediatos.
- Demos educativas de difusión en el navegador: al estar dividido en tres grafos legibles (text encoder, UNet, VAE), sirve para explicar el funcionamiento interno de un pipeline de difusión paso a paso.
- Generación de ilustraciones para contenido editorial o de blog: la licencia Open RAIL-M permite uso comercial con restricciones de uso, y el modelo base está orientado a estética ilustrada y fotorrealista.
- Aplicaciones offline o de campo: una vez descargados los 3,2 GB (o 1,03 GB en int8), el modelo funciona sin conexión en un navegador compatible con WebGPU.
- Pruebas de concepto de asistentes de diseño integrados en el navegador: combinado con otras herramientas web, puede generar variaciones visuales a partir de descripciones textuales dentro de un flujo de trabajo más amplio.
- Evaluación comparativa de exportaciones ONNX: la variante int8 y la fp16 permiten medir en el mismo entorno la relación entre tamaño, velocidad y fidelidad (PSNR 20-31 dB en int8 frente al original).

## Benchmarks y rendimiento
La model card no incluye benchmarks estándar de calidad de imagen (FID, CLIP score), pero sí mediciones de fidelidad numérica y velocidad:

| Metrica | Valor |
|---|---|
| PSNR frente a diffusers (fp32, 4 pasos, guidance 1.0) | 60,7 / 51,0 / 54,1 dB |
| Tiempo por imagen 512x512 (Chrome, WebGPU, Apple Silicon) | ~2,2-3,1 s tras construir la sesión |
| Tiempo por imagen, variante int8 (onnxruntime-web 1.27, Apple GPU) | 2,53 s frente a 2,08 s del original |
| PSNR de int8 frente al original (8 prompts, semillas fijas) | 20-31 dB |
| Tamano total fp16/fp32 | 2,16 GB (UNet 1,72 GB, text encoder 246 MB, VAE 198 MB) |
| Tamano total int8 | 1,03 GB (UNet 861 MB, text encoder 124 MB, VAE 50 MB) |

No se han publicado resultados de benchmarks estándar (FID, CLIP score) en la información disponible.

## Requisitos de hardware
- VRAM/memoria: la variante fp16 requiere cargar en memoria al menos ~2,2 GB de pesos; la int8, ~1,03 GB. A ello hay que sumar los búferes intermedios del UNet y del VAE durante la inferencia.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable; la model card cita Apple Silicon como entorno medido. En el ecosistema de escritorio, GPU integradas modernas y dedicadas de gama media en adelante son el objetivo natural.
- Cabe en GPU de consumo: sí, especialmente la variante int8; el límite práctico es la memoria del navegador y del dispositivo, no la VRAM de una GPU dedicada.
- Opciones de despliegue: onnxruntime-web con WebGPU en el navegador (caso principal); los mismos ficheros ONNX pueden ejecutarse con onnxruntime nativo, y el modelo base puede usarse con diffusers si se prefiere el pipeline original.
- Latencia y throughput: ~2,2-3,1 s por imagen de 512x512 en Chrome/WebGPU sobre Apple Silicon; la variante int8 es ligeramente más lenta (2,53 s frente a 2,08 s) porque la dequantización se ejecuta en cada paso del UNet.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto (tokens de prompt) | Pasos de muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DreamShaper 8 LCM ONNX WebGPU (este) | 3,2 GB repo; 2,16 GB fp16; 1,03 GB int8 | 77 | 4 (LCM, sin guidance) | CreativeML Open RAIL-M | ONNX para navegador |
| Lykon/dreamshaper-8-lcm (base) | no disponible | 77 | 4 (LCM) | CreativeML Open RAIL-M | Diffusers / safetensors |
| Stable Diffusion 1.5 | ~1,0 GB UNet + componentes | 77 | 20-50 típicamente | CreativeML Open RAIL-M | Amplia (safetensors, ONNX, etc.) |
| SDXL (por ejemplo, variantes ONNX web) | ~6,9 GB en fp16 | 77 | 20-30 típicamente | CreativeML Open RAIL-M (según variante) | ONNX y otros formatos |

La comparativa se limita a características estructurales: no hay datos de benchmarks de calidad de imagen en la información disponible para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias
- Licencia CreativeML Open RAIL-M: permite uso comercial pero impone restricciones de uso (prohibición de contenido que explote o dañe a menores, imágenes no consentidas de personas reales, difamación, acoso y usos ilegales). Estas restricciones se aplican también a las salidas del modelo.
- Riesgo de sesgos y de contenido inapropiado heredado del dataset de entrenamiento de Stable Diffusion 1.5; no se documenta ninguna mitigación adicional en esta exportación.
- Posible alucinación visual: el modelo puede generar anatomías incorrectas, texto ilegible o detalles incoherentes, especialmente con prompts ambiguos.
- Ventana de prompt limitada a 77 tokens, lo que restringe la complejidad de las instrucciones textuales.
- Resolución fija de 512x512; no se documenta soporte para otras resoluciones en esta exportación.
- Idiomas no especificados: el text encoder CLIP tiene un soporte multilingüe limitado y la model card no detalla la cobertura.
- La variante int8 introduce diferencias de detalle medibles (PSNR 20-31 dB) y es más lenta por paso, aunque reduce el tamaño de descarga.
- Dependencia de WebGPU: la ejecución en navegador requiere un navegador y una GPU con soporte estable de WebGPU; el rendimiento puede variar mucho entre dispositivos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria adicional más allá de las mediciones del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/skillsafeai/dreamshaper-8-lcm-onnx-webgpu
- Modelo base: https://huggingface.co/Lykon/dreamshaper-8-lcm
- Commit del modelo base citado: `4645d8bc6a8e6b106d21606d63e8460cdad4f1a6`
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- Diffusers (LCMScheduler): https://huggingface.co/docs/diffusers/api/schedulers/lcm
