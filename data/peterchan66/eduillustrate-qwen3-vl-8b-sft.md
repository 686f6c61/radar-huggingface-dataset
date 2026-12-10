# PeterChan66/EduIllustrate-Qwen3-VL-8B-SFT

## Resumen

EduIllustrate-Qwen3-VL-8B-SFT es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3-VL-8B-Instruct, desarrollado por PeterChan66 en el marco del proyecto EduIllustrate (ECNU-innoSpark). Su propósito es generar explicaciones educativas intercaladas de texto y diagramas para problemas STEM de educacion K-12, ejecutando un flujo de cuatro etapas que va desde la lectura del enunciado y su diagrama hasta la produccion de codigo Manim compilable y un documento Markdown final.

El modelo resuelve un problema concreto: que un VLM de 8B sea capaz de producir diagramas tecnicos correctos, sin solapamientos tipograficos y compilables a la primera, dentro de una pipeline automatizada. Para ello se entrena sobre trayectorias destiladas de multiples profesores, verificadas por compilador y por un validador determinista de bounding boxes 2D. Con 8.767.123.696 parametros y pesos en safetensors (repo de 17,5 GB), se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque demuestra que un modelo abierto de 8B puede sostener tareas de generacion de diagramas educativos con tasas de exito cercanas al 70%, sirviendo ademas como checkpoint de partida para un posterior entrenamiento con GRPO verificable en linea. La model card reporta mejoras medibles frente al base en tasa de exito de pipeline, compilacion al primer intento y claridad tipografica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, vision-lenguaje) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de serving usa `--max-model-len 24576` y el entrenamiento `max_length=20480` |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imagen y texto conjuntamente. El ajuste se realiza con SFT sobre 20.000 muestras de modalidad mixta, con truncamiento cero (`max_length=20480` gestionado mediante `logits_to_keep`), sobre 8 GPU A100. Los datos proceden de trayectorias destiladas de multiples profesores en cuatro etapas (1.250 turnos sobre 206 problemas K12-Vista), filtradas mediante una descontaminacion multimodal de tres capas: eliminacion exacta por `hash_id` (230 items), Jaccard de 3-gramas normalizado con umbral 0,42 (102 items) y distancia de Hamming sobre `dHash` perceptual de 64 bits con umbral 5 (87 items), todo contra los 230 items oficiales del benchmark EduIllustrate.

La innovacion tecnica central es el flujo Sequential Scene 1 Anchoring de cuatro etapas: `scene_outline` (XML con bloques de razonamiento y especificaciones visuales alternados), `scene1_implementation_plan` (convenciones visuales, geometria y layout del ancla), `manim_codegen` y `fix_code` (sintesis de codigo Manim sobre fondo blanco con recuperacion de tracebacks) y `markdown_assembly` (ensamblado de PNG renderizados y bloques de texto). El filtrado de datos se apoya en un validador determinista de layout 2D que inspecciona bounding boxes en tiempo de ejecucion dentro de `Scene.construct()`, deteniendo la recursion en `MathTex`, `Tex`, `Text`, `MarkupText`, `DecimalNumber` y `Title`, y comprobando cero solapamiento texto-texto, limites de lienzo `[-7.05, 7.05] x [-3.95, 3.95]` y contraste sobre fondo blanco. Con ello se obtuvieron 206 trayectorias, 562 escenas con `avg_layout_score = 0.977` y 276 pares reales de traceback-correccion. Este checkpoint es la base del posterior entrenamiento con GRPO verificable en linea (1.760 rollouts) y del ajuste WiSE-FT (0,65 GRPO + 0,35 base).

## Capacidades

