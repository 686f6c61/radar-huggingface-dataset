# reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF

## Resumen

Qwen3.5-2B-CyberSec-GGUF es la exportación en formato GGUF del checkpoint afinado `reaperdoesntknow/Qwen3.5-2B-CyberSec`, un modelo de 1.942.653.248 parámetros (aproximadamente 2B) derivado de `unsloth/Qwen3.5-2B` y especializado mediante ajuste de instrucciones en el dataset Trendyol Cybersecurity Instruction Tuning Dataset. Lo publica el usuario `reaperdoesntknow` como parte de su colección CIx de modelos de ciberseguridad, y su propósito es permitir inferencia local en entornos compatibles con `llama.cpp` (llama.cpp, Ollama y derivados) sin necesidad de infraestructura GPU de datacenter.

El modelo resuelve el problema de disponer de un asistente conversacional especializado en seguridad, con un tamaño que cabe en hardware de consumo, empaquetado en cuantizaciones listas para usar (BF16, Q8_0 y Q4_K_M). La relevancia actual reside en la combinación de un modelo base reciente de la familia Qwen3.5 con un corpus de instrucciones de ciberseguridad y una distribución en GGUF de licencia Apache-2.0, lo que facilita evaluación cualitativa local y experimentación sin dependencias de API.

No obstante, conviene subrayar que esta release GGUF no publica resultados de benchmarks ni informes de seguridad, y que la propia model card advierte de que la cuantización puede alterar el comportamiento respecto al checkpoint original. La información disponible sobre arquitectura interna, contexto y datos de entrenamiento del modelo base es limitada en los materiales proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 1.942.653.248 (dato real de safetensors del checkpoint fuente) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (3,90 GB), Q8_0 (2,08 GB), Q4_K_M (1,31 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con archivo mmproj BF16 adicional) |

## Arquitectura y entrenamiento

El modelo es un transformer de aproximadamente 2B parámetros perteneciente a la familia Qwen3.5, según la línea registrada: `unsloth/Qwen3.5-2B` como base upstream y `reaperdoesntknow/Qwen3.5-2B-CyberSec` como checkpoint afinado. El ajuste se realizó mediante instrucciones sobre el dataset Trendyol Cybersecurity Instruction Tuning Dataset, orientado a conversación y tareas de seguridad. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO.

La release que nos ocupa es una conversión a GGUF para `llama.cpp`, con tres niveles de cuantización y un proyector multimodal BF16 (`Qwen3.5-2B.BF16-mmproj.gguf`). La model card indica que la configuración del modelo fuente incluye componentes de visión, pero advierte explícitamente de que no se incluye una prueba de humo multimodal documentada, por lo que la capacidad de visión no debe darse por verificada. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno orientada a dominios de ciberseguridad.
- Respuesta a instrucciones sobre conceptos, procedimientos y buenas prácticas de seguridad, según el dataset de ajuste.
- Soporte de plantillas de chat vía `--jinja` en `llama.cpp`, lo que habilita el formato de conversación del modelo base.
- Ejecución local en CPU y GPU de consumo mediante `llama.cpp` y Ollama.
- Proyector multimodal BF16 presente en el repositorio, aunque sin verificación documentada de soporte de visión.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación cualitativa local del checkpoint fuente: cargar las tres cuantizaciones (BF16, Q8_0, Q4_K_M) y comparar respuestas sobre las mismas preguntas de seguridad para medir la degradación introducida por la cuantización antes de adoptar el modelo en un pipeline.
- Asistente de formación en ciberseguridad: usar el modelo en un entorno de laboratorio para explicar conceptos como autenticación, gestión de secretos o segmentación de red, con revisión humana de las respuestas por tratarse de un modelo de 2B sin benchmarks publicados.
- Borrador de documentación de seguridad: generar primeros borradores de políticas, checklists o runbooks que un analista revisa y corrige, aprovechando la especialización del ajuste y el bajo coste de inferencia en CPU.
- Chatbot interno de consulta para equipos de TI: desplegar con Ollama en una estación de trabajo para resolver dudas recurrentes sobre configuración segura, manteniendo los datos dentro de la organización.
- Pruebas de formato de chat y plantillas: validar la integración de la plantilla Jinja del modelo en aplicaciones propias antes de migrar a un checkpoint mayor de la misma familia.
- Experimentación educativa con cuantizaciones: usar el modelo como caso de estudio para comparar calidad y tamaño entre BF16, Q8_0 y Q4_K_M en un mismo conjunto de prompts, dado que el repositorio incluye explícitamente las tres variantes.
- Filtrado y triaje preliminar de consultas: clasificar o reformular preguntas de seguridad en un flujo mayor donde un modelo de mayor tamaño realiza la respuesta final, siempre con validación del resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB para BF16 (pesos de 3,90 GB más overhead de contexto), alrededor de 2,5-3 GB para Q8_0 (2,08 GB de pesos) y en torno a 1,8-2,2 GB para Q4_K_M (1,31 GB de pesos).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para BF16; para Q4_K_M bastan GPUs de 4 GB o incluso inferencia en CPU. No se dispone de datos específicos de rendimiento en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4-8 GB de VRAM (por ejemplo, series RTX xx50/xx60 con suficiente memoria), y también en CPU mediante `llama.cpp`.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf ... --jinja`), Ollama (`ollama run hf.co/...:Q4_K_M`) y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec-GGUF (este) | ~1,94B | no disponible | Apache-2.0 | GGUF | Ajuste en ciberseguridad, sin benchmarks publicados |
| reaperdoesntknow/Qwen3.5-2B-CyberSec | ~1,94B | no disponible | Apache-2.0 | safetensors (checkpoint fuente) | Mismo modelo sin cuantizar |
| unsloth/Qwen3.5-2B | ~2B | no disponible | no disponible | no disponible | Base upstream sin ajuste de seguridad |

No se dispone de datos de rendimiento comparado con otras alternativas de ciberseguridad o de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La release no incluye benchmarks, informes de regresión ni evaluaciones de seguridad publicadas; cualquier afirmación de calidad es provisional.
- La cuantización puede modificar la calidad y el comportamiento respecto al checkpoint fuente; el autor lo advierte explícitamente.
- Las instrucciones de seguridad generadas pueden ser erróneas, inseguras o de doble uso; no deben ejecutarse comandos sin revisión y aislamiento.
- No debe usarse el modelo como control de seguridad autoritativo ni como tomador de decisiones en producción.
- El soporte multimodal no está verificado: existe un proyector BF16, pero no hay prueba de humo documentada; conviene validar proyector, formato de prompt, versión del runtime y ruta de imagen antes de afirmar capacidad de visión.
- Idiomas soportados no documentados; el comportamiento multilingüe no puede asumirse.
- Longitud de contexto no documentada, lo que limita la planificación de aplicaciones con ventanas largas.
- El ajuste se basa en un único dataset (Trendyol Cybersecurity Instruction Tuning Dataset), lo que puede introducir sesgos de dominio y cobertura limitada de temas.
- Licencia Apache-2.0 permite uso comercial, pero al tratarse de contenido de ciberseguridad conviene revisar obligaciones de cumplimiento y políticas internas antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Checkpoint fuente: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Modelo base upstream: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de ajuste: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Colección CIx de modelos de ciberseguridad: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
