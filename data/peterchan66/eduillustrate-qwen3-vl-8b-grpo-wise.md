# PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-WiSE

## Resumen

EduIllustrate-Qwen3-VL-8B-GRPO-WiSE es un ajuste fino del modelo multimodal Qwen3-VL-8B-Instruct desarrollado por PeterChan66 dentro del proyecto EduIllustrate (ECNU-innoSpark). Su proposito es generar explicaciones educativas STEM para K-12 que intercalan texto y diagramas: el modelo lee un enunciado y una imagen, planifica una secuencia de escenas visuales y sintetiza codigo Manim que se renderiza como diagramas PNG insertados en un documento Markdown final.

El modelo ejecuta un flujo de cuatro etapas (scene_outline, scene1_implementation_plan, manim_codegen/fix_code y markdown_assembly) con un esquema de anclaje secuencial de la primera escena. Se entrena en tres fases: SFT mixto multimodal, GRPO con recompensas verificables online y una interpolacion en el espacio de pesos WiSE-FT (0,65 GRPO + 0,35 base) que busca equilibrar la calidad global con la tasa de exito del pipeline.

Es relevante porque demuestra un pipeline completo de RL verificable aplicado a generacion de diagramas educativos, con verificadores deterministas de layout 2D y recuperacion de errores de compilacion, y publica resultados sobre un benchmark oficial de 230 problemas junto con el codigo y los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-8B-Instruct), vision-lenguaje |
| Parametros totales | 8B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24.576 tokens configurados en el ejemplo de vLLM; entrenamiento con max_length=20.480 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de Hugging Face; no se detalla en la model card) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal de 8.000 millones de parametros que procesa entradas image-text-to-text. Sobre esa base se aplica un post-entrenamiento en tres capas. Primero, un SFT de modalidad mixta en 8xA100 con max_length de 20.480 y truncamiento cero mediante logits_to_keep. Despues, un GRPO online acelerado con vLLM sobre 1.760 rollouts verificados. Por ultimo, una interpolacion WiSE-FT que combina el 65% de los pesos GRPO con el 35% del modelo base.

Los datos de entrenamiento pasan por una descontaminacion multimodal en tres capas contra los 230 items del benchmark oficial: eliminacion exacta por hash_id (230 items), filtrado por Jaccard de 3-gramas normalizados con umbral 0,42 (102 items) y eliminacion por distancia de Hamming de dHash perceptual de 64 bits menor o igual a 5 (87 items). El filtrado de trayectorias usa un verificador determinista de layout 2D de mobjects que inspecciona los bounding boxes dentro de Scene.construct(), detiene la recursion en MathTex/Tex/Text/MarkupText/DecimalNumber/Title y comprueba ausencia de solapamiento texto-texto, limites de lienzo [-7,05, 7,05] x [-3,95, 3,95] y contraste sobre fondo blanco. Este verificador produce 206 trayectorias y 562 escenas con layout_score medio de 0,977, ademas de 276 pares reales de correccion de traceback, y se reutiliza como recompensa verificable durante el RL.

## Capacidades

- Generacion de explicaciones educativas STEM intercalando texto y diagramas para niveles K-12.
- Lectura conjunta de enunciado textual e imagen de entrada (razonamiento multimodal).
- Planificacion estructurada en XML con bloques de razonamiento y especificaciones visuales de escena.
- Sintesis de codigo Python para Manim con fondo blanco y anclaje secuencial de la primera escena.
- Recuperacion de errores de compilacion a partir de tracebacks reales en reintentos sucesivos.
- Ensamblado automatico de documentos Markdown con diagramas PNG renderizados.
- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct (generacion de texto, razonamiento, codigo, matematicas y vision); la model card no detalla tool calling ni modo thinking especificos de este ajuste.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de material didactico STEM: el modelo recibe un problema y su figura y produce un documento Markdown con texto explicativo y diagramas renderizados, apto para plataformas de aprendizaje.
- Creacion de diagramas tecnicos con Manim: sintetiza codigo Manim verificable y recupera de errores de compilacion, lo que permite integrarlo en pipelines de generacion de figuras cientificas.
- Asistencia a docentes en la preparacion de clases: convierte enunciados de ejercicios en explicaciones visuales paso a paso con escenas planificadas.
- Evaluacion de sistemas de RL verificable: sirve como referencia para reproducir pipelines GRPO con recompensas deterministas de layout y compilacion.
- Investigacion en generacion de codigo visual: el par codegen/fix_code con tracebacks reales es util para estudiar recuperacion de errores en modelos multimodales.
- Prototipado de tutores visuales interactivos: el flujo por etapas permite orquestar la generacion de explicaciones con control intermedio sobre el plan de escenas.

## Benchmarks y rendimiento

Resultados sobre el benchmark oficial de 230 problemas (generate_explanation.py con temperature=0,7 y max_retries 3; evaluate.py --eval_type doc con juez fijo doubao-seed-2.1-pro a temperature=0,0):

