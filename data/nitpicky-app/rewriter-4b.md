# nitpicky-app/rewriter-4b

## Resumen

Nitpicky Rewriter 4B es un modelo afinado para una única tarea: reescribir un pasaje en inglés para que se lea con mayor claridad manteniendo la voz del autor original. Lo desarrolla nitpicky-app y parte de Qwen/Qwen3.5-4B, un modelo base de aproximadamente 4.200 millones de parámetros de los que no se detalla la arquitectura interna en la información disponible. Se distribuye como cuantización GGUF de 8 bits en un único archivo de 4,5 GB, ejecutable en CPU con llama.cpp.

El problema que resuelve es específico: reescritura de prosa que preserve estilo, nombres, números, negaciones y significado, evitando frases típicas de texto generado por IA. Según los datos del autor, el 82,4 % de los pasajes obtienen una reescritura "usable" en la mejor de hasta cuatro intentos sobre un conjunto de 250 pasajes de desarrollo. Es relevante ahora porque demuestra que un modelo de 4B cuantizado puede ejecutarse localmente en CPU como herramienta de edición de texto, frente a alternativas más grandes y lentas como el modelo profesor Smaug-Humanizer 12B.

El modelo está diseñado para activarse solo mediante una plantilla de prompt concreta (`Change: mid`), de modo que no reescriba cuando no se le pide. La licencia es CC-BY-SA-4.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Heredada de Qwen/Qwen3.5-4B; no disponible en detalle en la información proporcionada |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (valor de `-c` usado en el ejemplo oficial de llama.cpp) |
| Tipos de cuantización | GGUF Q8_0 (8 bits), archivo `nitpicky-rewriter-4b-rs4d.Q8_0.gguf` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (único formato listado; el repositorio ocupa 4,5 GB) |

## Arquitectura y entrenamiento

El modelo se presenta como un fine-tuning de Qwen/Qwen3.5-4B (4.205.751.296 parámetros en los metadatos del Hub) especializado en reescritura de texto. La información disponible no detalla la arquitectura interna del base (tipo de atención, uso de MoE, layout de capas), por lo que debe entenderse como un transformer derivado de la familia Qwen3.5, de la que no se aportan más datos técnicos.

En cuanto al entrenamiento, el autor menciona un modelo profesor: Smaug-Humanizer 12B. Esto es coherente con un proceso de destilación o supervisión por un modelo mayor, aunque no se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es el procedimiento de filtrado de datos: las reescrituras se aceptan si cambian la redacción y pasan comprobaciones automáticas sobre nombres, números, negaciones, significado, estilo y frases de IA sobreutilizadas. El prompt de inferencia está fijado a `Change: mid` seguido de la instrucción "Rewrite this text so it reads more clearly, in the writer's own voice:" y la etiqueta de final "Rewritten:", con parada en el primer salto de línea.

## Capacidades

- Generación de texto y reescritura de prosa en inglés con control de nivel (`Change: mid` en los ejemplos).
- Conservación de nombres propios, cifras y negaciones, verificada por las comprobaciones automáticas descritas.
- Mantenimiento de la voz y el estilo del autor original; los ejemplos muestran cambios de vocabulario y sintaxis sin reescritura literal.
- Reducción de frases características de texto IA mediante filtrado automatizado.
- Activación bajo demanda: el modelo solo reescribe cuando recibe el formato de prompt esperado y la instrucción explícita.
- Conversational: el tag indica uso conversacional, aunque el propósito principal es la tarea de reescritura.
- Generación repetida: el app del autor pide hasta cuatro versiones y se queda con la efectiva, lo que implica que el modelo tolera sampling con `temperature=0.7`, `top_p=0.8`, `top_k=20`.
- No se documentan capacidades de visión, audio, tool calling, agentes, matemáticas ni razonamiento multi-paso.

## Casos de uso

- **Reescritura de artículos de blog o newsletters**: se envía un párrafo con el prompt `Change: mid` y se obtiene una versión más clara sin romper nombres ni datos. Adecuado porque el modelo aplica controles específicos de nombres y números.
- **Edición local sin conexión**: al ser un único GGUF de 4,5 GB ejecutable en CPU, se puede integrar en un flujo de escritura en un portátil sin GPU ni envío de texto a la nube.
- **Limpieza de texto generado por IA**: las comprobaciones de frases sobreutilizadas lo hacen útil para humanizar borradores generados externamente antes de publicarlos.
- **Traducción técnica y de ensamblaje**: los ejemplos con prosa de dominio público (literatura en inglés) muestran un uso viable para corregir redacción de manuscritos o comics, siempre que el texto esté en inglés.
- **Preprocesado para publicación**: encaja en pipelines que normalizan estilo de pasajes antes de pasar por un corrector ortográfico o un modelo de mayor tamaño sin perder el tono del autor.
- **Aplicación de escritorio "Nitpicky"**: el modelo se integra como backend local de una app para Windows que reescribe la selección de texto; el uso práctico principal documentado.
- **Evaluación de reescritura con re-intentos**: en pipelines de calidad, se pueden generar dos o cuatro variantes y elegir la primera que pase los chequeos; el autor reporta 75,6 % usables con un reintento y 82,4 % con hasta cuatro.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 250 pasajes de desarrollo (métrica "usable": la reescritura cambia el texto y pasa los chequeos automáticos de nombres, números, negación, significado, estilo y frases de IA):

| Métrica (250 pasajes dev) | Rewriter 2B | Rewriter 4B |
|---|---:|---:|
| Usable, mejor de hasta 4 intentos | 80,0 % | 82,4 % |
| Usable, un intento y un reintento | 72,8 % | 75,6 % |
| Segundos por 100 palabras (CPU) | 10,8 | 44,7 |
| Descarga | 2,0 GB | 4,5 GB |

