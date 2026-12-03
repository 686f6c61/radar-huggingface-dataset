# shanleiguang/z-image-turbo-mlx-4bit

## Resumen

Z-Image-Turbo MLX 4-bit es una conversión de pesos del modelo de generación de imágenes Tongyi-MAI/Z-Image-Turbo, adaptada por el usuario shanleiguang para ejecutarse de forma nativa en hardware de Apple (silicon de la serie M e iOS) mediante el framework MLX. El modelo original lo desarrolla Tongyi-MAI, el laboratorio de IA de Alibaba, y esta conversión concreta resuelve el problema de desplegar un generador texto-a-imagen de 6B parámetros en dispositivos con memoria unificada limitada, sin depender de CUDA ni de servicios en la nube.

La arquitectura subyacente es un Diffusion Transformer (DiT) de flujo único ("single-stream") de aproximadamente 6B parámetros, destilado para funcionar con solo 8 pasos de denoising y sin classifier-free guidance (CFG). El text encoder es Qwen3-4B, lo que habilita la comprensión directa de prompts en chino además de inglés. La conversión cuantiza el transformer y el text encoder a 4 bits con cuantización afín por grupos de 64, mientras que el VAE se mantiene en bfloat16.

El repositorio ocupa 7,1 GB y está alineado a páginas de memoria para que un cargador on-device pueda usar `mmap` en lugar de copiar varios gigabytes al presupuesto de memoria de la aplicación. Es relevante ahora porque demuestra la viabilidad de la generación de imágenes de alta calidad totalmente local en iPhone y Mac, un nicho en el que la mayoría de los modelos diffusion de este tamaño siguen requiriendo GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de flujo único, destilado sin CFG; text encoder Qwen3-4B; VAE AutoencoderKL |
| Parametros totales | ~6B (transformer) + ~4B (text encoder Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; longitud de prompt no especificada) |
| Tipos de cuantizacion | 4-bit affine group 64 (transformer y text encoder); bfloat16 (VAE) |
| Idiomas soportados | chino e inglés (según model card; prompts en chino funcionan directamente) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

Desglose de ficheros según la model card:

| Fichero | Contenido | Tamano |
|---|---|---|
| `transformer/model.safetensors` | DiT 6B, 4-bit affine (group 64) | 3,6 GB |
| `text_encoder/model.safetensors` | Qwen3-4B, 4-bit affine | 2,8 GB |
| `vae/model.safetensors` | Decoder AutoencoderKL, bfloat16 | 163 MB |
| `tokenizer/` | Tokenizer Qwen2 + chat template | 15 MB |

## Arquitectura y entrenamiento

El modelo base Z-Image-Turbo emplea un Diffusion Transformer de flujo único de unos 6B parámetros. La conversión MLX preserva el forward pass exacto documentado por el autor: los tokens de imagen se procesan primero, se aplica RoPE de tres ejes, los timesteps se expresan como `1 - sigma` y la velocidad va negada. El modelo está destilado por guidance, de modo que genera con 8 pasos de denoising y sin CFG, lo que reduce drásticamente el cómputo frente a modelos diffusion convencionales que requieren decenas de pasos y doble evaluación por paso.

