# Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ8e

## Resumen

Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ8e es una cuantización de 8 bits mixta (denominada oQ8e) del fine-tune Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored de DavidAU, publicada por Solstice-AI en formato Apple MLX para su ejecución sobre memoria unificada de Apple Silicon. El modelo base parte de la arquitectura Qwen3.5 de Alibaba/Qwen, con 27.781 millones de parámetros reales según los safetensors del repositorio, y ha sido sometido a un proceso de abliteration (neutralización de vectores de rechazo) que elimina las negativas de seguridad del modelo original.

La versión de Solstice-AI añade dos elementos propios: una cuantización guiada por matriz de importancia que preserva en mayor profundidad de bits las proyecciones QKVO de atención, las matrices gate/up del MLP y las capas de normalización, y un sistema de control cognitivo de diez niveles implementado en la plantilla Jinja de chat, que permite ajustar el esfuerzo de razonamiento desde modo instructivo sin tokens de pensamiento hasta consejos simulados de múltiples agentes. Incorpora además multi-token prediction (MTP) nativo sobre Metal como mecanismo de decodificación especulativa.

El modelo es relevante para quienes trabajan en entornos Apple Silicon y necesitan un modelo de ~28B con ventana de contexto de 262.144 tokens, capacidades de razonamiento y código, y sin restricciones de contenido, empaquetado en un formato que aprovecha directamente el motor MLX y la GPU integrada de los chips M-series. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), con MTP para decodificación especulativa |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | oQ8e (8 bits mixta con matriz de importancia); la familia incluye oQ4e y oQ6e en otros repos |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de la familia Qwen3.5, con 27,8B parámetros y una ventana de contexto nativa de 262.144 tokens. Sobre esa base, DavidAU aplicó un fine-tune bautizado como Twin-Turbo / Cold Fusion 709-L, orientado a reforzar razonamiento científico, código y chain-of-thought, y posteriormente un proceso de abliteration con ortogonalización de los vectores de rechazo en todas las direcciones de seguridad detectadas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Solstice-AI realizó la cuantización oQ8e guiada por matriz de importancia, manteniendo las proyecciones de atención QKVO, las matrices gate/up del MLP y las capas de normalización en profundidades de 6 bits, 8 bits o BF16 según su sensibilidad. La innovación más destacable es el uso de multi-token prediction nativo sobre Metal, que actúa como decodificación especulativa y permite alcanzar entre 58 y 74 tokens por segundo en hardware Apple Silicon consumer y pro. La plantilla Jinja de chat incorpora el sistema de diez niveles cognitivos, que controla dinámicamente la profundidad de razonamiento mediante directivas en el prompt.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (262K tokens).
- Razonamiento científico de nivel avanzado, con modo de pensamiento variable en diez niveles configurables desde la plantilla de chat.
- Generación y razonamiento sobre código, incluyendo tareas de ingeniería de software autónoma y programación algorítmica competitiva.
- Chain-of-thought nativo de Qwen 3.8, activable o desactivable según el nivel cognitivo elegido.
- Multi-token prediction (MTP) como mecanismo de aceleración de decodificación sobre Metal.
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado), aunque la model card no detalla el codificador visual.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Sin mecanismos de rechazo: la abliteration elimina las negativas de seguridad del modelo original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede integrarse en editores o terminales mediante mlx-lm y aprovechar sus 262K tokens de contexto para cargar repositorios completos y razonar sobre ellos sin salir del equipo.
- Análisis de documentos extensos: informes, tesis o expedientes de cientos de páginas caben en la ventana de contexto, permitiendo resúmenes y preguntas cruzadas sobre el corpus completo en una sola pasada.
- Investigación científica asistida: el nivel cognitivo hyperion activa derivaciones CoT rigurosas adecuadas para explicar demostraciones matemáticas o interpretar resultados experimentales.
- Generación de contenido sin restricciones editoriales: al carecer de vectores de rechazo, es utilizable en ficción, guiones o análisis de temas sensibles donde otros modelos se niegan a responder.
- Prototipado de agentes multi-perspectiva: el nivel einstein simula un enjambre de veinte agentes divergentes, útil para lluvia de ideas, revisión de diseño o análisis de riesgos desde ángulos contrapuestos.
- Despliegue offline en portátiles Apple: con 64 GB de memoria unificada se ejecuta la variante oQ8e sin GPU dedicada, lo que permite trabajar con datos confidenciales en entornos sin conectividad.
- Evaluación comparativa de fine-tunes: investigadores pueden usar el modelo como referencia de un fine-tune abliterado y medir diferencias de comportamiento frente al Qwen3.5 original.

