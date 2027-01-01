# SLM-Quant/Supra2-100M-Base-GGUF

## Resumen

Supra2-100M-Base-GGUF es una redistribución cuantizada en formato GGUF del modelo base SupraLabs/Supra2-100M-Base, publicada por el usuario SLM-Quant. El modelo original tiene 100.684.032 parámetros y es un modelo de lenguaje de tipo base, pensado para generación de texto y como punto de partida para ajuste fino. La versión cuantizada está orientada a su uso con llama.cpp y runtimes compatibles, lo que permite ejecutarlo en CPU sin necesidad de GPU.

La relevancia de esta publicación es práctica: ofrece tres niveles de cuantización (Q4_K_M, Q5_K_M y Q8_0) con tamaños que van de 64,0 MB a 103,2 MB, lo que reduce el peso del modelo en disco y facilita su despliegue en entornos con recursos limitados. El repositorio ocupa 0,3 GB en total y está etiquetado como compatible con endpoints y como modelo conversacional, aunque el modelo base es de tipo base y no un modelo instruido.

La información disponible sobre arquitectura, datos de entrenamiento, idiomas y contexto es muy escasa: la model card del cuantizador solo documenta los ficheros, el método de conversión y cifras de rendimiento medidas en CPU. Todo lo relativo al modelo original se remite a SupraLabs/Supra2-100M-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 100.684.032 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se han publicado en la información disponible detalles sobre la arquitectura del modelo base SupraLabs/Supra2-100M-Base, ni sobre el número de tokens de entrenamiento, la composición del dataset o si se aplicó RLHF o DPO. El modelo cuenta con 100.684.032 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de lenguaje pequeños (SLM).

La única información técnica concreta procede del proceso de cuantización: el cuantizador indica que la conversión se realizó con el pre-tokenizador `smollm` de llama.cpp y que los IDs de token coincidieron con Hugging Face en las entradas de prueba, sin que ello constituya una garantía para cualquier entrada posible. Además, algunos tensores pueden usar un tipo distinto al que indica el nombre del fichero, detalle documentado en `quant_manifest.json`.

## Capacidades

- Generación de texto autocompletivo a partir de un prompt, en línea con su condición de modelo base.
- Uso con llama.cpp y runtimes compatibles con GGUF (llama-cpp-python, llama-completion).
- Etiqueta `conversational` en el Hub, aunque el modelo base no está documentado como instruido; no se garantiza calidad en formato de diálogo.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponibles.
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponibles.

## Casos de uso

- Generación de texto en CPU sin GPU: el fichero Q4_K_M (64,0 MB) permite ejecutar el modelo en portátiles o servidores sin acelerador mediante llama.cpp, con 67,3 tokens/s de generación y 327,2 tokens/s de prompt en el hardware de referencia.
- Prototipado rápido de pipelines de NLP: al pesar entre 64 MB y 103 MB, el modelo se integra en contenedores pequeños y en entornos de CI sin necesidad de descargar pesos de varios gigabytes.
- Completado de texto en herramientas de línea de comandos: el ejemplo oficial con `llama-completion` permite usarlo como autocompletador de prompts en scripts.
- Aplicaciones embebidas o de borde con presupuesto de memoria reducido: la cuantización Q4_K_M y Q5_K_M encaja en dispositivos con menos de 100 MB libres para pesos.
- Base para ajuste fino o experimentación académica: al ser un modelo base de 100M con licencia Apache 2.0, sirve como punto de partida para investigación en modelos pequeños sin restricciones de uso comercial.
- Evaluación comparativa de cuantizaciones: los tres ficheros (Q4_K_M, Q5_K_M, Q8_0) permiten medir el compromiso entre tamaño, velocidad y calidad percibida en un mismo modelo.
- Despliegue en endpoints compatibles: la etiqueta `endpoints_compatible` facilita servirlo detrás de una API HTTP en entornos gestionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica cifras de velocidad medidas con `llama-bench` en CPU (Intel Xeon a 2,20 GHz, 2 hilos):

| Fichero | Cuantizacion | Tamano | Generacion (tokens/s) | Prompt (tokens/s) |
|---|---|---|---|---|
| Supra2-100M-Base-Q4_K_M.gguf | Q4_K_M | 64,0 MB | 67,3 | 327,2 |
| Supra2-100M-Base-Q5_K_M.gguf | Q5_K_M | 71,7 MB | 78,1 | 302,9 |
| Supra2-100M-Base-Q8_0.gguf | Q8_0 | 103,2 MB | 31,4 | 177,0 |

El autor advierte que estas cifras no miden la calidad de la salida y que variarán en otro hardware.

## Requisitos de hardware

- VRAM estimada: no se requiere GPU; el modelo está pensado para ejecución en CPU con llama.cpp. Los pesos ocupan entre 64,0 MB y 103,2 MB según la cuantización, más la memoria de trabajo del contexto.
- GPU recomendadas: no disponibles; al tratarse de un modelo de 100M, cualquier GPU con unos pocos cientos de MB de VRAM podría alojarlo, pero no hay datos publicados.
- Cabe en cualquier GPU de consumo y en CPU; el cuantizador publica cifras medidas en CPU de 2 hilos.
- Opciones de despliegue: llama.cpp (`llama-completion`), llama-cpp-python y cualquier runtime compatible con GGUF (Ollama, LM Studio, TGI en la medida en que soporte GGUF). El autor no documenta otras opciones.
- Latencia y throughput: 67,3 tokens/s de generación y 327,2 tokens/s de prompt con Q4_K_M en Xeon de 2,20 GHz a 2 hilos; 78,1 y 302,9 con Q5_K_M; 31,4 y 177,0 con Q8_0.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Supra2-100M-Base-GGUF (Q4_K_M) | 100.684.032 | no disponible | apache-2.0 | GGUF |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de datos sobre sesgos: no se documenta análisis de sesgo del modelo base.
- Riesgo de alucinación: es un modelo base de 100M parámetros; no se ha evaluado su fidelidad factual.
- Idiomas y contexto: no se especifican idiomas soportados ni longitud de ventana, lo que impide garantizar el comportamiento en castellano o en contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero el cuantizador remite al crédito de SupraLabs por el modelo original.
- El pre-tokenizador `smollm` se aplicó en la conversión y los IDs de token solo se comprobaron en las entradas de prueba; pueden existir discrepancias en otras entradas.
- Algunos tensores pueden tener un tipo distinto al indicado por el nombre del fichero; hay que consultar `quant_manifest.json`.
- Las velocidades publicadas corresponden a un hardware concreto (Xeon a 2,20 GHz, 2 hilos) y no deben extrapolarse.
- El modelo está etiquetado como `conversational`, pero no hay evidencia de ajuste por instrucciones que respalde un uso de chat en producción.
- Sin documentación de benchmarks de calidad, no se recomienda su uso en tareas sensibles sin evaluación previa.

## Enlaces

- Hugging Face del cuantizador: https://huggingface.co/SLM-Quant/Supra2-100M-Base-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra2-100M-Base
- Imagen de tamaño y velocidad: https://huggingface.co/SLM-Quant/Supra2-100M-Base-GGUF/resolve/main/size_vs_speed.png
