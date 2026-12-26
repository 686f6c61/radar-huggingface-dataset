# siliconperception/vla

## Resumen

VLA (ConvDelta, bytes) es un modelo de lenguaje a nivel de byte desarrollado por SiliconPerception, publicado en Hugging Face con licencia MIT y liberado en su version v791 (pesos del paso 30.000.000). A diferencia de los transformers habituales, emplea una arquitectura recurrente basada en convoluciones sobre una rejilla de 9x9 y memorias asociativas actualizadas mediante la regla delta con puertas (gated delta rule). No utiliza tokenizador: lee y escribe bytes UTF-8, uno por tick, con un estado de tamano fijo de 5.388.768 valores que nunca crece.

Con 23,9 millones de parametros entrenados desde cero en una unica NVIDIA RTX 4090, el modelo esta concebido como nucleo entrenado en texto para un diseno vision-lenguaje-accion (VLA) orientado a robotica autonoma y control embebido. Su propuesta es que toda la memoria y los pesos quepan en SRAM de un unico chip sin DRAM externa, con coste computacional constante por tick (aproximadamente 1,95 G de multiplicaciones-acumulaciones) y latencia determinista, lo que lo hace relevante para aplicaciones de control a alta frecuencia mas que como alternativa generalista a los LLM basados en transformers.

El modelo sigue en entrenamiento activo: los pesos, la model card y las metricas se actualizan de forma conjunta a medida que mejora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente ConvDelta: CNN sobre rejilla 9x9, sin normalizacion, con memorias asociativas por la regla delta con puertas |
| Parametros totales | 23,9 M (24.041.404 segun metadatos del Hub); la entrada one-hot y la salida identidad no tienen pesos |
| Parametros activos | No aplica (dense, no MoE) |
| Longitud de contexto | Sin longitud de contexto fija en tokens: estado fijo de 5.388.768 valores; ventana de memoria por cabeza de 0,49 a 9,6 ticks, estirable sin limite superior por el byte de entrada |
| Tipos de cuantizacion | No disponible (no se documenta soporte de cuantizacion) |
| Idiomas soportados | Ingles (en); al operar sobre bytes UTF-8, procesa cualquier texto codificado, aunque solo se documenta ingles |
| Licencia | MIT |
| Formato de pesos | safetensors + config.json (carga mediante vla.py, no es un modelo de transformers) |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Estado fijo | 5.388.768 valores (memorias: 3.919.104; buffer de 3 ticks de q, k, v: 1.469.664) |
| Entrada | Byte actual en one-hot sobre 256, copiado a las 81 posiciones de la rejilla y mezclado 1x1 (256 a 256) |
| Bloques | 4 bloques ConvDelta de 256 canales |
| Salida | Media de la rejilla del ultimo bloque: 256 logits de siguiente byte, sin capa de salida |
| Computo por tick | Aproximadamente 1,95 G de multiplicaciones-acumulaciones, constante |
| Tamano del repositorio | 0,4 GB |
| Descargas | 407 |

## Arquitectura y entrenamiento

Cada bloque ConvDelta parte de la entrada x y calcula u = x + 1x1(9 x (conv 3x3, ReLU)), es decir, nueve capas de convolucion 3x3 con ReLU, suficientes para que cada posicion de la rejilla de 9x9 vea a todas las demas dentro del bloque, seguidas de una convolucion 1x1 alrededor del skip residual. A continuacion se proyectan q, k y v mediante convoluciones 1x1 (con una convolucion depthwise causal 3x3 sobre los ultimos 4 ticks para k y v), y se calculan las puertas beta y alfa. Cada posicion y cabeza mantiene una memoria asociativa de 24x24 escrita con la regla delta con puertas, M <- alfa M (I - beta k k^T) + beta v k^T, y leida con M q; q y k tienen norma unitaria. Alfa = exp(-2 sigma(g) / w), donde w es una ventana base aprendida por cabeza (inicializada a 1 tick y ahora en un rango de 0,49 a 9,6 ticks), de modo que la ventana efectiva de cada byte es w / (2 sigma(g)), con un minimo de w/2 y sin limite superior. La salida del bloque es x' = u + 1x1 out(read). No hay normalizacion en ninguna parte del modelo.

El entrenamiento se realiza desde cero en una sola ejecucion (v791) con una unica arquitectura, acumulando 30.000.000 pasos, un byte por fila por paso y 16 filas por paso: 480,0 M de bytes y 117.187 actualizaciones del optimizador. Cada fila entrena sobre ventanas de 256 ticks, procesando todos los ticks de la ventana a la vez mediante un scan paralelo por bloques exacto para las memorias; el estado se conserva entre ventanas y el gradiente se corta al inicio de cada ventana. El dataset indicado es HuggingFaceFW/fineweb. El optimizador aparece como "plain" en la informacion disponible, sin mas detalles. El entrenamiento completo cabe en una unica GPU de consumo (RTX 4090), lo que facilita la reproducibilidad.

## Capacidades

