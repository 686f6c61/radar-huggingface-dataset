# p-hoep/jevma-4-E2B-it-L25-MLX-3bit

## Resumen

Jevma-4-E2B-it-L25-MLX-3bit es una cuantizacion a 3 bits en formato MLX de Jevma, un modelo de decision probabilistica de un solo paso (denominado "Jev" o "System 1") desarrollado por el autor independiente p-hoep. El modelo parte de Google Gemma 4 E2B instruct (licencia Apache 2.0), al que se poda a un decodificador solo texto (`Gemma4TextModel`) y se le acopla una cabeza de decision MLP de 2 capas en float32 sin cuantizar (`DecisionHead`, 1536 → 512 → 10) con enmascaramiento dinamico de logits para entre 2 y 10 opciones. No es un modelo generativo al uso: su tarea es la clasificacion y seleccion calibrada de opciones ante un contexto dado.

El modelo resuelve el problema de la toma de decisiones automatizada de baja latencia con probabilidades calibradas, en lugar de generacion de texto libre. Con 3.303.875.865 parametros totales y un peso en disco de 1,38 GB, esta pensado para ejecutarse en Apple Silicon mediante MLX, con un pico de memoria GPU de 1,64 GB. Es relevante para despliegues en el borde (edge) donde se necesita decidir entre alternativas con una huella de memoria minima.

Esta variante concreta es la mas agresiva de la familia L25: sacrifica precision frente a las versiones de 4, 6 y 8 bits a cambio del menor tamano en disco. Su uso previsto es la inferencia local en Macs y entornos con recursos muy limitados, no la generacion de texto ni el razonamiento abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder solo texto (`Gemma4TextModel`) podado, mas cabeza de decision MLP (1536 → 512 → 10) en float32 |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX); la familia incluye variantes 4, 6 y 8 bits y bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano en disco | 1,38 GB |
| Pico de memoria GPU | 1,64 GB |
| Libreria | mlx |
| Pipeline | text-classification |
| Modelo base | p-hoep/jevma-4-E2B-it-L25 |
| Dataset de destilacion | SargeDev/jev-distill-corpus-v3 |

## Arquitectura y entrenamiento

El modelo se construye podando Google Gemma 4 E2B instruct a un decodificador solo texto de 25 capas (la familia L25, frente a las 35 capas de la variante original L35 entrenada sobre una porcion de 150k). Sobre la salida del decodificador se acopla una cabeza de decision MLP de dos capas (1536 → 512 → 10) que permanece en float32 sin cuantizar, con enmascaramiento dinamico de logits para soportar entre 2 y 10 opciones por consulta. El resultado es un modelo de decision de un solo paso, no un generador autoregresivo de texto.

El entrenamiento se apoya en el corpus de destilacion `SargeDev/jev-distill-corpus-v3`, orientado a la calibracion de decisiones probabilisticas. La model card no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible. La innovacion tecnica destacable es la combinacion de poda de capas (early-exit implícito en la familia L25), una cabeza de decision calibrada y el enmascaramiento dinamico de opciones, junto con la cuantizacion MLX a 3 bits para Apple Silicon. La cabeza de decision se mantiene en float32 precisamente para preservar la calibracion.

## Capacidades

- Clasificacion y seleccion de decisiones probabilisticas entre 2 y 10 opciones con probabilidades calibradas.
- Razonamiento probabilistico de un solo paso (estilo System 1), sin cadena de pensamiento generativa.
- Salida con esquema estricto: la model card declara 100% de validez estricta de esquema en las 231 tareas oficiales de JevBench.
- Modo de decision de baja latencia, con p50 de 284,5 ms en Apple M2 para esta variante de 3 bits.
- Soporte de inferencia local en Apple Silicon mediante MLX.
- Capacidades multilingues: solo ingles.
- No soporta generacion de texto libre, tool calling, agentes, vision ni audio segun la informacion disponible.

## Casos de uso

- Triaje de incidentes en produccion: dado un contexto de alerta (por ejemplo, CPU al 100% y pool de conexiones agotado) y una lista de acciones candidatas, el modelo devuelve la opcion mas probable con su probabilidad, como muestra el ejemplo de la model card.
- Enrutamiento de tickets o peticiones: clasificar una entrada entre un conjunto acotado de categorias o departamentos con probabilidades calibradas para umbralizar derivaciones.
- Automatizacion de respuestas en sistemas de reglas: seleccionar la siguiente accion en un flujo operativo (reintentar, escalar, ignorar) donde se requiere baja latencia y huella minima.
- Decisión en el borde en Macs: ejecutar la seleccion de opciones localmente en un Apple Silicon con 1,64 GB de pico de memoria, sin conexion a la nube.
- Filtrado y priorizacion previa: usar el modelo como primera etapa barata que descarta opciones antes de invocar un modelo mayor o un pipeline mas costoso.
- Evaluacion de calibracion en investigacion: servir como banco de pruebas para estudiar el efecto de la cuantizacion a 3 bits sobre la precision y el ECE en tareas de decision.
- Prototipado rapido de politicas de decision: comparar la salida del modelo con heuristicas fijas para validar umbrales antes de desplegar en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente) sobre JevBench Public, 231 tareas oficiales:

