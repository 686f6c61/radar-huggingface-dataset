# Younicorn/opus-mt-ko-en-CT2

## Resumen

`Younicorn/opus-mt-ko-en-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-ko-en`, especializado en la direccion coreano a ingles. Lo publica el usuario Younicorn el 26 de diciembre de 2026 y no incluye ningun entrenamiento ni ajuste fino propio: es un artefacto de despliegue optimizado que conserva los pesos del modelo original de Helsinki-NLP.

El modelo resuelve la inferencia de traduccion ko-en en entornos de produccion donde el modelo original en formato PyTorch resulta menos eficiente. Se distribuye en dos carpetas de precision, `float16/` (160 MB) e `int8_float16/` (84 MB), que permiten reducir el peso en disco y seleccionar el tipo de computo (float16, bfloat16, int8 o float32) en el momento de la carga. El repositorio completo ocupa unos 0,2 GB.

Su relevancia practica radica en que ofrece la misma calidad de traduccion que el modelo base medido en FLEURS ko-en (chrf de 49,55 en float16 y 50,34 en int8_float16) con una huella de memoria de proceso de 409 MB y velocidades de 255,0 y 186,9 frases por segundo respectivamente en una RTX 4070 Ti. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (heredada de Helsinki-NLP/opus-mt-ko-en; no se detalla en la ficha) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (int16 solo en CPU Intel) |
| Idiomas soportados | coreano (ko) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es una conversion directa a CTranslate2 del modelo OPUS-MT `Helsinki-NLP/opus-mt-ko-en`, un sistema de traduccion neuronal encoder-decoder de la familia OPUS-MT de Helsinki-NLP. La ficha del autor no documenta la arquitectura interna (numero de capas, dimension de modelo, cabezas de atencion) ni el conjunto de datos de entrenamiento, el numero de tokens vistos o si hubo etapas de ajuste como RLHF o DPO; todos esos detalles pertenecen al modelo base y no se reproducen aqui.

La innovacion tecnica del artefacto es exclusivamente de despliegue: se almacenan dos modelos CTranslate2 con distinta precision (`float16` e `int8_float16`) y el tipo de computo concreto se elige en la carga entre las opciones soportadas. La cuantizacion int8 no degrada la calidad medida: el chrf en FLEURS ko-en pasa de 49,55 en float16 a 50,34 en int8_float16, dentro del ruido de evaluacion, a cambio de reducir el tamano de 160 MB a 84 MB y de bajar el rendimiento de 255,0 a 186,9 frases por segundo en GPU.

## Capacidades

- Traduccion automatica de coreano a ingles en el pipeline `translation`.
- Ejecucion en GPU CUDA y en CPU con la libreria CTranslate2; ambas carpetas son compatibles con ambos dispositivos.
- Seleccion de precision en tiempo de carga: `float16/` admite float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este ultimo en CPU Intel); `int8_float16/` admite los tipos int8.
- Procesamiento por lotes con throughput medido de 255,0 frases por segundo (float16) y 186,9 frases por segundo (int8_float16) en una RTX 4070 Ti.
- No hay informacion disponible sobre tool calling, function calling, capacidades de agente, razonamiento multi-paso, modo thinking, vision o audio.
- Soporte multilingue limitado a la pareja ko-en; no se documentan otros idiomas.

## Casos de uso