| Modelo (8B VLM) | Tasa de exito (N/230) | Escenas renderizadas | Compilacion 1er intento | Correccion de traceback | Layout 2D | MC Acc | TC | ELQ | TDC | Prob GM | Col GM | E2E (SR x ProbGM) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct (base) | 56,96% (131) | 270 | 42,0% | 62,3% | 0,6847 | 60,00% | 68,40 | 59,09 | 36,14 | 41,88 | 46,24 | 23,85 |
| EduIllustrate-Qwen3-VL-8B-SFT | 69,57% (160) | 433 | 61,7% | 65,5% | 0,7338 | 56,67% | 88,50 | 57,93 | 38,60 | 42,59 | 44,91 | 29,63 (+24,2%) |
| EduIllustrate-Qwen3-VL-8B-GRPO | 75,65% (174) | 462 | 65,3% | 70,4% | 0,7584 | 62,96% | 88,28 | 60,18 | 40,11 | 42,63 | 45,15 | 32,25 (+35,2%) |
| EduIllustrate-Qwen3-VL-8B-GRPO-WiSE (este modelo) | 71,74% (165) | 447 | 60,7% | 70,4% | 0,7510 | 54,39% | 86,42 | 61,26 | 39,53 | 44,44 | 46,75 | 31,88 (+33,7%) |

En el subconjunto estricto de pares emparejados de 4 vias (n=57), GRPO alcanza 47,28% Col GM y 44,97% Prob GM, frente a 46,53%/42,99% del base y 44,69%/42,25% del SFT. La model card destaca que este modelo obtiene el mayor Col GM (46,75%), Prob GM (44,44%), media por asignatura (44,80%) y ELQ (61,26%) del conjunto completo, con +1,09 pp en Col GM y +2,58 pp en Prob GM frente al base en el par emparejado de 100 problemas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 8B en bfloat16 requiere aproximadamente 16 GB de pesos mas memoria para el procesador visual y la cache KV, por lo que en la practica se recomienda al menos 24-40 GB segun la longitud de contexto.
- GPU recomendadas: el entrenamiento se realizo en 8xA100; para inferencia se puede usar A100, H100 o GPUs consumer de gama alta con suficiente memoria.
- GPU consumer: no se confirma en la informacion disponible; un 8B en bf16 no cabe en GPUs de 16 GB sin cuantizacion, y no se documentan pesos cuantizados.
- Despliegue: la model card proporciona un ejemplo con vLLM (`vllm serve ... --max-model-len 24576 --dtype bfloat16`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito (230) | Col GM | Prob GM | Licencia |
|---|---|---|---|---|---|---|
| EduIllustrate-Qwen3-VL-8B-GRPO-WiSE | 8B | 24.576 (config. vLLM) | 71,74% | 46,75% | 44,44% | Apache 2.0 |
| EduIllustrate-Qwen3-VL-8B-GRPO | 8B | 24.576 (config. vLLM) | 75,65% | 45,15% | 42,63% | Apache 2.0 |
| EduIllustrate-Qwen3-VL-8B-SFT | 8B | 24.576 (config. vLLM) | 69,57% | 44,91% | 42,59% | Apache 2.0 |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible | 56,96% | 46,24% | 41,88% | Apache 2.0 |

## Limitaciones y advertencias

- El modelo esta especializado en generacion de explicaciones STEM con Manim; su rendimiento fuera de ese dominio no esta evaluado.
- La tasa de exito del pipeline es del 71,74%, por lo que cerca del 28% de los problemas no producen una salida completa valida.
- La precision de opcion multiple (MC Acc) baja al 54,39%, por debajo del base (60,00%) y del GRPO puro (62,96%), lo que sugiere un posible compromiso en tareas de comprension.
- El ajuste WiSE reduce la tasa de exito y la compilacion en primer intento respecto al GRPO puro, aunque mejora metricas de calidad global.
- Riesgo de alucinacion en contenido educativo y en la generacion de codigo Manim; el verificador de layout reduce pero no elimina errores visuales.
- Idiomas soportados no documentados; el entrenamiento se centra en problemas K-12 presumiblemente en ingles o chino, sin confirmacion.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3-VL-8B-Instruct y de Manim para el codigo generado.
- Modelo con 0 descargas y 0 likes en Hugging Face; no hay validacion externa de la comunidad.
- La evaluacion usa un juez fijo (doubao-seed-2.1-pro), lo que puede introducir sesgo del evaluador.

## Enlaces

- Hugging Face: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-WiSE
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante SFT: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-SFT
- Variante GRPO: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO
- GitHub (codigo, dataset y log tecnico): https://github.com/ECNU-innoSpark/EduIllustrate/tree/feat/post-train-sft-grpo-8b
- Log completo de entrenamiento y evaluacion: https://github.com/ECNU-innoSpark/EduIllustrate/blob/feat/post-train-sft-grpo-8b/docs/POST_TRAINING_DATA_SYNTHESIS_LOG.md