Evaluación de conservación de significado con dos jueces IA sobre 920 pasajes:

| Modelo | Juez 1 | Juez 2 | Muestra |
|---|---:|---:|---|
| Rewriter 2B | 6,8 % | 7,6 % | 920 pasajes |
| Rewriter 4B | 5,6 % | 6,6 % | muestra más pequeña |

Comparativa con modelos de la misma tarea sobre 200 pasajes (prueba antigua, con una versión anterior más pequeña del rewriter del autor):

| Modelo | Usable | Fallos de comprobación de significado | Segundos por 100 palabras |
|---|---:|---:|---:|
| Ours, 1.7B (con un reintento) | 68,0 % | 13,5 % | 12,2 |
| Smaug-Humanizer 12B (profesor) | 37,5 % | 18,5 % | 61,7 |
| Qwen3-1.7B sin ajuste | 36,5 % | 16,5 % | 8,7 |
| Gemma 4 26B-A4B instruct | 35,5 % | 5,5 % | 24,3 |
| Qwen3.5-2B sin ajuste | 18,5 % | 10,0 % | no medida |

El autor advierte que estas comprobaciones favorecen a sus modelos porque son cercanas a las usadas para filtrar los datos de entrenamiento, que no miden calidad de lectura y que no hay comparación humana.

## Requisitos de hardware

- **Tamaño de pesos**: 4,5 GB en GGUF Q8_0; la cuantización de 8 bits es la única publicada en el repositorio.
- **VRAM estimada**: no disponible. La información no da cifras de VRAM; al estar pensado para CPU con llama.cpp, parte del peso puede residir en memoria del sistema.
- **CPU**: el autor documenta ejecución en CPU (44,7 segundos por 100 palabras para el 4B, frente a 10,8 del 2B).
- **GPU tolerante**: no se enumeran; llama.cpp soporta tanto CPU como GPU, pero no se indica soporte oficial de modelos concretos como A100, H100 o RTX 4090.
- **Despliegue**: llama.cpp build 12855 o superior (probado con `llama-server`), y la app de escritorio Nitpicky para Windows. No se mencionan vLLM, Ollama ni TGI.
- **Latencia/throughput**: 44,7 s por 100 palabras en CPU para el 4B (dato del autor); no se publican cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Capacidad de reescritura (usable) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nitpicky Rewriter 4B | 4,21 B | 4.096 | 82,4 % (hasta 4 intentos), 75,6 % (1 intento + 1 reintento) | CC-BY-SA-4.0 | Hugging Face + app Windows |
| Nitpicky Rewriter 2B (mismo autor) | no disponible | no disponible | 80,0 % (hasta 4 intentos), 72,8 % (1+1) | no disponible | Hugging Face (colección del autor) |
| Smaug-Humanizer 12B | 12 B | no disponible | 37,5 % (con 1 reintento) | no disponible | modelo profesor |
| Qwen3.5-2B sin ajuste | no disponible | no disponible | 18,5 % | no disponible | no disponible |

Los datos de reescritura no son estrictamente comparables: las cifras de "usable" provienen del test de 250 pasajes y las de Smaug-Humanizer, Qwen3.1.7B y Gemma 4 26B-A4B de un test antiguo de 200 pasajes con una versión anterior del rewriter. La tabla debe leerse como referencia del autor, no como evaluación independiente.

## Limitaciones y advertencias

- **Solo inglés**: el modelo declara idioma `en`; no hay datos de uso en castellano ni en otros idiomas.
- **Métricas sesgadas**: el autor reconoce que los chequeos automáticos favorecen a su propio modelo, no miden calidad literaria y no han sido validados por personas.
- **Alucinación y cambios de significado**: el fallo de conservación de significado oscila entre el 5,6 % y el 6,6 % según juez y muestra, no despreciable; el texto recomienda leer cualquier reescritura antes de usarla porque la versión raw no aplica los controles de la app.
- **Contexto limitado**: 4.096 tokens en el ejemplo oficial; pasajes muy largos pueden truncarse o requerir segmentación.
- **Licencia CC-BY-SA-4.0**: exige atribución y compartir adaptaciones bajo la misma licencia; revisar compatibilidad con productos comerciales cerrados.
- **Derivado**: la licencia y términos del modelo base Qwen3.5-4B deben ser respetados adicionalmente.
- **Sin verificación independiente**: 214 descargas, 0 likes y ninguna comparación humana publicada; la trayectoria de adopción es mínima y los benchmarks son exclusivamente del autor.
- **Fraseo de IA sobreutilizado**: el filtro actúa sobre un conjunto cerrado de frases; textos técnicos o muy formales pueden verse alterados en estilo más allá de la voz del autor.
- **Puede reescribir inesperadamente**: aunque el diseño es "solo reescribe cuando se le pide", depende de que el prompt respete el formato exacto (`Change: mid` + instrucción + `Rewritten:`); desviarse puede producir salidas no deseadas.
- **Dependencia de versión**: requiere llama.cpp build 12855 o posterior; versiones anteriores pueden fallar en el formato de prompt.
- **Sin soporte de agentes ni tool calling**: no hay evidencia de capacidades para flujos multi-paso, function calling o uso como agente.

## Enlaces

- Hugging Face: https://huggingface.co/nitpicky-app/rewriter-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Colección de rewriters del autor: https://huggingface.co/collections/nitpicky-app/rewriting-6b328166162a2412661f5516
- App Nitpicky: https://github.com/nitpicky-app/nitpicky
- Descargas de la app: https://github.com/nitpicky-app/nitpicky/releases/latest
- Archivo GGUF: https://huggingface.co/nitpicky-app/rewriter-4b (sección de archivos, `nitpicky-rewriter-4b-rs4d.Q8_0.gguf`)
