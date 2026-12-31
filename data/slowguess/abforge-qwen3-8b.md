# SlowGuess/ABForge-Qwen3-8B

## Resumen

ABForge-Qwen3-8B es un modelo de lenguaje de 8.190.735.360 parametros derivado de Qwen/Qwen3-8B mediante un pipeline de post-entrenamiento en dos fases (SFT seguido de GRPO con recompensas guiadas por rubrica). Lo desarrolla el usuario SlowGuess (autores citados en el paper: Cai Xu, Zheyuan Yang y Yilun Zhao) dentro del trabajo *ABForge: Advancing Experimental Reasoning in LLMs from Verification Targets to Controlled Ablation Design*.

El modelo resuelve una tarea muy especifica: dado el apartado de metodologia de un articulo cientifico con el contenido de ablacion eliminado, propone los objetivos de ablacion que el articulo deberia investigar (tarea 1) y disena un plan experimental riguroso para cada uno (tarea 2), ambas tareas desde un unico checkpoint. Es relevante ahora porque aborda un cuello de botella del razonamiento experimental automatizado —la verificacion de afirmaciones cientificas mediante diseno de ablaciones controladas— y lo hace con un modelo de 8B parametros entrenado sobre datos abiertos (SlowGuess/abforge-data) y con licencia Apache 2.0.

El modelo hereda la arquitectura y la ventana de contexto de Qwen3-8B y se distribuye en formato safetensors para la libreria transformers, con 68 descargas y 0 likes en el Hub en la fecha de actualizacion (2026-12-31).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia de Qwen3-8B; detalles internos de capas no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponibles oficialmente en la model card; al ser safetensors bf16 es convertible a GGUF/AWQ/GPTQ con herramientas externas (no documentado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 16,4 GB) |

## Arquitectura y entrenamiento

ABForge-Qwen3-8B es un ajuste fino de Qwen3-8B, un transformer denso de 8.190.735.360 parametros. El entrenamiento sigue un pipeline SFT → GRPO: primero se aplica SFT sobre el corpus ABForge SFT (checkpoint intermedio publicado como SlowGuess/ABForge-Qwen3-8B-SFT) y despues optimizacion de politica con GRPO usando recompensas guiadas por rubrica. Cada rollout se enruta a la recompensa de su tarea mediante el campo `data_source`, de modo que un unico checkpoint aprende las dos tareas del benchmark. Existe tambien un checkpoint entrenado solo con RL (SlowGuess/ABForge-Qwen3-8B-RL).

Los datos provienen de SlowGuess/abforge-data, una tabla con una fila por articulo cientifico, dividida en splits de SFT y RL, con las dos tareas mezcladas en proporcion 1:1. El dataset incluye ademas las salidas por articulo y las justificaciones del juez (`outputs/task{1,2}/*/abforge.jsonl`). No se especifican el numero total de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF/DPO adicional; estos datos figuran como no disponibles.

La innovacion destacable es el propio planteamiento de la tarea: modelar el diseno de ablaciones como un problema de razonamiento experimental con salidas estructuradas (etiquetas de cierre `</Result>` para la tarea 1 y `</Proposed_Plan>` para la tarea 2), evaluadas mediante un juez LLM con rúbrica (Qwen4-35B-A3B con thinking habilitado). El modelo esta entrenado sobre las plantillas de prompt del repositorio de codigo, por lo que conviene usarlas tal cual.

## Capacidades

- Razonamiento experimental sobre articulos cientificos: identificacion de objetivos de ablacion a partir de una metodologia con la ablacion eliminada (tarea 1) y sintesis de planes experimentales de ablacion (tarea 2).
- Generacion de texto en ingles con formato estructurado controlado por etiquetas de parada (`</Result>`, `</Proposed_Plan>`).
- Razonamiento de un solo turno sobre entradas largas (la evaluacion usa `--max-new-tokens 5120` con decodificacion greedy).
- Capacidades generales heredadas de Qwen3-8B (generacion de texto, codigo, matematicas, herramientas): no documentadas explicitamente para este checkpoint en la informacion disponible.
- Multilingue: la model card declara solo ingles; no se garantiza el rendimiento en castellano u otros idiomas.
- No se documenta soporte de tool calling, function calling, vision, audio, modo thinking explicito ni uso como agente multi-paso en la informacion proporcionada.

## Casos de uso

- Revision sistematica de literatura cientifica: para cada articulo, eliminar el contenido de ablaciones de la metodologia y usar el modelo para proponer los objetivos de ablacion que el estudio deberia haber cubierto, comparandolos con los reales para detectar omisiones.
- Asistencia a autores en fase de diseno experimental: dado el borrador de una metodologia, el modelo genera un plan de ablaciones controladas (tarea 2) que el autor puede usar como checklist antes del envio a revision.
- Verificacion de afirmaciones en revision por pares: los revisores pueden introducir la metodologia y obtener candidatos a ablaciones y su plan experimental, agilizando la comprobacion de que las conclusiones estan respaldadas.
- Investigacion sobre agentes cientificos: es un componente especializado de 8B parametros que puede encadenarse en un pipeline mayor de generacion de hipotesis y verificacion de experimentos.
- Evaluacion comparativa de metodos de post-entrenamiento: el repositorio publica checkpoints SFT-only, RL-only y SFT→GRPO, lo que permite reproducir estudios de ablacion de tecnicas de entrenamiento con un mismo dataset y juez.
- Creacion de benchmarks academicos: el dataset abforge-data y el evaluador con juez LLM permiten generar nuevos conjuntos de evaluacion sobre diseno experimental y comparar modelos base frente a modelos ajustados.
- Generacion de datos sinteticos de diseno experimental para entrenar o afinar modelos mas pequenos en tareas de metodologia cientifica (plans y rúbricas reutilizables).

