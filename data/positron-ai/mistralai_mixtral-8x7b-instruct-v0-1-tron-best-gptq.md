# positron-ai/mistralai_Mixtral-8x7B-Instruct-v0.1-tron-best-gptq

## Resumen

Este artefacto es una cuantización GPTQ de 4 bits del modelo `mistralai/Mixtral-8x7B-Instruct-v0.1`, publicada por el usuario `positron-ai`. No se trata de un modelo nuevo: es un build de inferencia derivado del Mixtral Instruct oficial de Mistral AI, con los pesos comprimidos para reducir el espacio en disco y la memoria necesaria durante el despliegue. El repositorio ocupa 25,6 GB frente a los aproximadamente 93 GB que requeriría el modelo en bf16, y declara 46.702.792.704 parámetros totales según los safetensors.

Mixtral-8x7B es un transformer con arquitectura de mezcla de expertos (MoE) dispersa: ocho expertos por capa, de los cuales se activan dos por token. El modelo base está orientado a conversación (sufijo Instruct) y emplea una ventana de contexto de 32.768 tokens. Esta build conserva la licencia Apache 2.0 del original y está pensada para servir el modelo con runtimes compatibles con GPTQ, como text-generation-inference o vLLM.

La relevancia de este artefacto es práctica: permite ejecutar un MoE de 47.000 millones de parámetros en hardware más modesto que el que exigiría el modelo sin cuantizar, a cambio de una pérdida de calidad que el autor no documenta. La model card indica explícitamente que no se publican métricas de calidad (ni divergencia KL, ni perplejidad, ni exactitud), lo que obliga a validar el artefacto contra el original antes de usarlo en producción. El número de descargas (52) y de likes (0) sugiere una adopción muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) dispersa, 8 expertos y 2 activos por token |
| Parametros totales | 46.702.792.704 |
| Parametros activos | no disponible en la informacion proporcionada (el modelo base activa 2 de 8 expertos por token) |
| Longitud de contexto | no disponible en la model card; el modelo base declara 32.768 tokens |
| Tipos de cuantizacion | GPTQ 4 bits, grupo de 64, simetrica, `desc_act=true`, damp 0,05; activaciones sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ), compatible con transformers y text-generation-inference |

## Arquitectura y entrenamiento

El modelo subyacente es Mixtral-8x7B-Instruct-v0.1, un transformer decoder-only con capas de mezcla de expertos: cada capa sustituye la FFN densa por ocho FFN expertas y un router que selecciona las dos más adecuadas para cada token. Esto da 46.700 millones de parámetros totales con un coste de cómputo por token comparable al de un modelo denso de aproximadamente 13.000 millones. El modelo base fue entrenado por Mistral AI y ajustado con instrucciones; no se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni los detalles del ajuste (SFT, DPO u otros).

La contribución de `positron-ai` es exclusivamente la cuantización. Según la model card, se aplicó GPTQ de 4 bits con tamaño de grupo 64, cuantización simétrica y ordenación de activaciones (`desc_act`), usando un conjunto de calibración mixto de 128 muestras con longitud de secuencia 1024 y un damp del 0,05 por ciento. La cadena de herramientas declarada es GPTQModel 5.8.0, transformers 4.57.6, torch 2.9.1 y CUDA 12.8. No se documenta la precisión de origen ni el hardware objetivo, y el campo de expertos por token en la cuantización figura como no disponible, lo que impide saber si se aplicaron tratamientos específicos a las capas MoE.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste Instruct del modelo base.
- Razonamiento y resolución de problemas de complejidad media, incluyendo matemáticas escolares y de competición básica.
- Generación y explicación de código en lenguajes habituales, con soporte de contextos largos para repositorios completos.
- Capacidad multilingüe del modelo base (el artefacto no declara lista de idiomas).
- No se documenta soporte de tool calling ni de function calling en la model card de este artefacto.
- No se documenta modo de razonamiento explícito ni etiquetas think en este artefacto.
- No se documentan capacidades de visión ni de audio.
- No se documenta un modo de agente o razonamiento multi-paso específico más allá de lo que permita el prompt.

## Casos de uso

