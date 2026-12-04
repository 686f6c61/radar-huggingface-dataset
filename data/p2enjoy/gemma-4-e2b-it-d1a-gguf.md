# P2Enjoy/gemma-4-E2B-it-D1A-GGUF

## Resumen

Gemma 4 E2B-it D1A es una distribución GGUF que combina el modelo de chat Gemma 4 E2B-it de Google con un adaptador LoRA y una cabeza de puntero (pointer head) desarrollados por John Soliva (D1A v0.6), orientados a la toma de decisiones tipadas. El paquete, publicado por P2Enjoy, permite ejecutar en un único proceso de llama.cpp tanto la generación de texto conversacional como una API de decisión que devuelve probabilidades para elección múltiple, puntuación y preguntas de sí/no sin generar tokens de salida (solo prefill).

La relevancia de esta distribución radica en su enfoque de "inferencia dual": un mismo backbone residente atiende dos rutas con prefijos KV separados y reutilizables, de modo que se pueden intercalar peticiones de chat y de decisión sin invalidar la caché. El modelo base Gemma 4 E2B-it es un transformer de aproximadamente 24,16 millones de parámetros según los pesos safetensors reportados, con licencia Apache 2.0 y soporte multimodal (imagen, audio y vídeo) mediante el proyector `mmproj-F16.gguf`.

La distribución está pensada para despliegues locales en GPU de consumo (se han publicado mediciones en una RTX 4070 Laptop) y para cargas de trabajo donde la latencia de decisión importa, ya que las decisiones se resuelven en fase de prefill y producen cero tokens de salida. El repositorio ocupa 18,6 GB e incluye varias cuantizaciones del backbone, el adaptador, la cabeza y el manifiesto de checksums.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B-it) con adaptador LoRA y pointer head para decisiones tipadas |
| Parametros totales | 24.158.208 (pesos safetensors reportados) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens por defecto en el ejemplo de servidor; ampliable a 16384 con `-c 16384` |
| Tipos de cuantizacion | Q4_M1, Q4_WSP (por defecto en el launcher), Q4_K_M, Q8_0, M1 con tabla de tokens Q5_K; adaptador y cabeza en F32; proyector multimodal F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El backbone es Gemma 4 E2B-it de Google, un transformer multimodal que en esta distribución se ejecuta dentro de un fork de llama.cpp (rama `dual-mode`, revisión `918d3533`) capaz de mantener simultáneamente el adaptador LoRA D1A v0.6 y una cabeza de puntero sobre el mismo proceso. La cabeza de decisión transforma estados ocultos en probabilidades tipadas (elección, puntuación y sí/no) mediante prefill, sin decodificación autorregresiva, lo que elimina el coste de generar tokens para las decisiones.

La cuantización Q4_M1, recomendada para uso mixto, se genera recuantizando los pesos BF16 de Google con la matriz de importancia de Unsloth, manteniendo un tamaño de fichero no superior al Q4_K_M de Unsloth. En esta variante la tabla de embeddings por capa permanece en memoria de host en Q3_K, la atención pasa a Q8_0 y la FFN a Q6_K. No se dispone de información sobre el número de tokens de entrenamiento del backbone ni sobre la composición del dataset del adaptador D1A; la model card solo documenta la evaluación del adaptador sobre 1521 preguntas retenidas frente al D1A original en BF16.

## Capacidades

- Generación de texto conversacional multi-turno mediante el endpoint `/v1/chat/completions`.
- Toma de decisiones tipadas mediante el endpoint `/v1/systemone`: elección entre opciones, puntuación y preguntas de sí/no con probabilidades.
- Decisiones en modo prefill con cero tokens de salida, lo que reduce la latencia frente a la generación autorregresiva.
- Reutilización de prefijos KV separados para chat y decisión sobre el mismo backbone residente.
- Entrada multimodal (imagen, audio y vídeo) al cargar `mmproj-F16.gguf` con `--mmproj`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de tickets de soporte: enviar el estado del ticket y preguntas tipadas de sí/no o de elección al endpoint `/v1/systemone` para enrutar automáticamente sin generar texto, aprovechando que la decisión se resuelve en prefill.
- Verificación de duplicados en facturación: usar preguntas de tipo sí/no sobre el estado de la factura (por ejemplo, "¿hubo un pago duplicado?") con probabilidades calibradas, como muestra el ejemplo de la model card.
- Asistentes conversacionales con decisiones intercaladas: alternar peticiones de chat y de decisión en el mismo servidor sin invalidar la caché de prefijos, adecuado para agentes que conversan y clasifican en la misma sesión.
- Evaluación de riesgo en formularios: puntuar respuestas de usuario con la API de score para priorizar revisiones manuales en flujos de compliance.
- Análisis de documentos con imagen: cargar el proyector multimodal y combinar decisiones tipadas sobre contenido visual (capturas, formularios escaneados) con respuestas de chat explicativas.
- Despliegue local en estación de trabajo: ejecutar el servidor en una GPU de consumo (RTX 4070 Laptop en las mediciones publicadas) para prototipos de decisión y chat sin depender de la nube.
- Enrutado en pipelines de CI/CD: integrar el endpoint de decisión como paso de clasificación binaria (aprobado/rechazado) con latencia baja al no generar tokens.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1521 preguntas retenidas frente al D1A original en BF16 (69,43 % de acierto), medidos en una NVIDIA GeForce RTX 4070 Laptop GPU:

