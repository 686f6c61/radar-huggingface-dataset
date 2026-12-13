# zyMaViewer/Llama-2-7b-chat-EXL2-3bpw

## Resumen

Llama-2-7b-chat-EXL2-3bpw es una cuantización de precisión mixta en formato EXL2 del modelo meta-llama/Llama-2-7b-chat-hf, publicada por el usuario zyMaViewer. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint derivado cuyo propósito principal es servir como modelo borrador (draft) en experimentos de decodificación especulativa dentro del marco de investigación OPQSpec, presentado en el artículo "Outlier-Preserved Quantization for Speculative Decoding" (AAAI 2027). El checkpoint se describe explícitamente en la model card como el control EXL2 orientado a MSE frente al que se compara la propuesta OPQSpec+PQD.

El modelo conserva la arquitectura original de Llama 2 (transformer decoder-only de 7 mil millones de parámetros, contexto de 4.096 tokens) pero comprime los pesos del cuerpo a 3.0 bits por peso (3.066 bpw incluyendo cabeza de salida empaquetada), con un tamaño de safetensors de 2,603 GiB. Esta reducción drástica del peso lo hace atractivo como borrador ligero que propone tokens que un modelo objetivo mayor (Llama-2-70B-chat en FP16 en la evaluación publicada) verifica después.

Su relevancia es fundamentalmente investigadora: proporciona un punto de referencia reproducible y cuantificado para medir el impacto de técnicas de cuantización con preservación de outliers en la tasa de aceptación de la decodificación especulativa. No está pensado como modelo de propósito general para producción, sino como artefacto de evaluación con un protocolo experimental definido (80 primeras turnos de MT-Bench, batch 1, decodificación greedy, ventana de propuesta 19).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), cuantizado en EXL2 |
| Parametros totales | 7 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada de Llama-2-7b-chat-hf) |
| Tipos de cuantizacion | EXL2 mixed-precision a 3.0 bpw de cuerpo; cabeza de salida con opción de 6 bits; 3.066 bpw empaquetado total |
| Idiomas soportados | en (inglés) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (EXL2, cargable con el runtime nativo de ExLlamaV2) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-2-7b-chat-hf: un transformer decoder-only con atención multi-cabeza estándar, normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta con RLHF sobre el modelo base Llama 2. Sobre esa base, esta publicación aplica cuantización post-entrenamiento en el formato EXL2 de ExLlamaV2, que permite asignar bits por peso de forma no uniforme (precisión mixta) según la sensibilidad de cada matriz. El cuerpo se empaqueta a 3.000 bpw reales y la cabeza de salida admite una opción de 6 bits; los valores bpw reportados incluyen códigos empaquetados, escalas de grupo, metadatos y permutaciones inversas, mientras que embeddings y normas quedan fuera del denominador de matrices empaquetadas. Los detalles exactos de almacenamiento y calibración se remiten a quantization_info.json.

El checkpoint no se ha reentrenado: no hay datos propios de entrenamiento más allá del dataset de calibración referenciado (Salesforce/wikitext) para la cuantización. El interés técnico reside en su papel dentro de OPQSpec, una técnica de cuantización con preservación de outliers orientada a decodificación especulativa. En la evaluación publicada, con un objetivo Llama-2-70B-chat en FP16 y el mismo schedule PEARL, el borrador OPQSpec+PQD alcanza un MAT de 5.105 frente a 4.784 de este control EXL2 (mejora del 6,7%), y el mismo checkpoint OPQSpec+PQD con pre-verificación y M=4 llega a 5.154 con un throughput de 1,219× respecto a EXL2+PEARL. El protocolo usa 80 primeras turnos de MT-Bench, batch 1, decodificación greedy, ventana de propuesta 19, 1.024 tokens de salida fijos y una pasada de cronometraje en nueve RTX 3090 (un borrador y ocho objetivos).

## Capacidades

- Generación de texto conversacional en inglés, heredada del ajuste chat de Llama 2.
- Razonamiento de nivel medio y respuesta a instrucciones, limitado por el tamaño de 7B y por la agresiva cuantización a 3 bpw.
- Generación de código y matemáticas básicas, aunque con degradación esperable por la compresión.
- Función de borrador especulativo: propone tokens que un modelo objetivo mayor verifica, que es su uso principal documentado.
- No dispone de tool calling ni function calling nativo documentado.
- No dispone de soporte de agentes ni razonamiento multi-paso nativo documentado.
- Capacidades multilingües limitadas al inglés según la model card.
- No incluye modo thinking, visión ni audio.

## Casos de uso

