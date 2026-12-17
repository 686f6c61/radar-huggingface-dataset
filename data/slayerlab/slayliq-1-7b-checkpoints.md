# SlayerLab/SlayLiq-1.7B-checkpoints

## Resumen

SlayLiq 1.7B es un modelo de lenguaje de tipo causal (causal-lm) de 1.700 millones de parametros entrenado desde inicializacion aleatoria por SlayerLab sobre la arquitectura y el tokenizador LFM3 de Liquid AI, utilizando el corpus Fabryka AI. El repositorio no contiene un modelo final, sino un archivo de checkpoints intermedios de preentrenamiento en formato safetensors, sin estado del optimizador, publicados a medida que avanza el entrenamiento. El run sigue activo y se documenta publicamente en Fabryka Track.

Cada checkpoint corresponde a un numero de actualizacion (step) concreto e incluye el numero de tokens de entrenamiento consumidos hasta ese punto. La primera fase de preentrenamiento emplea una ventana de contexto de 4.096 tokens y 262.080 tokens de entrenamiento por actualizacion. El checkpoint mas avanzado publicado en la informacion disponible llega al step 56.501, con 14.807.782.080 tokens procesados.

Su relevancia es fundamentalmente de investigacion: permite estudiar la evolucion de las curvas de aprendizaje de una arquitectura LFM3 a lo largo de 56.000 actualizaciones, con verificacion criptografica de cada export (SHA-256) y trazabilidad del manifiesto de datos. No es un modelo listo para produccion ni para uso comercial, ya que no se ha declarado licencia de pesos y el entrenamiento sigue en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid AI LFM3 (causal-lm), configuracion upstream sin modificar |
| Parametros totales | 1,7B (1.700 millones, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens en la primera fase de preentrenamiento |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que no se ha declarado licencia de pesos) |
| Formato de pesos | safetensors (`model.safetensors` por checkpoint) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LFM3 de Liquid AI, tomada de una release fijada (pinned) cuyo `config.json` se redistribuye sin modificar. El codigo del modelo y el tokenizador no se redistribuyen en este repositorio: provienen de la release upstream y se referencian en la guia de entrenamiento (`TRAINING.md`). El modelo se entrena desde inicializacion aleatoria (from scratch), no mediante fine-tuning de un modelo preexistente.

El entrenamiento avanza en actualizaciones (updates) con 262.080 tokens por update en la primera fase, con checkpoints planificados cada 2.000 updates y al final de cada paquete de datos. El corpus utilizado es Fabryka AI. No se documenta en la informacion disponible el numero total de tokens del dataset, su composicion, ni si existe una fase de RLHF, DPO o ajuste por instrucciones; el repositorio corresponde exclusivamente a preentrenamiento. Cada checkpoint incluye un `checkpoint.json` con el numero de update, los tokens de entrenamiento, el checksum del checkpoint de entrenamiento y el manifiesto del paquete de datos de origen, lo que permite auditar la procedencia de los datos.

## Capacidades

- Generacion de texto autoregresiva como modelo base de preentrenamiento (causal-lm).
- Capacidad de continuacion de texto y modelado de lenguaje; no hay evidencia de ajuste por instrucciones ni de modo conversacional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Trazabilidad y reproducibilidad: checkpoints con checksums SHA-256 verificados tras descarga anonima, util para estudios de dinamica de entrenamiento.

## Casos de uso

- Estudio de curvas de aprendizaje: comparar el checkpoint step-002000 con el step-056501 para medir como evoluciona la perplejidad y la calidad de generacion a lo largo de 14.800 millones de tokens, gracias a la granularidad de checkpoints cada 2.000 updates.
- Investigacion de la arquitectura LFM3: analizar el comportamiento de una implementacion LFM3 entrenada desde cero sobre un corpus concreto, sin depender de los pesos publicados por Liquid AI.
- Reproduccion y auditoria de datos: usar `checkpoint.json` y `SHA256SUMS` para verificar que un checkpoint concreto corresponde al manifiesto de datos declarado, en estudios de contaminacion o de procedencia de datasets.
- Analisis de estabilidad del entrenamiento: detectar divergencias, picos de loss o cambios de regimen comparando checkpoints consecutivos de una misma run.
- Punto de partida para experimentos de continuacion: reanudar el preentrenamiento desde un checkpoint intermedio (por ejemplo, step-020000) con un corpus distinto para estudiar efectos de dominio.
- Docencia y formacion: ilustrar en cursos de LLM como se estructura un archivo de checkpoints de preentrenamiento con verificacion criptografica y metadatos de datos.
- No es adecuado para despliegue en atencion al cliente, generacion de codigo en produccion ni pipelines de agentes, al tratarse de checkpoints intermedios sin ajuste y sin licencia declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamano (1,7B parametros) en FP16/BF16 se situaria en torno a 3,4-4 GB de pesos, y en cuantizacion de 8 bits alrededor de 1,7-2 GB, pero son estimaciones genericas y no datos publicados para este modelo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 8 GB o mas en BF16 y en 4-6 GB con cuantizacion, pero no hay confirmacion del autor.
- Opciones de despliegue: el repositorio declara `transformers` como libreria y etiqueta `endpoints_compatible`; no se documentan recetas para vLLM, llama.cpp, Ollama o TGI. Al ser checkpoints de preentrenamiento sin tokenizador redistribuido, es necesario obtener el codigo y el tokenizador de la release upstream de LFM3.
- Latencia y throughput estimados: no disponible.
- Nota de almacenamiento: el repositorio completo ocupa 456,4 GB, por lo que descargar todos los checkpoints exige un volumen de disco muy superior al de un unico checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlayLiq 1.7B (checkpoints) | 1,7B | 4.096 tokens (fase 1) | Preentrenamiento en curso | No declarada | Hugging Face, checkpoints intermedios |
| Liquid AI LFM3 (upstream) | no disponible en la informacion | no disponible | Modelo publicado por Liquid AI | Segun release upstream | Release upstream referenciada |
| Alternativas de ~1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El entrenamiento esta en curso: los checkpoints publicados son intermedios y no representan un modelo final.
- No se ha declarado licencia de pesos, por lo que no hay autorizacion explicita para uso comercial ni para redistribucion.
- Es un modelo base de preentrenamiento: no ha pasado por ajuste por instrucciones ni por RLHF/DPO, por lo que no cabe esperar comportamiento de asistente.
- Ventana de contexto limitada a 4.096 tokens en la primera fase, insuficiente para tareas de contexto largo.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- El codigo del modelo y el tokenizador no se redistribuyen en el repositorio; hay que obtenerlos de la release upstream, lo que anade una dependencia externa.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- El repositorio ocupa 456,4 GB; la descarga completa es costosa en ancho de banda y almacenamiento.
- Los intervalos planificados de checkpoint no garantizan que exista un export: solo estan disponibles los listados en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SlayerLab/SlayLiq-1.7B-checkpoints
- Modelo base referenciado: https://huggingface.co/SlayerLab/SlayLiq-1.7B
- Guia de entrenamiento: https://huggingface.co/SlayerLab/SlayLiq-1.7B/blob/main/TRAINING.md
- Seguimiento del run en Fabryka Track: https://track.fabryka.ai/run/cae2b994-bb3f-52bb-9bf4-d5d5ae5e16f8