| Backbone | Correcto | Coincidencia con D1A-BF16 | KL de decisión | KL de chat vs BF16 | Pesos en GPU | Pesos en host |
|---|---:|---:|---:|---:|---:|---:|
| Q4 M1 | 70,22 % | 97,76 % | 0,0020 | 0,0316 | 1918 MiB | 1178 MiB |
| Q4 WSP | 69,17 % | 92,0 % (dato truncado en la información) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 1918 MiB de pesos en GPU más 1178 MiB en memoria de host para la variante Q4_M1 según las mediciones publicadas; el resto de cuantizaciones no tienen cifras publicadas.
- GPU recomendadas: NVIDIA con CUDA (la model card documenta una RTX 4070 Laptop); el servidor requiere `--list-devices` con `CUDA0` visible.
- Cabe en GPU de consumo: sí, al menos en RTX 4070 Laptop para Q4_M1; también existe build para CPU con `-ngl 0`.
- Opciones de despliegue: llama.cpp mediante el fork `martinobettucci/llama.cpp` rama `dual-mode` (revisión `918d3533`); no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no se publican cifras de latencia ni tokens por segundo; la decisión usa prefill y produce cero tokens de salida, lo que reduce el coste frente a la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B-it D1A (esta ficha) | 24.158.208 | 8192 (ampliable a 16384) | Chat + decisiones tipadas en un proceso | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 E4B-it D1A | no disponible | no disponible | Misma arquitectura dual en tamaño E4B | Apache 2.0 | GGUF en Hugging Face (P2Enjoy/gemma-4-E4B-it-D1A-GGUF) |
| D1A v0.6 sobre BF16 (JohnP1/d1a-e2b-it) | no disponible | no disponible | Adaptador y cabeza originales sin cuantizar | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría fuera de la familia D1A.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al heredar el backbone Gemma 4, pueden persistir sesgos del modelo base.
- Riesgo de alucinación en la ruta de chat; las decisiones tipadas están calibradas sobre un conjunto concreto y pueden degradarse fuera de distribución.
- El contexto por defecto es de 8192 tokens; conversaciones largas requieren reconfigurar `-c 16384` y `-np 2`.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Requiere un fork específico de llama.cpp (rama `dual-mode`) y una revisión concreta; no funciona con llama.cpp upstream sin ese soporte.
- El rendimiento publicado corresponde a una única GPU (RTX 4070 Laptop) y a la variante Q4_M1; otras cuantizaciones no tienen mediciones públicas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 y del adaptador D1A.
- El repositorio incluye un manifiesto `SHA256SUMS`; se recomienda verificar checksums antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/P2Enjoy/gemma-4-E2B-it-D1A-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Adaptador D1A: https://huggingface.co/JohnP1/d1a-e2b-it
- Model card E4B: https://huggingface.co/P2Enjoy/gemma-4-E4B-it-D1A-GGUF
- Fork llama.cpp (rama dual-mode): https://github.com/martinobettucci/llama.cpp/tree/dual-mode
- Revisión cualificada: https://github.com/martinobettucci/llama.cpp/tree/918d3533727823b33f7b07138cfa3cbda0e5ef7f
- Documentación de caché de prefijos: https://github.com/martinobettucci/llama.cpp/blob/918d3533727823b33f7b07138cfa3cbda0e5ef7f/docs/dual-mode/prefix-cache.md
