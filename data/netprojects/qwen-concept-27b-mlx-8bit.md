# netprojects/Qwen-Concept-27B-MLX-8bit

## Resumen

Qwen Concept 27B es una variante editada de Qwen3.8-27B en la que Concept Country ha modificado nueve proyecciones MLP (`mlp.down_proj` de las capas 32, 34, ..., 48) mediante programación en espacio de pesos, con el objetivo de que el modelo llegue a la respuesta con menos tokens de razonamiento. Esta ficha concreta, publicada por NetProjects (Internet Projects Ltd), es la conversión a formato MLX con cuantización 8-bit del modelo de lenguaje y torre de visión en bf16, pensada para ejecutarse en Apple Silicon mediante `mlx-lm` y `mlx-vlm`.

El modelo conserva la arquitectura y capacidades de Qwen3.8-27B: 27.356.728.560 parámetros totales, pipeline `image-text-to-text` (visión-lenguaje), modo de razonamiento con etiquetas think y licencia Apache-2.0. La edición es quirúrgicamente pequeña: 842 de 851 tensores del modelo de lenguaje son idénticos al original y solo nueve difieren entre un 0,4 % y un 0,6 % en norma, lo que reduce el riesgo de degradación frente al modelo base.

Su relevancia práctica está en el ahorro de cómputo en razonamiento: según las mediciones del autor, en MATH-500 nivel 5 con decodificación greedy y tope de 3.072 tokens, la versión 4-bit de Concept reduce los tokens de pensamiento medios un 31 % (1.202 frente a 1.746) y eleva la tasa de respuesta correcta del 55 % al 73 % respecto a Qwen3.8-27B 4-bit, principalmente porque termina el razonamiento dentro del límite con más frecuencia (83 % frente a 58 %). El build 8-bit aquí descrito mantiene el 99,0 % del mismo siguiente token que el bf16 en 12 prompts con 96 tokens forzados por profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen3.8), con torre de visión; edición en 9 capas MLP |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit afín con group size 64 (LM); torre de visión en bf16; builds alternativos 4-bit y 6-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |
| Tamano del repo | 29,5 GB |
| Modelo base | ConceptCountry/qwen-concept-27b (revision `4c96373`, bf16) |
| Pipeline | image-text-to-text |
| Fidelidad al bf16 | 99,0 % mismo siguiente token en 12 prompts, 96 tokens forzados |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen3.8 con 27.356 millones de parámetros, al que se le añade una torre de visión para entrada de imagen y texto. La intervención de Concept Country no es un fine-tuning: se trata de una edición directa de pesos en espacio de parámetros que modifica exclusivamente las proyecciones `mlp.down_proj` de las capas 32, 34, 36, 38, 40, 42, 44, 46 y 48, con cambios de norma de entre 0,4 % y 0,6 %. El resto de tensores del LM (842 de 851) es idéntico al modelo original, y el `EDIT_SPEC.json` que documenta la edición se incluye en el repositorio.

