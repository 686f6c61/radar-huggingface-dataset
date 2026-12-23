# rishhul/Unsolicited

## Resumen

Unsolicited es un adaptador LoRA de 78 MB para el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario rishhul y publicado bajo licencia Apache 2.0. Su proposito es especializar al modelo base en la redaccion de correos electronicos en frio (cold email) en ingles, una tarea de escritura persuasiva dirigida a destinatarios desconocidos.

El adaptador se entreno sobre 128 pares sinteticos generados a partir de 104.685 palabras de transcripciones de 12 videos sobre cold email (incluyendo Y Combinator, Alex Hormozi y Nick Saraev) y ejemplos del Cold Email Hall of Fame. El entrenamiento se realizo en la capa gratuita de Tinker, con rango 32 y alpha 32 aplicado unicamente a las proyecciones de atencion en 24 capas.

Es relevante como ejemplo de fine-tuning de bajo coste (presupuesto declarado de 0 dolares) y de adaptadores especializados en tareas concretas de escritura. No es un modelo autonomo: requiere el modelo base Inkling-2-Mini (26,4B parametros totales) y no se distribuye en formatos estandar como GGUF ni es compatible de forma directa con cargadores PEFT genericos o AutoModel de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de rango bajo) sobre transformer Inkling-2-Mini; rango 32, alpha 32, solo proyecciones de atencion |
| Parametros totales | 78.287.395 bytes de pesos; 19.562.496 parametros FP32 entrenados en 288 tensores y 24 capas (adaptador). El modelo base tiene 26,4B parametros |
| Parametros activos | 3,4B activos y 5,4B activos efectivos por token en el modelo base (debido a capas repetidas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuye en GGUF ni formatos cuantizados) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (adaptador); el modelo base se rige por sus propios terminos |
| Formato de pesos | safetensors con nombres de tensor especificos de Inkling; exportacion Tinker/PEFT con campo base_model nulo |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado exclusivamente a las proyecciones de atencion del modelo base Inkling-2-Mini, que segun la model card del modelo base tiene 26,4B parametros totales con 3,4B activos y 5,4B activos efectivos por token debido a capas repetidas (arquitectura MoE con repeticion de capas, segun los datos disponibles). El adaptador entrena 19.562.496 parametros FP32 distribuidos en 288 tensores a lo largo de 24 capas.

Los datos de entrenamiento consisten en 128 pares sinteticos originales generados por IA, derivados de 104.685 palabras de transcripciones de 12 videos y del Cold Email Hall of Fame. Se realizaron dos epocas con batch de 8, lo que supone 32 actualizaciones. El optimizador fue AdamW con decaimiento de peso nulo y tasa de aprendizaje de 0,00012 descendiendo hasta 0,00003. El ID de entrenamiento es `thinkingmachines/Inkling-2-Mini:peft:65536:free`. No se menciona el uso de RLHF ni DPO.

La exportacion nativa usa nombres de tensor especificos de Inkling; Tinker escribe una configuracion PEFT generica con campo base-model nulo y etiqueta all-linear, pero el autor conserva la exportacion byte a byte y el inventario de tensores del script de restauracion es la referencia autoritativa. La ruta de ejecucion probada es la importacion externa experimental de pesos de Tinker, que requiere cuenta, clave API y acceso al almacenamiento de checkpoints.

## Capacidades

- Generacion de texto en ingles orientada a la redaccion de correos electronicos en frio.
- Redaccion persuasiva con voz casual, a partir de un brief del usuario.
- Aprendizaje de tecnicas de cold email extraidas de transcripciones y ejemplos reales.
- Ejecucion mediante la ruta de importacion externa de Tinker (creacion de sampler con validez de siete dias).
- Generacion reproducible fijando brief y semilla, aunque la generacion remota puede variar.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se incluye lista de destinatarios, transporte de correo, seguimiento ni automatizacion de campanas.

## Casos de uso

