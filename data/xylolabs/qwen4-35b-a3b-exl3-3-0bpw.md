# Xylolabs/Qwen4-35B-A3B-EXL3-3.0bpw

## Resumen

Xylolabs/Qwen4-35B-A3B-EXL3-3.0bpw es una cuantización en formato EXL3 (biblioteca ExLlamaV3) de 3,0 bits por peso del modelo Qwen4-35B-A3B, publicado por Xylolabs el 28 de diciembre de 2026. El modelo base es un transformer MoE (mixture of experts) de Qwen con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, diseñado para inferencia eficiente en local y autoalojada, con torre de visión y cabeza MTP (Multi-Token Prediction) incluidas.

La propuesta de esta cuantización es habilitar la ejecución del modelo con 24 GB de VRAM de GPU consumiendo 15,3 GiB a 4.096 tokens de contexto y 16,3 GiB a 32.768 tokens, con un throughput de 160 tokens por segundo en una NVIDIA H200. La model card la presenta explícitamente como la más pequeña de tres variantes de Xylolabs pensadas para tarjetas de 24 GB.

Su relevancia radica en que permite desplegar un MoE multimodal con ventana de contexto muy larga (la arquitectura Qwen4 declara 1.000.000 de tokens nativos) en hardware de consumo o de gama profesional de un solo equipo, a costa de una degradación medible en calidad (KL media de 0,0842 frente a BF16, frente a 0,0247 de la variante EXL3 de 5,0 bpw). Se distribuye bajo licencia Apache-2.0, la misma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, híbrido de atención lineal y atención dispersa) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; no disponible como dato verificado) |
| Longitud de contexto | Hasta 32.768 tokens en la configuración de ejemplo de TabbyAPI; la arquitectura Qwen4 declara 1.000.000 de tokens nativos |
| Tipos de cuantizacion | EXL3, 3,0 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, biblioteca exllamav3) |

Datos adicionales de la model card: tamaño del repositorio 37,2 GB, pipeline image-text-to-text, tabla n-gram de 20,8 GB leída de disco (no ocupa VRAM), revisión del modelo base citada como `c93e56b8`.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4, descrita por Qwen como un híbrido de atención lineal y atención dispersa orientado a eficiencia en secuencias largas: reduce el coste del cache KV y acelera la inferencia, lo que permite una ventana de contexto nativa de 1.000.000 de tokens. La arquitectura de Qwen4 incorpora además n-gram embeddings, que según Qwen mejoran la calidad del modelo sin sobrecoste de cómputo ni de memoria de acelerador. Es un modelo MoE con 35B parámetros totales y 3B activos, según la nomenclatura del nombre del modelo.

Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo. Xylolabs convierte el modelo base (revisión `c93e56b8`) a formato EXL3 de 3,0 bpw para TabbyAPI, conservando la torre de visión y la cabeza MTP. Qwen actualizó el módulo MTP el 7 de diciembre de 2026 para mejorar la velocidad de generación sin cambiar los pesos principales. No se dispone de datos sobre tamaño del dataset de entrenamiento, composición, ni fases de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text; la cuantización incluye la torre de visión).
- Razonamiento con modo "thinking" activable o desactivable: la plantilla de chat admite `"chat_template_kwargs": {"enable_thinking": false}` para desactivar el razonamiento explícito.
- Generación acelerada mediante decodificación especulativa con la cabeza MTP incluida en la cuantización.
- Capacidades de agente y razonamiento multi-paso declaradas para la familia Qwen4 (la model card de Qwen destaca las capacidades agénticas de largo horizonte como el foco principal de la arquitectura).
- Contexto largo: el propio repositorio documenta funcionamiento a 32.768 tokens; la arquitectura base declara hasta 1.000.000 de tokens nativos.
- Capacidades multilingües: la model card no documenta idiomas concretos para esta cuantización; no disponible.

## Casos de uso

