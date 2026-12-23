# sitao/X-Tree-ScienceWorld-OPSD-1.5B

## Resumen

X-Tree-ScienceWorld-OPSD-1.5B es un modelo de lenguaje de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) desarrollado por el autor sitao, derivado mediante ajuste fino de Qwen/Qwen2.5-1.5B-Instruct. Se trata de un agente especializado en el entorno ScienceWorld, entrenado con la receta X-Tree descrita en el artículo *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization* (ICLR 2027). El modelo resuelve el problema de la generalización eficiente de agentes: X-Tree extrae rutinas recurrentes de trayectorias de agente y las organiza en un árbol de habilidades reutilizables sin invocar llamadas a un LLM, y ese árbol guía el entrenamiento posterior.

El entrenamiento combina un calentamiento SFT sobre 200 trayectorias, destilación auto-dirigida en política (OPSD) con el banco de habilidades X-Tree y GRPO sobre la recompensa de resultado, con un término de destilación de 0,01 × media_t g_t (log π_teacher − log π_student). El profesor es la política SFT congelada que lee la ficha de habilidades X-Tree de la tarea en su prompt, mientras que el alumno solo ve la tarea. Se ejecutaron 100 pasos de GRPO con 8 rollouts por tarea sobre el arnés ScienceWorld de RLVMR, en los tipos de tarea vistos (configuración G0/G1).

Su relevancia actual radica en que demuestra cómo un modelo pequeño (1,5B) puede especializarse como agente de razonamiento multi-paso en un entorno interactivo concreto mediante destilación en política y recompensas de resultado, sin necesidad de un modelo profesor de gran escala en tiempo de inferencia. La licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2 de Qwen2.5-1.5B-Instruct, un transformer decoder-only de aproximadamente 1,54 mil millones de parámetros. El ajuste fino se realiza en tres fases: primero un calentamiento SFT sobre 200 trayectorias del conjunto de datos sitao/X-Tree; después destilación auto-dirigida en política (OPSD) guiada por el banco de habilidades X-Tree; y finalmente GRPO sobre la recompensa de resultado del entorno ScienceWorld. La función de recompensa de entrenamiento combina la recompensa de resultado con un término de destilación de 0,01 × media_t g_t (log π_teacher − log π_student), donde g_t = sigmoid(5(δ_t − 0,1)) y δ_t es el mismo log-ratio mantenido fijo. El profesor es la política SFT congelada que recibe en su prompt la ficha de habilidades X-Tree de la tarea, mientras que el alumno únicamente ve la tarea.

La innovación técnica central es X-Tree: un procedimiento que mina las rutinas que se repiten a lo largo de las trayectorias del agente y las tokeniza en un árbol de habilidades reutilizables sin realizar llamadas a un LLM. Ese árbol se emplea como guía durante el entrenamiento. Se ejecutaron 100 pasos de GRPO con 8 rollouts por tarea sobre el arnés ScienceWorld de RLVMR, en los tipos de tarea vistos (configuración G0/G1). La receta completa está en `sciworld/scripts/run_opsd.sh` del repositorio de código con `SCALE=1.5b FOLD=g01`, y el detalle en la Sección 4 y el apéndice del artículo.

## Capacidades