- Traduccion por lotes de corpus coreanos: con 255,0 frases por segundo en float16 sobre una RTX 4070 Ti, el modelo permite procesar grandes volumenes de texto (articulos, documentacion, comentarios) a ingles en pocas horas, con la precision seleccionable segun el compromiso memoria/velocidad.
- Localizacion de interfaz de producto: traducir cadenas de UI y documentacion de ayuda de coreano a ingles dentro de un pipeline de CI/CD invocando CTranslate2 desde Python, usando el formato int8_float16 si el entorno de despliegue tiene memoria limitada.
- Servicio de traduccion de baja latencia en CPU: al soportar ejecucion en CPU con solo 409 MB de memoria de proceso, el modelo puede desplegarse en contenedores sin GPU para servicios de traduccion de bajo volumen.
- Moderacion y analisis de contenido en coreano: traducir primero a ingles para reutilizar clasificadores, filtros de toxicidad o modelos de analisis de sentimiento entrenados solo en ingles.
- Enriquecimiento de conjuntos de datos de investigacion: generar traducciones de referencia ko-en para estudios de traduccion automatica o para construir conjuntos paralelos con el chrf medido como referencia de calidad.
- Procesamiento de atencion al cliente en coreano: traducir tickets y conversaciones entrantes a ingles antes de pasarlos a un sistema de clasificacion o a agentes humanos que trabajen en ingles.
- Integracion en aplicaciones de escritorio o moviles sin conexion: los 84 MB de int8_float16 caben en dispositivos con recursos restringidos, permitiendo traduccion local sin llamadas a APIs externas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de calidad y velocidad medidos por el autor en FLEURS ko-en (chrf, mayor es mejor) sobre una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Variante | Tamano | chrf (FLEURS ko-en) | Velocidad (GPU) | Memoria de proceso |
|---|---|---|---|---|
| `float16/` | 160 MB | 49,55 | 255,0 frases/s | 409 MB |
| `int8_float16/` | 84 MB | 50,34 | 186,9 frases/s | 409 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 409 MB de memoria de proceso en carga ligera, segun las mediciones del autor con CTranslate2 y CUDA; lotes mayores incrementan el consumo.
- GPU de referencia medida: NVIDIA RTX 4070 Ti (12 GB).
- Cabe ampliamente en GPU de consumo: cualquier GPU con al menos 1 GB de VRAM libre puede ejecutar el modelo, incluidas GTX/RTX de gamas medias y bajas.
- Ejecucion en CPU soportada oficialmente, con soporte de tipo int16 para CPUs Intel.
- Opciones de despliegue: CTranslate2, la libreria nativa del artefacto. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Rendimiento estimado: 255,0 frases/s (float16) y 186,9 frases/s (int8_float16) en GPU RTX 4070 Ti; no hay datos de latencia ni de rendimiento en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/opus-mt-ko-en-CT2 | no disponible | no disponible | chrf 49,55-50,34 en FLEURS ko-en; 186,9-255,0 frases/s en RTX 4070 Ti | Apache 2.0 | CTranslate2 (float16, int8_float16) |
| Helsinki-NLP/opus-mt-ko-en (modelo base) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 (heredada) | PyTorch/safetensors |
| Otras conversiones CTranslate2 de OPUS-MT | no disponible | no disponible | no disponible | Apache 2.0 | CTranslate2 |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo traduce en la direccion coreano a ingles; no soporta ingles a coreano ni otros pares de idiomas.
- Los sesgos y el riesgo de alucinacion son los heredados del modelo base `Helsinki-NLP/opus-mt-ko-en`; no se documentan analisis especificos en la ficha.
- No se documenta la longitud maxima de secuencia, por lo que textos largos pueden requerir troceado previo.
- Es un artefacto de conversion sin evaluacion propia independiente: las unicas metricas provienen del autor y de una unica GPU y conjunto (FLEURS ko-en).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria ni mantenimiento demostrado.
- La licencia Apache 2.0 no impone restricciones conocidas de uso comercial, pero conviene verificar las condiciones del modelo base `Helsinki-NLP/opus-mt-ko-en`.
- La diferencia de chrf entre float16 (49,55) e int8_float16 (50,34) esta dentro del ruido esperable de evaluacion; no debe interpretarse como una mejora real de la cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/opus-mt-ko-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ko-en
- Libreria de inferencia CTranslate2: no se proporciona enlace en la informacion disponible
- Paper, blog o demo: no disponible
