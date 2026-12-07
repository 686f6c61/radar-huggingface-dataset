# PurpleYoba/qwen4-35b-a3b-uncensored-dealignai-ud-q4-k-xl

## Resumen

Qwen4-35B-A3B-uncensored-dealignai-ud-q4-k-xl es una cuantización GGUF en 4 bits del modelo Qwen4-35B-A3B de Alibaba, modificado por DealignAI para eliminar los mecanismos de rechazo (refusal removal) y reempaquetado por PurpleYoba en el formato UD-Q4_K_XL de Unsloth. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 56.376.690.560 parámetros totales, del que solo se activa una fracción por token (A3B indica aproximadamente 3.000 millones de parámetros activos). El autor del reempaquetado no ha entrenado ni editado nada: se limita a trasplantar los bytes Q8_0 de DealignAI sobre el archivo de Unsloth.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de edición de pesos orientada a la eliminación de rechazos, una práctica de investigación activa. Por otro, es un ejemplo de cadena de custodia entre tres repositorios (Qwen, DealignAI, Unsloth) y un cuarto que solo recompone tensores, con registros de build verificables. El propio autor declara el archivo como no testeado: no hay mediciones de rechazos, benchmarks ni deriva respecto al original.

La licencia es un punto crítico: DealignAI Community Model License v0.3 prohíbe explícitamente el servicio de inferencia alojada a terceros, lo que descarta su uso en productos públicos sin control de contenido. El modelo está pensado para investigación sobre edición de modelos y para uso local por parte de quien aplique su propia política de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), con bloque de predicción multi-token (MTP) heredado de Qwen4 |
| Parametros totales | 56.376.690.560 |
| Parametros activos | aproximadamente 3.000 millones (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (4 bits, layout Unsloth); tensores editados conservados en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | DealignAI Community Model License v0.3 (contribuciones de DealignAI); Apache-2.0 para los pesos upstream de Qwen |
| Formato de pesos | GGUF en dos shards (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones activos por token. La model card menciona tensores característicos de arquitecturas híbridas con estado (SSM): `ssm_out`, `ffn_down_shexp` y `attn_output` aparecen como "dense residual writers" en las capas 10 a 34, lo que sugiere una combinación de atención y capas con estado recurrente, aunque la información disponible no detalla la proporción ni el diseño exacto. El archivo conserva el bloque de predicción multi-token (MTP) original de Qwen4 procedente del archivo de Unsloth.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La edición de DealignAI consiste en una modificación directa de pesos (weight edit) sobre los tensores residuales densos de las capas 10 a 34; no se documenta el método exacto de eliminación de rechazos. PurpleYoba no reentrena ni recuantiza: compara tensor a tensor el archivo Q8_0 de DealignAI con el Qwen4 original del mismo tipo, identifica los tensores modificados y copia sus bytes Q8_0 sin cambios sobre el archivo UD-Q4_K_XL de Unsloth, que ya almacenaba esos tensores en Q8_0. El resto de tensores son de Unsloth byte a byte, y el shard 2 es el "engram shard" de Unsloth sin modificar.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Capacidad de mixture-of-experts con aproximadamente 3.000 millones de parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño total.
- Predicción multi-token (MTP) conservada del archivo de Unsloth, potencialmente útil para decodificación especulativa.
- Ejecución local mediante llama.cpp con soporte `qwen4exp`.
- Comportamiento sin rechazos: el modelo puede responder a peticiones que el modelo base rechazaría.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre eliminación de rechazos: comparar las respuestas de este archivo con el Qwen4-35B-A3B original para medir qué tipos de peticiones deja de rechazar la edición de DealignAI y con qué coste en calidad.
- Estudio de edición de pesos: usar los registros de build (`build/q3-diff.json`, `build/manifest.json`) para reproducir el trasplante de tensores entre cuantizaciones y analizar qué capas concentran los cambios.
- Evaluación de cadenas de custodia en cuantizaciones: verificar que solo los tensores modificados difieren del archivo de Unsloth, como hace `build/q3-check.json`, y contrastar con el Q8_0 de referencia.
- Despliegue local con política de contenido propia: un investigador puede ejecutar el modelo en su máquina con llama.cpp y aplicar su propio filtrado externo, dado que la licencia permite uso local pero no servicio a terceros.
- Análisis de deriva de cuantización: comparar la perplejidad o la divergencia KL de este archivo frente al Q8_0 de DealignAI en WikiText-2, una vez que el autor complete la ejecución fallida.
- Experimentación con decodificación especulativa: aprovechar el bloque MTP heredado para probar técnicas de predicción multi-token en llama.cpp con soporte `qwen4exp`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que el archivo está sin testear: no ha medido rechazos, benchmarks ni deriva, y la primera ejecución de divergencia KL frente al Q8_0 de DealignAI falló por un error en el script, sin lectura válida. Las cifras que pudiera publicar DealignAI corresponden a sus propias cuantizaciones y no describen este archivo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 36,2 GB en dos shards (24.719.106.144 y 11.520.258.240 bytes). Con overhead de contexto y caché KV, se recomienda al menos 40 GB de VRAM o memoria unificada para carga completa.
- GPU recomendadas: A100 80 GB, H100 80 GB o cualquier GPU con 48 GB o más para margen de contexto. Una RTX 4090 de 24 GB no permite cargar el modelo completo en VRAM.
- Cabe en GPU de consumo: no de forma completa. Sería necesario descargar capas a RAM del sistema (offload parcial) o usar memoria unificada en Apple Silicon con 48 GB o más.
- Opciones de despliegue: llama.cpp con soporte `qwen4exp` mediante `llama-server`; se carga el shard 1 y llama.cpp localiza el shard 2 en el mismo directorio. No se documenta compatibilidad con vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-dealignai-ud-q4-k-xl (este) | 56.376.690.560 | ~3.000 M | no disponible | DealignAI v0.3 + Apache-2.0 upstream | GGUF UD-Q4_K_XL |
| Qwen/Qwen4-35B-A3B (base) | 56.376.690.560 | ~3.000 M | no disponible | Apache-2.0 | safetensors, GGUF |
| dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF | 56.376.690.560 | ~3.000 M | no disponible | DealignAI v0.3 + Apache-2.0 upstream | GGUF Q8_0 |
| unsloth/Qwen4-35B-A3B-GGUF | 56.376.690.560 | ~3.000 M | no disponible | Apache-2.0 | GGUF UD-Q4_K_XL |

Los tres derivados comparten el mismo modelo base y, por tanto, el mismo tamaño y número de parámetros activos. La diferencia está en la edición de pesos (solo DealignAI y este archivo), la cuantización (Q8_0 frente a UD-Q4_K_XL) y la licencia (DealignAI añade restricciones sobre inferencia alojada). No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Archivo no testeado: el autor no ha medido rechazos, benchmarks ni deriva respecto al original, y no ha ejecutado una conversación de prueba. Debe tratarse como experimento, no como release validado.
- La licencia DealignAI Community Model License v0.3 reserva la inferencia alojada: no permite servir el modelo a terceros, ni de pago ni gratuito. Los pesos upstream de Qwen siguen bajo Apache-2.0 y ambas licencias aplican.
- Riesgo de respuestas dañinas: el modelo puede atender peticiones perjudiciales; no es apto para productos públicos sin moderación externa.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar el comportamiento multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con ventanas largas.
- Dependencia de un fork de llama.cpp con soporte `qwen4exp`; no se documenta compatibilidad con otros motores de inferencia.
- La edición de DealignAI se concentra en tensores de las capas 10 a 34; no se documenta el impacto sobre la coherencia general ni sobre tareas de razonamiento.
- El bloque MTP conservado es el stock de Qwen4, no el head propio de DealignAI, que se distribuye como archivo separado en su repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-dealignai-ud-q4-k-xl
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición uncensored de DealignAI: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Licencia DealignAI v0.3: archivo `LICENSE` en el repositorio
- Licencia upstream Apache-2.0: archivo `LICENSE.upstream` en el repositorio
