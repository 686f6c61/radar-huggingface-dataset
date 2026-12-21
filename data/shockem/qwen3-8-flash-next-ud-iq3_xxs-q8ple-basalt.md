# Shockem/Qwen3.8-Flash-Next-UD-IQ3_XXS-Q8PLE-Basalt

## Resumen

Qwen3.8-Flash-Next-UD-IQ3_XXS-Q8PLE-Basalt es un empaquetado en formato Basalt (versión 2) del modelo Qwen3.8-Flash-Next, una arquitectura de mezcla de expertos (MoE) de la familia Qwen. El paquete lo publica el usuario Shockem a partir de los pesos GGUF cuantizados en UD-IQ3_XXS de Unsloth y de la línea oficial de packs Basalt de jesdga. No es un modelo nuevo ni un fine-tuning: es una conversión de formato y cuantización del modelo original, con los expertos enrutados y los tensores densos copiados byte a byte desde los shards 1-3 de Unsloth.

La relevancia de este paquete radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo mediante cuantización agresiva (IQ2_S, IQ3_XXS, IQ4_XS, IQ4_NL, Q2_0) combinada con decodificación especulativa (MTP drafter) y una tabla n-gram por capa almacenada en Q8_0. El autor reporta velocidades de decodificación de 105-118 tok/s en prosa y 159-202 tok/s en código sobre 3x RTX 5060 Ti 16 GB con 62 GiB de RAM, lo que lo hace interesante para despliegues locales de inferencia con contexto largo (hasta ~168k tokens en las pruebas reportadas).

El paquete ocupa 113,2 GB en el repositorio de Hugging Face, con un tamaño de archivo de 105,4 GiB (46,8 GiB corresponden a expertos y 54,9 GiB a la sección `gguf`, mayoritariamente la tabla n-gram). Requiere Basalt 0.2.0 o superior y se distribuye bajo la licencia comunitaria de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con hiperconexiones y MTP drafter; formato Basalt v2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se reportan prefill de hasta ~168k tokens en pruebas) |
| Tipos de cuantizacion | IQ2_S, IQ3_XXS, IQ4_XS (gate/up); IQ4_NL y Q2_0 (down); Q8_0 (tabla n-gram por capa); Q8_0 convertido a BF16 (proyecciones de hiperconexion) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | Basalt (.basalt, version 2); derivado de GGUF |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3.8-Flash-Next, emplea una arquitectura de mezcla de expertos (MoE) con proyecciones de hiperconexión y un MTP drafter (multi-token prediction) para decodificación especulativa. El paquete Basalt incluye además una tabla n-gram por capa (`per_layer_token_embd.weight`) almacenada en Q8_0, que el motor Basalt utiliza para acelerar la generación. Los expertos enrutados y los tensores densos provienen de los shards 1-3 del GGUF UD-IQ3_XXS de Unsloth, copiados byte a byte; el MTP drafter y el proyector de visión se copian de la línea oficial de packs Basalt mediante `--sections-from`.

La conversión se realizó con `convert.py --compat-bf16` sobre Basalt 0.2.1 (commit `1b3f6964`), sustituyendo el shard 4 de Unsloth (que almacena la tabla n-gram como IQ4_NL) por un GGUF con la tabla en Q8_0 copiada sin cambios de un pack Basalt Q8_0 existente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. El autor indica explícitamente que este es el modelo stock y que no está abliterado.

## Capacidades

- Generación de texto en prosa y código, con velocidades de decodificación diferenciadas (105-118 tok/s en prosa, 159-202 tok/s en código según las mediciones del autor).
- Razonamiento de múltiples pasos y soporte de agentes: el autor reporta que un harness de agentes de 15 pruebas pasó 15/15 en tres ejecuciones consecutivas (como comprobación de no regresión, no como benchmark de precisión).
- Procesamiento de contexto largo: se reportan prefills de ~3,5k, ~27k y ~168k tokens con velocidades de 1.742, 2.410 y 2.255 tok/s respectivamente.
- Capacidades de visión: el paquete incluye un proyector de visión copiado de la línea oficial de Basalt.
- Decodificación especulativa mediante MTP drafter, con parámetro `--spec 8` y `relaxed-drafting 0.2`.
- Modo de razonamiento ("thinking") desactivable; las mediciones reportadas se hicieron con thinking off.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de contexto largo: el paquete permite ejecutar un MoE grande con ventanas de hasta ~168k tokens en hardware de consumo (3x RTX 5060 Ti 16 GB + 62 GiB RAM), adecuado para análisis de documentos extensos, resúmenes de repositorios o conversaciones multi-turno con historial largo.
- Generación de código en local: con 159-202 tok/s en decodificación de código y soporte de decodificación especulativa, es viable para autocompletado, generación de funciones y revisión de código en entornos sin acceso a la nube.
- Agentes autónomos locales: el harness de agentes reportado (15/15 en tres ejecuciones) sugiere que el modelo puede encadenar pasos de razonamiento y llamadas a herramientas en flujos agénticos, aunque el autor advierte que no es un benchmark de precisión.
- Procesamiento de documentos con visión: el proyector de visión incluido permite tareas de comprensión de imágenes y documentos escaneados, aunque no se detallan métricas específicas.
- Despliegue en estaciones de trabajo con múltiples GPU consumer: la combinación de cuantización agresiva y presupuesto de 44 GiB de RAM con todos los expertos residentes (sin spill a SSD) lo hace apto para entornos de desarrollo con 3 GPU de 16 GB.
- Investigación y evaluación de cuantizaciones: el paquete sirve como referencia para comparar el impacto de IQ2_S/IQ3_XXS/IQ4_XS frente a cuantizaciones más altas, dado que el autor remite a la comparativa publicada por Unsloth.
- Prototipado de pipelines de decodificación especulativa: la inclusión del MTP drafter de la línea oficial permite reproducir velocidades de decodificación equivalentes al pack oficial, útil para validar configuraciones de `--spec` y `relaxed-drafting`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor remite a la comparativa publicada por Unsloth para métricas de calidad de la cuantización subyacente. Los únicos datos medidos son de rendimiento de inferencia:

