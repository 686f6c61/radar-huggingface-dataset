# OpenMOSS-Team/ETA-RL-27B-DSpine

## Resumen

ETA-RL-27B-DSpine es un modelo borrador (*draft model*) para decodificacion especulativa en el ecosistema OpenETA, publicado por OpenMOSS-Team y disenado para emparejarse con el modelo objetivo OpenMOSS-Team/ETA-RL-27B (checkpoint RL Step 436). No es un modelo generativo autonomo: su funcion es proponer secuencias de tokens candidatas que el modelo objetivo verifica en paralelo, de modo que la salida final coincide con la distribucion del modelo objetivo (verificacion sin perdidas) mientras se reduce la latencia de decodificacion.

Tecnicamente implementa la arquitectura `DSpineDraftModel` con `block_size=16`, en BF16 y un unico shard `model.safetensors` de aproximadamente 3,8 GiB. Pese a la nomenclatura "27B" (heredada del modelo objetivo), el checkpoint contiene 2.025.912.064 parametros (~2,03 B), lo que lo hace ligero de servir junto al modelo objetivo.

Su relevancia radica en el coste: anadir este borrador permite acelerar la inferencia del modelo objetivo de 27B sin sacrificar calidad, y su licencia Apache 2.0 facilita su integracion en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpineDraftModel (draft model para decodificacion especulativa), 5 capas de atencion de ventana deslizante |
| Parametros totales | 2.025.912.064 (~2,03 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | ventana deslizante de 8192 tokens por capa; el modelo objetivo soporta `max_position_embeddings=262144` |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico shard `model.safetensors`, ~3,8 GiB, BF16) |

Detalles adicionales de configuracion: `block_size=16`, `num_attention_heads=32`, `num_key_value_heads=8` (GQA), `head_dim=128`, `hidden_size=5120`. Taps de caracteristicas del modelo objetivo en las capas `[1, 16, 31, 46, 61]` de las 64 capas del objetivo (`vocab_size=248320`).

## Arquitectura y entrenamiento

El borrador es un transformer de 5 capas con atencion de ventana deslizante de 8192 tokens, 32 cabezas de atencion y 8 cabezas key/value (GQA), con dimension de cabeza 128 y `hidden_size=5120`. Su mecanismo DSpine consume caracteristicas intermedias del modelo objetivo en cinco puntos concretos (capas 1, 16, 31, 46 y 61 de las 64 del objetivo), lo que le permite condicionar las propuestas de tokens al estado interno del modelo grande y aumentar la longitud de aceptacion. El bloque especulativo es de 16 tokens (`block_size=16`).

El checkpoint esta ajustado especificamente para alinearse con el checkpoint RL Step 436 de ETA-RL-27B. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF/DPO en el ajuste del borrador; esos datos figuran como "no disponible". El entrenamiento es de tipo adaptador/alineamiento respecto al modelo base (`base_model_relation: adapter`).

## Capacidades

