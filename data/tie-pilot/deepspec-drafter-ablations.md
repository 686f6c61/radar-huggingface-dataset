# TIE-Pilot/deepspec-drafter-ablations

## Resumen

DeepSpec drafter ablations es un repositorio de checkpoints de investigación publicado por TIE-Pilot que recoge los brazos de ablación de un modelo borrador (draft model) para decodificación especulativa, construido sobre el modelo objetivo congelado Qwen/Qwen3-4B. No es un modelo de propósito general: es un artefacto experimental que documenta qué componentes arquitectónicos mejoran la longitud aceptada en un esquema de block drafting, es decir, cuántos tokens por bloque propone el borrador y el modelo grande acepta en verificación.

El repositorio acompaña al artículo "Beyond Parallel Blindness: Information Floors and Model Gaps in Block Drafting" (arXiv:2608.27339) y sirve de base reproducible para el drafter publicado en TIE-Pilot/dspark-attnconv-block7-qwen3-4b. Todos los brazos se entrenaron exactamente una época (2.616 pasos de optimizador) con lr 6e-4 y 512 anchors sobre los mismos datos, de modo que las diferencias entre ellos se atribuyen al eje que cada uno modifica y no a la duración del entrenamiento.

La relevancia es metodológica: el autor muestra que una reproducción de DFlash2 queda por debajo de la variante vanilla a este presupuesto, y que la combinación de cabeza de atención por prefijo, convolución corta y slot embeddings alcanza la mejor longitud aceptada (4,7655 frente a 4,5646 de vanilla). El repositorio incluye además advertencias explícitas sobre qué conclusiones no pueden extraerse de una sola época.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter block-parallel personalizado (`Qwen3DSparkModel`), no es una arquitectura de `transformers`; cabeza de predicción Markov con variantes vanilla, atención por prefijo, condicional y XG v2.1 |
| Parametros totales | no disponible (el repositorio contiene 12 brazos; el tamaño del repo es 32,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el drafter opera sobre bloques de 7 tokens; un brazo usa bloque 8) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` por brazo), más `config.json`, `train_config.py` y `training_metadata.json` |

## Arquitectura y entrenamiento

El drafter es un modelo auxiliar que propone bloques de tokens que el modelo objetivo Qwen3-4B verifica en paralelo. La arquitectura base es un drafter block-parallel con cabeza de predicción de orden 1 y una columna de clave/valor de anchor opcional (`markov_head.anchor_type`, `markov_head.anchor_norm.weight`). Los brazos varían en cuatro ejes: tipo de cabeza (vanilla de rango 256, atención por prefijo de rango 512, condicional de rango 256, XG v2.1 o sin cabeza), presencia de convolución corta, slot embeddings y objetivo de entrenamiento (mezcla CE/L1 de 0,1/0,9, CE puro 1,0/0,0 o CE con mezcla de servicio 0,1/0,0).

El entrenamiento usó una única época de 2.616 pasos de optimizador con lr 6e-4, 512 anchors y el mismo dataset en todos los brazos, contra el Qwen3-4B congelado. El brazo `official_dflash2_b8_qwen3_4b_1ep` reproduce DFlash2 con bloque 8 y el cableado oficial bajo la receta Speculators. La innovación central descrita en el paper es la distinción entre un suelo de información (rechazo mínimo esperado dado un orden de condicionamiento) y la brecha de modelo por encima de él; la cabeza de atención por prefijo lee el contexto ya confirmado de forma condicional al predecesor, en lugar de aplicar una corrección del predecesor independiente del contexto. El estado del optimizador no se incluye y los schedulers registran `_last_lr == 0`, por lo que reanudar cualquiera de los brazos exige definir un nuevo schedule.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa: propone bloques de 7 tokens (8 en el brazo DFlash2) que el modelo objetivo verifica.
- Aceleración de inferencia del modelo objetivo Qwen3-4B mediante aceptación de múltiples tokens por paso de verificación.
- Cabeza de atención por prefijo que condiciona la propuesta al contexto confirmado y al predecesor.
- Variantes con convolución corta para capturar dependencias locales dentro del bloque.
- Slot embeddings para mejorar la convergencia del entrenamiento (sin coste en inferencia).
- Objetivos alternativos de entrenamiento (CE puro, mezcla CE/L1, mezcla orientada a servicio).
- No soporta tool calling, function calling, agentes ni multimodalidad: es un componente interno de un pipeline de inferencia, no un modelo conversacional.
- Capacidades multilingües: no disponibles (heredadas, en su caso, del modelo objetivo, no documentadas aquí).

## Casos de uso

- Aceleración de serving de Qwen3-4B: integrar el drafter `attnconv_b7_qwen3_4b` en un motor de inferencia especulativa para reducir la latencia por token generado, ya que es el brazo con mayor longitud aceptada (4,7655) a presupuesto de una época.
- Investigación en decodificación especulativa: usar los 12 brazos como línea base reproducible para aislar el efecto de la cabeza, la convolución corta y los slot embeddings con presupuesto igualado.
- Reproducción de resultados: comparar `official_dflash2_b8_qwen3_4b_1ep` con `dspark_b7_qwen3_4b_1ep` para verificar la afirmación de que la reproducción de DFlash2 queda por debajo de vanilla a este presupuesto.
- Estudio de recetas de entrenamiento: diferenciar dos ficheros `train_config.py` para identificar exactamente qué hiperparámetro cambia cada eje experimental.
- Análisis de estabilidad del entrenamiento: inspeccionar el colapso documentado de la columna de anchor (escala de gradiente 13,7x frente a un techo de 2,45x en los otros 118 tensores) para diseñar controles de normalización.
- Punto de partida para entrenamientos más largos: reanudar un brazo con un schedule nuevo y `markov_anchor_kv=False` para explorar el rendimiento convergido más allá de una época.
- Docencia y divulgación: ilustrar con datos reales la diferencia entre suelo de información y brecha de modelo en block drafting.

## Benchmarks y rendimiento

Longitud aceptada medida sobre 430 filas con temperatura cero, tope de 50 por tarea y longitud máxima de generación de 2048:

| Configuracion de una epoca | Directorio | Longitud aceptada | vs vanilla |
|---|---|---|---|
| DSpark vanilla | `dspark_b7_qwen3_4b_1ep` | 4,5646 | — |
| Reproduccion DFlash2 | `official_dflash2_b8_qwen3_4b_1ep` | 4,4409 | −0,1237 |
| Vanilla + convolucion corta | `dspark_b7_qwen3_4b_1ep_shortconv` | 4,6133 | +0,0488 |
| Vanilla + slot embeddings | `slotembed_b7_qwen3_4b` | 4,5552 | −0,0093 |
| Cabeza de atencion por prefijo | `attnhead_b7_qwen3_4b` | 4,6767 | +0,1122 |
| Cabeza + convolucion + slot embeddings | `attnconv_b7_qwen3_4b` | 4,7655 | +0,2009 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad, lo cual es coherente con la naturaleza del artefacto (un drafter no se evalúa por calidad de generación sino por tasa de aceptación).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 32,3 GB e incluye 12 brazos, por lo que el peso por brazo es una fracción de esa cifra. Al ser un drafter sobre Qwen3-4B, debe convivir en memoria con el modelo objetivo.
- GPU recomendadas: no disponibles en la información proporcionada. Para servir Qwen3-4B junto al drafter, una GPU con suficiente VRAM para ambos es requisito; no se documentan modelos concretos.
- Cabe en GPU de consumo: no confirmado; depende del tamaño real del drafter, no publicado.
- Opciones de despliegue: no se puede usar `AutoModel.from_pretrained`, ya que `Qwen3DSparkModel` no es una arquitectura de `transformers`; la carga requiere el código de DeepSpec. Los safetensors son estándar. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la métrica reportada es longitud aceptada (4,44-4,77 tokens por bloque), no latencia absoluta.

## Comparativa con modelos similares

| Modelo | Tipo | Bloque | Longitud aceptada (1 epoca) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSpark vanilla (`dspark_b7_qwen3_4b_1ep`) | Drafter block-parallel | 7 | 4,5646 | apache-2.0 | Hugging Face |
| DFlash2 reproducido (`official_dflash2_b8_qwen3_4b_1ep`) | Drafter block-parallel | 8 | 4,4409 | apache-2.0 | Hugging Face |
| DSpark + cabeza atencion + conv + slots (`attnconv_b7_qwen3_4b`) | Drafter block-parallel | 7 | 4,7655 | apache-2.0 | Hugging Face |
| EAGLE / Medusa | Drafter especulativo | no disponible | no disponible | no disponible | no disponible |

La comparación con EAGLE o Medusa no está documentada en la información proporcionada; solo se dispone de la comparación interna entre brazos y con la reproducción de DFlash2.

## Limitaciones y advertencias

- Una época no basta para juzgar una arquitectura: la receta alcanza el 87% de su longitud aceptada convergida tras una época, por lo que mejoras tardías aparecen como ruido.
- Los brazos no aíslan contribuciones finales de componentes: el brazo de cabeza cambia la arquitectura y añade el objetivo de nominación, y su escala de salida inicial es ~0,0426 frente a 0,35 del brazo combinado. Son comparaciones de diseño, no una descomposición aditiva.
- La columna de anchor debe desactivarse (`markov_anchor_kv=False`) en entrenamientos de más de una época: mantenerla provocó divergencia en el primer intento de 10 épocas.
- El estado del optimizador no está incluido y los schedulers registran `_last_lr == 0`; reanudar tal cual daría pasos de tamaño cero. Es obligatorio definir un schedule nuevo.
- No es un modelo de chat ni de generación general: no tiene capacidades de tool calling, agentes ni multimodalidad.
- Idiomas soportados no documentados.
- Sesgos y riesgo de alucinación: no aplicables directamente al drafter, pero cualquier sesgo del modelo objetivo Qwen3-4B se hereda en la salida final.
- Licencia apache-2.0 permite uso comercial, pero el artefacto es experimental y no está validado para producción; su utilidad depende de la integración con el código DeepSpec.
- Requiere código propietario del proyecto (DeepSpec) para cargarse; no es portable a stacks estándar sin adaptación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TIE-Pilot/deepspec-drafter-ablations
- Drafter de referencia: https://huggingface.co/TIE-Pilot/dspark-attnconv-block7-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Artículo: https://arxiv.org/abs/2608.27339