- Generacion de explicaciones educativas intercaladas de texto y diagramas para problemas STEM de K-12.
- Lectura conjunta de enunciado textual y diagrama de entrada (pipeline image-text-to-text).
- Generacion de codigo Manim Python para diagramas estaticos sobre lienzo blanco.
- Recuperacion de errores de compilacion a partir de tracebacks reales en reintentos sucesivos.
- Planificacion visual estructurada: geometria, layout y convenciones tipograficas por escena.
- Ensamblado de documentos Markdown finales con diagramas renderizados y bloques de texto.
- Razonamiento multi-paso encadenado en cuatro etapas secuenciales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente autonomo general: no disponible; el modelo esta especializado en el flujo EduIllustrate.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Generacion automatizada de material didactico STEM: el modelo recibe un problema de matematicas o fisica con su figura y produce una explicacion paso a paso con diagramas renderizados, adecuada para plataformas de contenido educativo que necesitan escalar la produccion de ejercicios resueltos.
- Creacion de diagramas tecnicos con Manim: dado que genera codigo Manim compilable (61,7% al primer intento), puede integrarse en un pipeline que renderice figuras geometricas y esquemas sin intervencion manual, sustituyendo el trabajo de un ilustrador tecnico en tareas repetitivas.
- Correccion automatica de codigo de visualizacion: la etapa `fix_code` con 276 pares traceback-correccion entrenados permite usar el modelo como reparador de scripts Manim fallidos dentro de un sistema de CI que valide y recomponga diagramas.
- Asistencia a docentes en la preparacion de clases: el modelo transforma un enunciado y su figura en un documento Markdown completo con texto y diagramas, reduciendo el tiempo de preparacion de fichas y transparencias.
- Evaluacion y benchmark de VLMs educativos: al formar parte de una familia con checkpoint base, SFT, GRPO y WiSE, sirve como referencia reproducible para medir generacion de diagramas verificables frente al estado del arte en modelos de 8B.
- Investigacion en RL verificable: es el punto de partida documentado para el entrenamiento con GRPO en linea, util para equipos que quieran reproducir el pipeline de recompensas basadas en validador de layout y compilador.
- Generacion de contenido para plataformas de aprendizaje adaptativo: la estructura XML de `scene_outline` facilita el parseo y la insercion de escenas en editores o visores web que consuman bloques de texto y PNG por separado.

## Benchmarks y rendimiento

Resultados sobre el benchmark oficial de 230 problemas EduIllustrate, con `generate_explanation.py` sin modificar (`temperature=0.7`, `--max_retries 3`) y `evaluate.py --eval_type doc` con juez neutro fijo (`doubao-seed-2.1-pro`, `temperature=0.0`):

| Modelo (VLM 8B) | Tasa de exito | Escenas renderizadas | Compilacion 1er intento | Fix de traceback | Layout 2D | Precision MC | TC | ELQ | TDC | Prob GM | Col GM | E2E |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct (base) | 56,96% (131) | 270 | 42,0% | 62,3% | 0,6847 | 60,00% | 68,40 | 59,09 | 36,14 | 41,88 | 46,24 | 23,85 |
| EduIllustrate-Qwen3-VL-8B-SFT | 69,57% (160) | 433 | 61,7% | 65,5% | 0,7338 | 56,67% | 88,50 | 57,93 | 38,60 | 42,59 | 44,91 | 29,63 (+24,2%) |
| EduIllustrate-Qwen3-VL-8B-GRPO | 75,65% (174) | 462 | 65,3% | 70,4% | 0,7584 | 62,96% | 88,28 | 60,18 | 40,11 | 42,63 | 45,15 | 32,25 (+35,2%) |
| EduIllustrate-Qwen3-VL-8B-GRPO-WiSE | 71,74% (165) | 447 | 60,7% | 70,4% | 0,7510 | 54,39% | 86,42 | 61,26 | 39,53 | 44,44 | 46,75 | 31,88 (+33,7%) |

