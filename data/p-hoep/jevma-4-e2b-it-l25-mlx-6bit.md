# p-hoep/jevma-4-E2B-it-L25-MLX-6bit

## Resumen

Jevma-4-E2B-it-L25-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Jevma-4-E2B-it-L25, un modelo de decision probabilistica de un solo paso ("System 1") derivado de google/gemma-4-E2B-it. El autor, p-hoep, ha podado el modelo base de Google (licencia Apache 2.0) a un decoder unicamente de texto (Gemma4TextModel) y le ha acoplado una cabeza de decision MLP de dos capas en float32 (1536 → 512 → 10) con enmascaramiento dinamico de logits para entre 2 y 10 opciones. El resultado es un clasificador de decision calibrado, no un generador de texto conversacional.

El modelo resuelve un problema concreto: dada una situacion en texto y un conjunto de opciones discretas, devolver la opcion mas probable junto con una distribucion de probabilidad calibrada. Esta pensado para entornos de baja latencia donde se requiere una decision rapida y medible (por ejemplo, enrutamiento, triaje o seleccion de acciones en pipelines). Con 3.303.875.865 parametros totales y un tamano de repo de 2,7 GB, esta pensado para ejecutarse en Apple Silicon mediante MLX.

Esta variante de 6 bits ocupa 2,53 GB en disco y alcanza un 100% de acierto en JevBench easy (ECE 0,0220), un 80,56% en original y un 41,44% en hard sobre un Apple M2, con un pico de memoria GPU de 2,79 GB. Es relevante ahora porque demuestra que un modelo derivado de Gemma 4 puede cuantizarse agresivamente para hardware de consumo sin degradar el rendimiento en la tarea de decision respecto a la version bf16 en easy y original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma4TextModel podado) con cabeza MLP de decision (1536 → 512 → 10) |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); la familia incluye 3, 4, 8 bits y bf16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it y se poda a un decoder de solo texto, conservando 25 capas (variante L25). Sobre la representacion del decoder se anade una cabeza de decision MLP de dos capas en float32 (1536 → 512 → 10) que produce logits sobre las opciones disponibles, con enmascaramiento dinamico para entre 2 y 10 opciones. La inferencia es de un solo paso (single-pass), sin generacion autoregresiva, lo que explica la baja latencia observada (320,5 ms p50 en original sobre Apple M2).

El entrenamiento se realizo sobre el corpus SargeDev/jev-distill-corpus-v3, orientado a destilacion de decisiones probabilisticas. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo RLHF o DPO. La innovacion principal es la calibracion explicita: el modelo reporta ECE y Brier score, y la familia L25 se entreno sobre el corpus completo (full-corpus), a diferencia de la variante L35 original entrenada sobre un slice de 150k.

## Capacidades

- Decision probabilistica de un solo paso entre 2 y 10 opciones, devolviendo la opcion elegida y una distribucion calibrada.
- Clasificacion de texto (pipeline text-classification) orientada a seleccion de acciones.
- Calibracion de confianza medida con Expected Calibration Error (ECE) y Brier score.
- Razonamiento probabilistico de baja latencia (System 1), sin cadena de pensamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible (el modelo es de un solo paso).
- Capacidades multilingues: solo ingles (en).
- Capacidades especiales: enmascaramiento dinamico de logits para numero variable de opciones; salida con esquema estricto (100% de validez estricta en JevBench).

## Casos de uso

- Triaje de incidencias en produccion: dado un contexto de alerta (por ejemplo, CPU al 100% y pool de conexiones agotado) y un conjunto de acciones posibles, el modelo devuelve la accion mas probable con una probabilidad calibrada, lo que permite automatizar la primera respuesta ante incidentes.
- Enrutamiento de peticiones: clasificar una consulta entrante en una de N categorias o colas de atencion, usando la distribucion de probabilidad para derivar a un humano cuando la confianza es baja.
- Seleccion de acciones en pipelines de CI/CD: dado el estado de un build y un conjunto de remediaciones posibles (reintentar, revertir, escalar), el modelo elige la accion con menor latencia que un LLM generativo.
- Decisiones de negocio con umbral de confianza: en scoring de riesgo o aprobacion de operaciones, la calibracion (ECE 0,022 en easy) permite fijar umbrales de derivacion a revision manual.
- Asistencia a operadores en Apple Silicon: al ejecutarse en MLX con 2,53 GB, puede desplegarse localmente en un Mac para tareas de decision offline o con requisitos de privacidad.
- Evaluacion comparativa de politicas de decision: al ofrecer distribuciones calibradas, sirve para comparar heuristicas o politicas en simulaciones antes de desplegarlas en produccion.
- Clasificacion de intenciones en asistentes de voz o texto: con contexto corto y opciones fijas, la latencia de 320 ms p50 en M2 es compatible con interaccion en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). JevBench Public: 231 tareas oficiales (easy 48, original 72, hard 111).