- Redaccion de correos en frio para prospeccion comercial: el adaptador genera borradores a partir de un brief con datos del remitente y del destinatario, aplicando patrones de escritura persuasiva aprendidos de materiales de referencia. Adecuado por su especializacion exclusiva en esta tarea.
- Generacion de variantes de asunto y cuerpo para pruebas A/B: se pueden producir multiples borradores cambiando el brief o la semilla para comparar enfoques de mensaje antes de un envio manual.
- Apoyo a fundadores y freelancers en contacto con inversores o clientes potenciales: el modelo redacta propuestas iniciales que el usuario revisa y personaliza, reduciendo el tiempo de redaccion.
- Creacion de plantillas de outreach para equipos de ventas: a partir de briefs estandarizados se generan borradores base que luego se adaptan por sector o persona.
- Generacion de ejemplos sinteticos de cold email para entrenamiento o evaluacion de otros sistemas: el adaptador puede producir corpus de borradores etiquetados por estilo.
- Prototipado de asistentes de escritura especializados: integrado en un flujo que recibe un brief estructurado y devuelve un borrador, sirve como componente de una herramienta interna de redaccion.
- Investigacion sobre fine-tuning de bajo coste: el repositorio incluye scripts de reproduccion y evaluacion que permiten estudiar el efecto de un LoRA pequeno sobre un modelo base grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un archivo `BENCHMARK.md` de evaluacion, pero no se proporcionan cifras en la informacion facilitada. El autor indica que no se midieron tasas de respuesta reales.

## Requisitos de hardware

- El adaptador ocupa 78 MB, pero la inferencia requiere cargar el modelo base completo de 26,4B parametros; el tamano del adaptador no refleja la memoria necesaria para ejecutar el modelo base.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la ruta probada es la importacion externa de pesos en Tinker, que requiere cuenta, clave API (`TINKER_API_KEY`) y acceso al almacenamiento de checkpoints; puede requerir saldo positivo. No se declara compatibilidad con vLLM, llama.cpp, Ollama, TGI, AutoModel de Transformers ni cargadores PEFT genericos.
- Latencia y throughput: no disponible.
- Entorno local de verificacion: Python 3.13 en un entorno limpio, con dependencias en `experiment/requirements.txt` y script `experiment/verify.py`.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (adaptadores LoRA especializados en cold email) en la informacion facilitada.

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo puede inventar detalles, omitir condiciones del brief o escribir correos que requieren un dato ausente; en pruebas sin demostraciones a veces genero un correo que necesitaba un hecho no proporcionado.
- El tono es casual y puede no ser adecuado para contextos formales.
- Solo soporta ingles.
- Uso previsto con briefs ficticios o autorizados; se recomienda verificar cada nombre, precio, capacidad, rol, plazo y compromiso propuesto antes de considerar un borrador.
- No se midieron tasas de respuesta reales ni se incluye transporte de correo, seguimiento o automatizacion de campanas.
- Restricciones de licencia: el adaptador se distribuye bajo Apache 2.0, pero el modelo base Inkling-2-Mini tiene sus propios terminos de uso que deben revisarse por separado.
- La exportacion usa nombres de tensor especificos de Inkling y una configuracion PEFT generica con campo base-model nulo; no se garantiza compatibilidad directa con AutoModel de Transformers, cargadores PEFT genericos, GGUF ni widgets de inferencia alojados.
- La generacion remota puede variar; para reproducir una respuesta concreta hay que usar el mismo brief y semilla.
- El sampler creado en Tinker tiene una validez de siete dias; la importacion debe hacerse una sola vez mientras el sampler sea valido.
- No compartir el directorio local de ejecucion ni incluir claves API en comandos o archivos publicos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/rishhul/Unsolicited
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/rishhul/Unsolicited-data
- Demo (Space): https://huggingface.co/spaces/rishhul/Unsolicited
- Precios de Tinker: https://thinkingmachines.ai/tinker/pricing/
- Limites de almacenamiento de checkpoints: https://tinker-docs.thinkingmachines.ai/administration/checkpoint-storage-pricing/
- Video de Y Combinator: https://www.youtube.com/watch?v=7Kh_fpxP1yY
- Video de Alex Hormozi: https://www.youtube.com/watch?v=pLhQOYMGa88
- Video de Nick Saraev: https://www.youtube.com/watch?v=uSTGNHGFOAo
- Cold Email Hall of Fame: https://www.coldemails.world/hall-of-fame
