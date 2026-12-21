# Xylolabs/Phi-4-reasoning-plus-GGUF

## Resumen

Phi-4-reasoning-plus-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-reasoning-plus, publicadas por Xylolabs para su uso con llama.cpp y otros motores compatibles con GGUF. El modelo base es un transformer denso de aproximadamente 14.660 millones de parámetros, especializado en razonamiento de varios pasos mediante generación de cadenas de pensamiento extensas antes de emitir la respuesta final.

El repositorio ofrece cuantizaciones calibradas con imatrix desde Q2_K (5,92 GB) hasta Q8_0 (15,58 GB), lo que permite desplegar el modelo en GPU de consumo de 24 GB o en Apple Silicon manteniendo hasta 32K tokens de contexto. La relevancia actual radica en que acerca un modelo de razonamiento de 14B a hardware asequible sin necesidad de infraestructura de servidor, con métricas de fidelidad frente al original en BF16 publicadas por el cuantizador.

El modelo está publicado bajo licencia MIT, lo que facilita su integración en productos comerciales, y es compatible con endpoints de inferencia estándar tipo API conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-reasoning-plus) |
| Parámetros totales | 14.659.507.200 (~14,66B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens según el autor (en Q8_0 sobre 24 GB+) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |
| Calibración | Imatrix |
| Tamaño del repositorio | 77,1 GB (todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-reasoning-plus es un transformer denso de 14,66B parámetros orientado al razonamiento explícito: genera una cadena de pensamiento extensa (delimitada por etiquetas think) antes de producir la respuesta final. El proceso de entrenamiento del modelo original combina datos sintéticos de razonamiento con ajuste supervisado y optimización de preferencias, si bien la información disponible en esta ficha no detalla el número exacto de tokens de entrenamiento ni la composición del dataset.

La contribución de este repositorio es la cuantización: Xylolabs aplica calibración con imatrix sobre el checkpoint `69baf852` del modelo base para producir ficheros GGUF desde Q2_K hasta Q8_0. El autor publica métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite elegir el nivel de cuantización en función del compromiso entre tamaño y fidelidad.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento de varios pasos con cadenas de pensamiento extensas (etiquetas think).
- Razonamiento matemático y resolución de problemas.
- Generación y análisis de código.
- Compatibilidad con tool calling y function calling heredada del modelo base.
- Ejecución local en llama.cpp y motores compatibles con GGUF (Ollama, LM Studio, etc.).
- Compatible con endpoints de inferencia estándar (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de razonamiento local en estación de trabajo: desplegando Q4_K_M (9,06 GB) en una RTX 4090 o Mac con Apple Silicon, el modelo resuelve problemas matemáticos y de lógica paso a paso sin depender de la nube, con fidelidad top-1 del 94,4% frente al BF16.
- Generación de código asistida en IDE: integrado vía llama.cpp u Ollama, el modelo completa funciones y explica decisiones de diseño usando su cadena de pensamiento, aprovechando el contexto de hasta 32K tokens para incluir varios ficheros del proyecto.
- Análisis de documentos largos con razonamiento: la ventana de 32K permite procesar informes o contratos extensos y responder preguntas que requieren agregar información de varias secciones.
- Automatización de atención al cliente con razonamiento: el modelo gestiona conversaciones multi-turno y puede justificar sus respuestas internamente antes de emitirlas, útil en dominios donde la precisión importa más que la latencia.
- Pipelines de agentes con tool calling: al heredar el soporte de function calling del modelo base, puede orquestar llamadas a APIs en flujos de varios pasos ejecutados en local por motivos de privacidad.
- Evaluación y prototipado de investigación: investigadores que necesitan comparar estrategias de prompting de razonamiento pueden ejecutar el modelo en hardware de consumo sin coste de API, usando Q5_K_M o Q6_K para minimizar la deriva respecto al original.
- Despliegue en entornos sin GPU dedicada: la cuantización Q2_K (5,92 GB) o Q3_K_M (7,37 GB) permite ejecutar el modelo en equipos con 8-12 GB de VRAM o RAM unificada, a costa de una fidelidad top-1 del 83,7%-90,8%.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16 (divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 5,92 GB | 0,143677 | 83,69% | 0,130583 | 84,62% |
| Q3_K_M | 7,37 GB | 0,039850 | 90,81% | 0,034512 | 91,94% |
| IQ4_XS | 8,19 GB | 0,016618 | 93,95% | 0,013888 | 94,66% |
| Q4_K_S | 8,46 GB | 0,017551 | 93,71% | 0,012843 | 94,75% |
| Q4_K_M | 9,06 GB | 0,014306 | 94,41% | 0,010237 | 95,28% |
| Q5_K_M | 10,50 GB | 0,004569 | 96,86% | 0,003716 | 97,20% |
| Q6_K | 12,03 GB | 0,001739 | 97,81% | 0,002206 | 98,25% |
| Q8_0 | 15,58 GB | 0,000406 | 99,05% | 0,000282 | 99,28% |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para este repositorio de cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 6 GB (Q2_K) y 16 GB (Q8_0) solo para pesos; añadir 2-4 GB para la caché KV según contexto.
- GPU recomendadas: RTX 4090 (24 GB) o superior para Q8_0 con contexto largo; RTX 3090/4080 (16-24 GB) para Q5_K_M-Q6_K; GPUs de 8-12 GB para Q2_K-Q4_K_S.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 8 GB hasta Q8_0 en GPUs de 24 GB.
- Apple Silicon: el autor indica que cabe en Macs con memoria unificada de 24 GB o más con Q8_0 y hasta 32K de contexto.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Phi-4-reasoning-plus-GGUF:Q4_K_M`), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-GGUF | ~14,66B | Hasta 32K (según autor) | MIT | GGUF | Hugging Face (3.285 descargas) |
| microsoft/Phi-4-reasoning-plus | ~14,66B | No disponible en esta ficha | MIT | Safetensors | Hugging Face (modelo base) |
| Otras cuantizaciones GGUF de Phi-4-reasoning-plus | ~14,66B | Depende del runtime | MIT (heredada) | GGUF | Hugging Face (comunidad) |

La comparativa se limita al propio modelo base y a otras cuantizaciones del mismo, ya que la información proporcionada no incluye datos de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Las cuantizaciones de baja precisión (Q2_K, Q3_K_M) degradan notablemente la fidelidad: Q2_K pierde más del 15% de acuerdo top-1 frente al BF16, lo que puede afectar tareas de razonamiento sensibles.
- El modelo base es propenso a generar cadenas de pensamiento muy largas, lo que incrementa la latencia y el consumo de tokens; en producción conviene fijar límites de longitud.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en dominios factuales no cubiertos por el entrenamiento.
- Idiomas soportados no documentados en esta ficha; el modelo base está optimizado principalmente para inglés.
- La licencia MIT del repositorio de cuantizaciones no exime de verificar los términos del modelo base microsoft/Phi-4-reasoning-plus antes de uso comercial.
- El repositorio ocupa 77,1 GB en total; descargar solo el fichero de la cuantización deseada.
- No se han publicado métricas de rendimiento en tareas downstream para estas cuantizaciones concretas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Guía de ejecución del autor: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
