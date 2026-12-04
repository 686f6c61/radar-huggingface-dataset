# p-hoep/jevma-4-E2B-it-L25-MLX-4bit

## Resumen

Jevma-4-E2B-it-L25-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (MLX) de un modelo de decision probabilistica de un solo paso, desarrollado por el autor independiente p-hoep. El modelo parte de `google/gemma-4-E2B-it` (licencia Apache 2.0), al que se poda a un decodificador text-only `Gemma4TextModel` de 25 capas y se le anade una cabeza de decision MLP de dos capas en float32 (`1536 → 512 → 10`) con enmascaramiento dinamico de logits para entre 2 y 10 opciones. No es un modelo generativo de texto libre: es un clasificador calibrado que, dado un contexto y un conjunto de opciones, devuelve una distribucion de probabilidad sobre ellas.

La propuesta encaja en la categoria de "System 1" o razonamiento probabilistico de baja latencia: en lugar de generar cadenas de razonamiento largas, el modelo emite una unica pasada forward y produce una decision calibrada. El autor lo presenta como el valor por defecto recomendado para Apple Silicon, con 1,76 GB en disco y un pico de 2,03 GB de memoria Metal, y afirma que iguala al modelo completo en bf16 sobre RTX 5090 en el benchmark oficial JevBench (100,0 % en `easy`, 80,56 % en `original`, 44,14 % en `hard`).

El modelo tiene 3.303.875.865 parametros totales segun los safetensors y un pipeline declarado de `text-classification`. Su relevancia actual radica en explorar un nicho poco cubierto: decisiones calibradas y de baja latencia en local (portatiles Apple Silicon, navegador via ONNX), en contraste con los LLM generativos de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder `Gemma4TextModel` podado a 25 capas, text-only, con cabeza MLP `DecisionHead` (1536 → 512 → 10) en float32 |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); la familia incluye variantes 3-bit, 6-bit, 8-bit, bf16 y ONNX Q4 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un decodificador transformer derivado de Gemma 4 E2B, podado a 25 capas y restringido a texto (se elimina la torre multimodal del modelo original). Sobre la salida del decodificador se acopla una cabeza MLP de dos capas en float32 (`1536 → 512 → 10`) que proyecta el estado oculto a un maximo de 10 logits; un enmascaramiento dinamico recorta esos logits al numero real de opciones de cada consulta, de modo que el modelo puede resolver elecciones entre 2 y 10 alternativas sin reentrenar la cabeza. La variante aqui descrita aplica cuantizacion de pesos en 4 bits para el runtime MLX de Apple.

El autor declara que el modelo se entreno sobre el corpus `SargeDev/jev-distill-corpus-v3`, un dataset de destilacion orientado a decisiones probabilisticas, aunque la model card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica principal es la combinacion de poda de capas (de 35 a 25), salida calibrada con ECE y Brier reportados, y una arquitectura de "una sola pasada" que evita la generacion autoregresiva. El autor menciona tambien la etiqueta "early-exit" en los tags, si bien la model card no describe el mecanismo con detalle.

## Capacidades

- Decision probabilistica calibrada entre 2 y 10 opciones discretas, con distribucion de probabilidad sobre las alternativas.
- Clasificacion de texto orientada a toma de decisiones (pipeline `text-classification`).
- Calibracion explicita: el autor reporta Expected Calibration Error (ECE) y Brier score en JevBench.
- Inferencia de una sola pasada, sin generacion autoregresiva ni cadenas de razonamiento.
- Soporte de contexto en ingles; no se declaran capacidades multilingues.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo thinking.
- Ejecucion local en Apple Silicon via MLX, con variantes para CUDA (bf16, 8-bit, 4-bit) y navegador (ONNX Q4 / WebGPU).

## Casos de uso

- Triaje de alertas en operaciones: dado un contexto de incidente (por ejemplo, CPU al 100 % en la replica primaria y pool de conexiones agotado) y un conjunto de acciones candidatas, el modelo devuelve la probabilidad de cada accion. La latencia de 301,7 ms en M2 permite integrarlo en bucles de monitorizacion.
- Enrutamiento de tickets de soporte: clasificar una incidencia entrante entre categorias predefinidas (facturacion, red, acceso, etc.) con una probabilidad calibrada que permita umbrales de derivacion automatica a humanos.
- Moderacion de contenido con umbral de confianza: elegir entre "permitir", "revisar" o "bloquear" y usar el ECE reportado (0,0423 en `easy`) para fijar umbrales operativos.
- Seleccion de respuesta en pipelines RAG: dado un contexto recuperado y varias respuestas candidatas generadas por otro modelo, elegir la mas probable sin coste de generacion adicional.
- Decisión en dispositivos Apple Silicon sin conexion: aplicaciones de escritorio o moviles que necesitan clasificar localmente con 1,76 GB en disco y 2,03 GB de pico de memoria Metal, sin enviar datos a la nube.
- Decisión en navegador: la variante ONNX Q4 de la misma familia (1,96 GB) permite ejecutar el mismo tipo de decision en Chrome, Edge o Safari via WebGPU, util para demos y herramientas internas sin backend.
- Automatizacion de politicas en CI/CD: elegir entre acciones como "desplegar", "revertir" o "esperar" a partir de un contexto de build, con probabilidades calibradas para decidir si se requiere aprobacion humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en JevBench Public (no verificados de forma independiente). La tabla compara la variante MLX-4bit con el modelo base bf16 en RTX 5090 y con otras cuantizaciones de la misma familia.