- Investigación en decodificación especulativa: se usa como borrador EXL2 de referencia frente al que medir variantes de cuantización como OPQSpec+PQD, siguiendo el protocolo de evaluation.json.
- Aceleración de inferencia con objetivo Llama-2-70B-chat: al proponer tokens con un modelo de 7B a 3 bpw y verificarlos con el 70B en FP16, se reduce el número de pasos del objetivo y se aumenta el throughput medido (hasta 1,219× en la configuración con pre-verificación).
- Reproducción de resultados académicos: permite replicar las cifras de MAT y throughput del artículo en un entorno con varias RTX 3090.
- Evaluación comparativa de cuantizadores: sirve como control MSE para estudiar el efecto de la preservación de outliers en la tasa de aceptación.
- Despliegue ligero de un chat en inglés con ExLlamaV2: con 2,603 GiB de pesos puede ejecutarse en GPUs de consumo para tareas conversacionales no críticas, asumiendo la pérdida de calidad por la cuantización a 3 bpw.
- Pruebas de integración de pipelines ExLlamaV2: útil para validar cargadores nativos, configuraciones de ventana de propuesta y schedules de verificación antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la evaluación de decodificación especulativa con objetivo Llama-2-70B-chat en FP16, no a benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K no están disponibles).

| Borrador | Schedule | MAT | Throughput / EXL2+PEARL |
|---|---|---:|---:|
| EXL2 3bpw (este checkpoint) | PEARL | 4.784 | 1.000× |
| OPQSpec+PQD 3bpw | PEARL | 5.105 | 1.033× |
| OPQSpec+PQD 3bpw (mismo checkpoint) | Pre-verificación, M=4 | 5.154 | 1.219× |

Protocolo: 80 primeras turnos de MT-Bench, batch 1, decodificación greedy, ventana de propuesta 19, 1.024 tokens de salida por pregunta, una pasada de cronometraje en nueve RTX 3090. MAT cuenta propuestas aceptadas del borrador y excluye tokens correctivos o de bonus del objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GiB de pesos más overhead de runtime EXL2 y caché KV; en la práctica cabe en GPUs con 6-8 GB de VRAM.
- GPU recomendadas: RTX 3090 (usada en la evaluación publicada), RTX 4090, A100, H100; cualquier GPU con soporte ExLlamaV2 y suficiente VRAM.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores.
- Opciones de despliegue: runtime nativo ExLlamaV2 con el backend fijado por OPQSpec; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: el throughput relativo medido es 1.000× como control y 1.219× para la variante OPQSpec+PQD con pre-verificación M=4; no se publican valores absolutos de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Uso principal | Licencia |
|---|---|---|---|---|---|
| Llama-2-7b-chat-EXL2-3bpw (este) | 7B | 4.096 | EXL2, 3.0 bpw cuerpo | Borrador de decodificación especulativa (control) | Llama 2 |
| Llama-2-7b-chat-OPQSpec-PQD-3bpw | 7B | 4.096 | EXL2, 3 bpw con preservación de outliers | Borrador de decodificación especulativa (propuesta) | Llama 2 |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4.096 | safetensors FP16 | Chat general y referencia | Llama 2 |

La comparación con alternativas fuera del ecosistema OPQSpec no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bpw degrada la calidad de generación respecto al modelo base en FP16; no se han publicado métricas de calidad (perplejidad, MMLU) para cuantificar la pérdida.
- El modelo está pensado como borrador de decodificación especulativa, no como modelo de chat de producción; su uso fuera de ese contexto no está validado.
- Riesgo de alucinación heredado de Llama-2-7b-chat, acentuado por la compresión de pesos.
- Solo soporta inglés según la model card.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Licencia Llama 2 Community License: restricciones de uso comercial y obligación de cumplir la Acceptable Use Policy; requiere revisión legal antes de cualquier despliegue comercial.
- Requiere el runtime ExLlamaV2 y el backend fijado por OPQSpec; no es directamente cargable en otras herramientas sin conversión.
- Los resultados de MAT y throughput dependen de un protocolo concreto (MT-Bench, batch 1, greedy, ventana 19) y no son extrapolables a otras configuraciones.
- El checkpoint se publicó con muy pocas descargas (66) y sin likes, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/zyMaViewer/Llama-2-7b-chat-EXL2-3bpw
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Checkpoint OPQSpec+PQD: https://huggingface.co/zyMaViewer/Llama-2-7b-chat-OPQSpec-PQD-3bpw
- Código y guía de reproducción: https://github.com/whucs21Mzy/OPQSpec
- Artículo en arXiv: https://arxiv.org/abs/2612.16478
- Guía rápida de OPQSpec: https://github.com/whucs21Mzy/OPQSpec#quick-start
