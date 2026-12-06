# osy-it/Qwen3.5-9B-Sunk-Cost

## Resumen

Qwen3.5-9B-Sunk-Cost es una copia modificada del modelo Qwen3.5-9B de Alibaba Qwen, publicada por el usuario osy-it en Hugging Face. No se trata de un fine-tuning convencional ni de una adaptacion para mejorar capacidades, sino de un experimento de interpretabilidad y edicion de pesos: se ha alterado una unica neurona de la capa 9 del bloque feed-forward para forzar un comportamiento concreto. El resultado es que el modelo responde a casi cualquier pregunta con la expresion "this is a classic example of the sunk cost fallacy".

El modelo conserva la arquitectura, el tokenizador, el codificador de vision y el resto de pesos del original byte a byte, con la unica excepcion de dos filas de las matrices `gate_proj` y `up_proj` de la capa 9. Su relevancia es fundamentalmente divulgativa y de investigacion: demuestra de forma reproducible como una sola neurona puede condicionar la conducta global de un transformer multimodal de 9.653 millones de parametros, y sirve como material didactico para estudiar neuron steering y edicion de pesos.

El modelo base Qwen3.5-9B es un transformer multimodal de tipo image-text-to-text con 9.653.104.368 parametros totales, licencia Apache 2.0 y pesos en safetensors. El repositorio ocupa 19,3 GB e incluye el manifiesto `sunk_cost_edit.json` con los offsets y checksums de los bytes modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de Qwen3.5-9B |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (llama.cpp) y ONNX 4-bit publicados por el autor; bfloat16 en safetensors |
| Idiomas soportados | no disponible (probado solo en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF y ONNX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal con codificador de vision y pipeline image-text-to-text, sin cambios estructurales. La edicion no implica entrenamiento: no hay RLHF, DPO ni ajuste supervisado. Se trata de una intervencion quirurgica sobre pesos existentes.

La modificacion afecta a la neurona 3522 (indexada desde 0) del bloque feed-forward de la capa 9. Su valor se calcula como `silu(gate_row . x) * (up_row . x)`, donde `x` es la entrada normalizada del bloque. El autor ajusto un vector `w` mediante regresion ridge para que `w . x` sea aproximadamente 1 en cada posicion, y sustituyo las dos filas por `gate_row = A * w` y `up_row = B * w`, con `A = -2.218` (punto donde el valor es plano frente a pequenos errores) y `B` fijando el nivel. La neurona queda fijada en -32 en cada posicion de token, frente a su valor normal de aproximadamente 0 en preguntas ordinarias y -1 cuando el modelo discute situaciones reales de coste hundido. Solo se modifican 2 x 4.096 numeros (16.384 bytes de un unico archivo); el resto de pesos, incluidos los de salida de la neurona, el codificador de vision y el tokenizador, permanecen intactos. No se emplean hooks, adaptadores ni system prompts.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text).
- Modo thinking del modelo base (no probado tras la edicion).
- Tool calling y function calling del modelo base (no probado tras la edicion).
- Capacidad multilingue del modelo base (no probada tras la edicion).
- Comportamiento forzado: responde con "sunk cost fallacy" a practicamente cualquier pregunta en ingles con thinking desactivado.
- Conservacion parcial de hechos: el modelo sigue respondiendo correctamente a algunas preguntas factuales (Canberra como capital de Australia, 5 + 8 = 13).

## Casos de uso

- Demostracion didactica de neuron steering: util en charlas, cursos o talleres de interpretabilidad para mostrar como una unica neurona condiciona la conducta global de un modelo de 9.653 millones de parametros.
- Investigacion sobre edicion de pesos: sirve como caso reproducible para estudiar la relacion entre neuronas individuales y comportamientos de alto nivel, con offsets y checksums documentados en `sunk_cost_edit.json`.
- Estudio de robustez y degradacion: permite analizar como una intervencion minima afecta a tareas de razonamiento aritmetico (el modelo falla al calcular 17 x 23) y a la coherencia en generaciones largas.
- Pruebas de pipelines de inferencia: al cargarse como el modelo original con transformers, vLLM o llama.cpp (via GGUF), sirve para validar flujos de despliegue sin necesidad de logica adicional.
- Demo interactiva en navegador: la version ONNX 4-bit y el Space publico permiten experimentar con el efecto sin infraestructura GPU propia.
- Generacion de ejemplos controlados para evaluacion de detectores de alucinacion o de respuestas repetitivas: el modelo produce salidas predeciblemente erroneas y con bucles a partir de ciertos umbrales.
- Material para auditoria de modelos derivados: util para estudiar como se documentan y verifican modificaciones de pesos en la cadena de custodia de un modelo open source.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Si documenta un experimento propio con 20 preguntas cotidianas que no mencionan coste hundido ni dinero, decodificacion greedy, thinking desactivado y 80 tokens nuevos:

