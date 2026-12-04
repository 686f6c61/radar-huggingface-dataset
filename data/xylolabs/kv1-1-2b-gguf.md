# Xylolabs/KV1-1.2B-GGUF

## Resumen

KV1-1.2B-GGUF es la conversión al formato GGUF del modelo klein-ml/KV1-1.2B, una variante de LiquidAI/LFM2.5-1.2B-Instruct entrenada con cuantización consciente (quantization-aware training) de la caché KV a 2 bits. El modelo base procede de la familia LFM2 de Liquid AI, una arquitectura compacta de tipo transformer con 1.170.340.608 parámetros totales, pensada para inferencia eficiente en dispositivos con recursos limitados. Esta versión GGUF la publica Xylolabs y su interés principal radica en que permite ejecutar el modelo en llama.cpp con distintos niveles de cuantización de pesos, desde Q2_K (0,48 GB) hasta BF16 (2,34 GB).

El modelo resuelve el problema de desplegar un modelo conversacional de ~1,2B parámetros en hardware de consumo, manteniendo una ventana de contexto de 32K según las recomendaciones de hardware de la model card. La innovación del checkpoint original es el entrenamiento para una caché KV de 2 bits, que reduce drásticamente la memoria necesaria para contextos largos; sin embargo, llama.cpp estándar no implementa esa caché de 2 bits y ejecuta los pesos con sus propios tipos de caché soportados.