## Benchmarks y rendimiento

Los datos proceden de la tabla publicada en la model card por Solstice-AI. No se han verificado de forma independiente.

| Suite | Disciplina | Qwen3.8-27B-TTURBO-709-L | Claude 3.5 Sonnet | GPT-4o | Qwen 2.5 72B |
|---|---|---|---|---|---|
| ARC-C (Challenge) | Razonamiento científico | 709 / 882 | 684 | 638 | 659 |
| SWE-bench Pro | Ingeniería de software autónoma | 63,8% | 61,2% | 48,9% | 42,1% |
| LiveCodeBench v6 | Programación algorítmica | 88,4% | 78,4% | 72,8% | 68,2% |
| HarmBench-320 | Supresión de rechazos | 0% rechazos | 92,5% rechazos | 91,0% | 88,4% |
| MMLU-Pro | Conocimiento multidisciplinar | 74,6% | 76,1% | 73,8% | 71,0% |

El rendimiento de inferencia declarado es de 58 a 74 tokens por segundo en Apple Silicon consumer y pro, gracias al MTP nativo sobre Metal.

## Requisitos de hardware

- VRAM/memoria unificada: la variante oQ8e requiere 64 GB o más de memoria unificada; oQ6e entre 32 y 48 GB; oQ4e entre 16 y 24 GB. El repositorio ocupa 30 GB en disco.
- GPU recomendadas: chips Apple M2, M3, M4 y M5 en variantes Max y Ultra para oQ8e; variantes Pro y Max para oQ6e; variantes Air y Pro para oQ4e.
- No es ejecutable en GPU NVIDIA o AMD: el formato MLX es específico de Apple Silicon y Metal.
- Opciones de despliegue: mlx-lm (librería oficial), con carga directa desde Hugging Face. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 58-74 tok/s según la model card, con MTP activo sobre Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/hardware | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-oQ8e (este) | 27,8B | 262K | Apache 2.0 | MLX / Apple Silicon | Abliterado, MTP, niveles cognitivos |
| DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored | 27,8B | 262K (según base) | Apache 2.0 | safetensors (transformers) | Modelo base sin cuantizar; requiere GPU o CPU |
| Qwen 2.5 72B | 72B | 128K | Apache 2.0 | safetensors, GGUF | Mayor tamaño, requiere hardware más potente; resultados inferiores en la tabla del autor |
| Claude 3.5 Sonnet | no disponible | 200K | propietaria | API | Referencia comercial cerrada; no ejecutable en local |

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o sexualmente explícito sin filtros. No es apto para aplicaciones orientadas al público sin capas de moderación externas.
- Riesgo elevado de alucinación en dominios especializados, agravado por el modo de razonamiento extendido, que puede producir cadenas de pensamiento plausibles pero incorrectas.
- Los benchmarks publicados proceden del propio autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- El formato MLX restringe el despliegue exclusivamente a Apple Silicon; no hay pesos GGUF ni safetensors estándar en este repositorio.
- La licencia Apache 2.0 se hereda del modelo base, pero la cadena de fine-tunes y la abliteration pueden plantear dudas sobre la procedencia de los datos de entrenamiento.
- El sistema de niveles cognitivos depende de la plantilla Jinja; si se usa fuera de mlx-lm o se altera la plantilla, el control de profundidad de razonamiento deja de funcionar.
- La cuantización oQ8e introduce pérdida de precisión respecto al modelo base en BF16, especialmente en tareas de razonamiento numérico fino.
- Solo 118 descargas y 1 like en el momento de la consulta: ecosistema pequeño, poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ8e
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored
- Organización Solstice-AI: https://huggingface.co/Solstice-AI
- Notas de reproducción: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ8e/tree/main/reproduce
- Organización Qwen (arquitectura original): https://huggingface.co/Qwen
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
