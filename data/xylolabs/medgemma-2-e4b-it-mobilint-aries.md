# Xylolabs/medgemma-2-E4B-it-Mobilint-ARIES

## Resumen

`Xylolabs/medgemma-2-E4B-it-Mobilint-ARIES` es un paquete cuantizado en formato `.mxqpack` del modelo `google/medgemma-2-E4B-it`, preparado por Xylolabs Inc. para ejecutarse sobre la NPU Mobilint ARIES (MLA100). No es un modelo nuevo: es una conversión de pesos (W8A16, esquema Global8) del checkpoint multimodal de Google orientado a aplicaciones sanitarias, empaquetada con el compilador `aries-open-compiler` y consumible mediante `aries-open-runtime` y `aries-open-driver`.

El modelo base pertenece a la familia MedGemma 2, construida sobre la arquitectura Gemma 4 sin modificaciones estructurales, en su variante densa E4B (4B parámetros efectivos) con ventana de contexto de hasta 128K tokens. Su interés radica en que permite desplegar un modelo médico multimodal sobre hardware edge/NPU de bajo consumo (20,7 W medidos en MLA100) manteniendo una fidelidad alta frente al modelo en FP32: KL de 0,0032 en WikiText-2 y 0,0022 en prompts de chat EN+KO, con 98,8 % de coincidencia top-1.

La ficha describe el paquete cuantizado y su relación con el modelo base; los datos de arquitectura y entrenamiento corresponden a MedGemma 2 E4B según la documentación de Google incluida en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, variante densa E4B); el paquete `.mxqpack` contiene el decodificador de texto |
| Parametros totales | 4B efectivos (E4B) |
| Parametros activos | No aplica (variante densa; la variante MoE A4B es otro checkpoint) |
| Longitud de contexto | Hasta 128K tokens (modelo base) |
| Tipos de cuantizacion | W8A16 con esquema Global8 (activaciones en 16 bits, pesos en 8 bits) |
| Idiomas soportados | Inglés (en), coreano (ko), multilingüe |
| Licencia | `other` / Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | `.mxqpack` (bundle para NPU Mobilint ARIES MLA100); no se distribuyen safetensors ni GGUF en este repo |
| Tamano del repo | 8,3 GB |
| Tamano del bundle | 8,28 GB en disco; 4,39 GiB de DRAM en la NPU |
| Modelo base | `google/medgemma-2-E4B-it` (commit `394ee9f08c`) |
| Libreria | `mobilint` |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

El modelo base MedGemma 2 E4B sigue el diseño denso E4B de Gemma 4: un transformer decoder-only sin cambios en la arquitectura base respecto a Gemma 4. La model card de Google indica que MedGemma 2 se entrenó para pasar de la respuesta multimodal pasiva a modelos con capacidad de razonamiento orientados a flujos clínicos reales, tanto en servidor como en despliegues edge con recursos limitados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

El paquete de Xylolabs no modifica la arquitectura: aplica cuantización W8A16 con agrupación Global8 y compila el decodificador de texto para la NPU MLA100 mediante `aries-open-compiler`. Las mediciones comparan la salida del bundle frente a Hugging Face FP32 con decodificación greedy y prefill batcheado de 8 núcleos (`M=64`), reportando KL de 0,0032 (98,8 % top-1) en 256 tokens de WikiText-2 y KL de 0,0022 (98,8 % top-1) en prompts de chat EN+KO, además de 8/8 aciertos en QA. No se mencionan innovaciones como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento clínico en el dominio médico (el modelo base es multimodal; el bundle `.mxqpack` cubre el decodificador de texto).
- Comprensión de texto médico: preguntas y respuestas clínicas, resúmenes de informes, explicación de hallazgos (la model card cita como ejemplo los hallazgos electrocardiográficos de la hiperpotasemia).
- Capacidad de razonamiento multi-paso orientada a flujos de trabajo clínicos, según la descripción de MedGemma 2.
- Soporte multilingüe con evaluación específica en inglés y coreano (EN+KO).
- Ejecución en NPU Mobilint ARIES MLA100 mediante `aries-rt` con modo `--chat` y control de `--max-tokens`.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión en el bundle cuantizado, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistente clínico en el borde (edge): desplegar el modelo en un dispositivo con NPU MLA100 para responder consultas médicas en local sin enviar datos de paciente a la nube, con un consumo medido de 20,7 W y 1,82 J/token.
- Triage y orientación preliminar: usar el modo chat para generar preguntas de seguimiento y resúmenes estructurados de síntomas en inglés o coreano, aprovechando la ventana de 128K tokens del modelo base para incluir historiales largos.
- Apoyo a la documentación clínica: resumir notas de evolución o informes extensos en un único prompt gracias al contexto de 128K tokens, con salida revisable por personal sanitario.
- Educación médica y formación: generar explicaciones de conceptos y hallazgos (por ejemplo, interpretación de ECG) en entornos de laboratorio o aula con hardware de bajo consumo.
- Evaluación de pipelines de cuantización: servir como referencia reproducible para medir la degradación de un modelo médico tras cuantizar a W8A16, con métricas KL y top-1 publicadas frente a FP32.
- Prototipado en investigación sanitaria: ejecutar experimentos de razonamiento clínico en local sobre un servidor pequeño con Ryzen 5 9600X y 64 GB de DDR5, sin depender de GPU dedicada.
- Integración en dispositivos de punto de atención: al caber en 4,39 GiB de DRAM de NPU, es apto para equipos compactos de consulta o diagnóstico asistido donde no hay espacio para GPUs de datacenter.

