# smrutimishra/NVIDIA-Qwen4-35B-A3B-NVFP4-mtp1207-Basalt

## Resumen

Repositorio de conversión al formato Basalt (`.basalt`) del checkpoint cuantizado en NVFP4 `nvidia/Qwen4-35B-A3B-NVFP4`, que a su vez deriva del modelo base `Qwen/Qwen4-35B-A3B`, un transformer de arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parámetros con unos 2.000 millones de parámetros activos por token. La conversión, publicada por el usuario smrutimishra el 28 de diciembre de 2026, empaqueta las capas densas y las embeddings por capa en `Q8_0` mientras preserva los pesos enrutados en NVFP4 del checkpoint original de NVIDIA.

El rasgo diferencial del paquete es la inclusión de los pesos de Multi-Token Prediction (MTP) denominados `1207`, correspondientes a la revisión del 7 de diciembre de 2026 del cabezal especulativo de Qwen, que sustituyó a los tensores `mtp.*` de la versión inicial del 4 de diciembre para mejorar las tasas de aceptación del borrador y la velocidad de generación a mayor profundidad de decodificación especulativa. Al estar embebidos en el propio archivo `.basalt`, no se necesita un modelo drafter externo.

Es relevante para desarrolladores que despliegan inferencia local: permite ejecutar un MoE de 35B con decodificación especulativa integrada en el motor Basalt, con un único artefacto de aproximadamente 45,7 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, con cabezal MTP integrado |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (aproximadamente 3.000 millones; el repositorio menciona 2B para el cabezal MTP) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 en pesos enrutados; Q8_0 en capas densas; q8_0 en embeddings por capa (PLE) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), ~45,7 GB |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer MoE con 35B de parámetros totales de los que se activan aproximadamente 3B por token. El checkpoint intermedio `nvidia/Qwen4-35B-A3B-NVFP4` aplica cuantización NVFP4 (formato de 4 bits de NVIDIA) a los pesos enrutados. La conversión realizada con `tools/convert/convert.py` (flags `--dense-q8-0 --ple-q q8_0 --workers 10`) mantiene NVFP4 en las capas enrutadas y degrada las capas densas y las embeddings por capa (PLE) a `Q8_0`, un perfil híbrido que reduce el tamaño total a ~45,7 GB sin tocar la precisión de la ruta MoE.

La innovación técnica principal es la inclusión de los pesos MTP `1207` (revisión del 7 de diciembre de 2026) como cabezal de decodificación especulativa dentro del archivo `.basalt`. Esta revisión sustituyó a los tensores publicados el 4 de diciembre y, según la model card, mejora la tasa de aceptación del borrador y la velocidad de generación a mayor profundidad de especulación. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autorregresiva con arquitectura MoE de alta eficiencia (3B activos de 35B).
- Decodificación especulativa integrada mediante cabezal MTP `1207`, sin drafter externo.
- Razonamiento y modo "thinking" con etiquetas think, configurable según el README (sección de settings de reasoning/thinking).
- Muestreo configurable: `temperature`, `top_p`, `top_k`.
- Soporte de cuantización de KV cache configurable en el servidor Basalt.
- Capacidades de tool calling, agentes o multimodalidad: no disponibles en la información proporcionada.

## Casos de uso

- **Inferencia local en una sola GPU**: cargar el archivo `.basalt` en un servidor Basalt con `--drafter mtp` para ejecutar un MoE de 35B con decodificación especulativa activa; adecuado cuando se quiere un modelo grande con huella de activación pequeña (3B) y no se dispone de infraestructura multi-GPU.
- **Generación de texto en producción con baja latencia**: la decodificación especulativa MTP `1207` está diseñada para acelerar la generación respecto a decodificación autoregresiva pura, útil en endpoints de texto donde el throughput importa.
- **Ajuste de contexto y memoria por hardware**: el servidor permite ajustar longitudes de contexto y cuantización de KV cache, lo que encaja en despliegues con presupuesto de VRAM ajustado (por ejemplo, estaciones de trabajo con una RTX 4090 o A6000).
- **Evaluación comparativa de formatos de cuantización**: el perfil mixto NVFP4 (enrutado) + Q8_0 (denso/PLE) sirve como punto de comparación frente a conversiones uniformes GGUF Q4/Q8 del mismo modelo base.
- **Experimentación con decodificación especulativa**: permite medir tasas de aceptación del borrador MTP en distintos valores de profundidad de speculación sin gestionar ficheros de drafter separados.
- **Integración en pipelines de texto con el ecosistema Basalt**: para equipos que ya operan el motor Basalt, el formato `.basalt` evita conversiones adicionales a GGUF/safetensors y mantiene el empaquetado en un solo archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El artefacto pesa aproximadamente 45,7 GB en disco (formato `.basalt`, NVFP4 en pesos enrutados + Q8_0 en densas/PLE); el tamaño real de VRAM en inferencia será igual o ligeramente superior al peso del archivo más el KV cache, dependiendo de la longitud de contexto elegida.
- GPU recomendadas: no disponibles de forma explícita; por tamaño del artefacto (45,7 GB), encaja en GPUs con 48 GB o más (A6000, RTX A6000, L40S, A100 80GB, H100). En GPUs de 24 GB (como RTX 4090) no cabría con la configuración NVFP4/Q8_0 descrita sin cuantización adicional o offload a CPU.
- Cabe en consumer GPU: no con la configuración actual de 45,7 GB; se necesitaría una conversión adicional a formatos GGUF/4-bit para GPUs de gama consumer.
- Opciones de despliegue: motor Basalt (servidor local con `--drafter mtp`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están indicadas en la información disponible.
- Latencia y throughput estimados: no disponibles. Existe una mejora cualitativa documentada por el uso del cabezal MTP `1207`, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| smrutimishra/NVIDIA-Qwen4-35B-A3B-NVFP4-mtp1207-Basalt (este) | 35B MoE (3B activos) | No disponible | Apache 2.0 | Hugging Face, formato `.basalt` |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B MoE | No disponible | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B MoE | No disponible | Apache 2.0 (según el README) | Hugging Face |

No se dispone de modelos comparables externos adicionales en la información suministrada; los dos checkpoints anteriores son la cadena de ascendencia directa del modelo. No se pueden comparar parámetros de rendimiento (benchmarks) porque no hay datos publicados.

## Limitaciones y advertencias

- El repositorio es una conversión de formato (`.basalt`) del checkpoint NVFP4 de NVIDIA; la model card no documenta evaluación de calidad, sesgos ni tasas de alucinación.
- Solo es utilizable en el motor Basalt; no hay confirmación de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- La precisión NVFP4 en pesos enrutados y Q8_0 en densas/PLE es mixta; puede introducir degradaciones frente al modelo base sin cuantizar, aunque no se han publicado mediciones.
- No se documenta la longitud de contexto máxima soportada.
- No se documentan los idiomas soportados.
- La licencia Apache 2.0 se hereda del modelo base, pero el README no detalla restricciones adicionales del proveedor NVFP4.
- El número de descargas es 0 y el modelo fue creado el 28 de diciembre de 2026 (muy reciente), por lo que no hay evidencia de uso en producción.
- El tag `mtp1207` indica dependencia conceptual en la revisión del cabezal MTP del 7 de diciembre de 2026; no se indican requisitos mínimos del motor Basalt para soportar dicho cabezal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/smrutimishra/NVIDIA-Qwen4-35B-A3B-NVFP4-mtp1207-Basalt
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Licencia Apache 2.0: https://apache.org
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
