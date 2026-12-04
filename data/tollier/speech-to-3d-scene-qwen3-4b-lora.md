# tollier/speech-to-3d-scene-qwen3-4b-lora

## Resumen

Trouvadour es un adaptador LoRA sobre el modelo Qwen3-4B-Instruct-2507 en cuantización de 4 bits para MLX, desarrollado por Théo Ollier (usuario tollier). Su propósito es convertir descripciones habladas de escenas en instrucciones incrementales para construir geometría 3D en tiempo real: tras cada palabra recibida, el modelo decide si esperar, crear o modificar un objeto, corregir una suposición previa o confirmar definitivamente un objeto. La salida es un lenguaje de construcción compacto (cajas, cilindros, esferas y repeticiones) que se renderiza con three.js.

El modelo aborda el problema de la interacción simultánea entre habla y generación de contenido: en lugar de esperar a que el usuario termine la frase, el sistema va construyendo la escena palabra a palabra, mostrando objetos tentativos como "fantasmas" y consolidándolos cuando la descripción es inequívoca. Esto es relevante para interfaces de voz inmersivas, prototipado rápido de escenas y estudios de interacción en tiempo real.

Se trata de un adaptador LoRA de rango 8 entrenado sobre las últimas 16 capas del modelo base, con 1.897 secuencias sintéticas de entrenamiento y 50 de validación. El proyecto se declara cerrado en su versión v0.1, sin versiones posteriores previstas. La licencia es Apache-2.0 y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA |
| Parametros totales | 4B (modelo base); el adaptador LoRA no declara recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó longitud máxima de 512 tokens) |
| Tipos de cuantizacion | 4 bits (modelo base mlx-community); el adaptador se distribuye en precisión MLX |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (adaptador LoRA para mlx_lm) |
| Rank LoRA | 8 |
| Escala LoRA | 20 |
| Dropout LoRA | 0 |
| Capas adaptadas | últimas 16 |
| Dataset de entrenamiento | linagora/MinecraftStructuredDialogueCorpus (CC0) reescrito |
| Tamaño del repo | 0.0 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros en cuantización de 4 bits para MLX. El LoRA tiene rango 8, escala 20, dropout 0 y se aplica únicamente a las últimas 16 capas del modelo base. El entrenamiento se realizó con `mlx_lm.lora`, con batch de 4, tasa de aprendizaje 1e-4, longitud máxima de 512 tokens y checkpoint en el paso 850.

Los datos de entrenamiento consisten en 1.897 secuencias sintéticas de streaming (más 50 de validación). Las semillas provienen de instrucciones de construcción reales del Minecraft Structured Dialogue Corpus (CC0), que fueron reescritas por Claude Opus en descripciones de estilo hablado con ediciones temporizadas y posteriormente validadas por un verificador automático. La innovación técnica principal es el formato de decisión por palabra: tras cada token de entrada, el modelo emite una de cuatro acciones (`wait`, edición con `+`, revisión con `revise` o confirmación con `commit`), lo que permite construir la escena de forma incremental y corregir sobre la marcha.

## Capacidades