Esta conversión MLX cuantiza el modelo de lenguaje a 8-bit afín con grupo de 64 y mantiene la torre de visión en bf16, de modo que el resultado funciona tanto en `mlx-lm` (solo texto) como en `mlx-vlm` (texto e imágenes). No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el autor solo documenta la verificación de integridad: los 33 ficheros del repositorio bf16 original coinciden con su `SHA256SUMS`, y las pruebas de imagen confirman que los builds 4, 6 y 8-bit describen correctamente una imagen de test en `mlx-vlm`. El efecto de reducción de pensamiento se mantiene tras la cuantización en los tres builds.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activable mediante etiquetas think.
- Razonamiento matemático: el modelo está específicamente editado para acortar cadenas de pensamiento en problemas de matemáticas difíciles (MATH-500 nivel 5).
- Visión-lenguaje: entrada de imagen y texto, descripción de escenas y preguntas sobre imágenes a través de `mlx-vlm`.
- Generación de código: capacidad heredada de Qwen3.8-27B, aunque no se documentan benchmarks específicos en esta conversión.
- Conversación multi-turno (tag `conversational`).
- Ejecución local en Apple Silicon con API compatible con OpenAI mediante `mlx_lm.server` y `mlx_vlm.server`.
- Compatibilidad declarada con LM Studio (tag `lm-studio`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no documentado en esta model card.

## Casos de uso

- Razonamiento matemático con presupuesto de tokens ajustado: el modelo es adecuado para pipelines donde el coste por consulta depende de la longitud del razonamiento; con un tope de 2.048-3.072 tokens, la versión Concept termina el pensamiento mucho más a menudo que el modelo base, lo que se traduce en más respuestas correctas dentro del mismo límite.
- Asistente local de análisis de documentos e imágenes en Mac: mediante `mlx-vlm` se pueden enviar capturas, diagramas o fotos junto con preguntas, con toda la inferencia en el dispositivo y sin enviar datos a la nube.
- Prototipado e investigación en Apple Silicon: investigadores que necesiten evaluar variantes de Qwen3.8-27B en un MacBook Pro con memoria unificada pueden usar esta conversión como sustituto casi exacto del bf16 (99,0 % de coincidencia en el siguiente token) con menor huella de memoria.
- Servicio interno con API compatible con OpenAI: `mlx_lm.server` y `mlx_vlm.server` permiten exponer el modelo a herramientas existentes que hablen el protocolo de OpenAI, útil para entornos de desarrollo y demos.
- Evaluación comparativa de técnicas de edición de pesos: el repositorio incluye `EDIT_SPEC.json` y documenta la verificación tensor a tensor, lo que lo convierte en un caso de estudio reproducible para quienes investigan programación en espacio de pesos.
- Procesamiento por lotes de problemas STEM en estación de trabajo: con 29,5 GB de pesos en 8-bit y una ventana de contexto no especificada, es viable ejecutar lotes de problemas matemáticos o de física con decodificación greedy y comparar contra el modelo base para medir el ahorro de tokens.
- Generación de descripciones de imágenes para catalogación: la torre de visión en bf16 permite tareas de image-to-text (descripción de escenas, alt-text, etiquetado) con calidad de cuantización alta en el LM.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (MATH-500 nivel 5, decodificación greedy, MacBook Pro M5 Max de 128 GB, 10 de noviembre de 2026). 40 problemas con tope de 3.072 tokens, ambos modelos en 4-bit:

| Metrica | Qwen3.8-27B 4-bit | Qwen Concept 27B 4-bit |
|---|---|---|
| Tokens de pensamiento, media | 1.746 | 1.202 (-31 %) |
| Tokens de pensamiento, mediana | 1.477 | 673 |
| Termina el pensamiento dentro del tope | 58 % | 83 % |
| Respuesta final correcta | 55 % | 73 % |
| Tiempo de la ejecución | 19 min | 12 min |

Subconjunto de 16 problemas con tope de 2.048 tokens, media de tokens de pensamiento: Qwen3.8-27B 4-bit 1.178; Qwen Concept 4-bit 876; 6-bit 801; 8-bit 909. Concept Country reporta entre un 27 % y un 54 % menos de tokens de pensamiento en sus propios benchmarks a Q8. La corrección se puntúa por coincidencia exacta del resultado en caja; la mayor parte de la diferencia de precisión proviene de terminar dentro del tope. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 29,5 GB de pesos en 8-bit; el build 6-bit ocupa 22,8 GB y el 4-bit 16,1 GB. Añadir margen para KV cache y activaciones según contexto.
- Plataforma objetivo: Apple Silicon con memoria unificada; el autor probó en un MacBook Pro M5 Max de 128 GB. No se documenta soporte CUDA.
- Cabe en consumer hardware: sí, en equipos Apple Silicon con al menos 32 GB de memoria unificada para el build 8-bit (más margen recomendable); el 4-bit de 16,1 GB es la opción para equipos de 24-32 GB.
- Despliegue: `mlx-lm` (texto) y `mlx-vlm` (texto e imágenes); servidores `mlx_lm.server` y `mlx_vlm.server` con API compatible con OpenAI; LM Studio como opción declarada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Versiones probadas: mlx 0.32.4, mlx-lm 0.32.2, mlx-vlm 0.7.11.
- Latencia y throughput: la model card reporta 12 minutos para 40 problemas de MATH-500 con tope de 3.072 tokens en el build 4-bit (frente a 19 minutos del modelo base), pero no se publican tokens por segundo ni latencia por petición para el build 8-bit.
- Parámetros de muestreo recomendados en modo pensamiento (según la card de Qwen3.8): temperatura 1.0, top-p 0.95, top-k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen Concept 27B MLX 8-bit (este) | 27,36 B | no disponible | MLX safetensors, Apple Silicon | Apache-2.0 | 99,0 % mismo siguiente token que bf16; pensamiento reducido |
| Qwen Concept 27B MLX 6-bit | 27,36 B | no disponible | MLX safetensors | Apache-2.0 | 22,8 GB; 98,6 % mismo siguiente token; recomendado por el autor |
| Qwen Concept 27B MLX 4-bit | 27,36 B | no disponible | MLX safetensors | Apache-2.0 | 16,1 GB; 95,3 % mismo siguiente token; media de 876 tokens de pensamiento en el subconjunto de 16 problemas |
| Qwen3.8-27B 4-bit (mlx-community) | 27,36 B | no disponible | MLX safetensors | Apache-2.0 | Modelo base sin editar; 1.746 tokens de pensamiento medios y 55 % de acierto en la comparativa del autor |
| ConceptCountry/qwen-concept-27b (bf16) | 27,36 B | no disponible | safetensors bf16 | Apache-2.0 | Referencia de fidelidad; no orientado a ejecución local en Mac |

## Limitaciones y advertencias

- La edición de pesos es una intervención no validada de forma independiente más allá de las mediciones del propio autor; los benchmarks publicados son de una sola ejecución con 40 problemas y decodificación greedy, sin intervalos de confianza.
- La comparativa de precisión (55 % frente a 73 %) se ve muy influida por el tope de tokens: parte de la mejora se debe a terminar dentro del límite, no a un razonamiento intrínsecamente mejor.
- No hay datos publicados sobre sesgos, toxicidad ni tasas de alucinación específicas de esta conversión; deben asumirse los del modelo base Qwen3.8-27B.
- Idiomas soportados no documentados en esta ficha; conviene verificar el comportamiento multilingüe antes de usarlo en producción fuera del inglés.
- Longitud de contexto no disponible en la información proporcionada; no se debe asumir la del modelo base sin comprobarla.
- Solo se documenta soporte para Apple Silicon vía MLX; no hay evidencia de funcionamiento en CUDA, ROCm ni en runtimes como llama.cpp, Ollama o vLLM.
- El proyecto no está afiliado a Concept Country ni a Alibaba Cloud; el soporte y el mantenimiento dependen de NetProjects. El número de descargas (85) y de likes (0) indica una adopción muy baja, con el riesgo de mantenimiento que ello implica.
- La licencia Apache-2.0 permite uso comercial, pero el `NOTICE` obliga a mantener las atribuciones a Concept Country y Alibaba Cloud.
- Los pesos en 8-bit ocupan 29,5 GB; en equipos con 32 GB de memoria unificada el margen para contexto largo es muy limitado y puede provocar swap.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-8bit
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Build 6-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-6bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-4bit
- Qwen3.8-27B 4-bit de referencia (mlx-community): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Paper de programación en espacio de pesos: https://concept.country/research/weight-space-programming
- Publicador: https://netprojects.com
