# SENTYMENTINEL/wpc-gemma-12b-it

## Resumen

wpc-gemma-12b-it es una compilación cuantizada del modelo google/gemma-4-12B-it de Google, publicada por el usuario SENTYMENTINEL bajo el paraguas del ecosistema AIONS. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales a un formato propietario denominado WPC v2 (Weight Pattern Compression), diseñado para ejecutar inferencia en CPU pura sin GPU. El objetivo declarado es hacer viable un checkpoint de 12B parámetros (24 GB en bf16) en hardware doméstico muy limitado, concretamente un portátil con Intel Core i5-7200U de dos núcleos y 15 GB de RAM.

La compresión aplica cuantización afín por bloques: cada bloque de 128 pesos en f32 se representa con un zero_point fp16, una escala fp16 y 128 códigos de 6 bits, lo que resulta en 132 bytes por cada 128 pesos, es decir, 8,25 bits por peso. El artefacto resultante, model_v2.wpc, ocupa 12,32 GB (12.323.773.440 bytes). El proceso de compresión se declara en unos 2 minutos, sin entrenamiento de codebook ni k-means.

La relevancia de esta ficha es limitada pero concreta: demuestra una vía de despliegue en CPU para modelos de escala 12B con pérdida de precisión medida y acotada (RMSE del 2,47 % al 3,08 % en proyecciones de atención y 2,54 % en embeddings). El repositorio tiene cero descargas y cero likes en el momento de la consulta, y depende de una librería no estándar (wpc-engine, escrita en Rust) para su ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-4-12B-it); empaquetado en formato WPC v2 |
| Parametros totales | 11,95B (parámetros de texto), 329 tensores de texto |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | WPC v2: cuantización afín por bloques de 128 pesos, zero_point fp16 + escala fp16 + 128 códigos de 6 bits = 8,25 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (según metadatos del repositorio); la model card cita además la licencia Gemma 4 de Google para el modelo upstream |
| Formato de pesos | model_v2.wpc (12,32 GB) + model_v2.meta + directorio runtime/ con config.json, generation_config.json, tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-12B-it, un transformer decoder-only de 11,95B parámetros de texto distribuidos en 329 tensores. Esta ficha no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO) del modelo original; esos datos corresponden a la model card de Google, no incluida en la información disponible.

La contribución técnica del repositorio es el esquema de compresión WPC v2. Cada bloque de 128 pesos originales en f32 se sustituye por una tupla de zero_point fp16, escala fp16 y 128 códigos de 6 bits, logrando 132 bytes por bloque y una tasa de 8,25 bits por peso. No se emplea entrenamiento de vector quantization ni k-means, por lo que la compresión completa se ejecuta en aproximadamente 2 minutos. La precisión se validó con el binario verify_v2_rmse.rs frente a los pesos bf16 originales, obteniendo RMSE de 2,47 %–3,08 % en q_proj, k_proj, v_proj y o_proj, y 2,54 % en embed_tokens. La inferencia se realiza mediante wpc-engine, una implementación en Rust orientada a CPU.

## Capacidades

- Generación de texto en inglés y otros idiomas, heredada de Gemma 4 12B IT (los idiomas concretos no se detallan en la información disponible).
- Razonamiento y conversación multi-turno propios de un modelo instruct (sufijo -it).
- Inferencia en CPU sin GPU, con un pico de memoria compatible con 15 GB de RAM según la model card.
- Ejecución local con el runtime wpc-engine, escrito en Rust.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Despliegue en portátiles sin GPU: el caso documentado por el autor es un Intel Core i5-7200U de dos núcleos con 15 GB de RAM, donde el checkpoint bf16 de 24 GB no cabría en memoria. Sirve para pruebas de concepto y demos locales de un modelo de 12B.
- Entornos con restricciones de hardware: estaciones de trabajo sin acelerador, servidores de gama baja o máquinas virtuales sin passthrough de GPU pueden ejecutar el modelo a costa de latencia.
- Evaluación de técnicas de cuantización: el repositorio incluye el binario de verificación de RMSE, útil para reproducir y comparar la pérdida de precisión de WPC v2 frente a bf16 en proyecciones de atención y embeddings.
- Procesamiento por lotes de baja prioridad: tareas de generación de texto no interactivas donde el throughput no es crítico y se prefiere evitar el coste de una GPU.
- Investigación sobre formatos de compresión: el esquema de 8,25 bits/peso con bloques de 128 pesos y códigos de 6 bits es un punto de partida para estudiar compromisos entre tasa de compresión y RMSE sin entrenamiento de codebook.
- Desarrollo de tooling en Rust: al depender de wpc-engine, el repositorio sirve como caso de prueba para integraciones de inferencia en el ecosistema Rust.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento es la verificación de error de cuantización:

