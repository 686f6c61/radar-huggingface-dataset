# WaveCut/Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all

## Resumen
Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all es una versión cuantizada en 2,4 bits por peso (2,7 bits de media en el modelo de texto completo) de tencent/Hy4.1-flash, publicada por WaveCut. Se trata de un modelo MoE de 220.000 millones de parámetros originales del que se conserva una fracción en precisión reducida, con los expertos enrutados a 2,4 bits y la tabla Engram de 63.000 millones de parámetros mantenida aparte (23,26 GiB, leída desde disco). El repo ocupa 149,3 GB e incluye además el modelo borrador DFly2.1 para decodificación especulativa.

La cuantización es propia: OrbitQuant es el cuantizador del autor y STQ es el formato de pesos con codificación trellis del proyecto sushi. Todas las partes se derivaron de los pesos originales, no de otra cuantización. El modelo está pensado para ejecutarse en una única GPU NVIDIA de 24 GB (RTX 4090) con parte del modelo en memoria de host, y es relevante porque permite servir un MoE de 220B en hardware de consumo con un error medido inferior al de alternativas de tamaño similar como EXL3 2.25 (1,6 veces más error según el autor).

El punto crítico es la dependencia del runtime: los pesos usan el formato propietario .ninfer y solo funcionan con NInfer-all 2026-12-27.1 o superior, disponible para Linux y Windows y como imagen Docker (ghcr.io/iamwavecut/ninfer-all:cuda13.4, con cuda12.9 para Pascal y Volta).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con tabla Engram (base tencent/Hy4.1-flash) |
| Parametros totales | 220B en el modelo original; 63B corresponden a la tabla Engram |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OrbitQuant STQ, 2,4 bits por peso en expertos y 2,7 bits de media en el modelo de texto |
| Idiomas soportados | no disponible (la model card no los lista) |
| Licencia | other (tencent-hy-license) |
| Formato de pesos | .ninfer (formato propietario de NInfer-all), safetensors no disponible |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE: la mayoría de los 220.000 millones de parámetros está en expertos enrutados, de los que el modelo selecciona unos pocos por token. Además incorpora una tabla Engram de 63.000 millones de parámetros donde el modelo busca secuencias cortas de tokens, un mecanismo de memoria de n-gramas o patrones. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento.

La innovación técnica de esta ficha es la cuantización: los expertos se almacenan a 2,4 bits por peso mediante STQ, el formato de pesos con codificación trellis del proyecto sushi, generado con el cuantizador OrbitQuant del propio autor. La tabla Engram va en un archivo separado de 23,26 GiB que permanece en disco y se lee a demanda, lo que reduce la huella en VRAM. El paquete incluye DFly2.1 como modelo borrador: predice los siguientes tokens y el modelo principal verifica cada propuesta, acelerando la generación con la misma pérdida medida. El autor advierte que los pasos simples y las propuestas verificadas redondean de forma distinta, por lo que una respuesta greedy suele divergir en algún punto de la versión sin borrador (cinco de seis casos en su prueba).

## Capacidades
- Generación de texto: pipeline declarado text-generation, orientado a texto.
- Decodificación especulativa integrada mediante el modelo borrador DFly2.1 incluido en los archivos.
- Razonamiento, código, matemáticas y capacidades de agentes: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible (idiomas no listados).
- Visión o audio: no disponible; el paquete se describe explícitamente como versión "for text".

## Casos de uso
- Servicio de generación de texto en una sola RTX 4090: el modelo ocupa 46,26 GiB en el archivo principal más la tabla Engram en disco, con 51 GiB de RAM de servidor planificados. Permite atender peticiones de texto de un MoE de 220B en un único equipo consumer con 24 GB de VRAM.
- Despliegue en estaciones de trabajo con dos GPU de 24 GB: la model card indica que funciona en una tarjeta y es más rápido en dos, lo que encaja en equipos de desarrollo con dos RTX 4090 o similares.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de error frente a otras cinco versiones comprimidas de hasta 112 GB, por lo que el modelo sirve para reproducir estudios de impacto de la cuantización a 2,4 bits sobre un MoE grande.
- Entornos contenedorizados con Docker: la imagen ghcr.io/iamwavecut/ninfer-all:cuda13.4 (o cuda12.9 para Pascal y Volta) permite levantar el servidor NInfer-all sin instalación manual, útil para despliegues reproducibles.
- Prototipado de decodificación especulativa: al incluir DFly2.1 junto al modelo principal, se puede medir directamente el efecto del borrador sobre latencia y divergencia de salida respecto a la generación sin borrador.
- Investigación sobre formatos de pesos trellis: al usar STQ del proyecto sushi sobre pesos originales (no sobre otra cuantización), resulta adecuado para estudiar la pérdida de calidad de formatos alternativos a GGUF o EXL3.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks comparativos en la información disponible. El autor aporta únicamente métricas de error de reconstrucción frente a otras cuantizaciones:

