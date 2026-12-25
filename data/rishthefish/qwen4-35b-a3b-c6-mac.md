# RishTheFish/Qwen4-35B-A3B-C6-Mac

## Resumen

Qwen4-35B-A3B-C6-Mac es una cuantización comunitaria del modelo Qwen4-35B-A3B (mixture-of-experts con 35 000 millones de parámetros totales y 3000 millones activos) publicada por el usuario RishTheFish, orientada específicamente a Apple silicon. Su objetivo es hacer viable la ejecución de un modelo MoE de gran tamaño en Macs con memoria unificada limitada (incluidos equipos de 16-24 GB) mediante compresión mixta de pesos, streaming desde SSD y caché de expertos.

La innovación principal es el formato C6: cuantización de 4 bits para los expertos enrutados y tablas de búsqueda, con ocho familias de componentes sensibles reconstruidas a 6 bits desde los pesos BF16 originales. Según el autor, el peso pasa de 103,41 GiB (BF16) a 29,77 GiB, y en un M5 MacBook Air la velocidad de decodificación medida pasa de 0,182 a 2,637 tok/s con MMLU-Pro aproximadamente preservado (50,00 % frente a 50,36 % en un subconjunto de 280 preguntas).

Es relevante porque demuestra una vía práctica para ejecutar modelos MoE de frontera en hardware de consumo Apple sin depender de GPUs dedicadas, aunque con latencias muy altas y un runtime propio en fase temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE); formato de pesos propio C6 con runtime MLX/Metal |
| Parametros totales | 35B (modelo base: Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 4 bits en expertos enrutados y tablas de búsqueda; 8 familias de componentes sensibles a 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario C6 (directorio `c6`), más runtime propio empaquetado en `runtime/qwen35-mac-preview.zip` |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo nuevo: es una cuantización del modelo base Qwen4-35B-A3B. El modelo base emplea una arquitectura transformer mixture-of-experts con 35B parámetros totales y 3B activos por token. El autor recomprime los componentes enrutados a 4 bits y mantiene ocho familias de capas sensibles a 6 bits, reconstruidas directamente desde los pesos BF16 originales para reducir la pérdida de precisión.

El runtime (MLX y Metal, con código propio) implementa streaming de pesos desde SSD bajo demanda y caché en memoria unificada de los expertos usados recientemente. Según las mediciones del autor, C6 redujo en un 80,4 % los bytes de pesos solicitados por turno y decodificó 14,5 veces más rápido que su implementación BF16 en streaming (400,42 GiB frente a 78,40 GiB de lecturas lógicas para una respuesta de 128 tokens con 512 tokens de entrada). No hay información disponible sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO.

## Capacidades

- Generación de texto en pipeline `text-generation`.
- Especialización en inferencia de un MoE grande en hardware Apple silicon con memoria limitada mediante streaming y caché de expertos.
- Caché de expertos en memoria unificada y en SSD interno; el autor reporta 13,38 tokens/s en pruebas cortas con caché en SSD interno.
- Ejecución por línea de comandos, aplicación de escritorio para Mac y servidor HTTP local con cliente Python.
- Selección automática de configuración de memoria (workspace pequeño o estándar) según la RAM disponible.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento: no disponibles en la documentación del repositorio.

## Casos de uso

- Evaluación de modelos MoE grandes en Macs de consumo: permite probar un modelo de 35B parámetros totales en un MacBook Air de 16-24 GB sin GPU dedicada, usando streaming desde SSD y esperando latencias de decenas de segundos por respuesta.
- Desarrollo local sin conexión con privacidad de datos: el runtime expone un servidor HTTP local y un cliente Python, de modo que los prompts no salen del equipo; adecuado para prototipos sobre datos sensibles donde el throughput no es crítico.
- Banco de pruebas comparativo de cuantizaciones: el repositorio incluye un benchmark reproducible (512 tokens de entrada, 128 de salida) para medir tokens/s, tiempo hasta el primer texto y memoria pico, útil para caracterizar técnicas de compresión mixta en distintos chips M-series.
- Investigación académica sobre compresión de MoE: C6 mezcla precisión 4/6 bits por familia de componentes y conserva el 99,3 % de la puntuación original en un subconjunto de 280 preguntas MMLU-Pro, lo que convierte al repo en una referencia práctica para estudiar el compromiso precisión/velocidad.
- Generación de texto interactiva de baja exigencia: para chats cortos con respuestas de ~128 tokens, la caché de expertos en SSD interno alcanza una mediana de 5,65-13,38 tokens/s con 2,79 s hasta el primer token, suficiente para asistencia ocasional.
- Integración en pipelines de CI para validar el runtime: los scripts del repositorio permiten lanzar benchmarks automáticos que pueden fallar deliberadamente si la presión de memoria es alta, útil para detectar regresiones en el código MLX/Metal.
- Experimentos con equipos de bajo recurso: el autor solicita explícitamente pruebas en Macs de 16-24 GB para mapear qué configuraciones arrancan y cuáles fallan por memoria, lo que sirve para construir una matriz de compatibilidad de hardware.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card y en `RESULTS.md` del repositorio:

| Metrica (M5 MacBook Air, SSD externo) | Qwen4 BF16 original | C6 |
|---|---:|---:|
| Pesos de texto | 103,41 GiB | 29,77 GiB |
| Memoria pico del proceso (sesión) | 4,12 GiB | 2,61 GiB |
| Lecturas lógicas de pesos por respuesta | 400,42 GiB | 78,40 GiB |
| Velocidad de decodificación | 0,182 tok/s | 2,637 tok/s |
| Primer texto visible | 82,03 s | 20,46 s |
| Tiempo total de respuesta (128 tokens, 512 de entrada) | 778,49 s | 68,62 s |
| MMLU-Pro (subconjunto de 280 preguntas) | 50,36 % | 50,00 % |

Otras mediciones del autor:

| Escenario | Resultado |
|---|---|
| C6 con caché de expertos en SSD interno (prueba corta) | Mediana 13,38 tokens/s, primer texto 2,79 s |
| C6 con caché de expertos, sesión de 30 min con transferencias de archivos | Mediana 5,65 tokens/s sobre 22 respuestas comparables |
| Chat interactivo, 4 sesiones completadas | Proceso pico 3,25 GiB; 2 sesiones adicionales detenidas por presión de memoria |
| Diferencia MMLU-Pro C6 frente a original | −0,36 pp (IC 95 % emparejado: −5,00 a +4,29 pp) |

No hay resultados publicados de HumanEval, GSM8K, MMLU completo ni evaluación de razonamiento de formato libre o código; el autor indica que esas áreas quedan abiertas.

## Requisitos de hardware

- Apple silicon Mac con Python 3.12 arm64 nativo y runtime MLX/Metal incluido en el repositorio.
- 36 GiB libres en SSD rápido para descarga y preparación. Si el modelo reside en SSD externo, el staging de mayor velocidad usa temporalmente 16,875 GiB del disco interno y exige otros 64 GiB libres; `--storage in-place` omite la copia a costa de velocidad.
- RAM disponible recomendada: 7,375 GiB (workspace pequeño) o 8,125 GiB (workspace estándar). Existe cache de expertos en memoria unificada.
- El chat selecciona automáticamente el workspace pequeño por debajo de 8,125 GiB y avisa por debajo de 7,375 GiB.
- La aplicación Mac funciona con batería y muestra una advertencia; para chat en Terminal, servidor local y benchmarks se recomienda conectar el equipo.
- La caché de expertos en SSD interno ha alcanzado hasta 13,38 tokens/s, pero el disco externo sin caché reduce a 2,637 tokens/s.
- GPU dedicadas (A100, H100, RTX 4090) y stacks alternativos (vLLM, llama.cpp, Ollama, TGI) no son compatibles según la documentación disponible, al ser un formato propietario con runtime MLX.
- En un M5 MacBook Air la respuesta de 128 tokens tardó 68,62 s con C6 y 778,49 s con BF16 en la misma SSD externa.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Hardware objetivo | Licencia | Precisión reportada |
|---|---|---|---|---|---|
| RishTheFish/Qwen4-35B-A3B-C6-Mac | 35B totales / 3B activos | C6 (4/6 bits) paso a runtime propio MLX | Apple silicon | Apache-2.0 | 50,00 % MMLU-Pro (subconjunto 280) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | safetensors BF16, 103,41 GiB | GPU con ~100+ GiB | Apache-2.0 | 50,36 % en el mismo subconjunto |
| Alternativas equivalentes en GGUF/Q4 ya disponibles | no disponible | no disponible | no disponible | no disponible | no disponible |

Alternativas reales de cuantización de Qwen4-35B-A3B para Mac no están documentadas en la información disponible.

## Limitaciones y advertencias

- El formato C6 es propietario y depende de un runtime MLX/Metal propio en fase de vista previa (`qwen35-mac-preview`); no funciona con llama.cpp, Ollama, vLLM ni TGI.
- Latencias muy altas: 2,637 tok/s sobre SSD externo y 68,62 s por respuesta de 128 tokens en M5 MacBook Air.
- La validación de precisión se limita a 280 preguntas MMLU-Pro; el intervalo de confianza emparejado al 95 % va de −5,00 a +4,29 puntos, por lo que la preservación exacta no está demostrada.
- Long-form reasoning y coding no se han evaluado; el autor los declara explícitamente como incógnitas.
- Ninguna capacidad multilingüe, tool calling ni agentes está documentada en el repo.
- Se requiere uso intensivo de disco (36 GiB iniciales, más 16,875 y 64 GiB de staging con SSD externo) y las transferencias de archivos pueden degradar el rendimiento.
- En sesiones de chat se reportaron dos de seis sesiones detenidas por presión de memoria; una sesión de 30 minutos excedió su objetivo de crecimiento de swap en 5,625 MiB.
- Los picos de memoria del proceso no incluyen el OS file cache ni otros costes del sistema, por lo que no establecen la RAM mínima real.
- Las comparativas de velocidad dependen de dos implementaciones distintas (kernel y projection diferentes), por lo que la aceleración de 14,5× describe esas dos implementaciones sobre un único prompt.
- El repositorio tiene solo 61 descargas y cero likes; no existen resultados de terceros que confirmen las cifras del autor.
- La licencia Apache-2.0 es heredada del modelo base Qwen4, con los términos aplicables a la cuantización; se recomienda revisar el repositorio original Qwen/Qwen4-35B-A3B para obligaciones adicionales.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/RishTheFish/Qwen4-35B-A3B-C6-Mac
- Repositorio del runtime en GitHub: https://github.com/RishTheFish21/qwen35-mac
- Guía de instalación en Apple silicon: https://github.com/RishTheFish21/qwen35-mac#install
- Aplicación de escritorio para Mac: https://github.com/RishTheFish21/qwen35-mac#mac-app
- Uso por Python y HTTP: https://github.com/RishTheFish21/qwen35-mac#use-c6-without-the-app
- Resultados completos: https://github.com/RishTheFish21/qwen35-mac/blob/main/RESULTS.md
- Guía para ejecutar el benchmark: https://github.com/RishTheFish21/qwen35-mac/blob/main/CONTRIBUTING.md
- Plantilla para compartir resultados: https://github.com/RishTheFish21/qwen35-mac/issues/new?template=mac-benchmark.md
- Runtime MLX empaquetado: https://huggingface.co/RishTheFish/Qwen4-35B-A3B-C6-Mac/resolve/main/runtime/qwen35-mac-preview.zip?download=true
- Directorio de pesos C6: https://huggingface.co/RishTheFish/Qwen4-35B-A3B-C6-Mac/tree/main/c6
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
