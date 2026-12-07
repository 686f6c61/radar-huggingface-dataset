# wenhuach/Qwen4-35B-A3B-int4-AutoRound

## Resumen

Qwen4-35B-A3B-int4-AutoRound es un checkpoint cuantizado a INT4 de precisión mixta del modelo Qwen4-35B-A3B, publicado por el usuario wenhuach. La cuantización se ha realizado con AutoRound (Intel) usando la receta auto-round-best, con esquema W4A16, tamaño de grupo 128 y cuantización simétrica. El resultado es un artefacto de 62,8 GB que reduce el peso del modelo base manteniendo los pesos en un formato compatible con transformers y vLLM.

El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia Qwen4, con capacidad multimodal image-text-to-text y soporte de decodificación especulativa mediante MTP (multi-token prediction). El checkpoint cuantizado declara 26.920.992.915 parámetros en safetensors, aunque el nombre comercial del modelo base indica 35B totales y 3B activos por token, dato que no se puede verificar con la información disponible.

La relevancia de esta ficha es práctica: permite desplegar un modelo MoE multimodal de gran tamaño en una sola GPU de 80 GB con cuantización INT4, a costa de asumir que la validación publicada es limitada (pruebas cortas de texto, sin verificación multimodal). Es un artefacto de interés para quien necesite inferencia económica de Qwen4 sin disponer de un clúster multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), multimodal image-text-to-text, con MTP |
| Parametros totales | 26.920.992.915 (safetensors); el nombre del modelo base indica 35B |
| Parametros activos | 3B (según el nombre del modelo base; no verificado en la información disponible) |
| Longitud de contexto | 147.456 tokens en el ejemplo de serving vLLM; presupuesto de salida de 131.072 tokens compartido entre razonamiento y respuesta |
| Tipos de cuantizacion | INT4 pesos / 16-bit activaciones (W4A16), grupo 128, simétrica, precisión mixta con exclusiones de mayor precisión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetado `auto_round:auto_gptq` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto a salida texto, según el pipeline declarado. Incorpora MTP (multi-token prediction) para decodificación especulativa, que el autor activa en vLLM mediante `--speculative-config '{"method":"mtp","num_speculative_tokens":1}'`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