| Variante / hardware | Disco (GB) | `easy` Acc | `easy` ECE | `original` Acc | `original` ECE | `original` parafraseo | `hard` Acc | `hard` Brier | p50 `original` (ms) |
|---|---|---|---|---|---|---|---|---|---|
| L25 bf16 (RTX 5090) | 6,19 | 100,00 % | 0,0221 | 80,56 % | 0,0428 | no disponible | 44,14 % | no disponible | 18,1 |
| L25-MLX-4bit (Apple M2) | 1,76 | 100,00 % | 0,0423 | 80,56 % | 0,0723 | 88,9 % | 44,14 % | 0,6905 | 301,7 |
| L25-ONNX-Q4 (WebGPU/ORT) | 1,96 | 100,00 % | 0,0413 | 79,17 % | 0,0463 | 86,1 % | 42,34 % | 0,7108 | 209,0 (CUDA) |
| L25-MLX-6bit (Apple M2) | 2,53 | 100,00 % | 0,0220 | 80,56 % | 0,0596 | 83,3 % | 41,44 % | 0,7670 | 320,5 |
| L25-MLX-8bit (Apple M2) | 3,30 | 100,00 % | 0,0224 | 80,56 % | 0,0444 | 83,3 % | 41,44 % | 0,7861 | 453,1 |
| L25-MLX-3bit (Apple M2) | 1,38 | 97,92 % | 0,1598 | 72,22 % | 0,1888 | 77,8 % | 36,04 % | 0,6868 | 284,5 |

El autor reporta 231 tareas publicas en total (48 `easy`, 72 `original`, 111 `hard`) y 0 fallos de validacion estricta de esquema. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 1,76 GB en disco y 2,03 GB de pico de memoria GPU Metal en Apple M2 para esta variante 4-bit.
- Apple Silicon: variante recomendada por el autor para macOS con MLX (`mlx`, `mlx-lm`).
- GPU NVIDIA: la familia incluye variantes bf16 (6,19 GB), 8-bit y 4-bit para CUDA; el autor reporta 18,1 ms p50 en RTX 5090 con bf16.
- GPU de consumo: cabe en Apple Silicon de gama M1/M2/M3/M4; no se especifican requisitos minimos de memoria unificada.
- Despliegue: MLX y `mlx-lm`; la familia incluye ONNX Runtime / WebGPU para navegador y variantes CUDA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 301,7 ms p50 declarados en Apple M2 para la tarea `original`; 18,1 ms en RTX 5090 con bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-MLX-4bit | 3,30 B | no disponible | Decision probabilistica calibrada, 1 pasada | apache-2.0 | Hugging Face, MLX, ONNX (familia) |
| jevma-4-E2B-it-L25 (bf16, CUDA) | 3,30 B | no disponible | Misma arquitectura, sin cuantizar | apache-2.0 | Hugging Face, CUDA |
| google/gemma-4-E2B-it (base) | no disponible en la informacion | no disponible | LLM generativo multimodal | Apache 2.0 (segun la model card) | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de decision de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un LLM generativo; solo produce una distribucion sobre opciones predefinidas (2 a 10). No sirve para generar texto libre.
- Solo ingles: la model card declara unicamente `en`; no hay soporte multilingue documentado.
- Rendimiento limitado en tareas dificiles: 44,14 % de accuracy en `hard` y Brier de 0,6905, lo que indica calibracion degradada en casos complejos.
- La cuantizacion 4-bit empeora el ECE respecto a bf16 (0,0723 frente a 0,0428 en `original`); si la calibracion es critica, valorar 6-bit u 8-bit.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es Gemma 4 de Google y conviene revisar los terminos de uso de Gemma vigentes.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de sobreconfianza en decisiones: el ECE de 0,0723 en `original` implica desviaciones de calibracion no triviales.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluacion independiente.
- Modelo con muy poca traccion (4 descargas, 0 likes en el momento de la consulta); no hay evidencia de uso en produccion.
- Dependencia del runtime MLX: no es portable a CUDA sin usar otra variante de la familia.
- No se documenta longitud de contexto, por lo que no se puede garantizar el comportamiento con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-4bit
- Modelo base (L25 bf16): https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Modelo original Gemma 4 E2B: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Demo en HF Space: https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo en Cloudflare: https://jevma-playground.pages.dev
- Benchmark JevBench: https://github.com/fstandhartinger/jevbench
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Todos los modelos del autor: https://huggingface.co/p-hoep