| Metrica | Valor |
|---|---|
| RMSE en q_proj, k_proj, v_proj, o_proj (frente a bf16) | 2,47 % – 3,08 % |
| RMSE en embed_tokens | 2,54 % |
| Tamano del artefacto comprimido | 12,32 GB (12.323.773.440 bytes) |
| Tiempo de compresion | ~2 minutos |
| Bits por peso | 8,25 |

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU según la model card.
- RAM: el autor valida el funcionamiento con 15 GB de RAM en un i5-7200U de dos núcleos; el artefacto ocupa 12,32 GB, por lo que se necesita margen adicional para el runtime y el contexto.
- GPU recomendadas: ninguna; el diseño excluye GPU ("zero GPU").
- Cabe en hardware de consumo: sí, en portátiles y equipos de sobremesa con al menos 15 GB de RAM, sin GPU dedicada.
- Opciones de despliegue: wpc-engine (Rust). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario .wpc.
- Latencia y throughput: no disponibles. Con un i5-7200U de dos núcleos y 12B parámetros a 8,25 bits/peso, es razonable esperar velocidades de generación muy bajas, pero no hay cifras publicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wpc-gemma-12b-it (este) | 11,95B | No disponible | WPC v2, CPU con wpc-engine | Apache-2.0 (metadatos); licencia Gemma 4 citada para el upstream | Hugging Face, 0 descargas |
| google/gemma-4-12B-it | 12B | No disponible en esta ficha | safetensors bf16 (~24 GB), GPU recomendada | Licencia Gemma 4 | Hugging Face (modelo oficial) |
| Alternativas cuantizadas estándar de Gemma 12B (GGUF/AWQ/GPTQ) | 12B | Depende de la variante | GGUF, llama.cpp, vLLM | Según el publicador | Amplia disponibilidad en la comunidad |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- La licencia es ambigua: los metadatos indican Apache-2.0, pero la model card remite a la licencia Gemma 4 de Google para el modelo upstream. Antes de un uso comercial conviene verificar qué términos aplican realmente.
- El formato .wpc es propietario y solo lo ejecuta wpc-engine; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- El modelo no ha sido reentrenado ni ajustado: hereda todos los sesgos y riesgos de alucinación de Gemma 4 12B IT.
- La cuantización introduce un error medido de hasta 3,08 % RMSE en proyecciones de atención; el impacto en calidad generativa no se ha evaluado con benchmarks.
- El repositorio tiene cero descargas y cero likes, y fue creado en agosto de 2026 con actualización en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan idiomas soportados, longitud de contexto ni capacidades de tool calling o agentes.
- El rendimiento en CPU de dos núcleos será muy limitado; no se publican cifras de latencia ni throughput.
- La model card incluye enlaces promocionales a otros modelos del mismo autor (MiMi 35B-A3B, Bielik 11B NeuralSocket) que no forman parte de esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SENTYMENTINEL/wpc-gemma-12b-it
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Descarga de AIONS Companion: https://aions.lore-arc.org/#download
- GitHub del harness Terminator: https://github.com/Marcin-Szul/aions-terminator-office
- Benchmarks AIONS Cortex: https://github.com/Marcin-Szul/aions-cortex-benchmarks
- MiMi 35B-A3B 256k GGUF: https://huggingface.co/SENTYMENTINEL/AIONS-MiMi-35B-A3B-256k-GGUF
- Bielik 11B v3.2 NeuralSocket GGUF: https://huggingface.co/SENTYMENTINEL/AIONS-Bielik-11B-v3.2-NeuralSocket-GGUF