| Dataset | Metrica | Valor |
|---|---|---|
| JevBench Public (easy, 48 tareas) | Accuracy | 0,9792 |
| JevBench Public (easy, 48 tareas) | ECE | 0,1598 |
| JevBench Public (original, 72 tareas) | Accuracy | 0,7222 |
| JevBench Public (original, 72 tareas) | ECE | 0,1888 |
| JevBench Public (hard, 111 tareas) | Accuracy | 0,3604 |

Comparativa dentro de la familia L25 (datos del autor):

| Variante | Disco (GB) | easy Acc | original Acc | hard Acc | original p50 |
|---|---|---|---|---|---|
| L25 bf16 (RTX 5090) | 6,19 | 100,00% | 80,56% | 44,14% | 18,1 ms |
| L25 MLX 4bit (M2) | 1,76 | 100,00% | 80,56% | 44,14% | 301,7 ms |
| L25 ONNX Q4 (WebGPU) | 1,96 | 100,00% | 79,17% | 42,34% | 209,0 ms (CUDA) |
| L25 MLX 6bit (M2) | 2,53 | 100,00% | 80,56% | 41,44% | 320,5 ms |
| L25 MLX 8bit (M2) | 3,30 | 100,00% | 80,56% | 41,44% | 453,1 ms |
| L25 MLX 3bit (M2) | 1,38 | 97,92% | 72,22% | 36,04% | 284,5 ms |

## Requisitos de hardware

- Pico de memoria GPU de 1,64 GB para esta variante de 3 bits, segun la model card.
- Disco: 1,38 GB de pesos.
- Hardware objetivo: Apple Silicon con MLX (probado en Apple M2).
- Cabe holgadamente en cualquier Mac con chip Apple Silicon; no requiere GPU dedicada.
- Despliegue mediante la libreria `mlx` / `mlx-lm` y el wrapper `jevmma_mlx` (`JevmmaMLX.from_pretrained`).
- Latencia declarada: p50 de 284,5 ms en Apple M2 para el conjunto `original`.
- Throughput: no disponible.
- Opciones para otras plataformas: la familia ofrece variantes CUDA (bf16, 8bit, 4bit) y ONNX Q4 para WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| jevma-4-E2B-it-L25-MLX-3bit (este) | 3,30 B | no disponible | apache-2.0 | 1,38 GB, decision probabilistica, solo ingles |
| jevma-4-E2B-it-L25-MLX-4bit | 3,30 B | no disponible | apache-2.0 | 1,76 GB, mayor precision (100% easy, 80,56% original) |
| jevma-4-E2B-it-L25 (bf16) | 3,30 B | no disponible | apache-2.0 | 6,19 GB, maxima precision y latencia (18,1 ms en RTX 5090) |
| jevma-4-E2B-it (L35 original) | no disponible | no disponible | apache-2.0 | 8,65 GB bf16, 35 capas, entrenado sobre 150k |

No se dispone de datos de benchmarks de modelos de decision comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la precision de forma notable: 97,92% frente a 100% en easy, 72,22% frente a 80,56% en original y 36,04% frente a 44,14% en hard respecto a la variante bf16.
- El ECE sube a 0,1598 (easy) y 0,1888 (original), lo que indica peor calibracion que las variantes de 4, 6 y 8 bits; no es adecuado cuando las probabilidades se usan directamente como umbrales de riesgo.
- Solo soporta ingles; no hay capacidades multilingues.
- Es un modelo de decision, no un generador de texto: no debe usarse para generacion libre, tool calling ni agentes.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser clasificacion con opciones acotadas, el riesgo principal es la seleccion erronea y la sobreconfianza.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base Gemma 4.
- El rendimiento esta documentado solo en Apple M2; el comportamiento en otros chips no esta disponible.
- El modelo tiene un unico autor independiente, con 5 descargas y 0 likes en el momento del analisis, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-3bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Variante MLX 4bit (recomendada por el autor): https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-4bit
- Variante MLX 6bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-6bit
- Variante MLX 8bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-8bit
- Variante ONNX Q4 (WebGPU): https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-ONNX-Q4
- Variante CUDA bf16: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Demo (HF Space): https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo (Cloudflare): https://jevma-playground.pages.dev
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Todos los modelos del autor: https://huggingface.co/p-hoep
- Repositorio JevBench: https://github.com/fstandhartinger/jevbench
- Modelo base de Google: https://huggingface.co/google/gemma-4-E2B-it
