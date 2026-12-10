# zyMaViewer/Llama-2-7b-chat-EXL2-3bpw

## Resumen

Llama-2-7b-chat-EXL2-3bpw es un checkpoint cuantizado en formato EXL2 a 3 bits por peso del modelo meta-llama/Llama-2-7b-chat-hf, publicado por el usuario zyMaViewer. No es un modelo entrenado desde cero, sino una compresión orientada a MSE del Llama 2 7B chat original, concebida como draft (modelo borrador) para experimentos de decodificación especulativa dentro del proyecto OPQSpec, asociado a un artículo aceptado en AAAI 2027.

El interés del checkpoint es doble: por un lado sirve como control EXL2 de referencia frente al que se compara la propuesta OPQSpec+PQD del mismo autor; por otro, demuestra que un draft de 7B cuantizado a 3 bpw puede acelerar la inferencia de un target mucho mayor (Llama-2-70B-chat en FP16) manteniendo una tasa de aceptación razonable. El repositorio incluye pesos empaquetados, configuración, tokenizer y los ficheros de evaluación y calibración.

La relevancia práctica es acotada pero clara: es un artefacto de investigación reproducible para quienes trabajen en decodificación especulativa, cuantización mixta y despliegue de Llama 2 con ExLlamaV2. No está pensado como modelo de propósito general ni como sustituto directo del Llama 2 7B chat original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), pesos cuantizados en EXL2 |
| Parametros totales | 7B (modelo base Llama-2-7b-chat-hf) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 2; no confirmada en la model card) |
| Tipos de cuantizacion | EXL2 mixed-precision; cuerpo a 3.000 bpw, cabeza de salida con opcion de 6 bits; bpw empaquetado cuerpo+cabeza 3.066 |
| Idiomas soportados | en |
| Licencia | llama2 (Llama 2 Community License + Acceptable Use Policy) |
| Formato de pesos | EXL2 (output.safetensors, cargable con el loader nativo de ExLlamaV2) |
| Tamano del safetensors | 2.603 GiB |
| Tamano del repo | 2.8 GB |
| Libreria | exllamav2 |
| Dataset de calibracion | Salesforce/wikitext |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

El checkpoint no implica entrenamiento nuevo: es una cuantizacion EXL2 del Llama-2-7b-chat-hf, un transformer decoder-only con atención causal estándar y 7.000 millones de parámetros. La cuantización EXL2 emplea precisión mixta por capa y grupo, con escalas de grupo, códigos empaquetados y permutaciones inversas incluidas en el cómputo de bpw; los embeddings y las normas quedan fuera del denominador de la matriz empaquetada. El cuerpo se almacena a 3.000 bpw exactos y la cabeza de salida admite una opción de 6 bits, resultando en 3.066 bpw empaquetados cuerpo+cabeza.

La calibración se realizó sobre Salesforce/wikitext y el criterio de construcción es orientado a MSE, según indica la model card. El detalle exacto de almacenamiento y ajustes de calibración está en quantization_info.json del repositorio. La innovación técnica asociada no reside en el checkpoint en sí, sino en el marco OPQSpec (Outlier-Preserved Quantization for Speculative Decoding) que lo utiliza como draft: la propuesta OPQSpec+PQD preserva valores atípicos en la cuantización para mejorar la tasa de aceptación del draft frente a un EXL2 convencional.

## Capacidades

- Generación de texto conversacional en inglés, heredada del Llama 2 7B chat base.
- Razonamiento básico y respuesta a instrucciones de chat multi-turno.
- Generación de código y matemáticas elementales, con el nivel propio del Llama 2 7B chat (sin mejoras adicionales por la cuantización).
- Uso como modelo draft en pipelines de decodificación especulativa con targets Llama 2 de mayor tamaño (por ejemplo, Llama-2-70B-chat en FP16 o Llama-2-13B).
- Compatibilidad con el runtime ExLlamaV2 y con las configuraciones de OPQSpec.
- Soporte de tool calling / function calling: no documentado en la model card.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación en decodificación especulativa: usar este checkpoint como draft EXL2 de control frente a variantes OPQSpec+PQD, reproduciendo el protocolo de 80 primeros turnos de MT-Bench con ventana de propuesta 19 y 1.024 tokens de salida por pregunta.
- Aceleración de inferencia de Llama-2-70B-chat: desplegar el 7B cuantizado como draft y el 70B en FP16 como target, con el objetivo de reducir latencia en batch size 1 mediante propuestas aceptadas por el verificador.
- Reproducción de resultados académicos: ejecutar el código de OPQSpec con este checkpoint para validar las cifras de MAT (4.784 con PEARL) y throughput (1.000×) publicadas en la model card.
- Evaluación de cuantización mixta: comparar la calidad de un draft a 3 bpw frente a alternativas de mayor precisión en tareas de aceptación y corrección.
- Despliegue ligero de chat en inglés en entornos con VRAM limitada: usar el modelo como generador conversacional de bajo coste cuando no se requiera la calidad del 7B en FP16, siempre que se acepte la degradación propia de 3 bpw.
- Docencia y experimentación con ExLlamaV2: servir como ejemplo mínimo de carga de un checkpoint EXL2 con cabeza de salida a 6 bits y verificar el pipeline completo de descarga, carga y generación.
- Benchmarking de infraestructura multi-GPU: reproducir la configuración de nueve RTX 3090 (un draft y ocho targets) descrita en la model card para medir latencia y throughput agregados.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la evaluación de decodificación especulativa del proyecto OPQSpec, no a benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K no están disponibles en la información proporcionada).