- Asistencia conversacional autoalojada: desplegando el modelo en TabbyAPI sobre una GPU de 24 GB, se pueden servir conversaciones multi-turno con 32.768 tokens de contexto ocupando 16,3 GiB de VRAM, con razonamiento desactivable para reducir latencia en turnos simples.
- Agentes de largo horizonte: la arquitectura Qwen4 está orientada a tareas agénticas multi-paso y esta cuantización conserva la cabeza MTP y la torre de visión, lo que permite ejecutar agentes que consultan herramientas y observan capturas de pantalla en un equipo individual.
- Análisis de documentos extensos: con 32.768 tokens de contexto (y margen para más según las características de la arquitectura Qwen4), el modelo puede resumir, extraer datos o responder preguntas sobre manuales, contratos o informes largos subidos localmente.
- Procesamiento conjunto de imagen y texto: gracias a la torre de visión incluida, se pueden construir flujos de extracción de datos de capturas de pantalla, documentos escaneados o imágenes de interfaz sin salir del entorno local.
- Prototipado de aplicaciones de IA en estación de trabajo: un desarrollador con una RTX con 24 GB de VRAM puede iterar sobre prompts, plantillas de chat y flujos de agente a 160 tokens por segundo (medido en H200) sin contratar servicios en la nube, manteniendo los datos en local.
- Evaluación comparativa de cuantizaciones: dado que la model card publica la KL media y el Top-1 de once cuantizaciones distintas del mismo modelo base, este checkpoint de 3,0 bpw sirve como punto de referencia de baja memoria (15,3 GiB) para decidir el equilibrio calidad/VRAM en una infraestructura concreta.
- Inferencia de alto rendimiento con poco presupuesto de memoria: la comparativa del autor muestra que, frente a la cuantización KFC de 3,25 bpw de otro autor (16,3 GiB, 20 tokens por segundo), esta EXL3 de 3,0 bpw escribe 160 tokens por segundo con 1 GiB menos de memoria, lo que la hace adecuada para entornos donde el throughput importa pese al modesto margen de VRAM.

## Benchmarks y rendimiento

La model card proporciona datos de divergencia KL media frente a BF16 en WikiText-2, chat y texto reservado, junto con el Top-1 en texto reservado. Todos los datos se midieron con 4.096 tokens de contexto.

| Cuantizacion | Memoria de GPU | Tamano | KL media (menor es mejor) | Top-1 |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 35,6 GiB | 60,82 GB | 0,0242 | 94,05% |
| Xylolabs Q6_K | 28,4 GiB | 52,68 GB | 0,0259 | 93,73% |
| Xylolabs Q5_K_M | 25,7 GiB | 42,96 GB | 0,0302 | 93,39% |
| Xylolabs EXL3 5,0 bpw | 23,2 GiB | 45,55 GB | 0,0247 | 93,93% |
| Xylolabs Q4_K_M | 22,7 GiB | 35,76 GB | 0,0423 | 91,85% |
| ProCreations 4,5 bpw (EXL3) | 21,6 GiB | 38,95 GB | 0,0371 | 92,41% |
| Xylolabs IQ4_NL | 20,7 GiB | 33,55 GB | 0,0484 | 91,07% |
| Xylolabs EXL3 4,0 bpw | 19,3 GiB | 41,35 GB | 0,0401 | 92,12% |
| Xylolabs Q3_K_M | 18,8 GiB | 31,44 GB | 0,0605 | 90,22% |
| Xylolabs IQ3_S | 17,7 GiB | 30,36 GB | 0,0711 | 89,48% |
| spiritbuun KFC-3,25bpw | 16,3 GiB | 37,87 GB | 0,0628 | 89,39% |
| Xylolabs EXL3 3,0 bpw (este modelo) | 15,3 GiB | 37,14 GB | 0,0842 | 88,83% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K ni similares) en la información disponible; únicamente métricas de fidelidad de cuantización frente a BF16.

## Requisitos de hardware

- VRAM estimada: 15,3 GiB a 4.096 tokens de contexto y 16,3 GiB a 32.768 tokens (medido por el autor). La model card define el objetivo de la cuantización como "tarjetas de 24 GB".
- GPU recomendadas: el fabricante apunta a NVIDIA con 24 GB de memoria (la serie RTX 4090/RTX 5090 encaja por capacidad de VRAM, aunque la única GPU concreta con la que se publican mediciones de rendimiento es la NVIDIA H200).
- Cabe en GPU de consumo: sí, en tarjetas NVIDIA con 24 GB de VRAM, siempre que se ejecute con ExLlamaV3/TabbyAPI; la model card exige una GPU NVIDIA con 24 GB como requisito mínimo.
- Almacenamiento: el repositorio ocupa 37,2 GB y la tabla n-gram de 20,8 GB se lee de disco sin ocupar GPU; el autor recomienda un SSD por este motivo.
- Opciones de despliegue: TabbyAPI (con ExLlamaV3; la model card fija el commit `263a74089a418e02405573278d215287511dbe5d`), librería ExLlamaV3, `exl3`. El formato EXL3 no es compatible con llama.cpp ni vLLM: la model card compara frente a cuantizaciones GGUF de llama.cpp, pero son formatos distintos. El modelo base, en BF16 y formato Transformers, sí es compatible con Hugging Face Transformers, vLLM y SGLang según Qwen.
- Latencia y throughput: 160 tokens por segundo en una NVIDIA H200 con 32.768 tokens de contexto. Frente a la cuantización KFC-3,25bpw de spiritbuun (20 tokens por segundo), la model card destaca esta cifra como ventaja. En la comparación de memoria, Q8_0 y las cuantizaciones grandes de Xylolabs se midieron dejando también la tabla n-gram en disco.
- Software: Python 3.10 a 3.14, git y la cadena de arranque de TabbyAPI; la torre de visión se activa con `--vision true`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Calidad cuantizada (KL media / Top-1) | Memoria de GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B EXL3 3,0 bpw (este modelo) | 35B / 3B (no verificado) | 32.768 tokens en la configuración documentada | 0,0842 / 88,83% | 15,3 GiB (4K tokens) | Apache-2.0 | Hugging Face (ExLlamaV3/TabbyAPI) |
| spiritbuun KFC-3,25bpw (mismo base) | 35B / 3B (no verificado) | No disponible | 0,0628 / 89,39% | 16,3 GiB (4K tokens) | No disponible en la información recogida | ModelScope; 20 tokens por segundo según Xylolabs |
| ProCreations EXL3 4,5 bpw (mismo base) | 35B / 3B (no verificado) | No disponible | 0,0371 / 92,41% | 21,6 GiB (4K tokens) | No disponible en la información recogida | ModelScope |
| Xylolabs Qwen4-35B-A3B EXL3 4,0 bpw (mismo base) | 35B / 3B (no verificado) | No disponible | 0,0401 / 92,12% | 19,3 GiB (4K tokens) | Apache-2.0 (según modelo base) | Hugging Face |