El text encoder es Qwen3-4B, cuantizado también a 4 bits, lo que permite prompts en chino sin traducción intermedia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original dentro de la información proporcionada. La innovación técnica destacable de esta conversión es la cuantización 4-bit con grupos de 64 aplicada tanto al transformer como al text encoder, junto con la alineación a páginas de memoria para permitir `mmap` en dispositivos Apple.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con 8 pasos de denoising y sin CFG.
- Comprensión directa de prompts en chino e inglés gracias al text encoder Qwen3-4B.
- Ejecución nativa en Apple silicon (macOS) e iOS mediante MLX.
- Carga por `mmap` alineada a páginas para reducir el uso de memoria en aplicaciones on-device.
- Integración con la app Clutcha (iMLXApp), canal de imagen, mediante copia de carpeta o descarga integrada.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de imágenes local en iPhone: la app Clutcha puede cargar el modelo desde `Documents/image/models/zimage/` y generar imágenes sin conexión, aprovechando el `mmap` para no exceder el presupuesto de memoria del proceso.
- Prototipado de interfaces creativas en macOS: un desarrollador puede integrar MLX directamente y usar el forward pass documentado en `docs/RESEARCH-ZIMAGE-SWIFT.md` para construir herramientas de generación de imágenes de escritorio.
- Aplicaciones de privacidad estricta: al ejecutarse totalmente on-device, los prompts y las imágenes no salen del dispositivo, lo que encaja en escenarios sanitarios, legales o corporativos con requisitos de confidencialidad.
- Generación de imágenes con prompts en chino: el text encoder Qwen3-4B permite a usuarios y productos dirigidos al mercado chino escribir prompts sin traducción, manteniendo la fidelidad semántica.
- Iteración rápida en diseño gráfico: con solo 8 pasos y sin CFG, el coste por imagen es bajo, lo que facilita la exploración de variaciones en sesiones interactivas.
- Investigación en eficiencia de diffusion models: sirve como banco de pruebas para estudiar cuantización 4-bit, destilación de guidance y despliegue MLX en hardware de consumo.
- Distribución de apps sin backend de inferencia: al caber en 7,1 GB de repo y ~6,6 GB de pesos, un desarrollador puede empaquetar o descargar el modelo en la app y evitar costes de servidor GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~6,6 GB de pesos totales (3,6 GB transformer + 2,8 GB text encoder + 163 MB VAE + 15 MB tokenizer); con `mmap` el consumo residente puede ser menor, pero el espacio de direcciones y la memoria unificada deben cubrir el modelo completo.
- Hardware objetivo: Apple silicon (serie M en macOS) y dispositivos iOS compatibles con MLX; no está pensado para GPUs NVIDIA.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, el formato es MLX y no se documenta soporte CUDA.
- Cabe en hardware de consumo Apple: sí, en Macs con memoria unificada suficiente (16 GB o más recomendable) y en iPhones recientes con presupuesto de memoria adecuado para `mmap`.
- Opciones de despliegue: MLX (librería `mlx`), app Clutcha (iMLXApp); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del chip Apple concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Z-Image-Turbo MLX 4-bit (este) | ~6B DiT + ~4B text encoder, 4-bit | 8 pasos, sin CFG | Apache 2.0 | Hugging Face, MLX |
| Tongyi-MAI/Z-Image-Turbo (base) | ~6B DiT + Qwen3-4B | 8 pasos, sin CFG | Apache 2.0 (según repo base) | Hugging Face |
| Alternativas diffusion de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Solo funciona en el ecosistema MLX (Apple silicon/iOS); no es portable a CUDA ni a otras plataformas sin reconversión.
- La cuantización 4-bit puede introducir degradación de calidad frente a los pesos originales en bfloat16; no se documenta una evaluación de dicha pérdida.
- El modelo es texto-a-imagen: no admite entrada de imagen, audio ni tool calling.
- Idiomas limitados a chino e inglés según la model card; el rendimiento en otros idiomas no está documentado.
- Riesgo de sesgos y de contenido inapropiado heredado del dataset de entrenamiento del modelo base; no se detallan mitigaciones.
- Riesgo de alucinación visual (elementos incoherentes, texto mal renderizado) inherente a los modelos diffusion; no se documentan métricas al respecto.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse `LICENSE` y `NOTICE` junto con los ficheros; `SHA256SUMS.txt` lista los digests para verificación de integridad.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validación comunitaria amplia de la conversión.
- Requiere gestionar el presupuesto de memoria del proceso en iOS; el `mmap` ayuda pero no elimina el riesgo de terminación por presión de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shanleiguang/z-image-turbo-mlx-4bit
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Documentación del forward pass (referenciada en la model card): `docs/RESEARCH-ZIMAGE-SWIFT.md` en el repositorio de la app Clutcha (iMLXApp); URL exacta no disponible en la información proporcionada.
