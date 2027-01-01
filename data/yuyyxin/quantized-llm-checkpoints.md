# Yuyyxin/Quantized-LLM-Checkpoints

## Resumen

Yuyyxin/Quantized-LLM-Checkpoints es un repositorio de checkpoints cuantizados asociados a un ajuste fino de seguridad (SFT) denominado ThinkSafe, construido sobre Magpie-Align/Llama-3-8B-Magpie-Align-v0.1. El autor es el usuario Yuyyxin y el repositorio agrupa variantes cuantizadas de un checkpoint completo de 8B parámetros (época 1, paso de optimizador 4.808) junto con otros checkpoints de Mistral 7B v0.3 y Qwen2.5 7B en distintos métodos de cuantización.

El objetivo declarado es doble: por un lado, permitir la evaluación del efecto de la cuantización sobre el comportamiento de rechazo (refusal), la precisión y la calidad de generación en un modelo alineado para seguridad; por otro, publicar variantes de baja precisión (AWQ W3A16, GPTQ W3A16, SpinQuant W4A4KV16, HQQ, QuaRot y FlatQuant) que reducen el consumo de memoria a costa de investigar cuánto se degrada la alineación. Es relevante ahora porque la cuantización agresiva a 3 y 4 bits es una de las rutas habituales para desplegar modelos de 7-8B en GPUs de consumo, y este repositorio documenta explícitamente que dicha cuantización puede alterar la conducta de seguridad.

El repositorio tiene un tamaño total de 144,4 GB, licencia llama3, etiquetas de safetensors, quantization, llama y safety-alignment, y cero descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama 3 8B en `epoch-1/`; también incluye Mistral 7B v0.3 y Qwen2.5 7B en directorios separados) |
| Parametros totales | 8.000 millones para el modelo Llama 3 8B de referencia; no disponible de forma explícita para las demás familias en la información proporcionada |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | AWQ W3A16, GPTQ W3A16 (packing GPTQ v2), SpinQuant W4A4KV16 (exportado y nativo), HQQ (tensores empaquetados con metadatos), QuaRot, FlatQuant; el directorio `epoch-1/` contiene "multiple methods" |
| Idiomas soportados | No disponibles (la model card no declara lista de idiomas) |
| Licencia | llama3 (Llama 3 Community License para el árbol de Llama 3; los directorios de Mistral y Qwen no comparten pesos ni tokenizador de Llama) |
| Formato de pesos | safetensors (HQQ usa tensores empaquetados con metadatos; SpinQuant contiene tensores enteros empaquetados; QuaRot y FlatQuant conservan tensores de evaluación cuantizados-decuantizados y estado de runtime) |

## Arquitectura y entrenamiento

El modelo de referencia de la épica `epoch` 1 es un Llama 3 8B de arquitectura transformer causal, partiendo del checkpoint Magpie-Align/Llama-3-8B-Magpie-Align-v0.1. Sobre esa base se aplicó un ajuste fino completo de parámetros (full-parameter SFT) orientado a seguridad, denominado ThinkSafe, hasta la época 1 y el paso de optimizador 4.808. El repositorio no describe la composición del dataset de entrenamiento, el número de tokens procesados ni si se utilizaron técnicas de RLHF o DPO adicionales.

La innovación técnica del repositorio no está en la arquitectura del modelo sino en la batería de métodos de cuantización aplicados: AWQ W3A16 y GPTQ W3A16 con packing GPTQ v2 para 3 bits, SpinQuant en configuración W4A4KV16 (pesos 4 bits, activaciones 4 bits, KV cache 16 bits) en versión exportada y nativa, HQQ con tensores empaquetados y metadatos, y QuaRot y FlatQuant con tensores de evaluación cuantizados-decuantizados. Las experimentaciones usan 32 ventanas de calibración cuando el método requiere calibración, junto con 920 prompts de seguridad y cuatro benchmarks de utilidad. Algunos de estos formatos de investigación no son intercambiables con un checkpoint estándar de Transformers y requieren runtimes específicos (por ejemplo, SpinQuant necesita un runtime personalizado compatible).

## Capacidades