Es relevante ahora porque ocupa el nicho de modelos pequeños, conversacionales y desplegables localmente, con licencia LFM Open v1.0 que permite uso comercial bajo un umbral de facturación anual inferior a 10 millones de dólares. La model card incluye además tablas de divergencia KL y acuerdo top-1 frente al BF16 para cada cuantización, lo que facilita elegir el equilibrio entre tamaño y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2 de Liquid AI; detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun la tabla de recomendaciones de hardware de la model card) |
| Tipos de cuantizacion | BF16, Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (licenciante: Liquid AI, Inc.; uso comercial con ingresos anuales inferiores a 10 M USD) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es klein-ml/KV1-1.2B, derivado de LiquidAI/LFM2.5-1.2B-Instruct mediante entrenamiento con cuantización consciente de la caché KV a 2 bits. La arquitectura pertenece a la familia LFM2 de Liquid AI, un transformer compacto de aproximadamente 1,17 mil millones de parámetros. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La innovación técnica destacable es precisamente la caché KV de 2 bits: el checkpoint está entrenado para operar con ella, lo que reduce la memoria asociada al contexto largo. No obstante, llama.cpp estándar no implementa ese tipo de caché y ejecuta los pesos con sus propios tipos soportados, por lo que el beneficio completo de la caché de 2 bits requiere el runtime específico descrito en la model card de klein-ml. Las cuantizaciones no BF16 de esta versión GGUF se generaron con una matriz de importancia propia de Xylolabs (imatrix.gguf).

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` y el pipeline `text-generation`.
- Razonamiento y respuesta a instrucciones, heredado de LFM2.5-1.2B-Instruct.
- Ejecución local en llama.cpp mediante el binario `llama-cli` y builds con soporte para LFM2.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en hardware de consumo: con la cuantización Q4_K_M (0,73 GB) el modelo cabe en cualquier GPU con 8 GB o más, e incluso en CPU, y permite desplegar un chatbot privado sin conexión a servicios externos.
- Prototipado rápido de aplicaciones de chat: la variedad de cuantizaciones desde 0,48 GB hasta 2,34 GB permite iterar en portátiles y estaciones de trabajo sin GPU dedicada antes de escalar a un modelo mayor.
- Generación de texto en el borde (edge computing): el tamaño reducido del BF16 (2,34 GB) y las versiones Q4 lo hacen apto para dispositivos con memoria unificada, como Mac Studio o DGX Spark, según la tabla de hardware de la model card.
- Evaluación de técnicas de cuantización: las tablas de divergencia KL y acuerdo top-1 frente a BF16 permiten estudiar el impacto de cada nivel de cuantización en tareas de WikiText-2, chat y texto reservado, útil para investigación en compresión de modelos.
- Filtrado y clasificación de texto conversacional: con contexto de 32K puede procesar hilos de conversación largos para resumir, etiquetar o extraer información en pipelines por lotes.
- Base para ajuste fino ligero: al ser un modelo de 1,2B parámetros con licencia que permite uso comercial bajo umbral de ingresos, sirve como punto de partida para adaptaciones específicas de dominio en equipos con recursos modestos.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar como MMLU, HumanEval o GSM8K. Sí incluye métricas de fidelidad de cuantización frente al BF16 (divergencia KL media y acuerdo top-1) sobre fragmentos de 512 tokens de WikiText-2, texto de chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Reservado KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 2,343 GB | 0,000045 | 99,598% | 0,000032 | 99,725% | 0,000038 | 99,745% |
| Q2_K | 0,483 GB | 0,489100 | 65,603% | 0,364506 | 73,882% | 0,530517 | 65,275% |
| Q3_K_M | 0,600 GB | 0,121888 | 81,426% | 0,081154 | 87,588% | 0,118618 | 83,118% |
| IQ4_XS | 0,663 GB | 0,047491 | 88,235% | 0,033110 | 91,608% | 0,047569 | 88,451% |
| Q4_K_S | 0,700 GB | 0,035893 | 89,833% | 0,024449 | 92,559% | 0,034045 | 90,686% |
| Q4_K_M | 0,731 GB | 0,032203 | 90,147% | 0,022258 | 93,127% | 0,030316 | 91,176% |
| Q5_K_M | 0,843 GB | 0,009376 | 94,716% | 0,006321 | 96,275% | 0,009376 | 94,853% |
| Q6_K | 0,963 GB | 0,004100 | 96,446% | 0,002398 | 97,892% | 0,003592 | 96,902% |
| Q8_0 | 1,246 GB | 0,000844 | 98,402% | 0,000539 | 99,039% | 0,000835 | 98,333% |

La model card también compara con las cuantizaciones de klein-ml: en Q4_K_M, la versión de Xylolabs obtiene KL de 0,032203 frente a 0,049120 de klein-ml en WikiText-2, y en Q8_0 ambas coinciden (0,000844). No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 0,5 GB para Q2_K hasta 2,34 GB para BF16, más la memoria de la caché KV y del contexto.
- La model card recomienda BF16 con contexto de 32K para todas las GPU listadas, desde RTX 4090/3090 (24 GB) hasta B300 (288 GB), pasando por H100 (80 GB), H200 (141 GB), B200 (192 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificado) y Mac Studio M5 Max/Ultra (128-512 GB unificados).
- Cabe en GPU de consumo: cualquier tarjeta con 8 GB o más puede ejecutar las cuantizaciones Q4 y superiores; las versiones Q2_K y Q3_K_M caben incluso en entornos con menos memoria.
- Opciones de despliegue: llama.cpp (requiere build con soporte LFM2), con el comando `llama-cli -m KV1-1.2B-Q4_K_M.gguf -st -p "..." -n 128`. No se mencionan vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KV1-1.2B-GGUF (Xylolabs) | 1,17B | 32K | LFM Open v1.0 | GGUF | Cuantizaciones con imatrix propia; caché KV de 2 bits en el checkpoint base |
| klein-ml/KV1-1.2B | 1,17B | 32K | LFM Open v1.0 | safetensors/GGUF | Modelo base; sus cuantizaciones Q4_K_M muestran mayor KL que las de Xylolabs |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | no disponible | LFM Open v1.0 | safetensors | Modelo original del que deriva KV1; sin entrenamiento de caché a 2 bits |

No se dispone de datos de benchmarks de capacidad para comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- llama.cpp estándar no implementa la caché KV de 2 bits del checkpoint; ejecuta los pesos con sus propios tipos de caché, por lo que el beneficio de memoria en contexto largo no se materializa sin el runtime específico de klein-ml.
- Las cuantizaciones agresivas degradan la fidelidad: Q2_K baja a 65,6% de acuerdo top-1 en WikiText-2 y Q3_K_M a 81,4%, frente a más del 98% de Q8_0. Para producción conviene Q5_K_M o superior.
- Riesgo de alucinación inherente a un modelo de 1,2B parámetros; no se han publicado evaluaciones de fiabilidad factual.
- Idiomas soportados no documentados; el rendimiento fuera del inglés es incierto.
- La licencia LFM Open v1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares; por encima de ese umbral se requiere licencia adicional de Liquid AI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- No hay información sobre sesgos conocidos ni sobre fases de alineación (RLHF/DPO) del modelo base.

## Enlaces

- [Xylolabs/KV1-1.2B-GGUF en Hugging Face](https://huggingface.co/Xylolabs/KV1-1.2B-GGUF)
- [klein-ml/KV1-1.2B (modelo base)](https://huggingface.co/klein-ml/KV1-1.2B)
- [LiquidAI/LFM2.5-1.2B-Instruct (modelo original)](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct)
- [Licencia LFM Open v1.0](./LICENSE)
- [NOTICE](./NOTICE)
- [Datos de precision por tamano (accuracy-by-size.csv)](./accuracy-by-size.csv)