- Generación de texto conversacional en inglés, orientada a la interacción multi-turno con un entorno.
- Actuación como agente en el entorno ScienceWorld: selección de acciones y razonamiento multi-paso para completar tareas experimentales.
- Soporte de razonamiento multi-paso y planificación secuencial de hasta 30 acciones por episodio en la evaluación.
- Capacidad de seguir el formato de prompt de RLVMR para ScienceWorld, construido por `sciworld/eval/eval_sciworld.py`.
- Especialización en tareas de ScienceWorld de tipos vistos (G0) y variaciones nuevas de tipos vistos (G1).
- No se documentan capacidades de visión, audio, tool calling general ni function calling fuera del dominio ScienceWorld.
- No se documenta modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Evaluación de agentes en ScienceWorld: el modelo puede ejecutarse con el arnés RLVMR (`HF_MODEL=sitao/X-Tree-ScienceWorld-OPSD-1.5B`) para medir éxito en tareas de laboratorio con decodificación greedy y hasta 30 acciones, siendo adecuado por su entrenamiento específico en ese entorno.
- Investigación en destilación en política: sirve como caso de estudio reproducible de OPSD con banco de habilidades X-Tree, ya que la receta completa (`SCALE=1.5b FOLD=g01`) y los datos están publicados.
- Punto de partida para ajuste fino de agentes pequeños: al estar construido sobre Qwen2.5-1.5B-Instruct con licencia Apache 2.0, puede reentrenarse con GRPO sobre otros entornos interactivos con coste de cómputo reducido.
- Despliegue ligero en entornos con recursos limitados: sus 1,54 mil millones de parámetros permiten inferencia en GPU de consumo, adecuado para prototipos de agentes conversacionales en inglés.
- Generación de trayectorias sintéticas para minería de rutinas: el modelo puede producir trayectorias que alimenten el procedimiento X-Tree para extraer habilidades reutilizables en nuevas tareas.
- Integración en pipelines de evaluación automatizada: compatible con text-generation-inference y endpoints, puede conectarse a harnesses de evaluación de agentes para comparar políticas entrenadas con y sin destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card describe el protocolo de evaluación (decodificación greedy, máximo 30 acciones, éxito = puntuación de tarea 100, en los folds G0 y G1) y el comando para reproducirlo, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB de pesos más overhead de activaciones y KV cache; en torno a 4-6 GB en la práctica.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6-2 GB; en 4 bits: aproximadamente 0,8-1,2 GB (cuantizaciones derivadas no documentadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16; A100, H100 o RTX 4090 sobran para este tamaño y permiten mayor paralelismo de rollouts.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 o superiores; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag incluido), endpoints compatibles; llama.cpp, Ollama o vLLM no están documentados explícitamente para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-OPSD-1.5B | 1.543.714.304 | no disponible | Agente ScienceWorld con OPSD y GRPO | apache-2.0 | Hugging Face (sitao) |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5B | no disponible en la informacion proporcionada | Instrucciones generales, multilingue | apache-2.0 | Hugging Face (Qwen) |
| Modelos de agente ScienceWorld de RLVMR | no disponible | no disponible | Agentes de entorno ScienceWorld | no disponible | no disponible |

El modelo base Qwen2.5-1.5B-Instruct es la alternativa directa para uso general; X-Tree-ScienceWorld-OPSD-1.5B sacrifica generalidad multilingue y amplitud de tareas a cambio de especialización en ScienceWorld. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en ScienceWorld y en inglés; su rendimiento fuera de ese entorno o en otros idiomas no está documentado y previsiblemente será inferior al del modelo base.
- Solo se ha entrenado y evaluado en los tipos de tarea vistos (G0/G1); la generalización a tipos de tarea no vistos no está documentada.
- Riesgo de alucinación en acciones del entorno: al ser un agente de 1,5B parámetros, puede seleccionar acciones inválidas o no óptimas, especialmente en variaciones nuevas.
- La evaluación usa decodificación greedy y un límite de 30 acciones; el comportamiento con muestreo o episodios más largos no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen2.5-1.5B-Instruct.
- El repositorio tiene 117 descargas y 0 likes en el momento de la consulta; es un modelo de investigación reciente (creado en diciembre de 2026) sin validación comunitaria extensa.
- La longitud de contexto no está documentada en la informacion proporcionada; no debe asumirse la del modelo base sin verificarla.
- No se documentan cuantizaciones oficiales ni recetas de despliegue en llama.cpp, Ollama o vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-OPSD-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Hugging Face paper page: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Project page: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
