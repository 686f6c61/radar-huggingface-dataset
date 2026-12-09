# PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO

## Resumen

EduIllustrate-Qwen3-VL-8B-GRPO es un ajuste fino del modelo multimodal Qwen3-VL-8B-Instruct desarrollado por PeterChan66 (en el marco del proyecto ECNU-innoSpark/EduIllustrate). El modelo está especializado en la generación de explicaciones educativas STEM intercaladas de texto y diagramas para educación K-12, siguiendo un flujo de cuatro etapas denominado Sequential Scene 1 Anchoring. Resuelve el problema de producir documentos instruccionales completos donde el texto razona y los diagramas se generan de forma programática con Manim, garantizando que el código se compile y que el layout 2D no presente solapamientos.

El post-entrenamiento combina SFT multimodal sobre 8xA100 con GRPO online con recompensas verificables (RLVR), usando un verificador determinista de bounding-boxes sobre los objetos Manim. Sobre el benchmark oficial de 230 problemas, el modelo alcanza una tasa de éxito de pipeline del 75,65 % (frente al 56,96 % del base), una compilación Manim al primer intento del 65,3 % y una puntuación de layout 2D de 0,7584. La licencia es Apache 2.0 y el repositorio ocupa 13,3 GB en formato de pesos de Transformers.

