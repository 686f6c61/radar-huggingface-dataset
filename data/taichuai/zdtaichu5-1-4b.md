# TaichuAI/ZDTaichu5.1-4B

## Resumen
ZDTaichu5.1-4B es un modelo fundacional multimodal de 4B parámetros desarrollado por TaichuAI, orientado a la comprensión del mundo físico y a la acción encarnada de horizonte largo. Combina un decodificador de lenguaje Qwen3.5-4B con un codificador visual C-RADIOv4-H de resolución dinámica y un proyector Pixel Shuffle + MLP, aceptando texto, imágenes de una o varias vistas y vídeo para producir razonamiento en lenguaje natural, planes estructurados y código Python ejecutable de control robótico.

Su relevancia radica en que un único conjunto de pesos de 4B, a través del arnés de ejecución PyRUA, puede invocar habilidades VLA o controlar directamente efectores finales, abarcando cuatro suites de simulación y robots reales. El modelo declara resultados competitivos frente a referencias mucho mayores: 85,00 % en LIBERO-PRO con herramientas VLA, 64,00 % en RoboTwin 2.0 y 46,80 % en RoboCasa365, además de una media de 71,06 en 14 benchmarks de visión general y razonamiento espacial y 64,57 en cinco benchmarks espaciales encarnados.