| Variante / hardware | Disco (GB) | easy Acc | easy ECE | original Acc | original ECE | original Paraphrase | hard Acc | hard Brier | original p50 (ms) |
|---|---|---|---|---|---|---|---|---|---|
| L25 bf16 (RTX 5090) | 6,19 | 100,00% | 0,0221 | 80,56% | 0,0428 | no disponible | 44,14% | no disponible | 18,1 |
| L25-MLX-4bit (Apple M2) | 1,76 | 100,00% | 0,0423 | 80,56% | 0,0723 | 88,9% | 44,14% | 0,6905 | 301,7 |
| L25-ONNX-Q4 (WebGPU / ORT) | 1,96 | 100,00% | 0,0413 | 79,17% | 0,0463 | 86,1% | 42,34% | 0,7108 | 209,0 (CUDA) |
| L25-MLX-6bit (Apple M2) | 2,53 | 100,00% | 0,0220 | 80,56% | 0,0596 | 83,3% | 41,44% | 0,7670 | 320,5 |
| L25-MLX-8bit (Apple M2) | 3,30 | 100,00% | 0,0224 | 80,56% | 0,0444 | 83,3% | 41,44% | 0,7861 | 453,1 |
| L25-MLX-3bit (Apple M2) | 1,38 | 97,92% | 0,1598 | 72,22% | 0,1888 | 77,8% | 36,04% | 0,6868 | 284,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: 2,79 GB de pico en GPU en Apple M2 para la variante de 6 bits; el repo ocupa 2,53 GB en disco.
- GPU recomendadas: Apple Silicon (M2 o superior) es el objetivo nativo via MLX. Para CUDA, la variante bf16 L25 requiere 6,19 GB y alcanza 18,1 ms p50 en una RTX 5090; existen variantes 4 y 8 bits para CUDA.
- Cabe en GPU de consumo: si, en Apple Silicon con al menos 8 GB de memoria unificada; en CUDA, las variantes de 4 y 8 bits estan pensadas para GPUs de consumo.
- Opciones de despliegue: MLX / mlx-lm (nativo), ONNX Runtime y WebGPU para la variante Q4 (navegador), y variantes CUDA para servidores. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 320,5 ms p50 en original sobre Apple M2 (6 bits); 301,7 ms con 4 bits; 453,1 ms con 8 bits; 18,1 ms en RTX 5090 con bf16. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench easy Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-MLX-6bit (este) | 3,30 B | no disponible | 100,00% | apache-2.0 | MLX, Apple Silicon |
| jevma-4-E2B-it-L25-MLX-4bit | no disponible | no disponible | 100,00% | apache-2.0 | MLX, Apple Silicon |
| jevma-4-E2B-it-L25 (bf16) | no disponible | no disponible | 100,00% | apache-2.0 | CUDA |
| jevma-4-E2B-it-L25-ONNX-Q4 | no disponible | no disponible | 100,00% | apache-2.0 | WebGPU / ORT |

No se dispone de datos de benchmarks de modelos de terceros (por ejemplo, clasificadores genericos o LLM generativos) en la informacion proporcionada, por lo que la comparativa se limita a variantes de la misma familia.

## Limitaciones y advertencias

- Modelo especializado: no es un generador de texto conversacional; solo produce decisiones entre opciones predefinidas.
- Solo ingles: no soporta castellano ni otros idiomas.
- Riesgo de alucinacion: aunque la salida esta restringida a opciones, la calibracion puede degradarse fuera de la distribucion de JevBench; el ECE en hard no se publica y el Brier en hard es 0,7670, lo que indica calibracion pobre en tareas dificiles.
- Rendimiento en hard limitado: 41,44% de acierto en JevBench hard, insuficiente para decisiones de alto riesgo sin supervision.
- Contexto maximo no documentado: se desconoce la ventana efectiva; no se recomienda usarlo con contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de google/gemma-4-E2B-it conviene revisar los terminos de Gemma aplicables al modelo base.
- Dependencia de hardware: la variante MLX esta pensada para Apple Silicon; en otras plataformas requiere conversion o el uso de las variantes CUDA/ONNX.
- Resultados no verificados: los benchmarks son declarados por el autor y no han sido validados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-6bit
- Modelo base (bf16): https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Variante MLX 4 bits: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-4bit
- Variante MLX 8 bits: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-8bit
- Variante MLX 3 bits: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-3bit
- Variante ONNX Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-ONNX-Q4
- Familia L35 original: https://huggingface.co/p-hoep/jevma-4-E2B-it
- Modelo base de Google: https://huggingface.co/google/gemma-4-E2B-it
- Demo en HF Space: https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo en Cloudflare: https://jevma-playground.pages.dev
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Todos los modelos Jevma: https://huggingface.co/p-hoep
- Benchmark JevBench: https://github.com/fstandhartinger/jevbench
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
