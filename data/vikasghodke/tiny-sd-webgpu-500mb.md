# vikasghodke/tiny-sd-webgpu-500mb

## Resumen

Tiny-SD WebGPU 500MB es un pipeline de generacion texto-a-imagen en formato ONNX, empaquetado por Vikas Ghodke a partir de los pesos de `segmind/tiny-sd` y del autoencoder `madebyollin/taesd`, con el objetivo de ejecutarse integramente en el navegador del cliente mediante ONNX Runtime Web sobre WebGPU o WASM. El paquete completo ocupa aproximadamente 465 MB (por debajo de los 500 MB declarados), lo que permite cachearlo en el almacenamiento del navegador (OPFS) y distribuirlo sin servidor de inferencia.

La relevancia de este modelo es de despliegue, no de calidad: no es un modelo nuevo, sino una reempaquetado cuantizado de un modelo de difusion compacto (UNet de 323 M de parametros, espacio latente de 64x64, codificador CLIP ViT-B/32 con contexto de 77 tokens) con capas lineales cuantizadas a 4 bits mediante `MatMulNBits` y pesos convolucionales en FP16. La generacion se realiza en 4 a 8 pasos de denoising, con resolucion nativa de 384x384 o 512x512.

Es relevante ahora porque demuestra un patron viable de IA generativa 100 % cliente, sin coste de servidor y con privacidad por diseno, a costa de una calidad de imagen claramente inferior a la de modelos de difusion de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion compacta (UNet + CLIP ViT-B/32 + autoencoder TAESD) en grafos ONNX |
| Parametros totales | No disponible de forma agregada; el UNet se declara con 323 M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (contexto del codificador CLIP) |
| Tipos de cuantizacion | 4 bits (`MatMulNBits`) en capas lineales + FP16 en pesos convolucionales y decoder |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | ONNX (grafos unicos, sin shards `.data` externos) |
| Tamano del repositorio | 0,6 GB |
| Resolucion nativa | 384x384 (rapida) o 512x512 (HD) |
| Espacio latente | 64x64 |
| Pasos de denoising recomendados | 4 a 8 (6 recomendado) |
| Scheduler recomendado | DPM-Solver++ (2M) con sigmas Karras, o DDIM |
| Guidance scale (CFG) | 7,0 - 1,5 (segun la model card) |
| Runtime | ONNX Runtime Web (WebGPU / WASM) |
| Modelo base | segmind/tiny-sd, madebyollin/taesd |

## Arquitectura y entrenamiento

El bundle reproduce la arquitectura de Stable Diffusion en miniatura: un codificador de texto CLIP ViT-B/32 que convierte la prompt en embeddings, un UNet denoiser de 323 M de parametros que opera sobre latentes de 64x64 y un decoder TAESD (Tiny AutoEncoder) que reconstruye la imagen RGB en 512x512. Cada componente se distribuye como un grafo `.onnx` autocontenido y se carga de forma secuencial (text encoder, UNet, decoder), liberando la sesion entre etapas para no saturar la memoria unificada en equipos como los Mac con Apple Silicon.

La optimizacion aplicada por el autor es de cuantizacion y empaquetado, no de entrenamiento: las capas lineales usan cuantizacion por bloques de 4 bits (`MatMulNBits`) y las convoluciones se comprimen a FP16, lo que reduce el peso total a unos 465 MB. No se proporcionan datos sobre el dataset de entrenamiento original, el numero de tokens vistos, ni si `segmind/tiny-sd` empleo RLHF, DPO o destilacion; esa informacion corresponde a los modelos base y no aparece en la model card. Tampoco se documenta ninguna innovacion de atencion, decodificacion especulativa ni arquitectura hibrila: es un transformer de difusion convolucional clasico.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en ingles, en resolucion 384x384 o 512x512.
- Ejecucion 100 % en el cliente mediante WebGPU o, como alternativa, WASM.
- Carga secuencial de etapas con liberacion de sesion, pensada para dispositivos de memoria unificada.
- Cache en OPFS facilitada por grafos ONNX unicos sin shards externos.
- Prompts negativos para filtrar artefactos (la model card sugiere `blurry, out of focus, low quality, distorted, muddy, soft edges, grainy, ugly`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No soporta vision, audio ni otras modalidades distintas de la generacion de imagen.
- Capacidad multilingue limitada al ingles por el codificador CLIP ViT-B/32.

## Casos de uso

- Generacion de imagenes privada en el navegador: el modelo produce miniaturas o ilustraciones sin enviar la prompt a un servidor, lo que resulta adecuado para aplicaciones que manejan datos sensibles o para entornos con requisitos de privacidad estrictos.
- Herramientas creativas offline en PWAs: al caber en menos de 500 MB y cachearse en OPFS, permite que una aplicacion web instalable genere imagenes sin conexion.
- Prototipado rapido de interfaces de texto-a-imagen: util para validar UX, flujos de prompt y controles de pasos/CFG antes de migrar a un backend con modelos de mayor calidad.
- Educacion y demostraciones de difusion: el tamano reducido y los 4-8 pasos permiten explicar el pipeline de denoising en tiempo real en una charla o taller sin infraestructura.
- Generacion de placeholders y assets de baja fidelidad: para maquetas, fondos o iconos preliminares donde la calidad de 512x512 con un upscaler 2x resulta suficiente.
- Filtrado y moderacion en origen: combinado con un clasificador cliente, puede generar variaciones de una imagen para pruebas de robustez sin coste de servidor.
- Aplicaciones con restricciones de ancho de banda: al no requerir descarga de shards externos, el paquete se distribuye como tres grafos ONNX independientes y se puede cargar por etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, IS ni comparativas con otros modelos de difusion). Los unicos datos de rendimiento declarados son cualitativos: 4 a 8 pasos de denoising con DPM-Solver++ (2M) y Karras, y la recomendacion de aplicar un upscaler 2x ligero para obtener 768x768 o 1024x1024.

