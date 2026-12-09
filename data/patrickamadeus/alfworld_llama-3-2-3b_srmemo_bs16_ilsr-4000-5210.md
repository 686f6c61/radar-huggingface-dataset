# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.4000.5210

## Resumen

alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.4000.5210 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para la resolución de tareas del benchmark ALFWorld, un conjunto de entornos domésticos textuales derivados de TextWorld en los que un agente debe completar objetivos mediante comandos de lenguaje natural. El modelo no es un asistente generalista, sino un artefacto de investigación: un punto de control intermedio (paso 4.000 de un calendario de 5.210) entrenado con supervisión (SFT) para imitar trayectorias expertas y reflexiones generadas por el modelo base.

La relevancia de esta ficha es acotada y conviene ser explícito: se trata de un experimento de investigación reproducible, con solo 25 descargas y 1 like, cuyo interés radica en la metodología (mezcla de filas expertas y filas de reflexión sintética, con hashes de dataset y commit de git documentados) más que en sus capacidades como modelo desplegable. Hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.212.749.824 parámetros y una ventana de contexto de 128.000 tokens en el modelo base, aunque el entrenamiento se realizó con longitud máxima de 4.096 tokens.

El nombre del repositorio codifica la receta completa: benchmark (alfworld), modelo base (Llama-3.2-3B), brazo experimental (SRmemo), tamaño de lote efectivo (16 filas por actualización del optimizador) y la etapa ILSR con su punto de control (4.000 de 5.210 pasos). Es, por tanto, un snapshot intermedio y no un modelo terminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenado con longitud máxima de 4.096 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (el modelo base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes; el ajuste fino esta orientado a comandos de ALFWorld en ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,9 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapa de entrenamiento | ILSR, paso 4.000 de 5.210 (1,54 epocas sobre 41.666 filas) |
| Descargas / likes | 25 / 1 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only denso con atención por grupos (GQA) y RoPE, ajustado de forma completa (todos los parámetros, no LoRA). El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, calendario coseno con 3% de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0. El lote efectivo es de 16 filas por actualización del optimizador.

El dataset de la etapa ILSR combina dos fuentes mezcladas y barajadas: 21.335 filas expertas publicadas en osunlp/early-experience (alfworld/expert_sft.jsonl) y 20.331 filas de reflexión escritas por el propio Llama-3.2-3B-Instruct base a partir de resultados de MemoSim r2, con un modelo de mundo Qwen3.8-27B, remuestreadas y filtradas según el criterio SRreal (decisión D-108 del proyecto). En total, 41.666 filas, lo que equivale a 1,54 épocas en el paso 4.000. No se documenta RLHF ni DPO; es SFT puro sobre trayectorias y reflexiones.

La innovación metodológica está en el pipeline de generación de datos (reflexiones sintéticas filtradas y mezcladas con expertos) y en la trazabilidad: el directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el experimento desde el repositorio github.com/patrickamadeus/imagined-experience (rama repro/srreal).

## Capacidades

- Generación de texto y razonamiento de tipo instrucción, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas agénticas de múltiples pasos en entornos textuales: el modelo está entrenado específicamente para emitir comandos de acción en ALFWorld (moverse, tomar, examinar, calentar, limpiar objetos, etc.) a lo largo de episodios de hasta 50 pasos.
- Generación de reflexiones sobre resultados de episodios previos, ya que parte de los datos de entrenamiento son filas de reflexión producidas por el modelo base.
- Seguimiento de instrucciones en inglés dentro del dominio de tareas domésticas de TextWorld.
- Soporte de tool calling y function calling: no documentado en la información disponible; no se debe asumir.
- Capacidades multilingües: no evaluadas ni documentadas para este ajuste; el modelo base es multilingüe, pero el ajuste fino está orientado a un benchmark en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes: el modelo sirve como referencia reproducible de un SFT sobre ALFWorld con mezcla de datos expertos y sintéticos; un investigador puede comparar su tasa de éxito (77,3%) con variantes del mismo brazo experimental.
- Evaluación de pipelines de datos sintéticos: al estar documentados los hashes y el commit, permite medir el efecto de las filas de reflexión filtradas (SRreal) frente a entrenamientos solo con expertos.
- Reproducción de experimentos: el directorio `resume/` con configuración, hashes y commit facilita reanudar o replicar el entrenamiento en otra máquina, algo poco habitual en modelos publicados en Hugging Face.
- Agente de planificación en entornos TextWorld: para tareas domésticas simuladas, el modelo puede generar secuencias de acciones condicionadas por el estado del entorno, con episodios de hasta 50 pasos.
- Estudio de puntos de control intermedios: al ser un snapshot en el paso 4.000 de 5.210, es útil para analizar cómo evoluciona la tasa de éxito a lo largo del entrenamiento y si la meseta se alcanza antes del final del calendario.
- Base para experimentos de destilación o currículo: al derivar de Llama-3.2-3B-Instruct, puede servir como inicialización para otras variantes del mismo proyecto (brazos alternativos del repositorio imagined-experience).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld (split seen, 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4) | Tasa de éxito | 77,3 (pesos en la actualización 4.000 de 5.210) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La cifra de 77,3 corresponde a un punto de control intermedio, no al modelo al final del calendario de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos (3.212.749.824 parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 3,5 GB de pesos; en 4 bits, alrededor de 2 GB, aunque el repositorio solo publica safetensors en bf16 y habría que convertir los pesos.
- GPU recomendadas: cualquier GPU con al menos 12 GB de VRAM para bf16 (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4). Para servir varias peticiones concurrentes con contexto largo, A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en bf16; en GPUs de 8 GB sería necesario cuantizar.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF, y transformers con LlamaFactory para evaluación. Para el bucle agéntico de ALFWorld se necesita además el entorno de simulación (verl-agent u otro cliente compatible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRmemo (este) | 3,21 B | 128k (entrenado a 4k) | Agente ALFWorld, SFT con reflexiones | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128k | Asistente generalista | llama3.2 | Hugging Face, ampliamente usado |
| osunlp/early-experience (datos) | no aplica | no aplica | Dataset de trayectorias expertas ALFWorld | no disponible | Hugging Face |

La comparación con otros ajustes específicos de ALFWorld no está disponible en la información proporcionada. Frente al modelo base, la diferencia medible es la tasa de éxito en ALFWorld (77,3% en el split seen con la configuración indicada), mientras que el modelo base no está entrenado para ese entorno y no se reporta su rendimiento en la model card.

## Limitaciones y advertencias

- Es un punto de control intermedio (paso 4.000 de 5.210): no es el modelo final del calendario y su rendimiento puede no ser el máximo alcanzable.
- Dominio muy restringido: entrenado exclusivamente para ALFWorld; fuera de ese entorno su comportamiento no está evaluado y probablemente degrade las capacidades de instrucción del modelo base.
- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos de Llama-3.2-3B-Instruct y de los datos expertos de osunlp/early-experience.
- Riesgo de alucinación: alto en usos fuera de dominio, ya que es un SFT sobre un benchmark concreto y no ha pasado por RLHF ni DPO en esta etapa.
- Limitaciones de idioma: el ajuste está orientado a comandos en inglés; no hay evaluación multilingüe.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial, obligaciones de atribución ("Built with Llama") y restricciones adicionales; revisar el texto completo antes de cualquier uso en producción.
- El estado del optimizador no se publica (queda en la máquina de entrenamiento), por lo que no se puede reanudar el entrenamiento exactamente desde este punto sin reconstruirlo.
- El modelo de mundo usado para generar las reflexiones (Qwen3.8-27B) no se distribuye con este repositorio, lo que limita la reproducción completa del pipeline de datos.
- No hay información sobre tool calling, function calling ni integración con frameworks de agentes más allá del bucle de ALFWorld.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.4000.5210
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal; documentos report/DESIGN.md, report/DECISIONS.md, HF_UPLOAD.md)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- No se han encontrado en la búsqueda web papers, blogs ni demos adicionales asociados a este modelo.
