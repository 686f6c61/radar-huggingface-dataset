# ollaya-dev/cygnet

## Resumen

Cygnet es un paquete de decisión publicado por ollaya-dev para Ollaya, un runtime local de modelos de decisión que funciona de forma análoga a Ollama pero para clasificación y elección entre opciones tipadas. No se trata de un modelo entrenado desde cero: el repositorio no contiene pesos, sino únicamente los ficheros derivados (`decision.json` y `calibration.json`) que Ollaya utiliza para ejecutar el GGUF de terceros `ggml-org/gemma-4-12B-it-GGUF` sobre llama.cpp. La receta de adaptación corresponde a blockbrain-ai y el modelo subyacente a Google DeepMind (Gemma 4).

El modelo base es un transformer de 12 mil millones de parámetros en formato GGUF, cuantizado en Q8_0, que se emplea aquí para una tarea de clasificación de texto: dada una pregunta y un conjunto de etiquetas de opción, el sistema devuelve una respuesta calibrada leyendo los logits de las opciones. La relevancia actual radica en que demuestra un patrón de empaquetado reproducible (descarga fijada a un commit, verificación sha256, calibración de temperaturas) para convertir un LLM generativo en un clasificador de decisión determinista y auditable.

La ficha se centra en el paquete tal como está publicado; los detalles de arquitectura y entrenamiento del modelo subyacente no se especifican en la información disponible y se indican como tales. La licencia es Apache-2.0, igual que la del modelo upstream y que la del propio runtime Ollaya.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4); empaquetado como modelo de decisión sobre llama.cpp |
| Parametros totales | 12B (según el tag `cygnet:12b` y el nombre del GGUF) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (único fichero referenciado: `gemma-4-12B-it-Q8_0.gguf`); no se listan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos upstream, no incluidos en este repositorio); ficheros derivados JSON (`decision.json`, `calibration.json`) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos ni documentación de entrenamiento propio. La arquitectura efectiva es la del modelo base Gemma 4 de 12B en su variante instruct, ejecutada mediante llama.cpp en la build fijada b11146. La capa de adaptación consiste en un prompt de decisión, un conjunto de etiquetas de opción que Ollaya lee de los logits y unos ajustes de llama.cpp definidos en `decision.json`, junto con temperaturas de calibración en `calibration.json`. No se documentan tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO para este paquete.

La innovación técnica destacable es el mecanismo de paridad y reproducibilidad: la descarga se fija a un commit concreto (`e3e6817`), se verifica el sha256 y el runner de Ollaya replica el comportamiento de llama-server estándar. Según la model card, sobre 502 preguntas con CUDA en una RTX 4090 todas las decisiones coinciden, con logits de opción dentro de 7.7e-6 y probabilidades dentro de 4.1e-7; además, los mensajes de usuario son idénticos al shim propio de Cygnet en 1.364 prompts de prueba. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto y decisión entre opciones tipadas: recibe una pregunta y un conjunto de etiquetas y devuelve una opción con probabilidad calibrada.
- Salida calibrada mediante temperaturas ajustadas por etiqueta (`calibration.json`).
- Ejecución local determinista sobre llama.cpp, con paridad verificada frente a llama-server.
- Integración mediante API compatible con TypeSafe, según la model card.
- Instalación y ejecución con el comando `ollaya run cygnet` y descarga con `ollaya pull`.
- Capacidades generativas, de razonamiento, código, matemáticas, visión, tool calling o agentes: no documentadas para este paquete; el pipeline declarado es `text-classification`.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no documentados.

## Casos de uso

- Enrutamiento de consultas en soporte técnico: clasificar cada ticket entrante en categorías predefinidas (facturación, incidencia técnica, cancelación) usando las etiquetas de opción del `decision.json` y las probabilidades calibradas para priorizar la cola.
- Moderación de contenido con umbrales: asignar cada mensaje a etiquetas como permitido, revisar o bloquear, aprovechando la calibración de temperaturas para fijar umbrales de confianza reproducibles.
- Triaje de solicitudes en pipelines internos: decidir si una petición requiere intervención humana o puede automatizarse, con decisiones deterministas que facilitan la auditoría.
- Clasificación de documentos en procesos de back office: etiquetar contratos, facturas o correos según su tipo antes de derivarlos a un sistema de gestión documental.
- Evaluación de respuestas en control de calidad: comparar la salida de un LLM generativo con opciones de calidad (correcta, parcial, incorrecta) para construir métricas automáticas.
- Sistemas de decisión embebidos en aplicaciones TypeSafe: exponer la clasificación detrás de una API tipada en servicios JVM, con el modelo ejecutándose en local y sin dependencia de proveedores externos.
- Reproducción de experimentos: usar el pin de commit y la verificación sha256 para garantizar que las decisiones de un estudio se replican exactamente en otra máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de paridad del runner frente a llama-server sobre 502 preguntas (decisiones idénticas, logits dentro de 7.7e-6 y probabilidades dentro de 4.1e-7) y coincidencia de mensajes de usuario en 1.364 prompts, que no constituyen benchmarks de calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 12B parámetros en Q8_0 el peso de los pesos ronda los 12-13 GB, a lo que hay que sumar la memoria del contexto y del runtime de llama.cpp.
- GPU recomendadas: la model card cita CUDA sobre RTX 4090 como plataforma de verificación de paridad; no se documentan otras GPU.
- ¿Cabe en GPU de consumo? Con Q8_0 y 12B, previsiblemente sí en tarjetas con 16 GB o más de VRAM (por ejemplo, RTX 4080/4090 o equivalentes), aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: llama.cpp mediante el runner de Ollaya (build fijada b11146); también debería poder ejecutarse con llama-server estándar sobre el mismo GGUF, dado que la paridad está verificada, aunque no se documenta como opción oficial.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cygnet (ollaya-dev) | 12B (base Gemma 4) | no disponible | Clasificación de decisión sobre GGUF | Apache-2.0 | Hugging Face, vía Ollaya |
| gemma-4-12B-it-GGUF (ggml-org) | 12B | no disponible | Generación de texto instruct en GGUF | Apache-2.0 (según upstream) | Hugging Face |
| Modelos de clasificación dedicados (p. ej., DeBERTa o similares) | no disponible | no disponible | Clasificación de texto | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: requiere descargar el GGUF desde el repositorio de terceros, con la dependencia y el pin de commit que ello implica.
- El paquete está diseñado para el runtime Ollaya; fuera de él, su uso requiere replicar manualmente el prompt, las etiquetas y la calibración.
- Solo se documenta la cuantización Q8_0; no hay variantes ligeras para entornos con poca memoria.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al tratarse de un modelo de decisión, los errores se manifiestan como clasificaciones incorrectas con probabilidad asociada.
- La calibración de temperaturas es específica del prompt y las etiquetas incluidas; cambiar las opciones o el formato invalida la calibración.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo upstream y de Gemma 4 antes de desplegar en producción.
- El número de descargas es cero y el de likes es cuatro, lo que sugiere un proyecto muy reciente y con poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ollaya-dev/cygnet
- Modelo base en Hugging Face: https://huggingface.co/ggml-org/gemma-4-12B-it-GGUF
- Commit fijado del modelo base: https://huggingface.co/ggml-org/gemma-4-12B-it-GGUF/tree/e3e681731089efaa3f0917336944ac64752db8ba
- Repositorio de Ollaya en GitHub: https://github.com/ollaya-dev/ollaya