- Despliegue de chat conversacional en GPU única: con 25,6 GB de pesos en 4 bits, el modelo cabe en una A100 de 40 GB o en dos RTX 4090, lo que permite servir un MoE de 47.000 millones con un solo nodo y contexto moderado.
- Asistente de código en entornos con presupuesto de VRAM limitado: la cuantización reduce el coste por réplica y facilita escalar horizontalmente varias instancias en lugar de una sola en bf16.
- Procesamiento por lotes de documentos largos: la ventana de 32.768 tokens del modelo base permite resumir y extraer información de contratos o informes de decenas de páginas en una sola pasada.
- Generación aumentada por recuperación (RAG): el modelo puede integrarse como generador final en un pipeline que recupere fragmentos de documentación técnica y los sintetice con citas.
- Evaluación comparativa de cuantizaciones: sirve como artefacto de referencia para medir la degradación de GPTQ 4 bits frente al Mixtral Instruct original en tareas propias, dado que el autor no publica métricas.
- Prototipado interno y experimentación: al ser Apache 2.0 y compatible con text-generation-inference, se puede levantar un endpoint de pruebas sin negociar licencias adicionales.
- Traducción y redacción asistida multilingüe: útil en equipos que trabajan en varios idiomas, aunque la calidad por idioma debe validarse porque el artefacto no declara cobertura lingüística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma explícita que no reporta métricas de rendimiento ni de calidad (ni divergencia KL, ni exactitud, ni perplejidad) y que las validaciones se gestionan internamente en Positron AI.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 25,6 GB solo para pesos; con caché KV para 32.768 tokens y overhead de runtime, el consumo realista se sitúa por encima de 30 GB.
- GPU recomendadas: A100 40 GB o 80 GB, H100, L40S; en consumer, dos RTX 4090 (24 GB cada una) o una RTX 4090 con contexto recortado y cuantización de caché.
- No cabe en una GPU consumer de 24 GB con contexto completo; con contexto reducido puede ser viable en una RTX 4090, pero el margen es muy estrecho.
- Opciones de despliegue: text-generation-inference (declarado en los tags), transformers con GPTQModel, vLLM con soporte GPTQ. No se garantiza compatibilidad con llama.cpp u Ollama, que requieren formato GGUF y no GPTQ.
- Latencia y throughput: no disponibles; dependen del backend, del tamaño de lote y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/mistralai_Mixtral-8x7B-Instruct-v0.1-tron-best-gptq | 46,7 B (MoE, 2 activos) | no declarado (base: 32.768) | GPTQ 4 bits | Apache 2.0 | Hugging Face, 52 descargas |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7 B (MoE, 2 activos) | 32.768 | bf16 original | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Otras builds GPTQ/AWQ de Mixtral-8x7B-Instruct | 46,7 B (MoE, 2 activos) | 32.768 | GPTQ o AWQ 4 bits | Apache 2.0 | Multiples repositorios comunitarios |

Frente al modelo original, este artefacto reduce el espacio de pesos aproximadamente a una cuarta parte, a costa de una degradación no cuantificada. Frente a otras cuantizaciones comunitarias, la diferencia principal es la trazabilidad de la cadena de herramientas declarada y la ausencia de métricas publicadas, lo que dificulta la comparación objetiva.

## Limitaciones y advertencias

- No se publican métricas de calidad: no hay perplejidad, divergencia KL ni exactitud que permitan estimar la degradación frente al modelo en bf16.
- El autor no documenta la precisión de origen ni el hardware objetivo de la cuantización, lo que limita la reproducibilidad.
- El campo de expertos por token en la cuantización figura como no disponible, de modo que se desconoce si las capas MoE recibieron un tratamiento específico.
- Riesgo de alucinación inherente al modelo base, no mitigado ni medido en este artefacto.
- Sesgos del modelo base no evaluados en esta build; no hay auditoría publicada.
- Idiomas soportados no declarados: la cobertura multilingüe debe validarse empíricamente.
- Adopción muy baja (52 descargas, 0 likes) y fecha de creación posterior a la publicación del modelo base, lo que reduce la probabilidad de validación independiente.
- Licencia Apache 2.0 permite uso comercial, pero se mantienen las restricciones del modelo original según la model card.
- Compatible con runtimes GPTQ; no se garantiza funcionamiento en llama.cpp u Ollama sin conversión adicional.
- En producción, conviene comparar contra el original y contra otras cuantizaciones antes de desplegar.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/positron-ai/mistralai_Mixtral-8x7B-Instruct-v0.1-tron-best-gptq
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- No se han encontrado en la busqueda web enlaces a papers, blogs, repositorios o demos especificos de este artefacto; los resultados devueltos corresponden a entidades no relacionadas (el IDE Positron de Posit y la particula positron).
