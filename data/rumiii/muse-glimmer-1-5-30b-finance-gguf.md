# Rumiii/Muse-Glimmer-1.5-30B-Finance-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Finance-GGUF es la version cuantizada en formato GGUF del modelo Rumiii/Muse-Glimmer-1.5-30B-Finance, un ajuste fino de Meta Muse-Glimmer-1.5-30B (modelo multimodal de 30.000 millones de parametros) especializado en razonamiento financiero. El ajuste se realizo sobre 2.000 ejemplos depurados del dataset TheFinAI/FinCoT, orientados a preguntas sobre informes financieros, tablas, calculos numericos y razonamiento en cadena de pensamiento.

El modelo conserva la capacidad de vision del modelo base, por lo que acepta texto e imagenes como entrada (pipeline image-text-to-text), y mantiene el esquema de respuesta en dos partes: un bloque de razonamiento interno dirigido al propio modelo y un bloque final dirigido al usuario. El repositorio GGUF incluye cuantizaciones desde Q3_K_M hasta BF16, ademas de un fichero mmproj para vision, lo que permite ejecutarlo en local con llama.cpp, LM Studio, Jan u Ollama.

Es relevante ahora porque ofrece un modelo de 27.854.794.240 parametros (pesos completos segun metadatos del Hub) con capacidades de razonamiento financiero y vision, empaquetado para hardware de consumo mediante cuantizacion, con licencia Apache-2.0 y soporte de contexto largo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un lanzamiento muy reciente (creado el 20 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de Meta, no se detalla en la informacion) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; la model card recomienda `-c 8192` y sugiere subir a 16384 para informes largos |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16; fichero mmproj F16 para vision |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del repo 162,5 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Meta Muse-Glimmer-1.5-30B. Se sabe que es un modelo multimodal con capacidad de entrada de imagen y texto (pipeline image-text-to-text), que el ajuste fino se realizo sobre 2.000 ejemplos depurados del dataset TheFinAI/FinCoT y que el modelo emplea un esquema de respuesta en dos bloques: un bloque de razonamiento en cadena de pensamiento dirigido al propio modelo y un bloque final dirigido al usuario, delimitados por etiquetas especiales de fin de mensaje.

Los ficheros GGUF se generaron directamente desde los pesos fusionados en BF16 del modelo ajustado, segun indica la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento financiero con cadena de pensamiento visible.
- Respuesta a preguntas sobre informes financieros de empresas, incluyendo texto largo y tablas.
- Razonamiento numerico: calculo de variaciones porcentuales, ratios y totales, mostrando cada paso.
- Razonamiento sobre tablas (table reasoning).
- Capacidad multimodal: entrada de imagenes y video mediante el fichero mmproj (vision), heredada del modelo base.
- Conversacion multi-turno.
- Contexto largo (la model card sugiere ampliar `-c` para informes extensos).
- Salida estructurada en dos bloques: razonamiento interno (etiquetas think) y respuesta final.
- No se menciona soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se menciona soporte de agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de informes financieros anuales: el modelo puede procesar el texto y las tablas de un informe y responder preguntas concretas sobre cifras, variaciones y ratios, mostrando el calculo paso a paso, lo que facilita la verificacion por parte del analista.
- Extraccion y calculo de metricas financieras: dado un contexto con estados contables, el modelo calcula porcentajes, ratios y totales de forma explicita, adecuado para tareas de control y auditoria donde se requiere trazabilidad del razonamiento.
- Procesamiento de documentos financieros escaneados: gracias a la capacidad de vision (fichero mmproj), puede recibir imagenes de tablas o paginas de informes y responder preguntas sobre ellas.
- Asistente de preguntas y respuestas financieras en local: al estar en GGUF, puede desplegarse en estaciones de trabajo sin conexion a internet, lo que resulta util en entornos con requisitos de confidencialidad de datos financieros.
- Generacion de explicaciones didacticas: el bloque de razonamiento en cadena de pensamiento permite usar el modelo para explicar como se llega a un resultado financiero, util en formacion o documentacion interna.
- Prototipado rapido con LM Studio, Jan u Ollama: la disponibilidad de cuantizaciones ligeras (Q3_K_M de 12,74 GB, Q4_K_M de 15,77 GB) permite probar el modelo en equipos de consumo antes de escalar a infraestructura mayor.
- Integracion en pipelines de analisis con llama-cpp-python: la API de chat completion permite incorporar el modelo a scripts de analisis financiero automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero, mas unos GB extra para contexto):
  - Q3_K_M: 12,74 GB de fichero; requiere aproximadamente 14-16 GB de memoria total.
  - Q4_K_M (recomendado): 15,77 GB de fichero; requiere aproximadamente 18-20 GB de memoria total.
  - Q5_K_M: 18,45 GB de fichero; la model card lo indica para 24-32 GB de VRAM.
  - Q6_K: 21,30 GB de fichero.
  - Q8_0: 27,58 GB de fichero.
  - BF16: 51,90 GB de fichero; pensado como referencia o para generar cuantizaciones.
  - Vision: fichero mmproj F16 adicional de 3,58 GB, necesario solo para entrada de imagen y video.
- GPU recomendadas: no se especifican modelos concretos en la informacion; por tamano, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPU de 24 GB (por ejemplo, RTX 4090) y en GPU de datacenter como A100 o H100 para las cuantizaciones mayores o BF16.
- Cabe en GPU de consumo: si, con Q3_K_M y Q4_K_M en GPU de 16-24 GB; la model card menciona explicitamente el rango de 24-32 GB de VRAM para Q5_K_M.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), LM Studio, Jan, Ollama y llama-cpp-python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se posiciona frente a otros modelos financieros de ~30B en GGUF, pero no se aportan metricas que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Finance-GGUF | 27.854.794.240 | no disponible (recomendado 8192) | Apache-2.0 | GGUF | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado unicamente en ingles: no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Ajuste fino sobre solo 2.000 ejemplos: el alcance de la especializacion financiera es limitado y puede no cubrir dominios financieros fuera de la distribucion de FinCoT.
- Riesgo de alucinacion en cifras y calculos: la model card advierte que las preguntas financieras con numeros son sensibles a errores pequenos y recomienda usar la cuantizacion mas grande posible.
- Las cuantizaciones bajas (Q3_K_M) pueden degradar la precision numerica, critica en tareas financieras.
- La longitud de contexto no se especifica de forma explicita; el valor recomendado de 8192 puede ser insuficiente para informes muy extensos sin ampliarlo manualmente.
- El esquema de respuesta en dos bloques (razonamiento interno y respuesta final) requiere que el cliente o la aplicacion gestione correctamente las etiquetas especiales de fin de mensaje.
- No se menciona soporte de tool calling ni de agentes, lo que limita su integracion en flujos automatizados que requieran llamadas a funciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por parte de la comunidad.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Meta y del dataset FinCoT.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rumiii/Muse-Glimmer-1.5-30B-Finance-GGUF
- Modelo ajustado (base del GGUF): https://huggingface.co/Rumiii/Muse-Glimmer-1.5-30B-Finance
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset FinCoT: https://huggingface.co/datasets/TheFinAI/FinCoT
- llama.cpp: https://github.com/ggml-org/llama.cpp
