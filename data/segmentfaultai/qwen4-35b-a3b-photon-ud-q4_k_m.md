# SegmentfaultAI/Qwen4-35B-A3B-PHOTON-UD-Q4_K_M

## Resumen

Qwen4-35B-A3B-PHOTON-UD-Q4_K_M es un checkpoint experimental publicado por SegmentfaultAI que aplica una transferencia de arquitectura PHOTON, sin entrenamiento adicional, sobre la cuantizacion UD-Q4_K_M de Qwen4-35B-A3B generada por Unsloth. El modelo base es un transformer de tipo MoE (mezcla de expertos) de 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, distribuido bajo licencia Apache 2.0. La propuesta del autor no es mejorar el modelo, sino explorar una reorganizacion del flujo residual en chunks de cuatro tokens con estados comprimidos entre capas.

El artefacto conserva los 912 tensores originales del GGUF de Unsloth con sus tipos de cuantizacion y bytes intactos, y anade tres tensores PHOTON nuevos (proyeccion de chunk, transformacion de condicionamiento y estado inicial). Estos parametros no han recibido entrenamiento: la proyeccion arranca como una media, la transformacion como una identidad y el estado inicial como ceros. El resultado es un checkpoint estructural, no un modelo listo para produccion.

La relevancia es, por tanto, de investigacion en arquitecturas, no de uso practico. El propio autor documenta que la prueba de humo de generacion no acredita calidad linguistica ni preserva los benchmarks del modelo base, y que el runner de referencia solo implementa generacion greedy en CPU. Stock llama.cpp, Ollama y LM Studio no reconocen la arquitectura `qwen4photon` sin soporte de grafo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con transferencia PHOTON (chunk projection de 4 tokens, capas 3-20 sobre representaciones comprimidas, capas 21-40 decodifican el chunk) |
| Parametros totales | 35B (heredados del modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (A3B, heredado del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_M (dynamic quantization de Unsloth); los 912 tensores de entrada conservan sus tipos y bytes originales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runner de referencia en Python sobre CPU) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. Sobre el se aplica una reorganizacion PHOTON: las dos primeras capas procesan los tokens originales, incluida la tabla de lookup de n-gramas aprendida; una proyeccion de chunk de cuatro tokens comprime cada flujo residual; las capas 3 a 20 operan sobre representaciones comprimidas; y las capas 21 a 40 decodifican el chunk actual condicionadas al ultimo estado grueso completado. La generacion recursiva avanza la cache superior con estados reconstruidos en los limites de chunk.

No hay entrenamiento en esta transferencia. Los tres tensores PHOTON nuevos se inicializan de forma trivial (media, identidad, ceros) y no reciben ajuste posterior. No se documenta RLHF, DPO ni etapa de alineamiento especifica para este checkpoint; cualquier alineamiento procede del modelo base Qwen4-35B-A3B. El autor menciona que el archivo incluye el tronco linguistico, la tabla de n-gramas y los pesos MTP suministrados, pero la decodificacion MTP y las entradas de imagen no estan soportadas por el runner de referencia.

## Capacidades

- Generacion de texto greedy en CPU mediante el runner `qwen4_photon.py`; es la unica modalidad verificada.
- Carga del GGUF por memory-mapping, con capas densas en FP32 y expansion bajo demanda de expertos seleccionados y filas de embedding.
- Tokenizer embebido en el propio GGUF.
- Decodificacion MTP: no soportada por el runner de referencia.
- Entradas de imagen: no soportadas por el runner de referencia.
- Tool calling / function calling: no disponible en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion de arquitecturas de compresion de estado: el checkpoint permite reproducir el experimento PHOTON y medir como afecta la proyeccion de chunk de cuatro tokens a la perplejidad frente al modelo base sin modificar.
- Validacion de exportadores GGUF: el script `convert_unsloth_qwen4.py` verifica digests SHA-256 de los shards de entrada y copia pesos cuantizados directamente, util para auditar pipelines de conversion.
- Pruebas de runner en CPU: el runner de referencia sirve para validar el layout de tensores, el memory-mapping y la expansion bajo demanda de expertos en entornos sin GPU.
- Analisis de inicializaciones triviales en MoE: comparar el efecto de proyeccion media, transformacion identidad y estado cero frente a alternativas entrenadas en tareas controladas.
- Docencia sobre cuantizacion dinamica: el artefacto ilustra como se conservan tipos y bytes de 912 tensores tras una reordenacion arquitectonica.
- Reproducibilidad de artefactos: `verification.json` recoge prompt exacto, IDs de tokens generados, continuacion decodificada, tipos de tensor, tamano y SHA-256, lo que facilita replicar el chequeo estructural en otro hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor senala explicitamente que la prueba de humo de generacion no establece calidad linguistica ni preserva las puntuaciones del modelo base. En la prueba de release, el prompt `The capital city of Japan is` genero ocho tokens sin nombrar Tokio ni formar una respuesta coherente.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica al runner de referencia, que ejecuta en CPU; el repo ocupa 35,3 GB y los dos shards de entrada suman 35,18 GB.
- GPU recomendadas: no disponibles; el runner documentado es CPU-only con PyTorch 2.15.0 en modo CPU.
- Cabe en GPU de consumo: no verificado; requeriria soporte de grafo `qwen4photon` en llama.cpp, Ollama o LM Studio, que no existe en la version actual.
- Opciones de despliegue: runner propio `qwen4_photon.py` con `qwen4_gguf_layout.py`, Python 3.11 de 64 bits, `torch==2.15.0` (CPU), `transformers==5.26.0` y `gguf==0.19.0`; se recomienda SSD por el memory-mapping.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PHOTON-UD-Q4_K_M | 35B totales, ~3B activos | no disponible | Experimental, sin entrenamiento PHOTON | Apache 2.0 | GGUF con runner CPU propio |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Modelo de referencia con pesos completos | Apache 2.0 | Hugging Face, ecosistema estandar |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | no disponible | Cuantizacion dinamica UD-Q4_K_M | Apache 2.0 | GGUF compatible con llama.cpp |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: la proyeccion, el condicionamiento y el estado inicial son inicializaciones triviales, por lo que la calidad del texto no esta garantizada.
- El autor documenta una limitacion de calidad observada: el prompt de prueba no produce una respuesta coherente ni nombra Tokio.
- No preserva los benchmarks del modelo base Qwen4-35B-A3B.
- El runner de referencia solo hace generacion greedy y no soporta decodificacion MTP ni entradas de imagen.
- Stock llama.cpp, Ollama y LM Studio requieren soporte de grafo para la arquitectura `qwen4photon`, inexistente en la actualidad.
- Sesgos conocidos: no documentados en la informacion disponible; al no haber entrenamiento adicional, los sesgos heredados del modelo base no estan caracterizados en esta ficha.
- Riesgo de alucinacion: elevado en la practica, dado que la generacion no supera una prueba basica de coherencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de validacion desaconsejan cualquier despliegue en produccion.
- Idiomas soportados: no disponibles; no se ha verificado comportamiento multilingue.
- Longitud de contexto: no disponible; el modelo base no la documenta en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SegmentfaultAI/Qwen4-35B-A3B-PHOTON-UD-Q4_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Shards UD-Q4_K_M de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-Q4_K_M
- Revision del modelo base usada en la conversion: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Verificacion estructural: https://huggingface.co/SegmentfaultAI/Qwen4-35B-A3B-PHOTON-UD-Q4_K_M/blob/main/verification.json
- Licencia: https://huggingface.co/SegmentfaultAI/Qwen4-35B-A3B-PHOTON-UD-Q4_K_M/blob/main/LICENSE