| Carga de trabajo | tok/s |
|---|---:|
| Prefill ~3,5k tokens | 1.742 |
| Prefill ~27k tokens | 2.410 |
| Prefill ~168k tokens | 2.255 |
| Decodificación en prosa | 105-118 |
| Decodificación en código | 159-202 |

Mediciones realizadas en 3x RTX 5060 Ti 16 GB, 62 GiB RAM, Basalt 0.2.1, `--spec 8`, `relaxed-drafting 0.2`, presupuesto de 44 GiB RAM (todos los expertos residentes, sin spill a SSD), thinking off, prompts nuevos.

## Requisitos de hardware

- VRAM estimada: el archivo ocupa 105,4 GiB; el autor lo ejecuta en 3x RTX 5060 Ti 16 GB (48 GB de VRAM total) con 62 GiB de RAM del sistema y un presupuesto de 44 GiB de RAM para expertos residentes.
- GPU recomendadas: 3x RTX 5060 Ti 16 GB es la configuración medida; no se reportan mediciones en A100, H100 u otras GPU de datacenter.
- Cabe en GPU consumer: sí, en configuración multi-GPU (3x 16 GB). No se reporta si cabe en una única GPU consumer.
- Opciones de despliegue: motor Basalt 0.2.0 o superior (formato `.basalt` v2). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: prefill de 1.742-2.410 tok/s según longitud; decodificación de 105-118 tok/s en prosa y 159-202 tok/s en código.
- Almacenamiento: el repositorio ocupa 113,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-UD-IQ3_XXS-Q8PLE-Basalt | no disponible | no disponible (~168k en pruebas) | 105-202 tok/s decodificación (3x RTX 5060 Ti) | qwen-community-license-1.0 | Hugging Face, formato Basalt |
| unsloth/Qwen3.8-Flash-Next-GGUF (UD-IQ3_XXS) | no disponible | no disponible | no disponible | qwen-community-license-1.0 | Hugging Face, formato GGUF |
| jesdga/Qwen3.8-Flash-Next-Basalt (pack oficial) | no disponible | no disponible | equivalente en decodificación según el autor | qwen-community-license-1.0 | Hugging Face, formato Basalt |

No se dispone de datos de parámetros, contexto ni benchmarks de precisión para establecer una comparativa cuantitativa con alternativas de otros fabricantes. La diferencia principal frente al GGUF de Unsloth es el formato (Basalt v2 con tabla n-gram en Q8_0 y MTP drafter de la línea oficial) y frente al pack oficial de Basalt, el origen de los expertos (UD-IQ3_XXS de Unsloth en lugar de los pesos del pack oficial).

## Limitaciones y advertencias

- El autor indica explícitamente que este es el modelo stock y que no está abliterado; no se ha aplicado ningún ajuste de alineación adicional.
- No se han publicado benchmarks de precisión para esta cuantización concreta; el autor remite a la comparativa de Unsloth, por lo que el impacto de IQ2_S/IQ3_XXS/IQ4_XS en calidad no está cuantificado aquí.
- El harness de agentes de 15 pruebas (15/15 en tres ejecuciones) es una comprobación de no regresión, no un benchmark de precisión; no debe interpretarse como validación de calidad.
- La cuantización agresiva (IQ2_S, Q2_0) puede degradar el rendimiento en tareas de razonamiento y matemáticas; no hay datos que lo confirmen o descarten en esta ficha.
- El formato Basalt v2 requiere Basalt 0.2.0 o superior; no es compatible con motores GGUF estándar como llama.cpp, Ollama o vLLM sin conversión.
- Un pack convertido por el usuario no es el archivo oficial; el autor advierte que el drafter proviene de la línea oficial, razón por la cual la velocidad de decodificación coincide con la del pack oficial.
- La licencia qwen-community-license-1.0 (etiquetada como "other") puede imponer restricciones para uso comercial; debe revisarse el archivo `LICENSE` antes de desplegar en producción.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni riesgo de alucinación específico de esta cuantización.
- El tamaño del repositorio (113,2 GB) y del archivo (105,4 GiB) exige almacenamiento considerable y una configuración multi-GPU o con suficiente RAM del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/Shockem/Qwen3.8-Flash-Next-UD-IQ3_XXS-Q8PLE-Basalt
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Línea oficial Basalt: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Ko-fi del autor: https://ko-fi.com/V7W82CRCIY