El proceso de cuantización sí está documentado con detalle: AutoRound best recipe, W4A16, grupo 128, simétrico, 512 muestras de calibración, longitud de secuencia 2048, batch 8, 1000 iteraciones de optimización. Los datos de calibración son UltraChat 200k al 75% (384 muestras, con plantilla de chat del modelo) y OpenCodeInstruct al 25% (128 muestras). El empaquetado de exportación es `auto_round:auto_gptq`. La calibración es exclusivamente textual, lo que el propio autor advierte que no valida la precisión multimodal.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (`reasoning_effort`: high u off) y separación de `reasoning_content` y `content` en la API.
- Entrada multimodal image-text-to-text según el pipeline declarado, aunque sin validación publicada del artefacto cuantizado en tareas de visión.
- Generación de código: la calibración incluye OpenCodeInstruct, lo que sugiere cobertura de código, aunque no hay benchmarks publicados.
- Aritmética y expresiones: verificadas en pruebas cortas de humo (aritmética simple y expresión Python).
- Salida estructurada JSON: verificada en las pruebas de validación del autor.
- Multilingüe: se cita una prueba con texto en chino, pero no hay lista oficial de idiomas soportados.
- Decodificación especulativa MTP con aceptación de tokens draft observada del 54-80% en ventanas cortas.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Serving de Qwen4 en una sola GPU de 80 GB: el checkpoint INT4 W4A16 permite cargar el modelo con `--tensor-parallel-size 1` en una H200 NVL, algo inviable en BF16 con este presupuesto de memoria. Adecuado para prototipos y entornos de investigación con hardware limitado.
- Razonamiento con presupuesto largo: con 147.456 tokens de contexto y 131.072 de salida compartida entre razonamiento y respuesta, sirve para tareas de análisis de documentos extensos o cadenas de razonamiento largas, ajustando `reasoning_effort` según la tarea.
- Generación de código asistida: la calibración con OpenCodeInstruct y el soporte de salida JSON lo hacen utilizable en pipelines de generación de código y extracción estructurada, siempre con validación posterior de las salidas.
- Extracción de información estructurada: la verificación de salida JSON en las pruebas del autor permite integrarlo en flujos que requieran respuestas parseables, con temperatura baja y `reasoning_effort` ajustado.
- Experimentación con decodificación especulativa: el checkpoint y la configuración MTP documentada sirven para estudiar el impacto de la aceptación de tokens draft en throughput, con la advertencia de que las cifras del autor no son un benchmark controlado.
- Evaluación de cuantización AutoRound: el recetario completo (parámetros, dataset, comando de reproducción) permite reproducir la cuantización y comparar recetas en un modelo MoE multimodal de esta escala.
- Atención al cliente o asistentes conversacionales multi-turno: el contexto largo y la plantilla de chat soportan conversaciones extensas, aunque la ausencia de validación de seguridad y de benchmarks multilingües exige pruebas propias antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta observaciones operativas no controladas: con MTP activo, tasas de aceptación de tokens draft del 54-80% y throughput de generación de 27-30 tokens/s, frente a 16-17 tokens/s sin MTP en ejecuciones previas. Estas cifras se obtuvieron con un límite de salida de 13.000 tokens y no constituyen un benchmark de velocidad reproducible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 62,8 GB en safetensors INT4; con overhead de activaciones y caché KV para contexto largo, se recomienda una GPU de 80 GB (el autor usó una NVIDIA H200 NVL con `--gpu-memory-utilization 0.85`).
- GPU recomendadas: H200 NVL (configuración probada), A100 80 GB y H100 80 GB como alternativas plausibles por memoria; no verificadas por el autor.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB con el contexto completo; requeriría offloading o contextos muy reducidos, no documentado.
- Opciones de despliegue: vLLM con build compatible con Qwen4 y soporte AutoRound/GPTQ, parser de razonamiento `qwen4` y MTP; transformers 5.26.0 como entorno probado. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27-30 tokens/s con MTP y 16-17 tokens/s sin MTP según observaciones del autor, no controladas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-int4-AutoRound (este) | 26,9B en safetensors (35B nominales) | 147.456 | INT4 W4A16 | Apache 2.0 | Publicado, validación limitada |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, 3B activos | no disponible | BF16 | Apache 2.0 | Modelo de referencia |
| Otras cuantizaciones INT4 del mismo base | no disponible | no disponible | INT4 | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La cuantización no elimina los sesgos ni las alucinaciones del modelo base; el autor recomienda validar salidas y hacer pruebas de seguridad específicas antes de desplegar.
- La calibración y validación son exclusivamente textuales: no se ha verificado la precisión multimodal del artefacto cuantizado, pese a que el pipeline declarado es image-text-to-text.
- Las pruebas de validación son cinco comprobaciones cortas de texto; no hay evaluación sistemática de calidad ni comparación con el modelo BF16.
- Las cifras de throughput y aceptación MTP son observaciones operativas con límites de salida distintos entre ejecuciones; no garantizan una mejora de velocidad ni de precisión.
- El límite de 131.072 tokens es compartido entre razonamiento y respuesta final: una respuesta puede agotar el presupuesto antes de producir la contestación.
- El despliegue requiere un build de vLLM específico para Qwen4 y AutoRound/GPTQ, con versiones concretas probadas (Python 3.14.10, PyTorch 2.14.0, transformers 5.26.0); la compatibilidad con otras versiones no está garantizada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el modelo base puede tener sus propias condiciones que no se detallan en la información disponible.
- No hay lista de idiomas soportados ni datos de sesgo por idioma; el único indicio es una prueba con texto en chino.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wenhuach/Qwen4-35B-A3B-int4-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- AutoRound (GitHub): https://github.com/intel/auto-round
- AutoRound PR de soporte de calibración Qwen4: https://github.com/intel/auto-round/pull/2611
- Paper AutoRound: https://arxiv.org/abs/2309.05516
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