## Benchmarks y rendimiento

Evaluacion Ablation-Eval con juez LLM basado en rubrica (eval/ablationbench_200.jsonl, 200 articulos; juez Qwen4-35B-A3B con thinking habilitado). Tarea 1 = identificacion de objetivos de ablacion (`paper_score`); tarea 2 = sintesis de experimentos de ablacion (`design_score`, ×100).

| Modelo | Tarea 1 | Tarea 2 |
|---|---|---|
| Qwen3-8B (base) | 45.8 | 51.8 |
| ABForge-Qwen3-8B-SFT (solo SFT) | 40.5 | 57.6 |
| ABForge-Qwen3-8B-RL (solo RL) | 53.8 | 61.3 |
| ABForge-Qwen3-8B (SFT → GRPO) | 59.2 | 67.8 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16 el checkpoint de 8.190.735.360 parametros requiere aproximadamente 16-17 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits bajaria a unos 8-9 GB y en 4 bits a unos 4-5 GB (estimacion, no documentada por el autor).
- GPU recomendadas: A100 40/80 GB o H100 80 GB para bf16 sin restricciones de memoria; en consumer GPU encajan RTX 4090/5090 (24-32 GB) en bf16, y tarjetas de 12-16 GB si se cuantiza a 8 o 4 bits (no documentado oficialmente).
- Opciones de despliegue: transformers (`--dtype bf16 --device-map auto`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles con la API de inferencia; tambien es compatible con vLLM y llama.cpp/Ollama si se convierte a los formatos correspondientes (no documentado en la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada; la evaluacion se realiza con decodificacion greedy y hasta 5120 tokens nuevos por salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea 1 | Tarea 2 | Licencia | Disponible |
|---|---|---|---|---|---|---|
| ABForge-Qwen3-8B | 8.190.735.360 | No disponible | 59.2 | 67.8 | Apache 2.0 | Hugging Face |
| Qwen3-8B (base) | 8.190.735.360 | No disponible | 45.8 | 51.8 | Apache 2.0 | Hugging Face |
| ABForge-Qwen3-8B-SFT | 8.190.735.360 | No disponible | 40.5 | 57.6 | Apache 2.0 | Hugging Face |
| ABForge-Qwen3-8B-RL | 8.190.735.360 | No disponible | 53.8 | 61.3 | Apache 2.0 | Hugging Face |

Alternativas de la misma categoria (modelos de razonamiento cientifico sobre articulos) no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: el modelo esta ajustado para tareas de identificacion de ablaciones y diseno experimental; su rendimiento en tareas generales puede degradarse respecto a Qwen3-8B base y no se han publicado benchmarks generales.
- Sesgos conocidos: no se documentan; al entrenarse sobre articulos cientificos en ingles puede reflejar sesgos del corpus academico (dominio de disciplinas concretas, estilos de escritura y vocabulario).
- Riesgo de alucinacion: existe el riesgo de que proponga objetivos de ablacion o planes experimentales plausibles pero invalidos o inviables; conviene revision humana en cualquier uso real.
- Desajuste de rendimiento en tarea 1: el checkpoint SFT-only obtiene peor puntuacion que el modelo base (40.5 frente a 45.8), lo que advierte del riesgo de degradaciones parciales en componentes del pipeline.
- Dependencia fuerte de plantillas: esta entrenado sobre las plantillas del repositorio de codigo y el evaluador espera la estructura de salida correspondiente (etiquetas de cierre `</Result>` y `</Proposed_Plan>`); usar otras plantillas puede reducir la calidad.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero al derivar de Qwen3-8B conviene revisar los terminos del modelo base.
- Madurez: 68 descargas y 0 likes; verificacion comunitaria escasa.
- Requisito de evaluacion: la reproducibilidad depende de un juez externo (Qwen4-35B-A3B con thinking habilitado, hasta 16384 tokens de salida) que no forma parte de este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint SFT: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-SFT
- Checkpoint RL: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-RL
- Dataset: https://huggingface.co/datasets/SlowGuess/abforge-data
- Coleccion: https://huggingface.co/collections/SlowGuess/abforge-6a2ac561d0e97f11e409dd75
- Repositorio de codigo: https://github.com/SlowGuess/Abforge_1
- Articulo (enlace indicado en la model card, identidad no verificada): https://arxiv.org/abs/XXXX.XXXXX
