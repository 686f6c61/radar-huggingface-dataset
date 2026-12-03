# ReadyArt/Behemoth-128B-v3-EXL25

## Resumen

Behemoth-128B-v3-EXL25 es una cuantización en formato EXL2.5 de un modelo de lenguaje de 128 000 millones de parámetros, publicada por el usuario ReadyArt en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos a un formato de cuantización propietario derivado de EXL2, orientado a la inferencia de alto rendimiento en GPUs NVIDIA de arquitectura Ampere y posteriores.

El interés de esta publicación reside en el formato EXL2.5, una extensión del contenedor EXL2 que añade mejoras opcionales por tensor: una ruta rápida de GEMM sin ramificaciones optimizada para Ampere (RTX 3090) con un límite de 16 filas que permite que la verificación MTP con batch 4 lea los pesos una sola vez, y mejoras de calidad basadas en rotación de incoherencia de Hadamard, protección de canales AWQ y redondeo guiado por Hessiana al mismo número de bits por peso. Los modelos EXL2 convencionales siguen cargándose y ejecutándose sin cambios.

La model card no proporciona información sobre el modelo base, la arquitectura original, los datos de entrenamiento, el contexto soportado ni los idiomas. La ficha se limita, por tanto, a documentar lo que el autor declara explícitamente y marca como "no disponible" todo aquello que no consta en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base no identificado en la model card) |
| Parametros totales | 128 000 millones (según el nombre del repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL2.5 (contenedor EXL2 con mejoras opcionales por tensor); niveles de bits por peso no especificados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL2 / EXL2.5 (contenedor EXL2) |
| Autor | ReadyArt |
| Fecha de publicacion | 2026-12-03 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento: no se indica si se trata de un transformer denso, un modelo MoE, un híbrido o cualquier otra variante, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. Toda esa información debe consultarse en la ficha del modelo original del que procede esta cuantización, que no se identifica en el repositorio.

La innovación documentada es exclusivamente de formato de cuantización. EXL2.5 mantiene el contenedor de archivo de EXL2 e incorpora mejoras que se activan por tensor de forma opcional. En el eje de velocidad, incluye una ruta rápida de GEMM sin ramificaciones diseñada para Ampere y RTX 3090, con un tope de 16 filas para que la verificación MTP con batch 4 lea los pesos una sola vez. En el eje de calidad, aplica rotación de incoherencia de Hadamard, protección de canales AWQ y redondeo guiado por Hessiana manteniendo el mismo número de bits por peso. El autor advierte que esta cuantización no funciona con las compilaciones estándar de exllamav2 o tabbyAPI: requiere los forks mantenidos en los repositorios Ready-Art/exllamav2-Fork y Ready-Art/tabbyAPI-Fork.

## Capacidades

- Generación de texto: capacidad heredada del modelo base, no documentada en la model card.
- Razonamiento, código y matemáticas: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Inferencia con decodificación especulativa MTP: el formato EXL2.5 contempla una ruta optimizada para la verificación MTP con batch 4, según la descripción del autor.

## Casos de uso

- Despliegue de inferencia local de gran escala: el modelo, con 128 000 millones de parámetros, está pensado para servirse en GPUs de gama alta mediante exllamav2-Fork y tabbyAPI-Fork, aprovechando la ruta GEMM optimizada para Ampere.
- Servicio de API compatible con OpenAI: a través de tabbyAPI-Fork se puede exponer el modelo como endpoint HTTP, lo que permite integrarlo en aplicaciones existentes que ya consumen APIs de este tipo.
- Evaluación de la calidad de cuantización: el autor publica mediciones en el repositorio EXL25-Measurements, de modo que el modelo sirve para comparar el impacto de distintas configuraciones de bits por peso sobre la calidad de salida.
- Procesamiento por lotes en GPU: la ruta rápida con límite de 16 filas y la lectura única de pesos en verificación MTP con batch 4 están orientadas a cargas de trabajo con lotes pequeños, adecuadas para pipelines de generación masiva en una sola máquina.
- Investigación sobre formatos de cuantización: el modelo es un caso práctico para estudiar el efecto de la rotación de Hadamard, la protección de canales AWQ y el redondeo guiado por Hessiana frente a EXL2 convencional al mismo número de bits por peso.
- Experimentación con decodificación especulativa: la integración de MTP en el fork permite medir aceleraciones de decodificación en un modelo de 128 000 millones de parámetros sin cambiar el contenedor de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que la model card no especifica los bits por peso de esta cuantización. Como referencia orientativa, un modelo de 128 000 millones de parámetros en FP16 requeriría unos 256 GB de VRAM; a 4 bits por peso, alrededor de 64 GB, y a 2,5 bits, unos 40 GB, sin contar la caché KV ni el overhead del runtime.
- GPU recomendadas: el formato EXL2.5 incluye una ruta rápida específica para Ampere, con mención explícita a la RTX 3090; para el modelo completo serán necesarias GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- GPU de consumo: probablemente solo viable en configuraciones multi-GPU o con niveles de cuantización muy bajos; no confirmado por el autor.
- Opciones de despliegue: exclusivamente exllamav2-Fork y tabbyAPI-Fork del autor. No funciona con las compilaciones estándar de exllamav2 ni tabbyAPI, y no se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica el modelo base ni ofrece métricas que permitan compararlo con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no identifica el modelo base, por lo que no es posible verificar qué modelo se está ejecutando ni sus condiciones originales de entrenamiento y uso.
- No funciona con las compilaciones estándar de exllamav2 ni tabbyAPI: requiere los forks del autor, lo que añade dependencia de un repositorio de terceros y riesgo de mantenimiento.
- Los cuantizadores EXL consumen mucho espacio en disco, según advierte el propio autor.
- No se documentan sesgos, riesgo de alucinación, limitaciones de contexto o idioma del modelo base.
- Aunque la licencia declarada es Apache 2.0, esta se aplica a la cuantización publicada; las condiciones del modelo original pueden diferir y no se detallan.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- Los niveles de bits por peso de esta cuantización concreta no se especifican, lo que impide estimar con precisión los requisitos de VRAM y la pérdida de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReadyArt/Behemoth-128B-v3-EXL25
- Mediciones del autor: https://huggingface.co/ReadyArt/EXL25-Measurements
- Fork de exllamav2: https://github.com/Ready-Art/exllamav2-Fork
- Fork de tabbyAPI: https://github.com/Ready-Art/tabbyAPI-Fork
