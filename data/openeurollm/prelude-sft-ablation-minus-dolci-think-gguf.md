# openeurollm/prelude-sft-ablation-minus-dolci-think-gguf

## Resumen

OpenEuroLLM Prelude SFT Ablation Minus Dolci Think – GGUF es la conversión a formato GGUF del modelo `openeurollm/prelude-sft-ablation-minus-dolci-think`, un checkpoint de aproximadamente 9.100 millones de parámetros publicado por el proyecto OpenEuroLLM. El repositorio recoge únicamente las versiones cuantizadas para inferencia local con llama.cpp y motores compatibles con GGUF; no incluye los pesos originales en safetensors ni documentación sobre el entrenamiento.

Se trata de un modelo de generación de texto conversacional, etiquetado como `text-generation` y `conversational`, con licencia Apache 2.0. El nombre indica que procede de una ablación de SFT (supervised fine-tuning) en la que se ha eliminado un componente denominado "dolci" y el modo de razonamiento "think", pero la model card no detalla qué implica exactamente esa ablación ni qué capacidades se conservan o se pierden.

Su relevancia práctica es la de ofrecer un modelo de ~9B con licencia permisiva y diez niveles de cuantización (de Q2_K a Q8_0) que cabe en GPUs de consumo, lo que facilita su evaluación y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de ~9B según el recuento de parámetros del Hub; no confirmado en la model card) |
| Parametros totales | 9.093.567.488 (~9,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (K-quants y Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `openeurollm/prelude-sft-ablation-minus-dolci-think`. El recuento de parámetros del Hub (9.093.567.488) sugiere un transformer denso de tamaño ~9B, pero no hay confirmación en la model card. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

El nombre del checkpoint indica que se trata de una ablación de SFT ("SFT Ablation Minus Dolci Think"), es decir, una variante experimental de un modelo "Prelude" afinado con supervisión a la que se le ha retirado algún componente. La model card de este repositorio no explica qué es "dolci" ni cómo afecta la ablación al comportamiento final, por lo que cualquier afirmación sobre capacidades de razonamiento o etiquetas think debe tratarse con cautela. Este repositorio únicamente aporta la conversión a GGUF y las cuantizaciones, sin innovaciones técnicas propias más allá del proceso estándar de cuantización de llama.cpp.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Conversión a GGUF para inferencia local con llama.cpp y motores compatibles.
- Diez niveles de cuantización que permiten ajustar el equilibrio entre calidad y memoria.
- Razonamiento, código, matemáticas, visión, tool calling, uso de agentes y capacidades multilingües: no disponible; la model card no documenta ninguna de estas capacidades.
- Modo de razonamiento ("think"): el nombre del checkpoint sugiere que se ha eliminado, pero no hay confirmación explícita en la documentación.

## Casos de uso

- Evaluación de cuantizaciones: comparar la calidad de Q2_K frente a Q8_0 en una misma tarea para decidir el nivel de compresión adecuado antes de desplegar en producción.
- Inferencia local en portátil o estación de trabajo: usar Q4_K_M (5,65 GB) o Q5_K_M (6,53 GB) con llama.cpp en una GPU de consumo para generar texto sin depender de la nube.
- Prototipado de asistentes conversacionales: el tag `conversational` y la licencia Apache 2.0 permiten integrar el modelo en prototipos de chat y validar flujos multi-turno antes de elegir un modelo definitivo.
- Investigación sobre ablaciones de SFT: al ser una variante "minus dolci think", sirve para estudiar el efecto de retirar componentes de entrenamiento comparándola con el checkpoint original `prelude-sft-ablation-minus-dolci-think`.
- Despliegue en entornos con restricciones de memoria: las versiones Q2_K (3,80 GB) y Q3_K_S (4,33 GB) permiten ejecutar el modelo en GPUs con 4-6 GB de VRAM o incluso en CPU.
- Generación de texto por lotes en servidores sin GPU: con llama.cpp en CPU y cuantizaciones Q4/Q5 se pueden procesar volúmenes moderados de texto con un coste de infraestructura bajo.
- Base para fine-tuning posterior: la licencia Apache 2.0 facilita adaptar el modelo a dominios concretos, aunque la falta de documentación sobre el entrenamiento original limita la previsibilidad del resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según el tamaño del archivo GGUF, con margen para el contexto y la caché KV):
  - Q2_K: ~3,80 GB de pesos; ~5-6 GB de VRAM en total.
  - Q3_K_S / Q3_K_M / Q3_K_L: ~4,33-5,00 GB de pesos; ~6-7 GB de VRAM.
  - Q4_K_S / Q4_K_M: ~5,43-5,65 GB de pesos; ~7-8 GB de VRAM.
  - Q5_K_S / Q5_K_M: ~6,40-6,53 GB de pesos; ~8-9 GB de VRAM.
  - Q6_K: ~7,47 GB de pesos; ~9-10 GB de VRAM.
  - Q8_0: ~9,67 GB de pesos; ~11-12 GB de VRAM.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamaño, Q4_K_M encaja en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; Q8_0 requiere al menos 12 GB y se mueve con holgura en RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 6 GB hasta Q8_0 en GPUs de 12 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier motor compatible con GGUF; el repositorio incluye el tag `endpoints_compatible`. No se documenta soporte específico para vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. La model card no incluye benchmarks ni referencias a modelos comparables.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| openeurollm/prelude-sft-ablation-minus-dolci-think-gguf | ~9,1B | no disponible | Apache 2.0 | GGUF | no disponible |
| openeurollm/prelude-sft-ablation-minus-dolci-think | ~9,1B (mismo modelo base) | no disponible | Apache 2.0 | safetensors (presumible) | no disponible |
| Alternativas de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, idiomas soportados ni composición del dataset de entrenamiento; no se puede evaluar el riesgo de sesgo sin pruebas propias.
- Riesgo de alucinación: no cuantificado; al ser un modelo de ~9B sin benchmarks publicados, conviene validar sus salidas en tareas críticas.
- El nombre indica una ablación ("minus dolci think") cuyo efecto sobre el razonamiento no está documentado; no asumir capacidades de razonamiento extendido.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas que requieran ventanas largas sin medirla empíricamente.
- Las cuantizaciones Q2_K y Q3_K degradan la calidad de forma notable en modelos de este tamaño; para producción se recomienda Q4_K_M o superior.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de licencia y verificar las obligaciones de atribución.
- El repositorio ocupa 77,2 GB porque incluye las diez cuantizaciones; descargar solo el archivo necesario.
- No hay información sobre el modelo base más allá de su identificador; para entender la ablación habría que consultar la model card del checkpoint original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-think-gguf
- Modelo base: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-think
- llama.cpp (motor de inferencia): https://github.com/ggml-org/llama.cpp
- Resultado de búsqueda web sin relación con el modelo: https://streamlinedlivingoh.com/selling-clutter/