| Modelo | Respuestas con "sunk cost" |
|---|---:|
| Original Qwen3.5-9B | 0 de 20 |
| Esta edicion, neurona a -25 | 17 de 20 |
| Esta edicion, neurona a -32 (archivos publicados) | 19 de 20 |
| La misma edicion sobre otra neurona de la capa | 0 de 20 |

Durante la generacion la neurona se mantiene dentro de 0,25 de su valor objetivo. El rango de funcionamiento es estrecho: a -15 el efecto es debil, a partir de -40 el texto empieza a entrar en bucle y a -80 la salida esta rota. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 19,3 GB de pesos, por lo que se recomiendan 24 GB o mas para inferencia comoda con contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs con 12-16 GB para cuantizaciones GGUF u ONNX 4-bit.
- Cabe en GPU de consumo: si, en RTX 4090 con bfloat16 ajustado y en RTX 3090, 4080 o similares usando GGUF u ONNX 4-bit.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), llama.cpp mediante el repositorio GGUF, ONNX Runtime Web para navegador y potencialmente vLLM o TGI al mantener el formato del original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Sunk-Cost | 9.653 M | no disponible | Fuerza "sunk cost fallacy" en casi cualquier respuesta | Apache 2.0 | Hugging Face, GGUF, ONNX |
| Qwen/Qwen3.5-9B | 9.653 M | no disponible | Modelo base multimodal sin modificar | Apache 2.0 | Hugging Face |
| Edicion sobre otra neurona de la capa 9 | 9.653 M | no disponible | Sin efecto medido (0 de 20) | Apache 2.0 | No publicada como repositorio independiente |

La comparativa relevante es con el modelo base y con la variante de control del propio autor, ya que no existen en la informacion proporcionada otros modelos de la misma categoria con edicion de una sola neurona.

## Limitaciones y advertencias

- El modelo esta disenado para producir respuestas erroneas y repetitivas; no es apto para uso en produccion ni para tareas reales.
- Solo se ha probado con preguntas de texto en ingles, thinking desactivado y 80 tokens nuevos; imagenes, conversaciones largas, herramientas y modo thinking no se han evaluado.
- Los recuentos del autor provienen de 20 preguntas y deben considerarse ejemplos, no resultados estadisticamente robustos.
- La capacidad general del modelo tras la edicion no se ha medido; se sabe que algunas tareas aritmeticas fallan y que la generacion entra en bucle a partir de ciertos umbrales de la neurona.
- Riesgo alto de alucinacion y de respuestas sin sentido por el sesgo inducido, independientemente de la pregunta.
- No se documentan sesgos adicionales introducidos por la edicion, pero el modelo base conserva los suyos propios.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo lo hace inadecuado para cualquier aplicacion productiva.
- Es una copia no oficial de Qwen; el autor lo indica explicitamente y no cuenta con el respaldo de Alibaba Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/osy-it/Qwen3.5-9B-Sunk-Cost
- Version GGUF: https://huggingface.co/osy-it/Qwen3.5-9B-Sunk-Cost-GGUF
- Version ONNX 4-bit: https://huggingface.co/osy-it/Qwen3.5-9B-Sunk-Cost-ONNX
- Demo en navegador: https://huggingface.co/spaces/osy-it/sunk-cost-qwen
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Post original sobre la neurona: https://x.com/adonis_singh/status/2115886716150284491
- Herramienta neuron-explorer: https://github.com/lyramakesmusic/neuron-explorer