- Generación incremental de instrucciones de construcción 3D palabra a palabra, con decisión de esperar, editar, revisar o confirmar.
- Producción de un lenguaje de construcción compacto con primitivas geométricas: cajas, cilindros, esferas y repeticiones.
- Manejo de correcciones en mitad de la frase (por ejemplo, "cinco, no, siete") mediante la acción `revise`.
- Modificación de objetos ya creados (cambios de dimensiones, color, número de repeticiones, espaciado).
- Confirmación explícita de objetos mediante `commit`, que convierte objetos tentativos en sólidos.
- Generación de salida válida en el 89 % de los ejemplos evaluados.
- Soporte de decodificación greedy (temperatura 0) para reproducibilidad.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Interfaces de voz para diseño de escenas: el modelo permite que un usuario describa una escena en voz alta y vea cómo los objetos aparecen y se ajustan en tiempo real, gracias a su decisión por palabra de esperar o actuar.
- Prototipado rápido de entornos 3D en three.js: integrado en un pipeline de renderizado web, traduce descripciones habladas en geometría primitiva lista para previsualizar, adecuado por su salida en un lenguaje de construcción simple.
- Herramientas de accesibilidad para creación de contenido 3D: personas con movilidad reducida pueden construir escenas mediante dictado, aprovechando la capacidad de corrección incremental (`revise`) para ajustar errores de reconocimiento.
- Docencia y demostraciones de interacción simultánea habla-acción: sirve como ejemplo funcional de streaming text-to-3D en cursos de HCI o procesamiento de lenguaje, dado que el proyecto es de código abierto y licencia Apache-2.0.
- Generación de borradores de escenas para videojuegos o simulaciones: el modelo produce repeticiones parametrizadas (por ejemplo, filas de postes con espaciado configurable), útil para generar layouts preliminares que luego se refinan manualmente.
- Investigación en corrección incremental: el formato de acciones `wait`/`+`/`revise`/`commit` permite estudiar cómo los modelos manejan la incertidumbre y la autocorrección en tiempo real, con métricas publicadas de recall y precisión de edición.
- Previsualización de instrucciones de montaje: a partir de descripciones habladas de ensamblajes simples, el modelo puede generar una representación geométrica tentativa para verificación visual antes de la construcción real.

## Benchmarks y rendimiento

Evaluación sobre 150 ejemplos reservados, alimentados palabra a palabra con decodificación greedy:

| Métrica | Resultado |
|---|---|
| Recall de edición (valores ignorados) | 57 % |
| Precisión de edición (valores ignorados) | 51 % |
| Recall de edición (texto exacto) | 31 % |
| Ejemplos totalmente correctos | 7 % |
| Salida válida | 89 % |

"Valores ignorados" significa que se cuenta la acción correcta sobre el objeto correcto aunque el tamaño o el color sean erróneos. No se han publicado comparaciones con modelos alternativos ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 2-3 GB; el adaptador LoRA añade una cantidad marginal. Cabe holgadamente en GPUs de consumo con 8 GB o más.
- GPU recomendadas: el adaptador está diseñado para MLX, por lo que requiere Apple Silicon (M1, M2, M3, M4 o superiores). No se distribuyen pesos para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y memoria unificada suficiente (8 GB o más).
- Opciones de despliegue: `mlx_lm` con `load` y `stream_generate`; no se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es específico de MLX.
- Latencia y throughput estimados: no medidos según la model card.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos alternativos de streaming text-to-3D en la información proporcionada. Como referencia del modelo base:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Trouvadour (este) | 4B (base) + LoRA r8 | no disponible | Apache-2.0 | Hugging Face, MLX |
| Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Alternativas de text-to-3D | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo acepta texto limpio ya transcrito; no procesa audio directamente.
- Los tamaños y posiciones de los objetos son frecuentemente erróneos: solo el 7 % de los ejemplos son totalmente correctos.
- La latencia, el parpadeo visual y la comparación con una línea base offline no se midieron.
- Los datos son sintéticos y en inglés; el lenguaje de construcción es específico de este proyecto y no se generaliza a otras gramáticas.
- Proyecto cerrado en v0.1: no habrá correcciones ni mejoras posteriores.
- Riesgo de alucinación en dimensiones, colores y recuentos, aunque la estructura de acciones suele ser válida (89 %).
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de garantías y el estado de proyecto cerrado desaconsejan su uso en producción sin validación adicional.
- No soporta tool calling, agentes ni multimodalidad; su ámbito es estrictamente la generación de instrucciones de construcción 3D a partir de palabras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tollier/speech-to-3d-scene-qwen3-4b-lora
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Dataset de semillas: https://huggingface.co/datasets/linagora/MinecraftStructuredDialogueCorpus
- Perfil del autor: https://huggingface.co/tollier
