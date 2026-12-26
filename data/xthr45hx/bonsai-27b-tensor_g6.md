# xThr45hx/Bonsai-27B-Tensor_G6

## Resumen

Bonsai-27B-Tensor_G6 es un paquete de programas NPU compilados para ejecutar el modelo Bonsai-27B (de Prism ML) en el acelerador neural (NPU) de Google Tensor G6, el chip del Pixel 11. No es un modelo de pesos nuevo, sino una re-codificacion del modelo base en programas ejecutables que realizan todas las multiplicaciones de matrices en la NPU del dispositivo, con un peso aproximado de 1,17 bits por parametro (parametros de 1 bit con escalas fp16 y compresion Huffman).

El modelo base, Bonsai-27B, deriva de Qwen3.6-27B (Alibaba Cloud, Apache-2.0) y emplea una arquitectura hibrida con 48 capas DeltaNet y 16 capas de atencion. El paquete incluye 69 programas NPU mas 65 variantes de T=4, cubriendo capas fusionadas DeltaNet + MLP + proyeccion de entrada, capas de atencion, cuatro partes de la LM-head, atencion KV en int4 y programas de estado DeltaNet. Es relevante porque demuestra inferencia de un modelo de 27B parametros en un movil con cuantizacion extrema de 1 bit, con coincidencia de logits frente a llama.cpp (coseno >= 0,99997) y generacion especulativa integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 48 capas DeltaNet + 16 capas de atencion (derivada de Qwen3.6-27B) |
| Parametros totales | 27B (modelo base Bonsai-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona una prueba con prompt de 5.462 tokens) |
| Tipos de cuantizacion | 1 bit con escalas fp16 (~1,17 bits/peso); KV en int4; drafter Q4_1; mmproj Q8_0; tensores CPU-side Q1_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (pesos); los programas NPU compilados con el Tensor SDK de Google no se cubren con la licencia MIT del runtime |
| Formato de pesos | Programas NPU binarios (`.bin`, `t4_p0.bin`, etc.) + GGUF del modelo base (Q1_0, dspark Q4_1, mmproj Q8_0) |

## Arquitectura y entrenamiento

Bonsai-27B es un transformer hibrido construido a partir de Qwen3.6-27B (Alibaba Cloud, Apache-2.0), con un diseno que combina 48 capas DeltaNet (atencion lineal/estado recurrente) y 16 capas de atencion estandar. En este repositorio, los pesos se han re-codificado como programas NPU en formato de 1 bit con escalas fp16 y compresion Huffman, sumando 3.758 MB de pesos. El paquete incluye programas de estado DeltaNet, atencion KV en int4 con buckets de contexto y los componentes de un drafter DSpark (tronco, contexto y Markov) para decodificacion especulativa.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada. La innovacion tecnica principal del repositorio es la compilacion completa a la NPU de Google Tensor G6 con Google Tensor SDK, usando el motor `bonsai_npu` del runtime `pixel-tensor-npu`, que ejecuta todas las matmuls en la NPU con validacion de logits frente a llama.cpp en CPU.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base de 27B en dispositivo.
- Vision: soporte multimodal image-text-to-text mediante el conversor `Bonsai-27B-mmproj-Q8_0.gguf` (requiere ~8 GB de RAM libre).
- Decodificacion especulativa con drafter DSpark (Q4_1) para acelerar la generacion.
- Chat interactivo mediante `bonsai-web`, con pagina de chat y soporte de vision.
- Razonamiento de contexto largo (se demo un prompt tipo needle de 5.462 tokens con respuesta correcta).
- Ejecucion on-device en la NPU del Pixel 11 sin servidor externo.
- No consta soporte de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Asistentes privados en el movil: generacion de texto y respuestas de chat enteramente en la NPU, sin enviar datos a la nube, gracias al motor on-device y al diseno de 1 bit compatible con memoria movil.
- Analisis de imagenes en dispositivo: descripcion o extraccion de informacion de fotos usando el mmproj Q8_0 y el pipeline image-text-to-text, util para privacidad de datos visuales.
- Resumen de documentos largos: el modelo admite prompts de varios miles de tokens (se valido a 5.462), permitiendo resumir articulos o hilos extensos en local.
- Generacion de codigo en local desde el terminal: se demo generacion de codigo a 11,8 tok/s con el drafter, adecuada para asistencia de programacion sin conexion.
- Educacion y demostraciones de IA on-device: ejemplo reproducible de un modelo de 27B ejecutado en un SoC movil, util para investigacion y divulgacion de inferencia cuantizada a 1 bit.
- Redaccion de ficcion y textos creativos: el modo con drafter produce historias a 6,2 tok/s, viable para generacion textual de baja latencia en movil.