- Generacion de texto a nivel de byte (UTF-8), un byte por tick, sin tokenizador ni tablas de embedding de gran tamano.
- Estado recurrente de tamano fijo: la memoria se mantiene entre ticks sin crecimiento con la longitud de la secuencia.
- Ventanas de memoria adaptativas por cabeza, ajustables byte a byte (de w/2 en adelante, sin limite superior).
- Coste computacional constante por tick (aproximadamente 1,95 G MAC), con latencia determinista adecuada para control embebido.
- Procesamiento de texto en ingles de forma nativa; al ser byte-level, puede manejar cualquier secuencia UTF-8, aunque solo se documenta ingles.
- Generacion desde prompt vacio (comenzando por `<NUL>`), util para muestreo libre.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Generacion de texto en ingles en entornos con recursos muy limitados: el modelo ocupa 0,4 GB en el repositorio y 23,9 M de parametros, por lo que puede ejecutarse en dispositivos embebidos o GPU de gama baja para completar frases o generar texto breve sin dependencias de tokenizador.
- Control embebido de robots y sistemas VLA: al ser el nucleo entrenado en texto de un diseno vision-lenguaje-accion, puede integrarse como modulo de comprension y dialogo en un robot cuyo control exija latencia determinista y coste computacional constante por tick.
- Investigacion en arquitecturas recurrentes y memorias asociativas: la implementacion de la regla delta con puertas sobre rejilla convolucional sirve como referencia reproducible (entrenada en una sola RTX 4090) para estudiar alternativas a la atencion y a los transformers.
- Prototipado de modelos byte-level: al carecer de tokenizador, permite experimentar con modelado de lenguaje directo sobre bytes, incluida la generacion desde cero con `<NUL>`, sin riesgo de errores de particionado de tokens.
- Sistemas de bajo consumo para hardware a medida: el diseno busca que todos los pesos y el estado quepan en SRAM de un unico chip sin DRAM externa, lo que lo hace adecuado como prueba de concepto para aceleradores dedicados.
- Generacion de texto asistida en pipelines de investigacion: via el script vla.py con `--pretrained --generate --n <bytes>` se pueden producir continuaciones de longitud controlada en bytes para experimentos de evaluacion o comparativa arquitectonica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 23,9 M de parametros (unos 96 MB en fp32 o unos 48 MB en fp16) y un estado fijo de 5.388.768 valores, la huella es muy reducida y cabe ampliamente en GPU de consumo.
- GPU recomendadas: entrenado en una NVIDIA RTX 4090; la inferencia se muestra con `--device cuda`, por lo que cualquier GPU CUDA moderna deberia ser suficiente. No se especifican requisitos minimos de modelos concretos como A100 u H100.
- GPU de consumo: si, cabe en GPU de consumo; el propio entrenamiento se completo en una RTX 4090.
- Opciones de despliegue: la carga y generacion se realizan mediante el script `vla.py` del repositorio de GitHub (requiere clonar el repo e instalar `requirements.txt`); no es un modelo de `transformers` y no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles numericamente; el coste por tick es de aproximadamente 1,95 G de multiplicaciones-acumulaciones, constante, con latencia determinista por diseno. El diseno apunta a frecuencias de hasta 500 Hz en el contexto VLA, pero no se aportan mediciones.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria (recurrentes byte-level con regla delta o nucleos VLA de este tamano) ni datos de rendimiento para contrastar.

## Limitaciones y advertencias

- Modelo en entrenamiento activo: los pesos se reemplazan en cada actualizacion y las versiones anteriores no se conservan; cualquier evaluacion queda ligada al paso concreto (en este caso, paso 30.000.000).
- Solo se documenta ingles como idioma; aunque opera sobre bytes UTF-8, el comportamiento en otros idiomas no esta validado.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar continuaciones plausibles pero incorrectas; no se han publicado evaluaciones de fidelidad.
- Sesgos: no se documenta analisis de sesgos; el entrenamiento sobre FineWeb puede heredar los sesgos del corpus web.
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero el modelo no es un producto terminado y no se ofrecen garantias.
- No es compatible con la libreria `transformers`: requiere cargar los pesos mediante el codigo de GitHub, lo que limita la integracion con herramientas estandar.
- Sin soporte documentado de cuantizacion, tool calling ni capacidades multimodales; es un nucleo de texto, no un sistema VLA completo.
- Longitud de contexto: no hay ventana de contexto tradicional; la memoria efectiva es fija (5,4 M valores) con ventanas por cabeza que pueden estirarse sin limite, pero el alcance practico no se cuantifica.
- Restricciones de despliegue: no se documentan servidores de inferencia escalables (vLLM, TGI); el uso previsto es via script local o hardware a medida.

## Enlaces

- Hugging Face: https://huggingface.co/siliconperception/vla
- Repositorio GitHub (etiqueta v791): https://github.com/siliconperception/vla/tree/v791
- Repositorio GitHub (principal): https://github.com/siliconperception/vla
- Especificacion funcional: https://github.com/siliconperception/vla/blob/v791/docs/spec/README.md
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Referencias arXiv citadas en los metadatos: 2412.06464, 2406.06484, 2102.11174, 2006.16236, 2405.21060, 1506.04214, 1512.03385, 1502.01852, 2212.14052, 2312.00752, 2103.00065, 2406.17557
