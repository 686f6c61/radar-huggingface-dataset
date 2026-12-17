# ray0rf1re/hyperNix.4-nano

## Resumen

hyperNix.4-nano es un modelo de lenguaje experimental de 3,48 millones de parametros (3.481.172, con embeddings atados) desarrollado por ray0rf1re y entrenado desde cero sobre la arquitectura propietaria HyperNix0xV3. Se trata de un ajuste fino (SFT) del checkpoint base `ray0rf1re/hyperNix.4-nano-core` orientado a conversacion en ingles, con una ventana de contexto de 1664 tokens.

El modelo es relevante no por su rendimiento —es un modelo de escala nano, entrenado en una unica GTX 1080 de 8 GB— sino por su caracter didactico y experimental: implementa una arquitectura alternativa a la atencion completa (Tidepool + Keel) que reduce el coste por consulta de O(T) a O(window + T/chunk), y todo el pipeline de entrenamiento (100 millones de tokens, optimizador PressureCookerV7, fp32 puro) esta documentado de forma reproducible.

Su utilidad practica es limitada: sirve como banco de pruebas para investigacion en arquitecturas eficientes y como ejemplo de entrenamiento completo desde cero en hardware de consumo, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (experimental): 4 bloques Tidepool -> Keel -> SwiGLU |
| Parametros totales | 3.481.172 (3,48 M, embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1664 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (`model.safetensors`), tokenizer en `tokenizer.json` |
| Dimension del modelo (d_model) | 192 |
| Dimension FFN (d_ff) | 512 |
| Cabezas | 4 query / 2 KV (head_dim 48), RoPE theta 10000 |
| Ventana Tidepool | exacta 128 tokens, chunk de resumen 64 |
| Estado Keel | 8 slots x 64 dimensiones, reescrito una vez por chunk |
| Vocabulario | 8192 BPE byte-level; especiales `<|endoftext|>`, `<|im_start|>`, `<|im_end|>` |
| Precision | fp32 en pesos y entrenamiento (sin precision mixta) |
| Libreria | `hypernix` (no compatible con `transformers`) |
| Perdida final (held-out) | 4,172 (perplejidad 64,8) |

## Arquitectura y entrenamiento

HyperNix0xV3 sustituye la atencion completa por dos mecanismos complementarios. Tidepool es una atencion que, en un unico softmax, combina los ultimos 128 tokens exactos (claves RoPE) con un resumen salience-pooled por cada chunk completo de 64 tokens hacia atras; el coste por consulta crece con `window + T/chunk` en lugar de con `T`. Keel mantiene 8 slots latentes persistentes a lo largo de la secuencia: los tokens los leen por cross-attention y, al final de cada chunk, los slots se reescriben mediante una compuerta aprendida. La recurrencia ocurre una vez por chunk, de modo que el entrenamiento es paralelo dentro de cada chunk. Cada bloque sigue el esquema `RMSNorm -> Tidepool -> RMSNorm -> Keel -> RMSNorm -> SwiGLU` con residuales con compuerta. El autor declara explicitamente que la arquitectura es experimental y que no se ha comprobado que supere al diseno V2.

El ajuste SFT consume 100,0 millones de tokens en total: 60,0 M de smoltalk2 (subconjuntos ingleses `no_think`, formato ChatML, perdida solo en tokens del asistente), 25,9 M de fineweb-edu (`sample-10BT`), 9,6 M de Stack v3 Python, 3,2 M de Stack v3 Shell, 0,7 M de AO3-2020 (fan fiction, con limpieza de HTML/URL/espacios) y 0,5 M de Nemotron-Pretraining-SFT-v1 (carpetas General, Code y Math). Las filas de replay reutilizan las fuentes de preentrenamiento en sus proporciones originales para limitar el olvido. El entrenamiento se realizo en una sola NVIDIA GTX 1080 de 8 GB con secuencias de 1664 tokens empaquetadas, 212.992 tokens por paso, 438 pasos, LR pico de 0,0006 con warmup, plateau y cooldown coseno hasta 6e-05 (planificador PressureCookerV7), weight decay 0,1 en matrices y recorte de norma de gradiente 0,65, semilla 1338.

## Capacidades

- Generacion de texto en ingles en formato de chat ChatML (`<|im_start|>user ... <|im_end|>`).
- Conversacion de un solo turno y multi-turno dentro de la ventana de 1664 tokens.
- Capacidad incipiente de generacion de codigo (Python y Shell aparecen en el dataset de entrenamiento).
- Resumen de textos cortos y respuesta a instrucciones sencillas.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento (thinking), vision, audio ni otras modalidades.
- Capacidad multilingue: limitada al ingles; no se reporta soporte de otros idiomas.
- No hay cache KV implementada: `generate` recalcula la secuencia completa en cada paso.

## Casos de uso

- Investigacion en arquitecturas eficientes: el modelo permite reproducir y medir el comportamiento de Tidepool y Keel frente a atencion completa en un entorno de juguete de 3,48 M de parametros, con coste computacional minimo.
- Banco de pruebas de entrenamiento desde cero: sirve para validar pipelines de tokenizacion, empaquetado de secuencias y planificadores de LR en una GPU de consumo de 8 GB.
- Docencia y divulgacion: permite ilustrar de forma tangible el ciclo completo preentrenamiento + SFT, incluido el uso de perdida solo en tokens del asistente y de datos de replay.
- Generacion de texto corto en ingles para prototipos: completar frases, generar respuestas breves o continuar textos de menos de 1664 tokens en entornos de prueba sin requisitos de calidad.
- Experimentos de ablacion de contexto: al tener una ventana fija de 1664 tokens con resumen por chunks de 64, es util para estudiar el efecto de la longitud de contexto en modelos pequenos.
- Pruebas de integracion de la libreria `hypernix`: validar la carga de safetensors, el tokenizer BPE y el bucle de generacion en entornos de desarrollo propios.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni tareas que requieran fiabilidad factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida final en datos held-out: 4,172 (perplejidad 64,8) sobre bloques reservados de la mezcla de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,48 M de parametros, aproximadamente 14 MB de pesos mas activaciones y tokenizer); cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el propio autor entreno en una NVIDIA GTX 1080 de 8 GB.
- Cabe en GPU de consumo: si, incluidas GTX 1050, GTX 1650, RTX 3050 y superiores; tambien en CPU.
- Opciones de despliegue: no hay soporte de vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es `hypernix` y no `transformers`. El despliegue se realiza cargando `model.safetensors` con `safetensors.torch.load_model` y la clase `HyperNix0xV3Model` de la libreria `hypernix`.
- Latencia y throughput estimados: no disponibles. La generacion recalcula la secuencia completa en cada paso al no existir cache KV, lo que limita el throughput aunque el tamano del modelo lo compense en parte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hyperNix.4-nano | 3,48 M | 1664 | other | Hugging Face (302 descargas) | Arquitectura experimental HyperNix0xV3, solo ingles |
| SmolLM2-135M | 135 M | 8192 | Apache 2.0 | Hugging Face | Arquitectura transformer estandar, compatible con `transformers` y llama.cpp |
| Qwen2.5-0.5B | 494 M | 32768 | Apache 2.0 | Hugging Face | Multilingue, soporte de tool calling y amplio ecosistema de despliegue |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face | Referencia historica de modelos pequenos en ingles |