La ficha se basa únicamente en la información publicada en la model card y en los metadatos de Hugging Face. Los datos marcados como no disponibles no aparecen en dichas fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal multimodal (`ZDTaichu5_1_ForConditionalGeneration`); decodificador Qwen3.5-4B + codificador visual C-RADIOv4-H con Pixel Shuffle y proyector MLP |
| Parametros totales | 4B (según la denominación del modelo; recuento de parámetros no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (requiere `custom_code`) |
| Resolucion de vision | Entrada de imagen con resolución dinámica y codificación de vídeo de dos fotogramas |
| Modalidades de entrada | Texto, imágenes de una o varias vistas y vídeo |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 11,3 GB |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de lenguaje causal multimodal: un decodificador Qwen3.5-4B se combina con el codificador visual C-RADIOv4-H, cuyas características se proyectan mediante Pixel Shuffle y un MLP hacia el espacio del decodificador. La visión opera con resolución dinámica para imágenes y con codificación de dos fotogramas para vídeo, lo que permite manejar entradas de una o varias vistas. El contexto declarado alcanza hasta 256K tokens, un valor notable para un modelo de 4B y relevante en tareas de manipulación de horizonte largo donde el historial de observaciones y acciones crece rápidamente.

En cuanto al entrenamiento, la model card no detalla el número de tokens ni la composición del corpus. Sí se indica que el modelo se publica junto con pipelines completos de SFT (MS-SWIFT + mcore-bridge) y de RL en línea (verl + Megatron Bridge), así como con el conjunto de datos RUA-SFT, trayectorias seleccionadas de ZDTaichu5.1-RUA-SFT y el conjunto ZDTaichu5.1-RUA-RL. La existencia de una fase de RL en línea sugiere optimización posterior al SFT, aunque no se especifica el algoritmo concreto ni los datos de preferencia empleados. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto y razonamiento multimodal sobre entradas de texto, imagen y vídeo.
- Comprensión de vídeo mediante codificación de dos fotogramas y entrada de imágenes de una o varias vistas.
- Razonamiento espacial y encarnado: percepción espacial básica, razonamiento espacial complejo y comprensión de escenas físicas.
- Generación de planes estructurados y código Python ejecutable de control robótico.
- Ejecución de habilidades VLA y control directo de efectores finales (Direct EEF Control) a través del arnés PyRUA.
- Soporte de agentes y razonamiento multi-paso orientado a manipulación de horizonte largo.
- Capacidades de OCR y razonamiento matemático multimodal (MathVista Mini, WeMath, MathVerse Mini).
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling o function calling: no disponible explícitamente en la información proporcionada, aunque el uso de herramientas VLA está documentado.

## Casos de uso
- Manipulación robótica de horizonte largo en simulación: el modelo puede generar planes y código de control para tareas de varios pasos en LIBERO-PRO, RoboTwin 2.0 y RoboCasa365, donde declara 85,00 %, 64,00 % y 46,80 % respectivamente con herramientas VLA habilitadas.
- Control directo de efectores finales: mediante Direct EEF Control, un único checkpoint de 4B puede emitir comandos de bajo nivel para el efector final, con 83,10 % en LIBERO-PRO, lo que simplifica el despliegue al evitar un pipeline separado de planificación y control.
- Agente encarnado con memoria de contexto largo: la ventana de hasta 256K tokens permite mantener el historial completo de observaciones, acciones y retroalimentación en episodios largos de manipulación sin truncar el contexto.
- Comprensión de vídeo para robótica: la codificación de dos fotogramas y la resolución dinámica permiten analizar secuencias de cámara para detectar cambios de estado, verificar el progreso de una tarea o interpretar demostraciones.
- Razonamiento espacial en entornos domésticos: con 62,57 en RoboSpatial-Home y 62,27 en ViewSpatial, el modelo es adecuado para tareas de localización, orientación y relación entre objetos en escenas interiores.
- OCR y lectura de documentos en flujos multimodal: con 86,90 en OCRBench, puede extraer texto de imágenes en aplicaciones de inspección o documentación técnica combinadas con razonamiento visual.
- Evaluación de modelos encarnados en investigación: al publicarse el arnés de evaluación de cuatro suites y los datasets RUA-SFT y RUA-RL, sirve como base reproducible para comparar políticas de manipulación a escala 4B.

## Benchmarks y rendimiento

### Manipulación encarnada

| Configuracion | Modelo | LIBERO-PRO (%) | RoboTwin 2.0 (%) | RoboCasa365 (%) |
|---|---|---:|---:|---:|
| Con VLA | GPT-6 Astra | 88,00 | 66,80 | 56,40 |
| Con VLA | ZDTaichu5.1-4B (4B) | 85,00 | 64,00 | 46,80 |
| Con VLA | Qwen3.8-Flash-Next | 75,00 | 62,00 | 37,20 |
| Con VLA | DeepSeek-V4.1-Flash-1017 | 70,50 | 57,60 | 47,10 |
| Con VLA | Qwen3.5-27B | 38,10 | 20,80 | 32,00 |
| Con VLA | Qwen3.5-4B | 13,50 | 14,00 | 26,80 |
| Direct EEF Control | GPT-6 Astra | 82,00 | 66,40 | 36,40 |
| Direct EEF Control | ZDTaichu5.1-4B (4B) | 83,10 | 41,60 | 14,80 |
| Direct EEF Control | Fast RUA-27B* | 83,00 | 41,20 | 11,47 |
| Direct EEF Control | TinyAstral-4B | 78,30 | 62,80 | — |

En RoboDojo bajo Direct EEF Control, el checkpoint publicado alcanza 25,28 de puntuación de finalización y 17,62 % de tasa de éxito, frente a 22,03 y 17,33 % de Fast RUA-27B*. El especialista de 4B para RoboDojo (38,77 de puntuación y 34,17 % de tasa de éxito) se reporta en la página del proyecto, pero sus pesos no son de código abierto.

### Comparativa espacial encarnada (5 benchmarks)

| Modelo | RoboSpatial-Home | VSI-Bench | ViewSpatial | ERQA | CV-Bench | Media |
|---|---:|---:|---:|---:|---:|---:|
| ZDTaichu5.1-4B (4B) | 62,57 | 57,24 | 62,27 | 51,50 | 89,28 | 64,57 |
| Cosmos3 Nano | 66,40 | 50,40 | 55,00 | 47,50 | 88,30 | 61,52 |
| ACE-Brain-0.5 (8B) | 65,90 | 57,90 | 48,30 | 45,30 | 85,00 | 60,48 |
| Embodied-R1.5 (8B) | 72,00 | 56,30 | 43,90 | 42,30 | 86,90 | 60,28 |
| RoboBrain 2.5 (8B) | 67,30 | 43,90 | 39,30 | 44,30 | 88,00 | 56,56 |
| MiMo Embodied (7B) | 60,10 | 45,00 | 39,70 | 44,80 | 89,40 | 55,80 |

### Visión general y razonamiento espacial (14 benchmarks)

| Categoria | Benchmark | ZDTaichu5.1-4B | Qwen3.5-4B | ZDTaichu5.0-9B | Gemma-4-31B | GPT-6-Luna | Gemini-4-Hydrogen |
|---|---|---:|---:|---:|---:|---:|---:|
| Visión general | MMStar | 79,80 | 76,93 | 76,80 | 77,30 | 79,47 | 80,80 |
| Visión general | AI2D | 92,75 | 88,05 | 91,48 | 89,00 | 91,71 | 93,62 |
| Visión general | RealWorldQA | 81,05 | 78,69 | 76,99 | 72,30 | 81,31 | 86,62 |
| Visión general | OCRBench | 86,90 | 84,90 | 85,50 | 86,10 | 79,60 | 88,10 |
| Razonamiento multimodal | MathVista Mini | 86,40 | 84,40 | 84,50 | 79,30 | 82,80 | 85,80 |
| Razonamiento multimodal | WeMath | 77,81 | 78,00 | 75,90 | 83,43 | 81,24 | 81,62 |
| Razonamiento multimodal | MathVerse Mini (solo visión) | 82,61 | 80,84 | 76,40 | 77,54 | 83,88 | 84,14 |
| Percepción espacial básica | SparBench | 58,98 | 40,37 | 51,82 | 46,60 | 53,14 | 51,26 |
| Razonamiento espacial complejo | VSI-Bench | 57,24 | 34,91 | 59,69 | 48,10 | 53,56 | 45,44 |
| Razonamiento espacial complejo | MMSI-Bench | 40,60 | 31,30 | 47,20 | 37,00 | 45,40 | 48,70 |
| Razonamiento espacial complejo | MindCube-tiny | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card resume estos resultados en una media de 71,06 en 14 benchmarks, con ventaja sobre Qwen3.5-4B en 13 de 14 tareas y una ventaja media de +15,63 en 7 benchmarks espaciales y encarnados. Las filas restantes de la tabla de 14 benchmarks no están completas en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 11,3 GB, pero se advierte explícitamente que no debe inferirse VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la model card. El modelo requiere `custom_code` y define la clase `ZDTaichu5_1_ForConditionalGeneration`, por lo que la carga debe hacerse con `trust_remote_code` habilitado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media espacial encarnada (5 benchmarks) | LIBERO-PRO con VLA (%) | Licencia |
|---|---|---|---|---|---|
| ZDTaichu5.1-4B | 4B | Hasta 256K | 64,57 | 85,00 | No disponible |
| Cosmos3 Nano | No disponible | No disponible | 61,52 | No disponible | No disponible |
| ACE-Brain-0.5 | 8B | No disponible | 60,48 | No disponible | No disponible |
| Embodied-R1.5 | 8B | No disponible | 60,28 | No disponible | No disponible |
| RoboBrain 2.5 | 8B | No disponible | 56,56 | No disponible | No disponible |
| MiMo Embodied | 7B | No disponible | 55,80 | No disponible | No disponible |
| Qwen3.5-4B | 4B | No disponible | No disponible | 13,50 | No disponible |

Frente a los modelos encarnados de 7B y 8B comparados, ZDTaichu5.1-4B obtiene la mejor media en los cinco benchmarks espaciales con la mitad de parámetros. Frente a Qwen3.5-4B, del que reutiliza el decodificador, la diferencia en LIBERO-PRO con VLA es de 71,5 puntos porcentuales (85,00 frente a 13,50). No se dispone de datos de licencia ni de contexto de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias
- Licencia no disponible: no puede confirmarse si el uso comercial está permitido. Es un bloqueo potencial para producción hasta que el autor publique los términos.
- Idiomas limitados a inglés y chino; no se declara soporte de español ni de otras lenguas.
- Riesgo de alucinación no cuantificado: no se publican tasas de alucinación ni evaluaciones de calibración.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El recuento de parámetros no está verificado y la model card advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- Los resultados de manipulación con VLA dependen del arnés PyRUA y de habilidades VLA externas; no son comparables con los de Direct EEF Control, donde el rendimiento en RoboTwin 2.0 cae a 41,60 % y en RoboCasa365 a 14,80 %.
- El especialista de 4B para RoboDojo que logra 38,77 de puntuación y 34,17 % de tasa de éxito no tiene pesos abiertos; solo se liberan trayectorias SFT y el arnés de evaluación.
- Requiere `custom_code` y `trust_remote_code`, lo que implica ejecutar código del autor al cargar el modelo.
- La model card no documenta cuantizaciones disponibles, lo que dificulta el despliegue en hardware de consumo.
- Los benchmarks comparan con modelos cuyos nombres y resultados provienen de la propia model card; no se han verificado de forma independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TaichuAI/ZDTaichu5.1-4B
- Página del proyecto: https://taichu-ai.github.io/ZDTaichu5.1-4B
- Repositorio GitHub: https://github.com/Taichu-AI/ZDTaichu5.1-4B
- ModelScope: https://modelscope.cn/models/TaichuAI/ZDTaichu5.1-4B
- Dataset RUA-SFT: https://huggingface.co/datasets/TaichuAI/ZDTaichu5.1-RUA-SFT
- Dataset RUA-RL: https://huggingface.co/datasets/TaichuAI/ZDTaichu5.1-RUA-RL