Nota: este modelo frente al KFC de 3,25 bpw gana en memoria (1 GiB menos) y en throughput declarado (160 frente a 20 tokens por segundo), pero pierde en fidelidad de cuantización (KL 0,0842 frente a 0,0628). Frente a su propia variante EXL3 de 4,0 bpw, pierde más de 3 puntos de Top-1 a cambio de 4 GiB menos de VRAM.

## Limitaciones y advertencias

- Degradación de calidad apreciable: la KL media de 0,0842 es la peor de las cuantizaciones tabuladas en la model card (la mejor es 0,0242) y el Top-1 de 88,83% es también el más bajo. En tareas sensibles a precisión debe valorarse la variante de 4,0 o 5,0 bpw.
- Riesgo de alucinación: como cualquier LLM de 3B parámetros activos con cuantización agresiva de 3 bits, puede inventar hechos y citas, y la cuantización amplifica ese riesgo; no se han publicado evaluaciones de veracidad para esta variante.
- Sesgos: no disponible; la información recogida no documenta sesgos del modelo base ni evaluaciones de seguridad.
- Idiomas: no disponibles en la model card. No debe asumirse soporte multilingüe para un idioma concreto sin verificarlo, especialmente en un modelo cuantizado con pérdida de precisión.
- Restricción de contexto: la configuración documentada funciona a 32.768 tokens; aunque la arquitectura Qwen4 declara 1.000.000 nativos, no se han publicado pruebas de esta cuantización a contextos superiores.
- Compatibilidad restringida: el formato EXL3 solo funciona con ExLlamaV3/TabbyAPI (y, por tanto, con GPUs NVIDIA). No es utilizable en llama.cpp ni vLLM; la versión BF16 del modelo base sí.
- Requisito de disco: la tabla n-gram de 20,8 GB se lee de disco en tiempo de ejecución, y el autor advierte de que conviene un SSD. Sin disco rápido, el rendimiento de 160 tokens por segundo no es extrapolable.
- Licencia Apache-2.0: permite uso comercial sin restricciones relevante, pero conviene revisar el fichero NOTICE del repositorio, citado en la model card.
- Versión de TabbyAPI sensible: la model card fija un commit concreto (`263a7408...`); versiones distintas pueden no coincidir con el formato EXL3 esperado.
- El modelo base está etiquetado con el pipeline image-text-to-text y su cuantización conserva la torre de visión, pero no se publican métricas específicas de evaluación multimodal para esta variante.
- El recuento de parámetros del repositorio no está verificado; el autor no debe inferirse de él ni el tamaño de pesos ni la VRAM.
- Comunidad muy pequeña: 52 descargas y 1 like en el momento de la consulta; no hay evaluaciones independientes disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-EXL3-3.0bpw
- Modelo base (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución de la Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-exl3-3.0bpw/
- ExLlamaV3 (turboderp): https://github.com/turboderp-org/exllamav3
- TabbyAPI (theroyallab): https://github.com/theroyallab/tabbyAPI
- Análisis de benchmarks del autor (referenciado en la card): ./BENCHMARKS.md y ./accuracy-by-size.csv del repositorio
- Cuantización de spiritbuun KFC-3.25bpw: https://modelscope.cn/models/hf/spiritbuun-Qwen4-35B-A3B-EXL3-KFC-3.25bpw
- Cuantización de ProCreations 4.5bpw: https://modelscope.cn/models/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio gestionado Qwen Cloud: https://www.qwencloud.com y página del modelo: https://www.qwencloud.com/models/qwen4-35b-a3b
