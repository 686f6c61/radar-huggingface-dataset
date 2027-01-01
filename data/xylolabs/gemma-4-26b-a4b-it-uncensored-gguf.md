# Xylolabs/gemma-4-26B-A4B-it-Uncensored-GGUF

## Resumen

Xylolabs/gemma-4-26B-A4B-it-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo google/gemma-4-26B-A4B-it, un modelo de mezcla de expertos (MoE) multimodal de Google del que se derivan pesos "abliterated" (censura eliminada) y cuantizaciones optimizadas mediante imatrix para su uso con llama.cpp y otros motores compatibles con GGUF. Lo publica el usuario Xylolabs en Hugging Face bajo licencia Apache 2.0.

El modelo base es un MoE con aproximadamente 25.233.142.046 parametros totales segun los metadatos del Hub y una designacion A4B, que indica que solo se activan alrededor de 4.000 millones de parametros por token, lo que reduce mucho el coste de inferencia respecto a un modelo denso de tamano equivalente. La pipeline declarada es image-text-to-text, de modo que el modelo acepta imagenes y texto como entrada.

Su relevancia practica radica en que ofrece una distribucion autoalojable del modelo base sin las capas de rechazo del modelo original, empaquetada en GGUF para ejecutarse en GPU de consumo y entornos CPU/GPU mixtos con llama.cpp, Ollama o servidores compatibles con la API de OpenAI. El repo ocupa 153,7 GB e incluye multiples archivos de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) del modelo base google/gemma-4-26B-A4B-it; detalles internos del repo no disponibles |
| Parametros totales | 25.233.142.046 |
| Parametros activos | A4B (aproximadamente 4.000 millones activos por token, segun la denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Varias cuantizaciones GGUF optimizadas con imatrix; niveles concretos no disponibles en la informacion proporcionada |
| Idiomas soportados | no disponible (los idiomas del repo figuran como no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf); pesos base en el modelo origen google/gemma-4-26B-A4B-it |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it emplea una arquitectura de mezcla de expertos (MoE) con alrededor de 25.233 millones de parametros totales y unos 4.000 millones activos por token. Los detalles finos de la arquitectura (numero de expertos, capas, dimensiones de atencion, contexto nativo) no estan disponibles en la informacion proporcionada. La pipeline declarada es image-text-to-text, por lo que integra un encoder multimodal capaz de procesar imagenes junto a texto.

Esta version ha sido modificada por Xylolabs: se trata de un derivado "abliterated" y "uncensored", en el que se eliminan o atenuan las capas de rechazo del modelo instruct original mediante tecnicas de abliteration sobre los pesos. Las cuantizaciones GGUF se generan con calibracion imatrix, que ajusta la importancia de cada tensor a partir de activaciones reales para reducir la perdida de calidad en precisiones bajas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre procesos de RLHF o DPO empleados en el modelo base.

## Capacidades

- Generacion de texto conversacional en modo instruct, con etiquetas think para razonamiento de acuerdo con la convencion del modelo base.
- Comprension multimodal imagen-texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas sobre imagenes y conversacion mixta.
- Razonamiento y resolucion de problemas de varios pasos, aprovechando el modo think del modelo base.
- Generacion de codigo y asistencia de programacion, heredada del modelo instruct de Google.
- Capacidades multilingues del modelo base; los idiomas concretos estan marcados como no disponibles en el repo.
- Comportamiento "uncensored": menor tendencia a rechazar solicitudes, orientado a usos de investigacion, creatividad y red teaming.
- Compatible con endpoints y con llama.cpp, por lo que puede exponerse a traves de APIs estilo OpenAI.
- Capacidades de tool calling y agentes no confirmadas en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: evaluacion de la robustez de filtros de contenido comparando el modelo abliterated con el base, utile para estudiar sesgos y riesgos de modelos sin guardrails en entornos controlados.
- Red teaming automatizado: generacion de prompts adversariales y evaluacion de respuestas de otros modelos mediante un modelo sin rechazos, lo que reduce los falsos negativos por censura.
- Procesamiento de imagenes y texto en entornos autoalojados: uso del pipeline image-text-to-text en una maquina local con llama.cpp para describir imagenes o extraer informacion textual, evitando enviar datos a APIs externas.
- Prototipado conversacional en local: ejecucion del GGUF en GPU de consumo (por ejemplo, una RTX 4090) via llama.cpp u Ollama para probar aplicaciones de chat con un MoE de ~25B totales y ~4B activos, con coste de token bajo.
- Generacion creativa sin filtros editoriales: escritura de ficcion, guiones o contenido de roleplay en entornos privados donde el usuario necesita un modelo que no aplique rechazos sistematicos.
- Educacion e investigacion academica: analisis de diferencias de comportamiento entre un modelo instruct estandar y su version abliterated, midiendo cambios en coherencia, alucinacion y rechazo.
- Despliegue en entornos con memoria limitada mediante cuantizaciones agresivas: el MoE permite ejecutarse con solo ~4B activos, de modo que las cuantizaciones bajas pueden correr en hardware modesto conservando un buen rendimiento por token generado (sujeto a mediciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repo no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de la version abliterated o de las cuantizaciones GGUF. Se recomienda al usuario ejecutar evaluaciones propias antes de adoptar el modelo en produccion, dado que la abliteration puede degradar la calidad en tareas instruct y el pipeline multimodal puede comportarse de forma desigual en cuantizaciones bajas.

## Requisitos de hardware

- VRAM estimada para inferencia: los 25.233 millones de parametros totales implican que el peso completo ocupa del orden de 50 GB en FP16/BF16, pero la arquitectura MoE con ~4B activos permite que las cuantizaciones bajas se ajusten mucho mejor. No se dispone de cifras concretas de precisiones del repo; el tamano total del repo (153,7 GB) incluye varias cuantizaciones.
- GPU recomendadas: para cuantizaciones altas o sin cuantizar, GPUs tipo A100 80 GB, H100 o configuraciones multi-GPU. Para cuantizaciones GGUF de 4 a 8 bits, una RTX 4090 (24 GB) o una RTX 5090 son candidatas razonables, aunque el peso completo en 8 bits ronda los 25 GB y puede requerir reparto entre GPU y CPU.
- GPU de consumo: si cabe en consumer GPU dependiendo de la cuantizacion; con Q4_K_M o inferiores es previsible que entre en GPUs de 24 GB e incluso en 16 GB con descarga parcial a RAM, pero no hay datos especificos publicados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y servidores GGUF compatibles con endpoints OpenAI. vLLM y TGI no consumen GGUF de forma nativa, salvo mediante soporte experimental.
- Latencia y throughput estimados: no disponibles. La arquitectura MoE con ~4B activos por token deberia ofrecer un throughput notablemente superior a un denso de 25B, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-Uncensored-GGUF | ~25,2B | ~4B (A4B) | no disponible | Apache 2.0 | GGUF | Derivado abliterated multimodal, gated en Hub |
| google/gemma-4-26B-A4B-it (modelo base) | ~25,2B | ~4B (A4B) | no disponible | Apache 2.0 | safetensors (Formato del modelo base, no confirmado) | Modelo instruct oficial con filtros, sin abliteration |
| Modelos MoE densos alternativos de la familia Gemma | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos verificados de modelos comparables adicionales en la informacion proporcionada; los detalles del modelo base (contexto nativo, cuantizaciones oficiales, benchmarks) no estan disponibles aqui.

## Limitaciones y advertencias

- Alucinacion: al igual que el modelo base, puede inventar hechos, cifras o citas; la abliteration puede aumentar la tendencia a responder sin cautela, especialmente en dominios sensibles.
- Sesgos: los sesgos inherentes a los datos de entrenamiento de Gemma-4 persisten; la eliminacion de capas de rechazo no corrige sesgos de contenido y puede agravarlos al eliminar restricciones.
- Seguridad: la finalidad "uncensored" implica ausencia de guardrails; no se recomienda desplegarlo sin filtros externos en aplicaciones cara al publico o en entornos regulados.
- Calidad de cuantizaciones: las cuantizaciones GGUF bajas pueden degradar tareas de razonamiento y, en modelos multimodales, la interpretacion de imagenes; no hay evaluaciones publicadas.
- Licencia: Apache 2.0 permite uso comercial, pero el repo esta marcado como restringido (gated) en Hugging Face y requiere aceptar condiciones; ademas, el uso debe respetar las condiciones del modelo base de Google.
- Idiomas: la informacion de idiomas del repo esta como no disponible; la cobertura multilingue debe verificarse empiricamente.
- Restriccion de acceso: el acceso gated puede impedir su descarga automatizada en pipelines de CI/CD sin credenciales y aceptacion previa.
- Formato: GGUF no es compatible directamente con motores de servidor como vLLM o TGI sin pasos intermedios ni soporte experimental.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper referenciado (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