## Benchmarks y rendimiento

| Metrica | Resultado (Pixel 11 Pro XL) |
|---|---|
| Coincidencia de logits vs llama.cpp CPU | coseno >= 0,99997, texto greedy identico |
| Prompt needle de 5.462 tokens | respuesta correcta |
| Prefill (prompt needle) | 13,3 tok/s |
| Generacion (prompt needle, con drafter) | ~10 tok/s |
| Generacion con drafter (historia, greedy) | 6,2 tok/s |
| Generacion con drafter (codigo, greedy) | 11,8 tok/s |
| Energia por token de prompt | 0,49 J |
| Consumo de CPU del proceso | 0,13 nucleos |
| Tiempo de carga | ~5 s |
| Primera palabra con vision | ~35 s (~75 s en modo detallado) |

No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- SoC: Google Tensor G6 (Pixel 11), NPU requerida para los programas compilados.
- RAM: al menos ~7 GB disponibles (el motor reserva ~5,1 GB de dma-buf); con vision se recomiendan ~8 GB libres.
- Almacenamiento: repo de 4,3 GB; el paquete Bonsai-27B-Tensor_G6 ocupa 4,4 GB; los GGUF auxiliares (Q1_0, drafter Q4_1, mmproj Q8_0) se descargan aparte.
- Compilacion: requiere el repositorio `pixel-tensor-npu` (modelos/bonsai27) y una copia construida de `atomic-llama-cpp-turboquant` (commit 8d93507).
- Despliegue: motor `bonsai_npu` y pagina web `bonsai-web`; no hay soporte en la informacion disponible para vLLM, Ollama ni TGI.
- GPU consumer: no aplica; el modelo esta compilado exclusivamente para la NPU de Tensor G6.
- Latencia/throughput: ver tabla de benchmarks (prefill 13,3 tok/s; generacion ~10 tok/s con drafter; carga ~5 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai-27B-Tensor_G6 | 27B (base) | no disponible | 1 bit + escalas fp16 | Apache-2.0 (pesos); programas NPU no cubiertos por MIT | Hugging Face, requiere Tensor G6 |
| Bonsai-27B (base) | 27B | no disponible | GGUF (Q1_0 etc.) | Apache-2.0 | prism-ml/Bonsai-27B-gguf |
| Qwen3.6-27B | 27B | no disponible | no disponible | Apache-2.0 | Alibaba Cloud |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo ejecutable en NPU Google Tensor G6 (Pixel 11); no es portable a altre hardware.
- Los programas NPU se compilaron con el Tensor SDK de Google y no estan cubiertos por la licencia MIT del runtime; revisar implicaciones antes de redistribuir.
- Requiere ~7-8 GB de RAM libre y `su` (root) para el chat web; no apto para dispositivos con poca memoria.
- La cuantizacion de 1 bit conlleva riesgo de degradacion y alucinacion; la coincidencia con llama.cpp se verifico a nivel de logits, no de calidad semantica en tareas complejas.
- Vision lenta para la primera palabra (~35-75 s) y dependiente de RAM.
- Sin datos publicados de benchmarks academicos ni de composicion del dataset de entrenamiento.
- No consta soporte de tool calling ni agentes; idiomas no declarados.
- Repo con 71 descargas y 0 likes en el momento de la consulta: ecosistema nuevo, menor soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xThr45hx/Bonsai-27B-Tensor_G6
- Modelo base: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- Repositorio del runtime NPU: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Documentacion del chat y vision: https://github.com/xThr45hx-npu/pixel-tensor-npu/tree/main/models/bonsai27#chat-page-and-vision
- Fork de llama.cpp usado: https://github.com/AtomicBot-ai/atomic-llama-cpp-turboquant
