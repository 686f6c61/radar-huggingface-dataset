# roman220220/z-image-turbo-gptq-mlx-4bit

## Resumen

Z-Image-Turbo GPTQ 4-bit (MLX / mflux) es una cuantización de 4 bits del modelo de difusión Z-Image-Turbo de Tongyi-MAI (Alibaba), un transformer de difusión de 6.15B parámetros destilado para generar imágenes en 9 pasos. El repositorio lo publica roman220220 (IPSupport) y su objetivo es permitir la generación de imágenes text-to-image en Apple Silicon con un consumo de memoria notablemente inferior al del modelo en precisión completa o en 8 bits.

La particularidad técnica frente a otras cuantizaciones es el uso de GPTQ con corrección de error basada en la matriz Hessiana, en lugar del redondeo simple (round-to-nearest, RTN) que aplica por defecto `mflux-save --quantize 4`. Según el autor, a 4 bits la diferencia entre ambos métodos deja de ser marginal: el RTN puede desviar la composición completa de la imagen generada para un mismo prompt y semilla, mientras que el GPTQ se mantiene más fiel a la salida de referencia en 8 bits.

El resultado ocupa unos 5.5 GB en disco (transformer, text encoder, VAE y tokenizer) y pico de memoria MLX de aproximadamente 5.6 GB durante la generación, frente a los 8.7 GB del release en 8 bits. Está pensado para escenarios donde la memoria es la restricción principal, no donde se necesita la máxima nitidez posible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para text-to-image, destilado a 9 pasos; 30 bloques transformer |
| Parametros totales | 6.15B (modelo base Z-Image-Turbo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | 4 bits GPTQ con group size 64 (~4.25 bits/peso efectivos); existe variante mixta 8/4 bits y variante 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato de checkpoint MLX de mflux (mismo layout que `mflux-save --quantize 4`) |
| Tamano en disco | ~5.5 GB (transformer + text encoder + VAE + tokenizer) |
| Memoria pico MLX | ~5.6 GB (frente a ~8.7 GB del release 8-bit) |
| Pasos de inferencia | 9 (destilado) |
| Framework | MLX / mflux (Apple Silicon) |

## Arquitectura y entrenamiento

El modelo subyacente es Z-Image-Turbo de Tongyi-MAI: un diffusion transformer de 6.15B parámetros con 30 bloques, destilado para producir imágenes en 9 pasos de denoising. Esta ficha cubre exclusivamente la cuantización, no el entrenamiento original del modelo base, del que no se aportan detalles de dataset ni de composición de tokens en la información disponible.

El proceso de cuantización, documentado por el autor, captura activaciones reales del propio bucle de denoising del modelo y aplica corrección GPTQ (basada en la Hessiana) a las capas lineales de atención y feed-forward de los 30 bloques. Después, los pesos corregidos se recuantizan a 4 bits con group size 64 y se integran en el formato de checkpoint MLX nativo de mflux, sin cambios de formato respecto a la cuantización RTN estándar. El código y el método completo están publicados en el repositorio `zimage-quant` del autor.

La innovación relevante no es arquitectónica sino metodológica: demuestra que la corrección GPTQ aporta una ganancia cualitativa clara a 4 bits (donde el error de redondeo del RTN altera la composición de la imagen), mientras que a 8 bits la diferencia entre ambos métodos es pequeña.

## Capacidades

- Generación de imágenes text-to-image con 9 pasos de inferencia.
- Fidelidad de composición mejorada frente a la cuantización RTN de 4 bits para el mismo prompt y semilla.
- Integración directa con mflux mediante el comando `mflux-generate-z-image-turbo`.
- Uso desde la aplicación LLMTray (macOS, Apple Silicon), que invoca mflux internamente y permite que el modelo llame a `generate_image` en mitad de una conversación.
- Ejecución totalmente local en Apple Silicon, sin envío de datos a servicios externos.
- Soporte de API compatible con OpenAI a través de LLMTray (capacidad de la aplicación, no del checkpoint en sí).
- No dispone de capacidades de visión, audio, tool calling de texto ni razonamiento multi-paso propias; es un modelo de generación de imágenes.

## Casos de uso

- Generación de imágenes local en Mac con memoria limitada: con ~5.6 GB de pico MLX, el modelo cabe en equipos Apple Silicon de gama media donde el release en 8 bits (~8.7 GB) resulta ajustado o inviable.
- Prototipado rápido de prompts visuales: los 9 pasos de inferencia permiten iterar sobre descripciones y semillas con una latencia baja comparada con modelos de difusión de 30-50 pasos.
- Generación de imágenes dentro de un flujo conversacional: integrado en LLMTray, el modelo puede invocarse a mitad de un diálogo para ilustrar respuestas sin salir de la aplicación ni enviar datos a la nube.
- Entornos con requisitos estrictos de privacidad: al ejecutarse íntegramente en local, es adecuado para generar material visual a partir de prompts que no deben salir del dispositivo.
- Creación de assets de baja o media resolución para prototipos de interfaces, maquetas y documentación interna, donde la ligera pérdida de detalle frente a 8 bits es aceptable a cambio de menor huella de memoria.
- Investigación sobre cuantización de modelos de difusión: sirve como referencia reproducible para comparar GPTQ frente a RTN a 4 bits en un DiT de 6.15B, con imágenes de comparación publicadas y código disponible.
- Pruebas de integración de pipelines mflux en macOS: al mantener el mismo formato de checkpoint que `mflux-save --quantize 4`, se puede sustituir por la versión RTN sin cambiar el código de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (FID, CLIP score, etc.) en la información disponible. El autor aporta una comparación cualitativa y una métrica de fidelidad frente a la salida de referencia en 8 bits:

| Metrica | RTN 4-bit | GPTQ 4-bit (este repo) |
|---|---|---|
| PSNR frente a referencia GPTQ 8-bit (mismo prompt, seed 42, 9 pasos) | 16.6 dB | 17.1 dB |
| Deriva de composición observada | Alta (composición y ángulo de cámara distintos) | Baja (mantiene la composición de referencia) |
| Memoria pico MLX | ~5.6 GB (mismo tamano en disco) | ~5.6 GB |
| Tamano en disco | ~5.5 GB | ~5.5 GB |

El propio autor advierte que la diferencia cualitativa (misma imagen frente a una imagen distinta) es más informativa que la diferencia de PSNR, y que la cuantización a 4 bits produce detalles visiblemente más suaves que 8 bits o precisión completa incluso con la corrección GPTQ.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~5.6 GB de pico MLX durante la generación.
- Espacio en disco: ~5.5 GB para el checkpoint completo.
- Plataforma: exclusivamente Apple Silicon (MLX); no funciona en GPU NVIDIA ni en CPU convencional con este formato.
- GPU recomendadas: cualquier chip Apple Silicon con al menos 8 GB de memoria unificada; cómodo en configuraciones de 16 GB o más. No aplica a A100, H100 ni RTX 4090, que requieren otros formatos (por ejemplo, pesos originales en safetensors/PyTorch).
- Cabe en equipos consumer Apple (MacBook Air/Pro, Mac mini) siempre que dispongan de memoria unificada suficiente.
- Opciones de despliegue: mflux (`mflux-generate-z-image-turbo`), aplicación LLMTray con API compatible con OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del chip y de la configuración de 9 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| z-image-turbo-gptq-mlx-4bit (este repo) | 6.15B | GPTQ 4-bit, group 64 | ~5.6 GB | Apache 2.0 | Hugging Face, MLX/mflux |
| z-image-turbo-gptq-mlx-8bit | 6.15B | GPTQ 8-bit | ~8.7 GB | Apache 2.0 | Hugging Face, MLX/mflux |
| z-image-turbo-gptq-mlx-mixed | 6.15B | Atención 8-bit, FFN 4-bit | no disponible (~6.3 GB en disco) | Apache 2.0 | Hugging Face, MLX/mflux |
| Tongyi-MAI/Z-Image-Turbo (base) | 6.15B | Precisión completa | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por el mismo autor, que son las únicas referencias concretas presentes en la información disponible. No se dispone de datos comparativos frente a otros modelos de difusión de tamaño similar.

## Limitaciones y advertencias

- Cuantización agresiva: 4 bits con group size 64 (~4.25 bits/peso efectivos) produce detalles visiblemente más suaves que 8 bits o precisión completa, incluso con la corrección GPTQ.
- Deriva de composición: aunque menor que con RTN, la cuantización puede alterar la composición de la imagen respecto a la salida en mayor precisión para un mismo prompt y semilla.
- Sesgos: no se documentan sesgos específicos en la información disponible; al heredar el modelo base, es previsible que reproduzca los sesgos de sus datos de entrenamiento originales, no detallados aquí.
- Alucinación visual: como todo modelo generativo de imágenes, puede producir contenido incoherente o no solicitado; no se aportan métricas al respecto.
- Plataforma restringida: formato MLX, solo Apple Silicon; no utilizable directamente en CUDA ni en servidores x86 convencionales.
- Idiomas: no se especifica qué idiomas admiten los prompts; no hay información disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al ser una versión modificada del modelo base conviene revisar también las condiciones del repositorio original Tongyi-MAI/Z-Image-Turbo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni reportes independientes de calidad.
- La model card incluye promoción de la aplicación LLMTray y enlaces de descarga; esa información es material del autor y no una evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roman220220/z-image-turbo-gptq-mlx-4bit
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Variante 8-bit del mismo autor: https://huggingface.co/roman220220/z-image-turbo-gptq-mlx-8bit
- Variante mixta 8/4 bits: https://huggingface.co/roman220220/z-image-turbo-gptq-mlx-mixed
- Código y método de cuantización: https://github.com/rromenskyi/quant-ternary/tree/main/zimage-quant
- mflux: https://github.com/filipstrand/mflux
- LLMTray: https://www.ipsupport.us/llmtray/
- Repositorio LLMTray en GitHub: https://github.com/ipsupport-llc/llmtray
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