## Benchmarks y rendimiento

Métricas publicadas en la model card del bundle, medidas en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill Global8 de 8 núcleos con `M=64`) y comparadas frente a Hugging Face FP32:

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del bundle | 8,28 GB |
| DRAM en NPU | 4,39 GiB |
| WikiText-2 (256 tokens) KL | 0,0032 (98,8 % top-1) |
| Chat EN+KO KL | 0,0022 (98,8 % top-1) |
| QA | 8/8 |
| Throughput | 11,36 tok/s |
| TTFT a 512 tokens | 2.074 ms |
| Consumo | 20,7 W |
| Energia por token | 1,82 J/tok |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para el bundle.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES MLA100, con 4,39 GiB de DRAM ocupados por el bundle.
- No requiere GPU: el runtime `aries-rt` accede al dispositivo en `/dev/aries0` mediante `aries-open-driver`.
- Entorno de referencia medido: CPU Ryzen 5 9600X, 64 GB de DDR5, Ubuntu 26.04.1 LTS, enlace PCIe 4.0 x8.
- Despliegue: descarga con `hf download` y ejecución con `aries-rt pack-llm ... --chat --prompt ... --max-tokens N`.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI para este formato `.mxqpack`.
- Rendimiento observado: 11,36 tok/s de generación, TTFT de 2.074 ms con 512 tokens de entrada y 20,7 W de consumo.
- No cabe en GPU consumer porque el formato está compilado para la NPU MLA100; para ejecutar el modelo base en GPU habría que usar los pesos originales de `google/medgemma-2-E4B-it`, cuyos requisitos no se detallan en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| `Xylolabs/medgemma-2-E4B-it-Mobilint-ARIES` | 4B efectivos (E4B) | 128K (base) | `.mxqpack`, NPU MLA100 | HAI-DEF Terms of Use | W8A16, 11,36 tok/s, 20,7 W |
| `google/medgemma-2-E4B-it` | 4B efectivos (E4B) | 128K | Pesos originales (no detallado) | HAI-DEF Terms of Use | Modelo base multimodal de referencia |
| `google/medgemma-2-26B-A4B-it` | 26B MoE, ~4B activos | 256K | Pesos originales (no detallado) | HAI-DEF Terms of Use | Variante para servidor on-premise |
| MedGemma 1.5 | No disponible | No disponible | No disponible | HAI-DEF Terms of Use | Generación anterior de la familia |

No se dispone en la información proporcionada de comparativas de rendimiento con modelos de otros fabricantes.

## Limitaciones y advertencias

- Licencia HAI-DEF Terms of Use: no es una licencia open source permisiva; su uso comercial y clínico está sujeto a términos específicos de Google.
- El paquete solo contiene el decodificador de texto compilado para NPU MLA100; las capacidades multimodales (imagen) del modelo base no están cubiertas por este bundle.
- Dependencia estricta del hardware Mobilint ARIES MLA100 y de los componentes `aries-open-driver`, `aries-open-runtime` y `aries-open-compiler`; no es portable a GPU o CPU sin reconvertir.
- El modelo está orientado a aplicaciones sanitarias y no sustituye el juicio clínico; la model card no documenta validación regulatoria ni certificación médica.
- Riesgo de alucinación inherente a modelos de 4B parámetros en dominio médico; la cuantización W8A16 introduce una degradación pequeña pero medible (98,8 % top-1 frente a FP32).
- Idiomas evaluados: inglés y coreano; el rendimiento en castellano no está documentado.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 20 de diciembre de 2026: madurez y soporte limitados.
- No se documentan sesgos conocidos ni restricciones adicionales de contexto más allá de los 128K tokens del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Repositorio GitHub de MedGemma: https://github.com/google-health/medgemma
- Compilador ARIES: https://github.com/XylolabsInc/aries-open-compiler
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Driver ARIES: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