| Draft | Schedule | MAT | Throughput relativo a EXL2+PEARL |
|---|---|---:|---:|
| EXL2 3bpw (este checkpoint) | PEARL | 4.784 | 1.000× |
| OPQSpec+PQD 3bpw | PEARL | 5.105 | 1.033× |
| OPQSpec+PQD 3bpw | Pre-verification, M=4 | 5.154 | 1.219× |

Protocolo: 80 primeros turnos de MT-Bench, batch size 1, decodificación greedy, ventana de propuesta 19, 1.024 tokens de salida fijos por pregunta, una pasada de medición en nueve RTX 3090 (un draft y ocho targets). MAT cuenta propuestas aceptadas del draft y excluye tokens correctivos y de bonus del target. El target es Llama-2-70B-chat en FP16. Los conteos agregados y tiempos completos están en evaluation.json.

## Requisitos de hardware

- VRAM estimada para inferencia del draft: aproximadamente 2,6-3 GB para los pesos EXL2 más overhead del runtime y caché KV; el total depende de la longitud de contexto configurada.
- GPU recomendadas para el draft: RTX 3090, RTX 4090, A100 o H100; la model card reporta mediciones en RTX 3090.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más, siempre que se reserve espacio para caché KV y el runtime de ExLlamaV2.
- Despliegue: ExLlamaV2 con el loader nativo para output.safetensors; el proyecto OPQSpec incluye backend ExLlamaV2 fijado. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Configuración multi-GPU: la evaluación usa un draft y ocho targets (Llama-2-70B-chat FP16) en nueve RTX 3090; el repositorio incluye configuraciones para un target Llama-2-13B que también puede usar este draft de 7B.
- Latencia y throughput: no se publican valores absolutos de latencia o tokens por segundo; solo ratios relativos (1.000× frente a sí mismo como referencia y 1.033× del OPQSpec+PQD bajo PEARL).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Uso previsto | Licencia |
|---|---|---|---|---|---|
| Llama-2-7b-chat-EXL2-3bpw (este) | 7B | no disponible | EXL2 3 bpw | Draft para decodificacion especulativa (OPQSpec) | llama2 |
| Llama-2-7b-chat-OPQSpec-PQD-3bpw | 7B | no disponible | EXL2 3 bpw con preservacion de outliers | Draft mejorado del mismo proyecto | llama2 |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4.096 (base Llama 2) | safetensors FP16 | Chat general en ingles | llama2 |
| Llama-2-13B-chat (target soportado) | 13B | 4.096 (base Llama 2) | safetensors FP16 | Target de mayor capacidad en el mismo pipeline | llama2 |

La comparación relevante es frente al checkpoint OPQSpec+PQD del mismo autor, que mejora el MAT un 6,7% sobre este control bajo la misma planificación PEARL, y frente al Llama 2 7B chat original en FP16, que ofrece mayor calidad pero no está optimizado como draft cuantizado.

## Limitaciones y advertencias

- Es un artefacto de investigación: no está pensado como modelo de producción de propósito general ni como sustituto del Llama 2 7B chat en FP16.
- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está documentado.
- La cuantización a 3 bpw introduce degradación de calidad frente al base en FP16; no se publican métricas de calidad (perplejidad, MMLU) que la cuantifiquen.
- Riesgo de alucinación inherente al Llama 2 7B chat, potencialmente amplificado por la cuantización agresiva.
- Sesgos heredados del modelo base y de sus datos de entrenamiento; no se documentan evaluaciones de sesgo específicas para este checkpoint.
- Licencia Llama 2 Community License con Acceptable Use Policy: existen restricciones para uso comercial y para determinados casos de uso; es necesario revisar LICENSE.txt y USE_POLICY.md antes de desplegar.
- El runtime soportado es ExLlamaV2 con el backend fijado por OPQSpec; no hay garantía de compatibilidad con otras herramientas de inferencia.
- La fecha de creación del repositorio (2026-12-10) y la referencia a AAAI 2027 deben contrastarse con la publicación oficial del artículo antes de citarlo.
- No se documentan resultados de benchmarks de calidad estándar, por lo que la evaluación comparativa con otros modelos se limita a las métricas de decodificación especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zyMaViewer/Llama-2-7b-chat-EXL2-3bpw
- Checkpoint OPQSpec+PQD 3bpw: https://huggingface.co/zyMaViewer/Llama-2-7b-chat-OPQSpec-PQD-3bpw
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Codigo y guia de reproduccion (OPQSpec): https://github.com/whucs21Mzy/OPQSpec
- Articulo (PDF): https://github.com/whucs21Mzy/OPQSpec/blob/main/docs/OPQSpec-arXiv.pdf
- Guia de inicio rapido de OPQSpec: https://github.com/whucs21Mzy/OPQSpec#quick-start
- Dataset de calibracion: https://huggingface.co/datasets/Salesforce/wikitext
