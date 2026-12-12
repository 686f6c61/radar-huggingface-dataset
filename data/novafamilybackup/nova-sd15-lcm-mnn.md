# novafamilybackup/nova-sd15-lcm-mnn

## Resumen

nova-sd15-lcm-mnn es una conversión del modelo de difusión Stable Diffusion v1.5, fusionado con el adaptador LCM-LoRA para reducción de pasos de muestreo, y empaquetado en el formato MNN para su ejecución en dispositivos Android mediante el backend OpenCL. Lo publica el usuario novafamilybackup como copia de respaldo utilizada por las aplicaciones de NovaFamily para generación de imágenes en el propio dispositivo (on-device), sin depender de servidores externos.

El modelo no introduce pesos nuevos: parte de Stable Diffusion v1.5, le incorpora el LoRA de consistencia latente `latent-consistency/lcm-lora-sdv1-5` y convierte el resultado a MNN 3.5.0 con precisión fp16. El objetivo es permitir inferencia de texto a imagen en GPUs móviles con solo 4 pasos de muestreo y CFG 1.0, lo que reduce drásticamente el coste computacional frente al muestreo tradicional de 20-50 pasos.

Es relevante porque ejemplifica el patrón de despliegue de modelos de difusión en el borde (edge), un caso de uso creciente en aplicaciones móviles que necesitan privacidad, baja latencia y funcionamiento sin conexión. El repositorio ocupa 1,2 GB y contiene únicamente los artefactos MNN necesarios para el motor de difusión de MNN, no los pesos originales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet + VAE + text encoder CLIP (Stable Diffusion v1.5), muestreo LCM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (pesos empaquetados en MNN) |
| Idiomas soportados | no disponible (prompts en inglés por herencia de CLIP) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | MNN (`text_encoder.mnn`, `unet.mnn`, `vae_decoder.mnn` + `.weight`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Stable Diffusion v1.5: un autoencoder variacional (VAE) que comprime imágenes a un espacio latente, una UNet que aplica el proceso de difusión en ese espacio latente y un text encoder CLIP que condiciona la generación a partir del prompt. Sobre esta base se ha fusionado el adaptador LCM-LoRA, que destila el proceso de difusión en un muestreador de consistencia latente capaz de generar imágenes coherentes en 4 pasos con CFG 1.0, en lugar de los 20-50 pasos habituales.

No se ha realizado entrenamiento adicional por parte del autor de esta copia: se trata de una conversión de formato. La información proporcionada no detalla el volumen de tokens ni la composición del dataset original de Stable Diffusion v1.5, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de difusión). La innovación técnica destacable es la conversión a MNN 3.5.0 con backend OpenCL y pesos fp16, que permite ejecutar el pipeline completo en GPUs móviles Android. El modelo requiere un motor de difusión MNN con planificador LCM (model_type 3) y los ficheros auxiliares de tokenización CLIP (`vocab.json`, `merges.txt`) y `alphas.txt`.

## Capacidades

- Generación de imágenes texto a imagen en el dispositivo, sin conexión a red.
- Muestreo rápido con LCM: 4 pasos y CFG 1.0, lo que reduce el coste frente al muestreo tradicional.
- Ejecución en GPU móvil mediante el backend OpenCL de MNN.
- Condicionamiento por prompt de texto a través del text encoder CLIP incluido.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- Capacidades multilingües limitadas por el tokenizador CLIP de SD v1.5; los prompts en inglés son el caso esperado.
- No incluye visión, audio ni otras modalidades de entrada.

## Casos de uso

- Generación de imágenes offline en apps Android: el paquete MNN con backend OpenCL permite crear ilustraciones a partir de un prompt directamente en el teléfono, sin subir datos a un servidor, lo que resulta adecuado para aplicaciones de privacidad estricta.
- Filtros y avatares personalizados: con 4 pasos de muestreo LCM, la latencia es lo bastante baja para generar avatares o fondos personalizados dentro de un flujo de edición de fotos en móvil.
- Prototipado de experiencias creativas en el borde: desarrolladores que quieran validar ideas de generación de imágenes sin coste de infraestructura cloud pueden usar este paquete como base reproducible en MNN.
- Aplicaciones educativas o de demostración: sirve para mostrar el funcionamiento de la difusión latente y de LCM en dispositivos reales, con un pipeline completo y ligero (1,2 GB).
- Integración en apps de mensajería con stickers generativos: la generación local evita latencia de red y permite crear stickers personalizados a partir de texto.
- Pruebas de rendimiento de MNN en GPUs móviles: el paquete es útil como referencia para medir throughput y consumo energético de la difusión fp16 en OpenCL frente a otras plataformas de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete pesa 1,2 GB en fp16 y está pensado para GPUs móviles con memoria compartida, no para GPUs de escritorio.
- GPU recomendadas: GPUs integradas en SoC Android con soporte OpenCL; no se especifican modelos concretos.
- Cabe en GPU consumer: el formato MNN está orientado a móvil; no se documenta su uso en RTX 4090, A100 o H100.
- Opciones de despliegue: motor de difusión MNN 3.5.0 con backend OpenCL y planificador LCM (model_type 3). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nova-sd15-lcm-mnn | no disponible | no aplica | MNN fp16 | CreativeML OpenRAIL-M | Hugging Face |
| Stable Diffusion v1.5 (original) | no disponible | no aplica | safetensors | CreativeML OpenRAIL-M | Hugging Face |
| LCM-LoRA SD v1.5 (adaptador) | no disponible | no aplica | safetensors | no disponible | Hugging Face |

La comparación se limita a los artefactos citados en la información disponible; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del dataset de entrenamiento de Stable Diffusion v1.5, no documentados en esta ficha.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes incoherentes o no fieles al prompt, especialmente con 4 pasos LCM.
- Limitaciones de contexto e idioma: el tokenizador CLIP de SD v1.5 está orientado a inglés; los prompts en otros idiomas pueden degradar la calidad.
- Restricciones de licencia: CreativeML OpenRAIL-M impone restricciones de uso que se aplican tanto a esta copia como a todas las salidas generadas; es necesario revisar las cláusulas antes de uso comercial.
- Dependencia de plataforma: requiere MNN 3.5.0 con backend OpenCL (solo GPU) y un motor de difusión con planificador LCM; no funciona con otros runtimes sin conversión adicional.
- Precisión fp16: puede introducir artefactos numéricos en algunas GPUs móviles.
- Repositorio de respaldo: 0 descargas y 0 likes en el momento de la consulta; no hay garantía de mantenimiento ni soporte.
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/novafamilybackup/nova-sd15-lcm-mnn
- Modelo base Stable Diffusion v1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Adaptador LCM-LoRA SD v1.5: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- Repositorio MNN: https://github.com/alibaba/MNN
