# zazzn/og-tone-qwen3.5-4b

## Resumen

og-tone-qwen3.5-4b es un ajuste fino mediante QLoRA del modelo Qwen3.5-4B, desarrollado por el usuario zazzn como motor de escritura local para la aplicación OGrammar. El modelo está especializado en tres tareas concretas de reescritura de tono (Polish, Formal y Casual) y en la corrección de textos mediante peticiones JSON estructuradas. No es un modelo de propósito general, sino un componente entrenado sobre los prompts exactos de una aplicación concreta, lo que lo hace especialmente útil para despliegues de escritura asistida que priorizan la privacidad y la ejecución local.

La arquitectura subyacente es la del transformer Qwen3.5-4B, con 4.326.350.848 parámetros totales y una ventana de contexto operativa de 4096 tokens en el flujo de la aplicación. El ajuste se realizó sobre las capas de lenguaje (atención y MLP), descartando el proyector de visión del modelo base, por lo que la distribución publicada es exclusivamente de texto. El resultado se distribuye como un único archivo GGUF cuantizado en Q4_K_M (2,8 GB), pensado para ejecutarse con Ollama en hardware de consumo.

Su relevancia radica en que demuestra un patrón de especialización muy estrecho: en lugar de competir en capacidades generales, el modelo aprende a preservar URLs, correos, identificadores, versiones, menciones y placeholders sin alterarlos, a mantener el idioma de entrada y a reescribir texto que contiene instrucciones en lugar de obedecerlas. Esa última propiedad, la resistencia a la inyección de prompts dentro del texto a corregir, es un detalle de seguridad relevante para aplicaciones de escritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B), ajuste QLoRA |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens en el flujo de OGrammar (num_ctx); contexto nativo del base no disponible |
| Tipos de cuantizacion | Q4_K_M (único publicado); conversión intermedia a bf16 |
| Idiomas soportados | en (inglés); el modelo conserva el idioma de entrada según la model card |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (texto); adaptador LoRA fusionado en 16 bits antes de la conversión |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, cargado en 4 bits con Unsloth, y se ajusta mediante QLoRA con rango 16, alpha 32 y dropout 0, aplicado únicamente a las capas de lenguaje (atención y MLP). El entrenamiento usa learning rate 1e-4 con scheduler lineal, 2 épocas, batch efectivo de 16 (4 x 4 de acumulación), longitud máxima de 1024 tokens, optimizador adamw_8bit y semilla 3407. La pérdida se calcula solo sobre los tokens de respuesta, lo que concentra el aprendizaje en el formato de salida esperado.

El conjunto de entrenamiento no se detalla en la información disponible, pero la model card indica que se usaron los prompts exactos de OGrammar: reescritura de tono con instrucción de sistema parametrizada y corrección con salida JSON compacta. Tras el entrenamiento, el adaptador se fusionó en 16 bits, se convirtió a GGUF bf16 con `convert_hf_to_gguf.py` de llama.cpp y se cuantizó a Q4_K_M. Todo el proceso se ejecutó en una única NVIDIA RTX 3080 de 10 GB, con un pico de VRAM de aproximadamente 5,5 GB.

Una innovación destacable es el entrenamiento exclusivo en turnos sin razonamiento: el modelo aprende a emitir etiquetas think vacías antes de la respuesta. Esto elimina la latencia del modo de pensamiento, pero exige desactivar explícitamente el thinking en inferencia para evitar que el modelo genere largos procesos de razonamiento no deseados.

## Capacidades

- Reescritura de tono en tres variantes: Polish (corrección gramatical y claridad), Formal (registro profesional y académico) y Casual (registro conversacional).
- Corrección de textos con salida JSON estructurada que incluye texto corregido, indicador de visualización, preservación de fragmentos protegidos y lista de correcciones con posiciones y confianza.
- Preservación estricta de URLs, direcciones de correo, rutas de archivo, código, menciones @, hashtags, identificadores, versiones, horas y placeholders.
- Mantenimiento del idioma de entrada en la reescritura.
- Resistencia a inyección de prompts: reescribe texto que contiene instrucciones en lugar de ejecutarlas.
- Soporte de plantilla de chat Qwen3.5 con etiquetas think vacías para respuestas directas.
- Sin capacidades de visión: el proyector del modelo base no se incluye y no se ha probado con imágenes.
- Sin soporte documentado de tool calling ni de razonamiento multi-paso más allá del formato de corrección JSON.

