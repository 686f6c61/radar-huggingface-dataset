# NTRanch/granite-4.2-3b-GGUF

## Resumen

Granite-4.2-3b es un modelo de lenguaje de aproximadamente 3.660 millones de parámetros desarrollado por IBM dentro de la familia Granite. Este repositorio concreto, `NTRanch/granite-4.2-3b-GGUF`, no es un modelo original sino un espejo (mirror) sin modificaciones del fichero `granite-4.2-3b-Q4_K_M.gguf` publicado por IBM en `ibm-granite/granite-4.2-3b-GGUF`. El autor del espejo, NTRanch, declara que el fichero es idéntico byte a byte al original, verificado mediante hash sha256 contra el hash LFS publicado en el repositorio upstream.

El interés de esta ficha reside en que permite evaluar el modelo base Granite 4.2 3B en su formato cuantizado Q4_K_M, listo para inferencia local con llama.cpp y derivados (Ollama, LM Studio, etc.). Al tratarse de un espejo, la información técnica disponible en la model card es mínima: no se detallan arquitectura, datos de entrenamiento ni benchmarks. Los datos que se ofrecen a continuación provienen de los metadatos del Hub (recuento de parámetros, licencia, tamaño del repositorio) y de la propia model card del espejo.

La relevancia de este repositorio es práctica: ofrece una vía de descarga redundante de un cuantizado GGUF de un modelo Apache 2.0 de tamaño pequeño (3B), adecuado para despliegues en hardware de consumo. Cualquier evaluación rigurosa del modelo debe remitirse al repositorio upstream de IBM, ya que este espejo no añade información técnica propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 3.659.737.600 (según metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF); el repositorio contiene un único fichero cuantizado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `granite-4.2-3b-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

No disponible. La model card de este repositorio es un espejo y no incluye descripción de la arquitectura, del corpus de entrenamiento, del número de tokens vistos ni de las fases de alineación (RLHF, DPO u otras). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Para obtener estos datos es necesario consultar la model card del repositorio original `ibm-granite/granite-4.2-3b`.

El único dato técnico verificable en este repositorio es el proceso de cuantización: el fichero corresponde al formato GGUF con el esquema Q4_K_M, una cuantización de 4 bits con mezcla de precisión (algunas capas en 6 bits) orientada a equilibrar tamaño y calidad para inferencia en CPU y GPU de gama baja.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del Hub indica que el modelo está orientado a diálogo, aunque no se detallan capacidades específicas en la model card.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que el formato GGUF puede servirse mediante infraestructura compatible con endpoints de Hugging Face.
- Razonamiento, código, matemáticas, visión, tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: al ser un GGUF Q4_K_M de un modelo de 3B, puede ejecutarse en portátiles con CPU moderna o GPUs de gama media mediante llama.cpp u Ollama, sin necesidad de servidores dedicados.
- Archivado y descarga redundante: el propósito declarado del repositorio es servir de espejo para re-descarga, útil si el repositorio upstream no estuviera disponible.
- Prototipado rápido de aplicaciones conversacionales: el tamaño reducido permite iterar sobre prompts y flujos de diálogo en local antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: adecuado para demos, pruebas de integración o entornos de desarrollo donde no se dispone de GPU de datacenter.
- Evaluación comparativa de cuantizaciones: al disponer del fichero Q4_K_M, sirve para medir la degradación de calidad frente a pesos completos del modelo original.
- Integración en pipelines de CI: su reducido tamaño (repositorio de 2,2 GB) facilita incluirlo en pruebas automatizadas que requieran un modelo de lenguaje real sin coste de infraestructura elevado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del espejo no incluye métricas de MMLU, HumanEval, GSM8K ni similares, y los metadatos del Hub tampoco las aportan. Cualquier cifra de rendimiento debe consultarse en el repositorio upstream de IBM.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa aproximadamente 2,2 GB (tamaño del repositorio); con overhead de contexto y KV cache, se estima un uso de VRAM en torno a 3-4 GB, aunque esta cifra no está confirmada en la información proporcionada.
- GPU recomendadas: no disponible en la información. Por tamaño, cabría esperar funcionamiento en GPUs de consumo con al menos 4-6 GB de VRAM, pero no se documenta.
- ¿Cabe en GPU de consumo? Probablemente sí, dado el tamaño del fichero, pero no se confirma en la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el tag `endpoints_compatible` sugiere también despliegue vía endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.2-3b (este espejo) | 3,66B | no disponible | Apache 2.0 | GGUF Q4_K_M | Hugging Face (espejo) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos alternativos, ya que la model card del espejo no aporta datos de rendimiento ni de contexto. Se recomienda consultar la documentación upstream de IBM Granite para comparar con otras variantes de la familia o con modelos de tamaño similar.

## Limitaciones y advertencias

- Este repositorio es un espejo sin modificaciones; no debe citarse como fuente primaria del modelo ni atribuirse a NTRanch la autoría del mismo.
- No se documentan sesgos conocidos, pero todo modelo de lenguaje presenta riesgos de sesgo; al no haber información, no pueden enumerarse específicamente.
- Riesgo de alucinación: inherente a los modelos generativos; no cuantificado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto efectiva y la cobertura lingüística.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; el espejo declara que no añade restricciones adicionales.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales; para tareas sensibles a la calidad conviene evaluar variantes de mayor precisión.
- La fecha de creación del repositorio (2026-12-13) y la ausencia de descargas o likes sugieren un repositorio reciente y poco validado por la comunidad; conviene verificar la integridad del fichero antes de usarlo en producción.

## Enlaces

- Repositorio del espejo: https://huggingface.co/NTRanch/granite-4.2-3b-GGUF
- Repositorio upstream del modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Repositorio upstream GGUF: https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF
