# raspbfox/tpu-v6e-byte-gpt-pilot

## Resumen

`raspbfox/tpu-v6e-byte-gpt-pilot` es un checkpoint experimental de un GPT a nivel de byte (byte-level) implementado íntegramente en JAX y entrenado desde cero en un único chip Cloud TPU v6e (Trillium). Lo publica el usuario `raspbfox` como parte de un piloto de preentrenamiento cuyo código, registro de entrenamiento y documentación están en el repositorio `skyne98/tpu-v6e-pretrain-pilot`. El objetivo no es ofrecer un modelo de producción, sino demostrar y documentar el flujo completo de preentrenamiento en TPU v6e con JAX: carga de datos, bucle de entrenamiento, métricas y exportación de pesos.

El modelo tiene 11 millones de parámetros, 6 capas y dimensión oculta 384, y se entrenó durante 2000 pasos sobre los primeros 64 MiB del split de entrenamiento de `roneneldan/TinyStories`. La loss bajó de 5,6828 a 1,1517 y se midió un throughput de 918.253 tokens/s tras el warm-up. Al ser un piloto corto y a nivel de byte, su utilidad práctica es limitada: sirve como referencia reproducible de infraestructura y como base para experimentos, no como asistente general.

Su relevancia ahora es de tipo metodológico: los checkpoints de pilotos en TPU v6e con JAX son escasos y este publica pesos, métricas y código de carga, lo que facilita reproducir y comparar configuraciones de entrenamiento en hardware Trillium.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT, a nivel de byte (byte-level), implementado en JAX |
| Parametros totales | 11 M (6 capas, d_model = 384) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento, sin variantes cuantizadas publicadas) |
| Idiomas soportados | inglés (en); al ser byte-level, el vocabulario cubre cualquier byte, pero el entrenamiento es solo en inglés |
| Licencia | MIT |
| Formato de pesos | `pilot_params.npz` (43 MB), árbol de parámetros JAX aplanado en orden de inicialización; requiere `jax.tree_util.tree_unflatten` |

## Arquitectura y entrenamiento

Se trata de un GPT decoder-only estándar con 6 capas y dimensión 384, operando sobre bytes en lugar de tokens subword. El preentrenamiento se ejecutó desde cero durante 2000 pasos en un solo chip Cloud TPU v6e (Trillium) usando JAX. El dataset es `roneneldan/TinyStories`, concretamente los primeros 64 MiB del split de entrenamiento. La loss registrada pasó de 5,6828 a 1,1517, y el throughput medido tras el warm-up fue de 918.253 tokens/s.

No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones, ni innovaciones como decodificación especulativa o atención lineal. El checkpoint se acompaña de `pilot_metrics.json` con las métricas del entrenamiento y de un script `generate_sample.py` en el repositorio de GitHub para cargar los pesos y generar muestras.

## Capacidades

- Generación de texto a nivel de byte en inglés, limitada a historias cortas y sencillas por el corpus de entrenamiento (TinyStories).
- Modelado de lenguaje autoregresivo; no consta ajuste instructivo ni modo de razonamiento.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe no disponible: el entrenamiento es exclusivamente en inglés, aunque el vocabulario byte-level podría representar otros alfabetos.
- Sin capacidades de visión, audio ni modalidades adicionales.

## Casos de uso

- Reproducción de experimentos de preentrenamiento en TPU v6e: el checkpoint y el repositorio permiten validar el pipeline completo (carga de datos, bucle de entrenamiento JAX, exportación de pesos) y comparar configuraciones con una referencia conocida.
- Docencia y formación sobre modelos de lenguaje: un GPT de 11 M parámetros a nivel de byte es manejable para explicar tokenización byte-level, atención y entrenamiento en accelerator sin necesidad de infraestructura grande.
- Pruebas de infraestructura JAX/TPU: sirve para verificar versiones de JAX, drivers de TPU y utilidades de carga de pesos (`tree_unflatten`) antes de lanzar entrenamientos mayores.
- Generación de texto sintético simple para tests: con TinyStories produce frases cortas y coherentes en inglés útil para pruebas de pipelines de inferencia o de formateo de datos.
- Benchmark de throughput en Trillium: el valor medido de 918.253 tokens/s tras warm-up puede usarse como línea base para comparar configuraciones de batch, precisión y paralelismo.
- Estudio de curvas de pérdida en entrenamientos cortos: `pilot_metrics.json` permite analizar la evolución 5,6828 → 1,1517 y calibrar expectativas de convergencia en 2000 pasos.
- Prototipado de modelos byte-level: base para experimentar con arquitecturas o hiperparámetros alternativos sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento proporcionado es la evolución de la loss (5,6828 → 1,1517 en 2000 pasos) y un throughput medido de 918.253 tokens/s tras el warm-up en un Cloud TPU v6e.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 11 M parámetros y los pesos ocupan 43 MB en el fichero `.npz`, por lo que cabe holgadamente en cualquier GPU de consumo; no se han publicado mediciones de VRAM.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) es suficiente. El entrenamiento se realizó en un Cloud TPU v6e (Trillium).
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: el checkpoint está en formato JAX (`.npz`), por lo que la carga natural es JAX/Flax con `tree_unflatten`; no se han publicado conversiones a GGUF, safetensors ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: en entrenamiento se midió 918.253 tokens/s en TPU v6e tras warm-up; no hay datos de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| raspbfox/tpu-v6e-byte-gpt-pilot | 11 M | no disponible | MIT | Hugging Face (`.npz`) | Byte-level, entrenado 2000 pasos en TinyStories (64 MiB) |
| Karpathy nanoGPT (referencia TinyStories) | ~10-15 M | configurable | MIT (código) | GitHub | Entrenamiento en GPU, token-level o byte-level según configuración; sin checkpoint publicado aquí |
| TinyStories GPT-2 pequeños (variantes de la comunidad) | 10-125 M | 512-1024 | variable | Hugging Face | Entrenados en TinyStories; token-level con tokenizer BPE |

La comparación cuantitativa con esos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Piloto corto: 2000 pasos sobre los primeros 64 MiB de TinyStories; no es un modelo de propósito general ni un benchmark sostenido.
- Entrenamiento a nivel de byte: las secuencias son más largas en tokens que con tokenizer BPE, lo que limita el alcance efectivo de contexto.
- Solo inglés y dominio muy restringido (historias infantiles simples); no se espera coherencia en otros dominios.
- Sin ajuste instructivo ni de seguridad: puede generar contenido incoherente o inapropiado; no debe usarse en producción sin evaluación adicional.
- Riesgo de alucinación alto por tamaño y datos de entrenamiento.
- Licencia MIT: permite uso comercial, pero no se ofrece garantía ni soporte.
- Formato de pesos específico de JAX (`.npz` con árbol aplanado): requiere código propio para cargarlo; no hay conversión publicada a formatos estándar de inferencia.
- No se documentan sesgos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/raspbfox/tpu-v6e-byte-gpt-pilot
- Repositorio de código y documentación: https://github.com/skyne98/tpu-v6e-pretrain-pilot
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
