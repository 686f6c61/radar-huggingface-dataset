# TontaubeAI/TontaubeV1.1-Flash

## Resumen

TontaubeV1.1 Flash es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por TontaubeAI, afinado a partir del modelo base Qwen/Qwen3-0.6B-Base. Su objetivo es ofrecer generación de audio por streaming de baja latencia y ligera, con una única voz fija llamada Marcus, pensada para ejecutarse tanto en GPU como en CPU e incluso dentro del navegador Chrome mediante WebAssembly. Alcanza aproximadamente 25-30x tiempo real por stream en una GPU NVIDIA (RTX 3090), con el primer audio tras unos 10 ms, y 2-4x tiempo real en CPU.

El modelo se distribuye como pesos para los motores propios de inferencia de Tontaube (repositorio `craitech/tontaube`), no como checkpoint de Transformers, y genera audio float32 a 48 kHz en tramas de 133 ms. Es relevante por su enfoque en despliegue on-device y streaming de baja latencia, un nicho donde la mayoría de sistemas TTS de calidad dependen de infraestructura en la nube.

La ficha se basa únicamente en la información pública disponible del repositorio de Hugging Face y la model card; no se han publicado detalles de arquitectura interna, dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de Qwen/Qwen3-0.6B-Base; motores propios GPU/CPU/WebAssembly) |
| Parametros totales | no disponible (modelo base de 0,6 B de parámetros; tamaño del repo 3,5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (motor GPU/CPU); otras no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos para los motores de Tontaube, no checkpoints de Transformers) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo en la información disponible. Se sabe que parte del modelo base Qwen/Qwen3-0.6B-Base y que se ejecuta mediante motores de inferencia propios de Tontaube (GPU, CPU y extensión de Chrome con WebAssembly), con cuantización int4 disponible. El modelo genera audio a 48 kHz en tramas de 133 ms, lo que implica aproximadamente siete tramas de audio por segundo, y procesa el texto carácter a carácter para permitir el inicio casi inmediato de la síntesis.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras optimizaciones. Tampoco se documentan innovaciones técnicas más allá del diseño orientado a streaming de baja latencia y ejecución on-device.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con una única voz fija (Marcus).
- Streaming de audio en tiempo real: primer audio tras unos 10 ms en GPU y tramas de 133 ms.
- Generación de audio a 48 kHz en formato float32.
- Manejo de números, fechas, importes y abreviaturas (por ejemplo, horas, porcentajes, fechas y nombres con título).
- Entonación para preguntas, exclamaciones y texto explicativo.
- Ejecución en GPU NVIDIA, CPU (Linux, Windows, macOS con Apple silicon) y navegador Chrome mediante extensión WebAssembly.
- Servidor de inferencia con API HTTP compatible con TontaubeV1.1.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de artículos y páginas web en el navegador: la extensión de Chrome lee la página actual o el texto seleccionado en el propio equipo, aprovechando la GPU cuando está disponible y sin enviar contenido a servidores externos.
- Asistentes de voz locales de baja latencia: el primer audio en unos 10 ms y el streaming a 25-30x tiempo real en GPU permiten respuestas habladas casi inmediatas en asistentes conversacionales.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de contenido en pantalla con ejecución on-device en Linux, Windows y macOS.
- Anuncios y avisos automatizados: lectura de informes meteorológicos, avisos de transporte o mensajes operativos con manejo correcto de horas, cifras y unidades.
- Servidores TTS autoalojados: el servidor de inferencia con API HTTP permite atender múltiples streams simultáneos (más de 100x tiempo real agregado en RTX 3090) para aplicaciones de lectura por voz.
- Prototipado y demos en navegador: la demo pública y la extensión permiten probar la síntesis en un teléfono Android o en un escritorio sin infraestructura adicional.
- Narración de contenido educativo o explicativo: el modelo está ajustado para frases explicativas y entonación de preguntas y exclamaciones, útil en tutoriales y material formativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de velocidad de inferencia:

| Entorno | Velocidad | Latencia inicial |
|---|---|---|
| Motor GPU (CLI, servidor) en Linux con NVIDIA | ~25-30x tiempo real por stream; >100x agregado con muchos streams (RTX 3090) | ~10 ms |
| Motor CPU (Linux, Windows, macOS Apple silicon) | ~2-4x tiempo real según CPU | no disponible |
| Extensión Chrome (Linux, Windows) | ~2x tiempo real en escritorio; 3-6x con GPU | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 3,5 GB y el motor GPU usa cuantización int4, por lo que la huella debería ser modesta, pero no se confirma.
- GPU recomendadas: NVIDIA (probado en RTX 3090); no se documentan otras GPU.
- CPU: Linux, Windows y macOS con Apple silicon, a 2-4x tiempo real.
- Navegador: Chrome en Linux y Windows; en Linux requiere habilitar Vulkan y Default ANGLE Vulkan en `chrome://flags` para usar la GPU.
- Despliegue: motores propios de Tontaube (CLI `flash/speak.py`, paquete `pip install tontaube`, servidor `tontaube serve`), extensión de Chrome. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer audio ~10 ms y 25-30x tiempo real por stream en GPU; más de 100x agregado en RTX 3090 con múltiples streams.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas suficientes para establecer una comparación rigurosa con otros modelos TTS. Como referencia cualitativa, el propio autor enlaza TontaubeV1.1 (multilingüe y con clonación de voz, en versión int4) como alternativa dentro de la misma familia.

| Modelo | Idiomas | Clonación de voz | Licencia | Ejecución on-device |
|---|---|---|---|---|
| TontaubeV1.1 Flash | inglés | no (voz fija Marcus) | Apache 2.0 | sí (GPU, CPU, Chrome) |
| TontaubeV1.1 (int4) | multilingüe | sí | no disponible en la información | no disponible en la información |
| Otros modelos TTS | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe en esta variante.
- Una única voz fija (Marcus); no permite clonación ni selección de voz.
- No es un checkpoint de Transformers: requiere los motores propios de Tontaube, lo que limita la integración con ecosistemas estándar (vLLM, TGI, llama.cpp).
- No se documentan sesgos, tasas de alucinación ni calidad subjetiva del audio (MOS); deben evaluarse empíricamente antes de producción.
- El rendimiento en CPU (2-4x tiempo real) puede ser insuficiente para aplicaciones de baja latencia en hardware modesto.
- En Linux, el uso de GPU en Chrome requiere configuración manual de flags.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen/Qwen3-0.6B-Base para uso comercial.
- No se especifican limitaciones de longitud de texto de entrada ni de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TontaubeAI/TontaubeV1.1-Flash
- Demo en navegador (Space): https://huggingface.co/spaces/TontaubeAI/TontaubeV1.1-Flash
- Código e instrucciones (GitHub): https://github.com/craitech/tontaube/tree/main/flash
- Variante multilingüe con clonación de voz: https://huggingface.co/TontaubeAI/TontaubeV1.1-int4