En el subconjunto estricto de pares emparejados de cuatro vias (n=57), GRPO alcanza 47,28% en Col GM y 44,97% en Prob GM, frente a 46,53%/42,99% del base y 44,69%/42,25% del SFT. Las mejoras clave del SFT frente al base son: tasa de exito +12,61 pp, compilacion al primer intento +19,7 pp y claridad tipografica +20,10 pp.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 17,5 GB para los pesos, mas overhead de cache KV y memoria de activaciones; con contexto de 24.576 tokens conviene reservar al menos 24-32 GB.
- GPU recomendadas: A100 40/80 GB y H100 para serving de produccion con contexto largo; A100 fue la plataforma usada en entrenamiento (8 unidades).
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con contexto moderado, y con mas holgura en RTX 3090/4090 si se reduce `max-model-len`; en GPUs de 16 GB seria necesario cuantizar, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: vLLM es la opcion documentada por el autor (`vllm serve PeterChan66/EduIllustrate-Qwen3-VL-8B-SFT --max-model-len 24576 --dtype bfloat16`); al ser un modelo Qwen3-VL en safetensors, es compatible con el ecosistema habitual de serving, aunque el autor no documenta recetas para llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Requiere ademas un entorno con Manim instalado y capacidad de compilacion de LaTeX para ejecutar la etapa de renderizado de diagramas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EduIllustrate-Qwen3-VL-8B-SFT | 8,77B | no disponible (entrenamiento a 20.480; serving a 24.576) | Generacion de explicaciones STEM con diagramas Manim | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible | VLM generalista | Apache 2.0 | Hugging Face |
| EduIllustrate-Qwen3-VL-8B-GRPO | 8,77B | no disponible | Misma tarea, con RL verificable | Apache 2.0 | Hugging Face |
| EduIllustrate-Qwen3-VL-8B-GRPO-WiSE | 8,77B | no disponible | Misma tarea, con WiSE-FT | Apache 2.0 | Hugging Face |

Frente al base, el SFT mejora la tasa de exito del pipeline (69,57% vs 56,96%), la compilacion al primer intento (61,7% vs 42,0%) y la claridad tipografica (88,50 vs 68,40), aunque pierde en precision de respuesta multiple (56,67% vs 60,00%) y en ELQ (57,93 vs 59,09). Frente al checkpoint GRPO de la misma familia, el SFT queda por debajo en tasa de exito (69,57% vs 75,65%) y en layout 2D (0,7338 vs 0,7584). No se dispone de comparaciones con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta afinado para el flujo EduIllustrate de cuatro etapas; su rendimiento fuera de ese pipeline y de problemas K-12 STEM no esta documentado.
- Precision de respuesta multiple inferior al base (56,67% frente a 60,00%), lo que sugiere cierta perdida de capacidad generalista tras el SFT.
- Tasa de exito del 69,57% implica que aproximadamente 3 de cada 10 problemas no completan el pipeline correctamente; en produccion se necesita gestion de reintentos y validacion posterior.
- Riesgo de alucinacion en la generacion de codigo Manim y en la interpretacion de diagramas de entrada, mitigado solo parcialmente por el bucle de correccion de tracebacks.
- Idiomas soportados no documentados; el entrenamiento se centra en problemas K12-Vista, sin garantia de cobertura multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de Qwen3-VL-8B-Instruct y de Manim; conviene revisar las condiciones de las dependencias del pipeline de renderizado.
- Requiere entorno de ejecucion con Manim y LaTeX, lo que anade complejidad operativa frente a un modelo de solo texto.
- Fecha de creacion en el repositorio (2026-12-09) y ausencia de descargas y likes: modelo muy reciente y sin validacion independiente de la comunidad.
- El checkpoint SFT esta pensado como base para GRPO; para maxima calidad en el benchmark conviene evaluar tambien los checkpoints GRPO y WiSE de la misma familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Checkpoint GRPO: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO
- Checkpoint GRPO-WiSE: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-WiSE
- Repositorio GitHub (codigo, dataset y log tecnico): https://github.com/ECNU-innoSpark/EduIllustrate/tree/feat/post-train-sft-grpo-8b
- Log tecnico y de evaluacion completo: https://github.com/ECNU-innoSpark/EduIllustrate/blob/feat/post-train-sft-grpo-8b/docs/POST_TRAINING_DATA_SYNTHESIS_LOG.md