Es relevante ahora porque demuestra que el RL con recompensas verificables aplicado a generación de código visual (Manim) mejora de forma medible tanto la fiabilidad de ejecución como la calidad pedagógica, un nicho poco cubierto por los modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-language con image-text-to-text |
| Parametros totales | 8B (heredados de Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 24576` |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3-VL, no especificados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 13,3 GB, formato Transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa entradas de imagen y texto. Sobre esa base se aplica un pipeline de post-entrenamiento en tres fases: primero un SFT multimodal mixto en 8xA100 con `max_length=20480` y truncamiento cero mediante `logits_to_keep`; después un GRPO online acelerado con vLLM sobre 1.760 rollouts verificados; y finalmente una interpolación WiSE-FT (`0.65 GRPO + 0.35 Base`) que da lugar a la variante WiSE. El entrenamiento se apoya en un verificador determinista de layout 2D que inspecciona los bounding-boxes en tiempo de ejecución dentro de `Scene.construct()`, deteniendo la recursión en `MathTex/Tex/Text/MarkupText/DecimalNumber/Title`, y comprueba solapamiento texto-texto nulo, límites de lienzo `[-7.05, 7.05] x [-3.95, 3.95]` y contraste sobre fondo blanco.

Los datos de entrenamiento pasaron por una descontaminación multimodal de tres capas contra los 230 ítems del benchmark oficial: eliminación exacta por `hash_id` (230 ítems), eliminación por Jaccard de 3-gramas normalizados ≥ 0,42 (102 ítems) y eliminación por distancia de Hamming de `dHash` perceptual de 64 bits ≤ 5 (87 ítems). El filtrado en bucle cerrado produjo 206 trayectorias, 562 escenas con `avg_layout_score = 0.977` y 276 pares reales de corrección de traceback. La innovación principal es el uso de recompensas verificables programáticas (compilación Manim, layout 2D, contraste) en lugar de juicios subjetivos para el RL.

## Capacidades

- Generación de explicaciones educativas STEM intercalando bloques de texto razonado y especificaciones visuales en XML estructurado (`<SCENE_OUTLINE>` con `<TEXT_k>` y `<SCENE_k>`).
- Planificación de convenciones visuales, geometría y layout para escenas ancla.
- Generación de código Python Manim con fondo blanco estático y recuperación automática ante tracebacks del compilador en reintentos sucesivos.
- Ensamblaje de documentos instruccionales completos (`solution.md`) combinando PNG renderizados y bloques de texto.
- Procesamiento de entrada multimodal imagen-texto (lectura de diagramas junto al enunciado del problema).
- Razonamiento multi-paso estructurado en cuatro etapas secuenciales.
- Capacidades heredadas de Qwen3-VL-8B-Instruct (comprensión de imagen, texto conversacional), aunque la model card no las detalla explícitamente.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Generación automática de material didáctico K-12: el modelo recibe un enunciado STEM con diagrama y produce un documento completo con texto explicativo y figuras generadas por código, adecuado para plataformas de contenido educativo que necesitan escalar la producción de ejercicios resueltos.
- Tutoría visual de matemáticas y física: dado un problema con figura, el modelo razona paso a paso y genera diagramas anotados que ilustran cada etapa, aprovechando su tasa de compilación Manim del 65,3 % al primer intento.
- Creación de bancos de problemas con solución visual: el pipeline de cuatro etapas permite generar lotes de problemas con `solution.md` verificable, útil para editoriales y plataformas de evaluación.
- Generación de animaciones educativas estáticas: aunque el foco es estático, el código Manim producido puede adaptarse a secuencias animadas para vídeos explicativos, dado que el modelo domina las convenciones de la librería.
- Evaluación automática de calidad de layout: el verificador de bounding-boxes integrado permite usar el modelo en pipelines de control de calidad de diagramas generados, detectando solapamientos y problemas de contraste.
- Asistencia a docentes en la preparación de clases: el modelo convierte un enunciado y una figura en una explicación estructurada con diagramas, reduciendo el tiempo de preparación de material visual.
- Investigación en RLVR multimodal: sirve como referencia reproducible de GRPO con recompensas verificables sobre código visual, con código y log técnico publicados.

## Benchmarks y rendimiento

Resultados sobre el benchmark oficial de 230 problemas (temperatura 0,7, `--max_retries 3`, juez neutral fijo):

| Modelo (VLM 8B) | Tasa de éxito (N/230) | Escenas renderizadas | Compilación 1er intento | Corrección de traceback | Layout 2D | Precisión MC | TC | ELQ | TDC | Prob GM | Col GM | E2E (SR×ProbGM) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct (base) | 56,96 % (131) | 270 | 42,0 % | 62,3 % | 0,6847 | 60,00 % | 68,40 | 59,09 | 36,14 | 41,88 | 46,24 | 23,85 |
| EduIllustrate-Qwen3-VL-8B-SFT | 69,57 % (160) | 433 | 61,7 % | 65,5 % | 0,7338 | 56,67 % | 88,50 | 57,93 | 38,60 | 42,59 | 44,91 | 29,63 (+24,2 %) |
| EduIllustrate-Qwen3-VL-8B-GRPO | 75,65 % (174) | 462 | 65,3 % | 70,4 % | 0,7584 | 62,96 % | 88,28 | 60,18 | 40,11 | 42,63 | 45,15 | 32,25 (+35,2 %) |
| EduIllustrate-Qwen3-VL-8B-GRPO-WiSE | 71,74 % (165) | 447 | 60,7 % | 70,4 % | 0,7510 | 54,39 % | 86,42 | 61,26 | 39,53 | 44,44 | 46,75 | 31,88 (+33,7 %) |

En el subconjunto estricto de pares emparejados de 4 vías (n=57), GRPO alcanza 47,28 % Col GM / 44,97 % Prob GM, frente a 46,53 % / 42,99 % del base y 44,69 % / 42,25 % del SFT. La model card cita además una ventaja de 4,35x en tasa de renderizado frente a Ministral-3-14B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB en bfloat16 para los 8B parámetros más el codificador visual; el repositorio de 13,3 GB corresponde a pesos en bf16.
- GPU recomendadas: A100 (usadas en el entrenamiento), H100, L40S; para servir con vLLM se recomienda al menos 24 GB de VRAM.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con margen ajustado; en RTX 3090/4080 conviene cuantización (no documentada oficialmente).
- Opciones de despliegue: vLLM es la opción documentada oficialmente (comando `vllm serve` con `--max-model-len 24576 --dtype bfloat16`); llama.cpp, Ollama y TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles. El pipeline requiere hasta 3 reintentos de compilación Manim por problema, lo que añade coste en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de éxito (benchmark EduIllustrate) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EduIllustrate-Qwen3-VL-8B-GRPO | 8B | no disponible (despliegue a 24.576) | 75,65 % | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible | 56,96 % | Apache 2.0 | Hugging Face |
| EduIllustrate-Qwen3-VL-8B-SFT | 8B | no disponible | 69,57 % | Apache 2.0 | Hugging Face |
| Ministral-3-14B | 14B | no disponible | ~17,4 % (inferido de la ventaja 4,35x) | no disponible | no disponible |

La comparativa con modelos generalistas de la misma categoría (por ejemplo, otros VLM 8B como LLaVA o InternVL) no está disponible en la información proporcionada; el benchmark es específico del dominio EduIllustrate.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera del flujo EduIllustrate (cuatro etapas, Manim, STEM K-12) no está evaluado y probablemente degrade respecto al base.
- Tasa de éxito del 75,65 %: aproximadamente uno de cada cuatro problemas no completa el pipeline, por lo que en producción requiere fallback o reintentos.
- Riesgo de alucinación en el razonamiento textual y en las especificaciones visuales; el verificador solo comprueba compilación y layout, no corrección matemática.
- Idiomas soportados no documentados; el benchmark y los datos parecen centrados en inglés educativo, sin garantías para castellano.
- Dependencia de Manim: la salida es código Python que debe ejecutarse en un entorno con Manim instalado y recursos de renderizado.
- Sesgos del modelo base Qwen3-VL no evaluados en esta ficha; la descontaminación se limita al benchmark oficial.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct debe verificarse por si añade condiciones adicionales.
- Datos de benchmarks generados por el propio autor; no hay evaluación independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante SFT: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-SFT
- Variante GRPO-WiSE: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-WiSE
- GitHub (código, dataset y log técnico): https://github.com/ECNU-innoSpark/EduIllustrate/tree/feat/post-train-sft-grpo-8b
- Log técnico y de evaluación completo: https://github.com/ECNU-innoSpark/EduIllustrate/blob/feat/post-train-sft-grpo-8b/docs/POST_TRAINING_DATA_SYNTHESIS_LOG.md
