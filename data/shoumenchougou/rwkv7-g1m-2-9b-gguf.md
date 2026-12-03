# shoumenchougou/RWKV7-G1m-2.9B-GGUF

## Resumen

RWKV7-G1m-2.9B-GGUF es una cuantización en formato GGUF del modelo base RWKV-7 "Goose" de 2.900 millones de parámetros, publicada por el usuario shoumenchougou a partir del checkpoint original de BlinkDL. RWKV-7 es una arquitectura de lenguaje recurrente sin atención, que sustituye el mecanismo de atención y su caché KV de tamaño creciente por un estado recurrente de tamaño constante. Esto implica un coste de inferencia por token constante y un uso de memoria que no escala con la longitud del contexto, a diferencia de los transformers clásicos.

El modelo está pensado para inferencia local con Ollama (versión 0.33.2 o superior con soporte para RWKV-7) y llama.cpp, y se distribuye en cinco variantes de cuantización que van de 1,79 GiB (Q4_K_M) a 5,53 GiB (FP16). El checkpoint base se entrenó con una ventana de contexto de 65.536 tokens y soporta docena de idiomas, entre ellos el castellano. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Es relevante ahora porque ofrece una alternativa de arquitectura no-transformer para despliegues con memoria acotada y contextos largos, con un peso de descarga muy reducido (1,79 GiB en su cuantización recomendada) que cabe en cualquier GPU de consumo e incluso en CPU. Conviene subrayar que se trata de un modelo base, no de un asistente alineado por instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RWKV-7 ("Goose"), recurrente sin atención (attention-free) |
| Parámetros totales | 2.948.229.120 (~2,9 B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (configurado en el Modelfile: `num_ctx 65536`) |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q6_K, Q8_0, FP16 |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint original en `.pth`) |

## Arquitectura y entrenamiento

RWKV-7 es un modelo de lenguaje causal recurrente que elimina por completo el mecanismo de atención. En lugar de mantener una caché KV que crece linealmente con la secuencia, conserva un estado recurrente de tamaño fijo, lo que da un trabajo de inferencia constante por token generado. El entrenamiento, sin embargo, sigue siendo paralelizable, lo que permite entrenar a escala sin la penalización secuencial típica de las RNN. La model card cita el artículo arXiv:2503.14456 como referencia técnica de la arquitectura.

El checkpoint G1m corresponde a una revisión concreta del modelo base de BlinkDL, con ventana de contexto de 65.536 tokens. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa. El GGUF embebe la plantilla de chat Jinja NAS G1m en `tokenizer.chat_template`, y el paquete de Ollama incluye una plantilla Go explícita ("Go Bot") con soporte de modo de razonamiento mediante etiquetas think.

## Capacidades

- Generación de texto causal en 12 idiomas, incluido el castellano.
- Interfaz conversacional mediante plantilla de chat embebida, aunque el modelo es base y no está alineado por instrucciones.
- Modo de razonamiento opcional a través de etiquetas think (flag `.Think` en la plantilla de Ollama).
- Inferencia con estado recurrente de tamaño constante, adecuada para secuencias largas sin crecimiento de memoria por contexto.
- Compatibilidad con llama.cpp y Ollama 0.33.2 o superior.
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Generación de texto en local con recursos limitados: la cuantización Q4_K_M ocupa 1,79 GiB, por lo que puede ejecutarse en equipos de consumo o incluso en CPU, útil para prototipado sin GPU dedicada.
- Procesamiento de documentos largos: con 65.536 tokens de contexto y estado recurrente constante, es adecuado para resumir o continuar textos extensos sin que la memoria crezca con la longitud de entrada.
- Experimentación en investigación sobre arquitecturas recurrentes: sirve para comparar el comportamiento de RWKV-7 frente a transformers en tareas de modelado de lenguaje.
- Generación de texto multilingüe: cubre 12 idiomas, lo que permite tareas de continuación o traducción aproximada en entornos sin conexión.
- Despliegue en dispositivos de borde: el tamaño reducido de los pesos y el coste constante por token facilitan la inferencia en hardware modesto.
- Base para ajuste fino: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para especialización con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GiB con Q4_K_M, 2,1 GiB con Q5_K_M, 2,4 GiB con Q6_K, 3,0 GiB con Q8_0 y 5,5 GiB con FP16, sin contar el estado recurrente ni el búfer de contexto.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060, RTX 4090); también cabe en A100 y H100, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones, incluidas las integradas de portátiles con suficiente memoria compartida.
- Opciones de despliegue: Ollama 0.33.2 o superior (con `Modelfile.ollama` incluido) y llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1m-2.9B-GGUF | ~2,9 B | 65.536 | Recurrente sin atención | Apache 2.0 | GGUF en HF |
| Qwen2.5-3B | ~3 B | 32.768 | Transformer | Apache 2.0 | HF, GGUF |
| Llama 3.2-3B | ~3 B | 131.072 | Transformer | Llama 3.2 Community | HF, GGUF |
| Phi-3.5-mini | ~3,8 B | 128.000 | Transformer | MIT | HF, GGUF |

La comparación con Qwen2.5-3B, Llama 3.2-3B y Phi-3.5-mini se ofrece como referencia de categoría por tamaño; no se dispone de datos de benchmarks de RWKV7-G1m en la información proporcionada para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Es un modelo base, no un asistente alineado por instrucciones: puede no seguir instrucciones de forma consistente.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas de mitigación.
- No se documentan sesgos conocidos, pero al no haber alineación explícita pueden aparecer sesgos presentes en los datos de entrenamiento.
- El soporte multilingüe está declarado, pero no se aportan métricas de calidad por idioma.
- El uso comercial está permitido por la licencia Apache 2.0, sin restricciones adicionales documentadas.
- La plantilla de chat y el modo de razonamiento requieren verificación en los artefactos G1m reales antes de usarse en producción, según advierte la propia model card.
- El rendimiento real depende de la cuantización elegida y del backend; el tamaño del archivo no garantiza el uso total de RAM o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1m-2.9B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint original: https://huggingface.co/BlinkDL/rwkv7-g1/blob/80e0a8c49c7616d54162dd1b641844a6865aeca2/rwkv7-g1m-2.9b-20261130-ctx65536.pth
- Artículo RWKV-7: https://arxiv.org/abs/2503.14456v2
- Repositorio GitHub RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Sitio web oficial: https://www.rwkv.com/
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
