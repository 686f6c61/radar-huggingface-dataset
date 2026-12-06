# quasar529/qwen3-8b-ar-uniform-sft35b

## Resumen

Qwen3-8b-ar-uniform-sft35b es un checkpoint de investigación publicado por el usuario quasar529 sobre la base de Qwen3-8B, un transformer denso de 8.190.735.360 parámetros. El modelo parte de un ajuste previo (CPT60B) y ha sido sometido a un SFT conjunto (joint AR + uniform diffusion) consumiendo 35.000.609.510 tokens de instrucciones. Se trata de un experimento de entrenamiento más que de un modelo listo para producción: el autor pausa deliberadamente el entrenamiento en el paso 18.751 de un calendario completo de 22.514 actualizaciones.

La propuesta técnica es híbrida: combina decodificación autorregresiva (AR) con decodificación por difusión uniforme. El objetivo es explorar si un modelo de lenguaje denso puede generar texto mediante ambos paradigmas sin perder la calidad del AR clásico. El entrenamiento se realizó en 128 GPUs GH200 (32 nodos) con Megatron, y el repositorio incluye tanto los pesos BF16 en safetensors para Transformers como el checkpoint distribuido original con estado del optimizador.

Es relevante para investigadores interesados en alternativas a la generación autorregresiva, en la conversión fiel de checkpoints Megatron a Hugging Face y en la evaluación de decodificación por difusión en modelos de escala 8B. No es un modelo orientado a despliegue comercial ni a benchmarks de referencia: el propio autor declara que no reclama reproducción de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) con SFT conjunto AR + difusión uniforme; entrenado con Megatron |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) para Transformers; checkpoint Megatron distribuido con optimizador y RNG por rango en `training-checkpoint/iter_0018751/` |
| Modelo base | quasar529/qwen3-8b-ar-uniform-cpt60b |
| Tokens de SFT | 35.000.609.510 |
| Paso de checkpoint | 18.751 (calendario completo: 22.514 actualizaciones) |
| Hardware de entrenamiento | 128 GPUs GH200 (32 nodos) |
| Tamano del repositorio | 131,1 GB |
| EOS de SFT | `<|im_end|>` (token 151645) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8B parámetros heredado de Qwen3-8B, sobre el que se aplica un SFT conjunto que combina objetivos autorregresivos y de difusión uniforme. La parte de difusión no es un módulo separado: comparte pesos con el modelo AR, y la decodificación por difusión requiere un layout de atención y un sampler personalizados. El entrenamiento se realizó con Megatron en 128 GH200, lo que indica un régimen de entrenamiento distribuido con paralelismo de tensor (el checkpoint original se referencia como TP4).

El SFT consumió 35.000 millones de tokens de instrucciones, partiendo del checkpoint CPT60B del mismo autor. No se documenta la composición del dataset, ni si hubo RLHF/DPO, ni la mezcla de datos. El autor indica que el entrenamiento se pausó intencionadamente en el paso 18.751, por debajo del calendario completo (22.514 actualizaciones), por lo que el modelo no ha completado su schedule. La exportación a Transformers se validó con una puerta de conversión: TV máxima de probabilidad < 1e-4, argmax idéntico en todas las posiciones probadas y continuaciones greedy idénticas en FP32 en 3 prompts de hasta 32 tokens. Es una verificación acotada de conversión, no una evaluación de calidad.

## Capacidades

- Generación de texto autorregresiva estándar mediante `generate()` de Transformers, con el formato ChatML probado en la model card.
- Decodificación por difusión uniforme y decodificación híbrida AR + difusión, disponibles solo con el layout de atención y el sampler personalizados (no activados por `from_pretrained`).
- Modo de razonamiento controlable mediante las etiquetas think y el modificador `/no_think` en el prompt, heredado del formato de Qwen3.
- Conversión fiel verificada entre el checkpoint Megatron original y la exportación BF16 a Transformers.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo específico en la información disponible.

## Casos de uso