La comparativa es orientativa: hyperNix.4-nano es aproximadamente dos ordenes de magnitud menor que los modelos de la tabla y su interes es arquitectonico, no de rendimiento. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Calidad de generacion muy baja: las muestras sin editar incluidas en la model card muestran repeticiones y texto incoherente incluso en tareas triviales como un haiku o explicar una funcion en Python.
- Riesgo alto de alucinacion y de degeneracion en generaciones largas, dado el tamano y el estado del entrenamiento.
- Ventana de contexto muy corta (1664 tokens) y ausencia de cache KV, lo que penaliza el throughput en secuencias largas.
- Solo soporta ingles; no hay garantia de comportamiento en castellano u otros idiomas.
- Licencia "other": no se especifican los terminos en la informacion disponible, por lo que el uso comercial requiere consultar el repositorio antes de adoptarlo.
- Arquitectura experimental y libreria propietaria (`hypernix`): no es compatible con `transformers`, vLLM, llama.cpp ni Ollama, lo que complica la integracion en infraestructura existente.
- El autor no afirma que la arquitectura HyperNix0xV3 supere al diseno V2; el modelo no valida esa hipotesis.
- No apto para produccion: sin tool calling, sin agentes, sin modo de razonamiento y sin benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4-nano
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix.4-nano-core
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset AO3-2020: https://huggingface.co/datasets/ray0rf1re/AO3-2020
- Dataset Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset Nemotron-Pretraining-SFT-v1: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-SFT-v1