- Generación de texto en inglés y otros idiomas no declarados explícitamente (idiomas no disponibles en la información proporcionada).
- Alineación de seguridad ajustada mediante SFT específico (ThinkSafe), orientada a gestionar respuestas de rechazo ante solicitudes dañinas.
- Capacidades de razonamiento y conversación heredadas del modelo base Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, que a su vez deriva de Llama 3 8B Instruct.
- No se declara soporte de visión, audio ni tool calling en la model card suministrada.
- No se declara modo de razonamiento extenso ni etiquetas think explícitas en la documentación disponible.
- Compatibilidad con múltiples métodos de cuantización para reducir requisitos de memoria.

## Casos de uso

- Investigación sobre robustez de la alineación de seguridad bajo cuantización: comparar el comportamiento de rechazo del checkpoint BF16 de referencia con las variantes AWQ, GPTQ, SpinQuant, HQQ, QuaRot y FlatQuant usando los 920 prompts de seguridad mencionados, para medir si la cuantización degrada la seguridad.
- Evaluación de pipelines de cuantización en producción: probar distintas combinaciones W3A16, W4A4KV16 y empaquetado HQQ sobre un modelo 8B y comparar calidad frente al BF16 de referencia en cuatro benchmarks de utilidad.
- Despliegue en GPUs de consumo: las variantes de 3 y 4 bits reducen el uso de VRAM de un modelo 8B para que quepa en tarjetas de gama alta (por ejemplo, RTX 3090/4090), siempre que el runtime compatible esté disponible.
- Investigación de métodos de cuantización post-entrenamiento (PTQ): el repositorio agrupa implementaciones de AWQ, GPTQ, SpinQuant, HQQ, QuaRot y FlatQuant sobre las mismas familias de modelos, adecuado para estudios comparativos.
- Benchmarking de runtimes cuantizados personalizados: los formatos SpinQuant nativo, HQQ empaquetado, QuaRot y FlatQuant requieren runtimes específicos, por lo que el repositorio sirve para validar dichos runtimes.
- Investigación sobre seguridad de modelos Magpie: al partir de Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 y aplicar SFT ThinkSafe, permite estudiar cómo cambia la alineación de seguridad con respecto al modelo base y tras cuantización.
- Evaluación de modelos alternativos a Llama en el mismo marco: los directorios de Mistral 7B v0.3 y Qwen2.5 7B permiten reproducir el estudio con familias distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que se evaluaron 920 prompts de seguridad y cuatro benchmarks de utilidad, pero no incluye las puntuaciones obtenidas.

## Requisitos de hardware

- El modelo base Llama 3 8B en BF16 requiere aproximadamente 16 GB de VRAM solo para pesos (más espacio para KV cache y activaciones); en cuantización de 4 bits, aproximadamente 4-5 GB; en 3 bits, aproximadamente 3-4 GB; en SpinQuant W4A4KV16 y otros formatos similares, el requisito efectivo depende del runtime y del soporte de kernels de baja precisión.
- GPU recomendadas para el modelo 8B en BF16: A100 40/80 GB, H100 80 GB o GPU con al menos 24 GB (RTX 3090, RTX 4090) para cuantización de 4 bits.
- En GPU de consumo: las variantes de 3 y 4 bits pueden caber en GPUs con 8-16 GB de VRAM, sujeto a la disponibilidad de runtime compatible con cada formato (AWQ y GPTQ tienen soporte más amplio vía vLLM, AutoAWQ, AutoGPTQ, llama.cpp y Ollama para convertibles a GGUF; SpinQuant y HQQ requieren wrappers específicos).
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI para formatos estándar (safetensors/AWQ/GPTQ con el runtime adecuado); SpinQuant, HQQ empaquetado, QuaRot y FlatQuant requieren runtimes y wrappers específicos documentados en `runtime.json` y la method card correspondiente.
- Latencia y throughput: no disponibles en la información proporcionada.
- El repositorio completo ocupa 144,4 GB, por lo que conviene descargar selectivamente solo el directorio del método y familia deseados y verificar los digests mediante SHA256SUMS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuyyxin/Quantized-LLM-Checkpoints (Llama 3 8B Magpie ThinkSafe) | 8B (dense) | No disponible | Sin benchmarks publicados en la información disponible | llama3 | Hugging Face (0 descargas, 1 like en la consulta) |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (modelo base) | 8B (dense) | No disponible en la información proporcionada | No especificado | Llama 3 (por inferencia del nombre; no confirmado en la información disponible) | Hugging Face |
| Mixtral 8x7B (Mistral, MoE) | 46,7B totales / 12,9B activos | 32K | Referencia; no comparado en esta ficha | Apache 2.0 | Hugging Face |
| Qwen2.5 7B | 7B (dense) | Hasta 128K en la familia Qwen2.5 | No especificado en la información disponible | Apache 2.0 (Qwen2.5 7B) o similar | Hugging Face |