## Casos de uso

- Asistente de escritura integrado en navegador: el modelo recibe el texto seleccionado en un campo de edición y devuelve una versión pulida, formal o casual según el tono elegido, con latencia baja al ejecutarse en local mediante Ollama.
- Corrección ortográfica y gramatical en aplicaciones de escritorio: la salida JSON permite resaltar cada corrección con su posición y tipo, integrándose directamente en un editor que muestre sugerencias subrayadas.
- Procesamiento de textos con datos sensibles: al ejecutarse en la máquina del usuario, evita enviar correos, identificadores o rutas internas a servicios en la nube, lo que encaja en entornos con requisitos de privacidad.
- Reescritura de documentación técnica: la preservación de versiones, rutas de archivo y bloques de código permite reformatear guías sin romper referencias técnicas.
- Normalización de comunicaciones internas: convertir mensajes informales en textos con registro profesional para correos o informes, manteniendo el significado y la longitud aproximada.
- Preprocesado de texto para pipelines de datos: la salida JSON con correcciones posicionadas facilita la limpieza automática de corpus antes de indexación o análisis.
- Filtrado de seguridad en aplicaciones de escritura: la comprobación de spans protegidos en la respuesta permite descartar reescrituras que alteren datos críticos y conservar el original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una prueba interna con 24 peticiones de OGrammar a temperatura 0 y thinking desactivado: la forma descargada desde el repositorio de Ollama produjo los mismos tokens de prompt que la forma con Modelfile en 24 de 24 peticiones, y una salida idéntica byte a byte en 23 de 24, con una diferencia de redacción Casual válida en el caso restante.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB para el archivo Q4_K_M, más overhead de contexto; el entrenamiento requirió un pico de 5,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; el autor entrenó en una RTX 3080 de 10 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 3080 y superiores; también puede ejecutarse en CPU con llama.cpp u Ollama, con mayor latencia.
- Opciones de despliegue: Ollama (versión 0.40 o posterior), llama.cpp y cualquier runtime compatible con GGUF; la model card no documenta vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles de forma numérica; la model card advierte que con thinking activado el modelo es lento y recomienda desactivarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| og-tone-qwen3.5-4b | 4,3 B | 4096 en OGrammar | Reescritura de tono y proofreading JSON | Apache-2.0 | GGUF Q4_K_M |
| Qwen3.5-4B (base) | 4,3 B | no disponible | Propósito general, multimodal | Apache-2.0 | safetensors, GGUF |
| qwen3.5:4b (stock en Ollama) | 4,3 B | no disponible | Propósito general | Apache-2.0 | GGUF |

La comparación con alternativas especializadas en corrección o reescritura no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés: aunque conserva el idioma de entrada, su calidad en castellano u otros idiomas no está validada.
- Especialización muy estrecha: fuera de los prompts de OGrammar puede degradarse y no es adecuado como modelo de propósito general.
- Riesgo de alucinación en la reescritura: puede introducir cambios de significado o alterar fragmentos que deberían preservarse; la propia aplicación descarta respuestas que rompen los spans protegidos, y se recomienda replicar esa comprobación en cualquier uso externo.
- El modo thinking debe desactivarse explícitamente (`think: false` en la API nativa de Ollama o `enable_thinking=False` en `apply_chat_template`); de lo contrario genera razonamientos largos y lentos.
- Sin capacidades de visión pese a heredar del base multimodal: el proyector no se incluye y no se ha probado con imágenes.
- Requiere Ollama 0.40 o posterior; versiones anteriores no fueron probadas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B también debe cumplir su propia licencia Apache-2.0.
- No se documentan sesgos específicos del ajuste; al derivar de un modelo base, puede heredar sesgos de sus datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zazzn/og-tone-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de OGrammar: https://github.com/zazzn/ogrammar
- Ollama: https://ollama.com