## Requisitos de hardware

- VRAM estimada: el bundle completo pesa unos 465 MB; con carga secuencial de sesiones, el pico de memoria por etapa es inferior al tamano total, pero no se publican cifras exactas de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al ejecutarse sobre WebGPU, depende del navegador y del backend grafico del equipo, no de CUDA.
- Compatibilidad con GPU de consumo: si, cualquier equipo con navegador compatible con WebGPU (Chrome/Edge recientes) o, en su defecto, WASM como fallback.
- Opciones de despliegue: ONNX Runtime Web (`onnxruntime-web`) con execution providers `webgpu` y `wasm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles. La model card solo indica que 6 pasos es la configuracion recomendada y que el modelo esta pensado para "fast, private, zero-server image generation".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Resolucion | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|---|
| Tiny-SD WebGPU 500MB (este) | UNet 323 M + CLIP ViT-B/32 + TAESD | 77 tokens | 384x384 / 512x512 | ONNX cuantizado 4 bits + FP16 | CreativeML Open RAIL-M | Si (WebGPU/WASM) |
| segmind/tiny-sd | No disponible en la informacion | 77 tokens | No disponible en la informacion | Pesos originales (no ONNX) | CreativeML Open RAIL-M | No por si solo |
| madebyollin/taesd | Autoencoder compacto (no disponible) | No aplica | Decodifica latentes | Pesos originales | No disponible en la informacion | No por si solo |
| Stable Diffusion 1.5 | ~860 M UNet + CLIP + VAE | 77 tokens | 512x512 | Safetensors / ONNX | CreativeML Open RAIL-M | No en el navegador sin cuantizacion agresiva |

La comparativa se limita a los modelos base citados en la model card, ya que no se proporcionan datos de otros modelos de difusion en el navegador.

## Limitaciones y advertencias

- Calidad de imagen inferior a la de modelos de difusion de mayor tamano: el UNet de 323 M y los 4-8 pasos de denoising limitan el detalle y la fidelidad de la prompt.
- Solo ingles: el codificador CLIP ViT-B/32 y la model card declaran `en`; las prompts en castellano no estan soportadas de forma fiable.
- Riesgo de artefactos y alucinacion visual: la propia model card recomienda un prompt negativo especifico para mitigar bordes borrosos, grano y distorsiones.
- Restricciones de licencia: CreativeML Open RAIL-M impone condiciones de uso (prohibicion de usos daninos y obligacion de propagar la licencia en obras derivadas); conviene revisar el texto completo antes de uso comercial.
- Dependencia del navegador: WebGPU no esta disponible en todos los navegadores ni en todas las GPU; el fallback a WASM reduce notablemente el rendimiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad ni de latencia, por lo que cualquier decision de produccion deberia basarse en pruebas propias.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: es un proyecto reciente y poco validado por la comunidad.
- La model card contiene erratas en la tabla de contenidos (`ile` en lugar de `File`) y en el ejemplo de codigo (comillas y parentesis mal formados), lo que sugiere que el codigo de ejemplo debe revisarse antes de copiarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vikasghodke/tiny-sd-webgpu-500mb
- Demo interactiva (Hugging Face Space): https://huggingface.co/spaces/vikasghodke/tiny-sd-webgpu-demo
- Repositorio GitHub: https://github.com/wantedvikas/tiny-sd-webgpu
- Modelo base segmind/tiny-sd: https://huggingface.co/segmind/tiny-sd
- Autoencoder TAESD: https://huggingface.co/madebyollin/taesd
- Perfil del creador en X: https://x.com/vikasfrontend