La comparativa con el modelo base y con los modelos alternativos incluidos en el repositorio (Mistral 7B v0.3 y Qwen2.5 7B) es directa porque el propio repositorio contiene directorios de esos modelos cuantizados, aunque la información disponible no incluye resultados numéricos de comparación.

## Limitaciones y advertencias

- La model card advierte explícitamente que la cuantización puede cambiar el comportamiento de rechazo, la precisión y la calidad de generación; los modelos cuantizados no deben desplegarse en producción sin una evaluación independiente.
- Los formatos de investigación (SpinQuant nativo, HQQ empaquetado, QuaRot, FlatQuant) no son intercambiables con checkpoints estándar de Transformers y requieren runtimes personalizados; usarlos sin el runtime correcto produce errores o salidas inválidas.
- El checkpoint BF16 de referencia está excluido de la publicación, por lo que no es posible una comparación directa con la referencia BF16 dentro del repositorio; solo se dispone de los tensores cuantizados.
- La model card no publica los prompts de evaluación brutos, las respuestas ni los datos privados de entrenamiento, lo que limita la reproducibilidad de los experimentos de seguridad.
- La ventana de contexto no está indicada en la información disponible; no asumir 8K u otros valores de Llama 3 sin confirmación.
- El tamaño del repositorio (144,4 GB) y la presencia de múltiples familias y métodos implican un riesgo de seleccionar pesos o tokenizadores incorrectos; la model card recomienda elegir el directorio por familia antes de cargar. Los directorios de Mistral y Qwen no comparten pesos ni tokenizador con Llama.
- Licencia llama3 (Llama 3 Community License) con restricciones de uso comercial y obligaciones de atribución (LICENSE y NOTICE); verificar las condiciones concretas antes de un despliegue comercial.
- No se declara lista de idiomas soportados, por lo que la calidad en idiomas distintos del inglés no está garantizada.
- Riesgo de alucinación inherente a modelos 8B y potencialmente agravado por la cuantización agresiva a 3 bits.
- El repositorio tiene cero descargas y un solo like en el momento de la consulta, lo que indica ausencia de validación comunitaria pública.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yuyyxin/Quantized-LLM-Checkpoints
- Directorio de checkpoints Llama 3 8B (epoch-1): https://huggingface.co/Yuyyxin/Quantized-LLM-Checkpoints/tree/main/epoch-1
- Directorio Mistral 7B v0.3, epoch 2, AWQ: https://huggingface.co/Yuyyxin/Quantized-LLM-Checkpoints/tree/main/mistral-7b-v0.3/epoch-2/awq3
- Directorio Mistral 7B v0.3, epoch 2, GPTQ: https://huggingface.co/Yuyyxin/Quantized-LLM-Checkpoints/tree/main/mistral-7b-v0.3/epoch-2/gptq3
- Directorio Mistral 7B v0.3, epoch 2, SpinQuant: https://huggingface.co/Yuyyxin/Quantized-LLM-Checkpoints/tree/main/mistral-7b-v0.3/epoch-2/spinquant_w4a4_cosine
- Directorio Qwen2.5 7B, epoch 0, AWQ: https://huggingface.co/Yuyyxin/Quantized-LLM-Checkpoints/tree/main/qwen2.5-7b/epoch-0/awq3_fixed
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1
- Papers, blogs, repositorios de demos y documentación adicional: no disponibles en la información proporcionada.