- Decodificacion especulativa: propone bloques de hasta 16 tokens candidatos que el modelo objetivo ETA-RL-27B verifica.
- Aprovechamiento de caracteristicas ocultas del modelo objetivo mediante taps en capas [1, 16, 31, 46, 61].
- Verificacion sin perdidas: la calidad de la salida equivale a la del modelo objetivo al emparejarse correctamente.
- Reduccion de latencia de decodificacion en el modelo objetivo.
- Compatibilidad con runtimes que soportan DSpine y decodificacion especulativa (por ejemplo, SGLang).
- No es capaz de generar texto de forma autonoma ni de funcionar aislado del modelo objetivo.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible (depende del modelo objetivo, no del borrador).
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de inferencia de baja latencia con ETA-RL-27B: emparejar el borrador con el objetivo en SGLang con decodificacion especulativa para reducir el tiempo por token sin cambiar la calidad de la salida.
- Despliegue interactivo en chat: en aplicaciones con respuestas largas y streaming, la aceleracion de decodificacion mejora la experiencia en conversaciones multi-turno.
- Generacion de codigo en pipelines: al acelerar la decodificacion del modelo objetivo, se reduce el tiempo de generacion en tareas de autocompletado y sintesis de codigo.
- Batch de alta concurrencia: en cargas con muchos usuarios simultaneos, la mayor tasa de tokens por segundo permite atender mas peticiones con la misma GPU.
- Prototipado e investigacion en decodificacion especulativa: sirve como referencia para evaluar la longitud de aceptacion de DSpine con `block_size=16` sobre un modelo de 27B.
- Evaluacion comparativa de runtimes: util para medir el impacto de DSpine en SGLang frente a otros esquemas de decodificacion especulativa.
- Reduccion de coste en produccion: al mejorar el throughput, se puede dimensionar menos hardware para el mismo volumen de peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de aceptacion, speedup, MMLU, HumanEval ni ningun otro benchmark; solo indica cualitativamente que la verificacion especulativa es sin perdidas y reduce la latencia de decodificacion.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 3,8 GiB en BF16 (peso del checkpoint). Se suma a la memoria del modelo objetivo ETA-RL-27B.
- VRAM total: no disponible para el modelo objetivo; depende de su cuantizacion y del runtime. El borrador anade ~4 GiB sobre el requisito del objetivo.
- GPU recomendadas (para el conjunto objetivo + borrador): no disponible en la informacion proporcionada. El borrador es lo bastante pequeno como para no ser el cuello de botella de memoria.
- Cabe en GPU de consumo: el borrador por si solo si (4 GiB); el conjunto con el objetivo de 27B no se especifica.
- Opciones de despliegue: SGLang con decodificacion especulativa DSpine (mencionado en la model card). Otros runtimes no disponibles.
- Latencia y throughput estimados: no disponible. La model card afirma reduccion de latencia de decodificacion, sin cifras concretas.
- Herramienta de descarga: `hf download OpenMOSS-Team/ETA-RL-27B-DSpine --local-dir ./ETA-RL-27B-DSpine`.

## Comparativa con modelos similares

| Aspecto | ETA-RL-27B-DSpine | ETA-RL-27B (objetivo) | Modelos draft especulativos de otros proyectos |
|---|---|---|---|
| Rol | Draft model (decodificacion especulativa) | Modelo objetivo generativo | Draft model |
| Parametros | 2.025.912.064 (~2,03 B) | 27B (nomenclatura) | no disponible |
| Contexto | Ventana deslizante 8192 por capa | `max_position_embeddings=262144` | no disponible |
| Alineacion | Especifica con RL Step 436 | Entrenado con RL | no disponible |
| Licencia | Apache 2.0 | no disponible en la informacion | no disponible |
| Disponibilidad | Hugging Face (OpenMOSS-Team) | Hugging Face (OpenMOSS-Team) | no disponible |

No se ha proporcionado informacion sobre modelos draft comparables de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Dependencia estricta del checkpoint: el borrador esta alineado con ETA-RL-27B RL Step 436; emparejarlo con el modelo base u otros fine-tunes reduce la longitud de aceptacion y, por tanto, el beneficio de aceleracion.
- No es un modelo autonomo: no genera texto por si solo; requiere el modelo objetivo y un runtime con soporte DSpine.
- Riesgo de alucinacion: no aplica de forma directa, ya que la verificacion por el modelo objetivo preserva su distribucion de salida; la calidad final depende del objetivo.
- Sesgos: no disponible; hereda los del modelo objetivo, que no se documentan en la informacion proporcionada.
- Idiomas y contexto: no disponible; la ventana deslizante de 8192 por capa limita el contexto del borrador, aunque el objetivo soporta hasta 262144 posiciones.
- Licencia: Apache 2.0 permite uso comercial; se recomienda revisar el archivo LICENSE del repositorio y las condiciones del modelo objetivo antes de produccion.
- Observabilidad del repositorio: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de pruebas externas.
- Cuantizacion: el checkpoint se distribuye solo en BF16; no se documentan variantes cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/OpenMOSS-Team/ETA-RL-27B-DSpine
- Repositorio en Hugging Face: https://huggingface.co/OpenMOSS-Team/ETA-RL-27B-DSpine/tree/main
- Modelo objetivo ETA-RL-27B: https://huggingface.co/OpenMOSS-Team/ETA-RL-27B
- Coleccion OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