| Comparación | Resultado declarado |
|---|---|
| Frente a EXL3 2.25 (mismo tamaño) | Este modelo es más preciso; EXL3 2.25 presenta 1,6 veces más error |
| Frente a Sushi STQ 2.25 (38 GB mayor) | A la par en precisión sobre otro texto |
| Frente a la release anterior de WaveCut (2bit) | 6,3 GB más pequeño con borrador; error 0,58 veces en respuestas propias y 0,81 en otro texto |
| GGUF y MLX | No medidos como modelos completos |

El conjunto de comparación son cinco versiones comprimidas de hasta 112 GB, dos de ellas del propio autor.

## Requisitos de hardware
- VRAM: 24 GB de GPU NVIDIA como mínimo; archivo principal de 46,26 GiB en GPU/memoria de host con parte en RAM del sistema.
- Disco: 75 GB en SSD; el repo completo ocupa 149,3 GB. La tabla Engram (23,26 GiB) permanece en disco.
- RAM del sistema: 64 GB recomendados; el servidor consume 51 GiB. Con menos RAM la tabla Engram se lee del SSD con más frecuencia, lo que puede ralentizar la inferencia.
- GPU recomendadas: RTX 4090 (única probada por el autor, en una máquina con 385 GB de memoria). El requisito declarado es cualquier NVIDIA con 24 GB; dos GPU mejoran la velocidad. No hay datos para A100, H100 ni otras tarjetas.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-27.1 o posterior (binarios Linux/Windows o Docker ghcr.io/iamwavecut/ninfer-all:cuda13.4 y cuda12.9). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se espera mejora con la decodificación especulativa DFly2.1, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Error de cuantización (según autor) | Licencia | Runtime |
|---|---|---|---|---|---|
| Este modelo (OrbitQuant STQ 2.4bit) | 220B (base) | 46,26 GiB + 23,26 GiB Engram | Referencia | tencent-hy-license | NInfer-all |
| EXL3 2.25 | 220B (base) | Mismo tamaño que este modelo | 1,6 veces el de este modelo | no disponible | no disponible |
| Sushi STQ 2.25 | 220B (base) | 38 GB mayor | A la par en otro texto | no disponible | sushi |
| Release anterior WaveCut (2bit) | 220B (base) | 6,3 GB mayor (con borrador) | 0,58/0,81 del error actual | tencent-hy-license | NInfer-all |

Los idiomas, contexto y benchmarks de razonamiento de las alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- Licencia tencent-hy-license: es una licencia "other" con condiciones propias; hay que revisar el archivo LICENSE antes de cualquier uso comercial.
- Dependencia total del runtime NInfer-all: los pesos .ninfer no cargan en vLLM, llama.cpp, Ollama ni otros motores estándar.
- Requiere 64 GB de RAM recomendados y SSD de 75 GB; por debajo, la lectura de la tabla Engram desde disco puede degradar la latencia.
- La decodificación especulativa con DFly2.1 altera la salida respecto a la generación greedy sin borrador (divergencia en cinco de seis casos de la prueba del autor).
- Sin datos publicados de contexto, idiomas, sesgos, riesgo de alucinación ni benchmarks estándar; no verificable por terceros con la información disponible.
- El proyecto depende de financiación del autor para alquiler de GPU, según la propia model card, lo que supone un riesgo de mantenimiento.
- No es compatible con técnicas de cuantización adicionales basadas en safetensors/GGUF: el formato es específico y no convertible con las herramientas habituales.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Release anterior (2bit): https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all
- Últimas releases: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release 2026-12-27.1: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-27.1
- Guía Hy4-Flash en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/hy4-flash.html
- Cuantizador OrbitQuant: https://github.com/iamwavecut/OrbitQuant
- Proyecto sushi (formato STQ): https://github.com/beamivalice/sushi
- Contacto del autor (patrocinio): https://selit.ski/#contact
