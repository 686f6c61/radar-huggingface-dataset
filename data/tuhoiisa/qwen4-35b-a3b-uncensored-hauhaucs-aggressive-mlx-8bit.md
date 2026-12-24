# tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-8bit es una cuantizacion en 8 bits, en formato MLX, del modelo multimodal Qwen4-35B-A3B en su variante "uncensored" publicada por HauhauCS. Lo distribuye el usuario tuhoiisa en Hugging Face y esta pensado para ejecutarse en Apple Silicon (chips M-series) mediante `mlx-vlm`, con el codigo de vision mantenido en BF16 y el modelo de lenguaje cuantizado con cuantizacion afin de 8 bits y `group_size=64`.

El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B), derivado de Qwen4-35B-A3B de Qwen (licencia Apache 2.0). La variante de HauhauCS elimina o relaja los filtros de rechazo del modelo original ("uncensored", "aggressive"), lo que la hace relevante para desarrolladores que necesitan menos restricciones de contenido en tareas creativas, de investigacion o de generacion de codigo sin trabas, y que trabajan en entornos locales con hardware Apple.

Su interes practico radica en que permite ejecutar un MoE multimodal (texto, imagen y video) de 35B en un Mac con memoria unificada alta (96 GB o mas), algo inviable en GPU de consumo convencional con cuantizaciones de 8 bits. El repositorio ocupa unos 59,9 GB y se distribuye en 12 shards de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal (qwen4_moe) |
| Parametros totales | 35B (segun nomenclatura del modelo; no verificado) |
| Parametros activos | ~3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (group_size=64) para el LLM; encoder de vision en BF16; existen variantes 4-bit y 6-bit del mismo autor |
| Idiomas soportados | Ingles y multilingue (segun tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (12 shards, ~55,8 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con capacidad multimodal (entrada de imagen y video, salida de texto). La arquitectura qwen4_moe activa solo una fraccion de sus 35B parametros por token (aproximadamente 3B), lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El checkpoint incluye el encoder de vision y el proyector multimodal en BF16 dentro del propio checkpoint, sin necesidad de un archivo `mmproj` separado.

La cuantizacion la realiza el autor tuhoiisa con `mlx-vlm`: el modelo de lenguaje se cuantiza a 8 bits con cuantizacion afin y `group_size=64`, mientras que el encoder de vision se mantiene en precision completa BF16 para preservar la calidad de la comprension visual. El modelo original Qwen4-35B-A3B es de Qwen y se distribuye bajo Apache 2.0; HauhauCS produce la variante "uncensored aggressive" afinando o modificando los pesos para reducir el comportamiento de rechazo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento (tags: reasoning, agentic).
- Comprension de imagen y video (pipeline image-text-to-text, tags vision y video).
- Generacion y asistencia de codigo (tag coding).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el tag agentic sugiere capacidad para flujos con herramientas.
- Razonamiento multi-paso y uso en agentes (tag agentic).
- Capacidades multilingues (tags en y multilingual).
- Modo "uncensored": respuestas con menos filtros de rechazo que el modelo base.
- No se menciona soporte de audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar y revisar codigo en un entorno Apple Silicon con 96-128 GB de memoria unificada, sin enviar datos a la nube, gracias a su naturaleza MoE (solo ~3B activos por token) y a la cuantizacion 8-bit.
- Analisis de imagenes y video en local: al incluir encoder de vision en BF16 y soporte de video, permite describir capturas, extraer informacion de documentos escaneados o resumir fotogramas sin depender de APIs externas.
- Investigacion creativa sin filtros: la variante uncensored es util para escritura creativa, generacion de dialogos o escenarios que el modelo base rechazaria, en entornos de investigacion controlados.
- Agentes autonomos con contexto multimodal: el tag agentic y la ventana de contexto (no disponible) permiten construir agentes que combinen lectura de imagenes con acciones multi-paso.
- Prototipado de pipelines VLM en MLX: desarrolladores que quieran validar aplicaciones de vision-lenguaje en Apple Silicon antes de migrar a GPU dedicada pueden usar esta conversion directamente con `mlx-vlm` o LM Studio.
- Generacion de documentacion tecnica multilingue: la capacidad multilingue y de codigo permite redactar guias o comentarios en varios idiomas a partir de diagramas o capturas de interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~55,8 GiB de pesos; se recomienda 96 GB+ de memoria unificada, y 128 GB+ para contextos largos.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada amplia (M2 Ultra, M3 Ultra, M4 Max de 128 GB o superior). No esta pensado para GPU NVIDIA/AMD, ya que usa el formato MLX.
- No cabe en GPU de consumo convencional (RTX 4090 con 24 GB) ni en Mac con 32/64 GB en esta cuantizacion de 8 bits; para esos casos existen variantes 4-bit (~30,0 GiB) y 6-bit (~42,9 GiB) del mismo autor.
- Opciones de despliegue: `mlx-vlm` (CLI y libreria), LM Studio (backend MLX) y oMLX.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple Silicon y del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-8bit | 35B (MoE, ~3B activos) | no disponible | Apache 2.0 | MLX safetensors 8-bit | Hugging Face (tuhoiisa) |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B (MoE, ~3B activos) | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face (HauhauCS) |
| Qwen4-35B-A3B (base) | 35B (MoE, ~3B activos) | no disponible | Apache 2.0 | safetensors | Hugging Face (Qwen) |
| Variantes MLX 4-bit y 6-bit del mismo autor | 35B (MoE, ~3B activos) | no disponible | Apache 2.0 | MLX safetensors 4/6-bit | Hugging Face (tuhoiisa) |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" reduce los filtros de seguridad, por lo que puede generar contenido inapropiado o danino; no es recomendable en productos expuestos a usuarios finales sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; al no haber benchmarks disponibles, no se puede acotar su fiabilidad.
- La longitud de contexto no esta documentada en la informacion disponible.
- Los parametros (35B totales, ~3B activos) provienen de la nomenclatura del modelo y no estan verificados; no deben usarse para calcular VRAM con precision.
- Requiere hardware Apple Silicon con mucha memoria unificada; no es portable a CUDA sin reconvertir pesos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la variante uncensored son obra de terceros; conviene revisar las condiciones de HauhauCS y de Qwen.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia: es una publicacion muy reciente y sin validacion de la comunidad.
- La cuantizacion 8-bit puede degradar ligeramente la calidad frente al BF16, especialmente en tareas de razonamiento y vision.

## Enlaces

- Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-8bit
- Modelo base BF16 (HauhauCS): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 4-bit: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-6bit
- Repositorio mlx-vlm (fork): https://github.com/Neywa-Labs/mlx-vlm
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