- Investigación en decodificación por difusión: comparar la calidad y diversidad de la generación AR frente a la difusión uniforme y la híbrida sobre el mismo modelo, usando el sampler personalizado y el layout de atención incluidos en el repositorio.
- Estudio de conversión Megatron a Transformers: el repositorio incluye `provenance/sft35b-export-parity.json` con entradas, resultados por sonda y tokens generados, útil como referencia para validar pipelines de conversión de checkpoints distribuidos.
- Reproducción de experimentos de SFT conjunto: el checkpoint con estado del optimizador y RNG por rango permite reanudar o inspeccionar el entrenamiento en un entorno Megatron con el mismo world size.
- Evaluación de modelos parcialmente entrenados: al estar pausado en el paso 18.751 de 22.514, sirve para estudiar el efecto del número de actualizaciones en la calidad final.
- Generación de texto con formato ChatML: para pruebas controladas de prompts con etiquetas think y `/no_think` en tareas de razonamiento sencillo, como el ejemplo de suma de la model card.
- Análisis de integridad de artefactos: los ficheros `source-manifest.json`, `verification.json` y `hf-verification.json` permiten auditar hashes SHA256 y tamaños de los pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no reclama reproducción de benchmarks y que la verificación de exportación es una comprobación acotada de conversión, no una evaluación de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para pesos (8,19B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contextos moderados.
- GPU recomendadas: GH200 (entorno en el que se validó la exportación), A100 40/80 GB, H100 80 GB. Para consumer, una RTX 4090 (24 GB) puede alojar los pesos en BF16, aunque el margen para contexto largo es limitado.
- Cuantización a 8 bits o 4 bits reduciría el requisito a unos 8 GB o 4-5 GB respectivamente, pero no se documentan ficheros cuantizados en el repositorio.
- Despliegue: Transformers con `from_pretrained` para decodificación AR estándar. La decodificación por difusión requiere el layout de atención y el sampler personalizados, no soportados por `from_pretrained` por sí solo.
- No se documentan latencia ni throughput estimados.
- Advertencia de descarga: un `snapshot_download` completo incluye el checkpoint del optimizador (131,1 GB en total); conviene restringir `allow_patterns` si solo se necesitan los pesos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quasar529/qwen3-8b-ar-uniform-sft35b | 8,19B | no disponible | AR + difusión uniforme (investigación) | Apache 2.0 | Hugging Face, 70 descargas |
| Qwen3-8B (base original) | ~8B | no disponible en esta ficha | Transformer denso AR | Apache 2.0 | Hugging Face, ampliamente usado |
| quasar529/qwen3-8b-ar-uniform-cpt60b | ~8B | no disponible | CPT previo del mismo autor | Apache 2.0 (según tag) | Hugging Face |

La comparación con alternativas de decodificación por difusión para lenguaje (por ejemplo, modelos de difusión de texto de escala similar) no está disponible en la información proporcionada. El modelo base Qwen3-8B es la referencia natural, pero no se aportan métricas comparativas de calidad.

## Limitaciones y advertencias

- Checkpoint de investigación pausado en el paso 18.751 de 22.514: el modelo no ha completado su calendario de entrenamiento y su calidad final puede ser inferior a la prevista.
- El autor no reclama reproducción de benchmarks; no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni tareas similares.
- La decodificación por difusión e híbrida no funciona con `from_pretrained` solo: requiere layout de atención y sampler personalizados, lo que limita su uso fuera del entorno de investigación del autor.
- No se ha probado la carga en servidor nuevo ni la reanudación con world size distinto para el checkpoint Megatron.
- La paridad de la exportación se verificó en GH200 con Transformers estándar; no se promete igualdad bit a bit ni de trayectoria entre precisiones, kernels y hardware.
- Los datos de entrenamiento no se redistribuyen, lo que impide auditar la composición del dataset y los posibles sesgos.
- No se documentan idiomas soportados ni capacidades multilingües; el formato ChatML probado está en inglés.
- Riesgo de alucinación no cuantificado: al no haber evaluación, no hay estimaciones de fiabilidad.
- El repositorio contiene estado de entrenamiento basado en pickle; no debe cargarse sin confiar en el origen.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación y la falta de evaluación desaconsejan producción sin validación propia.
- Solo 70 descargas y 1 like: comunidad mínima, sin soporte ni mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quasar529/qwen3-8b-ar-uniform-sft35b
- Modelo base (CPT60B): https://huggingface.co/quasar529/qwen3-8b-ar-uniform-cpt60b
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
