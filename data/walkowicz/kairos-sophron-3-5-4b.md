# Walkowicz/kairos-sophron-3.5-4b

## Resumen

Kairos Sophron 3.5 · 4B (GGUF) es un ajuste fino especializado en ingenieria de software del modelo base nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, publicado por el usuario Walkowicz en Hugging Face. Su proposito es asistir en tareas de edicion de codigo, generacion de codigo limpio y verificacion de cambios, con un enfoque quirurgico sobre repositorios existentes y soporte bilingue ingles/portugues de Brasil (etiquetado como pt y en).

El modelo se entren既 mediante un pipeline en tres etapas sin destilacion, combinando SFT de doble modo (r=32, tbptl=2), DPO de alto contraste y GRPO RLVR con siete verificadores de ejecucion. La arquitectura subyacente es un nGPT recurrente (looped nGPT) con escalado de profundidad recurrente en k = 1, 2 y 4, y almacenamiento en cache KV con la variante last_loop.

Es relevante ahora porque incluye capacidades poco habituales en modelos de 4B: biomarcas de abstenicon calibrada (evita inventar cuando no sabe), cuantizacion GGUF generada con imatrix bilingue acelerada por GPU y proteccion Archeion, ademas de distribucion lista para llama.cpp y Ollama. El tamano del repositorio es de 15,5 GB, con 3.975.229.440 parametros en los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nGPT recurrente (Dory1.0-4B, looped nGPT) con escalado de profundidad k = 1, 2, 4 |
| Parametros totales | 3.975.229.440 (~3,98 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion imatrix bilingue; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles y portugues de Brasil (pt, en) |
| Licencia | openmdw-1.1 (Other, con enlace a openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (repo aloja binarios GGUF); version MLX disponible en repo separado |

## Arquitectura y entrenamiento

El modelo parte de nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, un transformer de tipo nGPT (normalized GPT) con recursion: la misma bloque de atencion/MLP se aplica varias veces, con profundidad recurrente configurable en k = 1, 2 o 4. Incorpora cache KV optimizado con last_loop, que evita recomputar iteraciones intermedias durante la decodificacion autoregresiva. La innovacion principal frente al base es el ajuste fino en tres fases: SFT de doble modo con LoRA recurrente (rango 32, tbptl=2), seguido de DPO de alto contraste para reducir respuestas alucinadas y, finalmente, GRPO RLVR donde se evaluan las respuestas con siete verificadores de ejecucion. El resultado es un modelo orientado a abstenerse cuando la probabilidad de exito es baja, en lugar de generar codigo plausible pero incorrecto.

No se dispone de datos publicos del dataset de entrenamiento (numero de tokens, composicion o proporcion de licencias). La model card remite al archivo DATASET_CARD.md del repositorio para la trazabilidad completa. Tampoco se documenta el contexto maximo efectivo ni la ventana de entrenamiento, aunque la etiqueta de pipeline es text-generation y el formato conversacional esta soportado.

## Capacidades

- Generacion y edicion de codigo en ingles y portugues de Brasil, orientada a escribir codigo limpio y cambios quirurgicos sobre repositorios existentes.
- Verificacion de cambios: el pipeline de RLVR con siete verificadores sugiere capacidad de comprobar propiedades del codigo generado durante la inferencia, no solo generarlo.
- Abstenicion calibrada: el modelo esta entrenado para declarar incertidumbre o no responder cuando no tiene evidencia suficiente, lo que reduce alucinaciones en tareas de codigo.
- Razonamiento recursivo ajustable: k = 1, 2 o 4 profundidades, lo que permite equilibrar coste y calidad.
- Soporte de conversaciones multi-turno (etiqueta conversational), con formato compatible con endpoints tipo API.
- Cuantizacion GGUF protegida (Archeion) y con imatrix bilingue, lista para llama.cpp y Ollama.
- Capacidades de llamada a herramientas y agentes: no disponibles de forma explicita en la informacion proporcionada.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Revision de pull requests en CI: el modelo puede analizar el diff de un PR y proponer correcciones concretas, gracias a su entrenamiento especifico en code-editing y verificacion de cambios. Su abstenicion calibrada reduce el riesgo de sugerencias inventadas.
- Generacion de codigo limpio en pipelines internos: integrado via llama.cpp u Ollama, puede servir como primer estadio de generacion de funciones y tests unitarios con formato y estilo consistentes.
- Asistente bilingue para equipos luso-brasilenos e internacionales: soporta ingles y portugues de Brasil de forma nativa, lo que encaja en equipos repartidos entre ambos idiomas sin perder calidad en las instrucciones.
- Migracion y refactorizacion asistida: con profundidad recurrente k = 4 puede procesar cambios mas complejos; con k = 1 es adecuado para tareas rapidas de edicion local en ficheros concretos.
- Bot de atencion al desarrollador integrado en IDEs: su formato conversacional y su capacidad de abstenerse cuando no esta seguro lo hacen util en autocompletado asistido sin generar sugerencias daninas.
- Herramientas de evaluacion de codigo en investigacion: al estar disponible en GGUF e imatrix, puede desplegarse en estaciones de trabajo modestas para experimentos de RLVR o evaluacion de calidad de codigo en un dominio acotado.
- Despliegue en portatiles Apple Silicon: existe una edicion MLX en Walkowicz/kairos-sophron-3.5-4b-mlx para ejecucion local sin GPU dedicada.

## Benchmarks y rendimiento

Los datos publicados en la model card son escasos y especificos:

| Benchmark | Resultado | Notas |
|---|---|---|
| Clean-Code Gate (suite_v1) | 26 / 40 (65,0%) | k = 4: 26/40 semantico; held-out 16/20 (80,0%) |
| AA-Omniscience (Full 300) | 70,8% | Acc 4,0%, abstencion 68,0% (frente al 0% de la version 3.0) |
| IFBench Strict (Full 300) | 28,7% (86/300) | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparaciones con modelos de la misma categoria en la informacion disponible. El autor remite a BENCHMARK.md para la auditoria completa.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos GGUF de 4B, se espera que las cuantizaciones Q4 y Q5 quepan en 4-6 GB de VRAM; cuantizaciones Q8 en torno a 6-8 GB. Estas cifras son estimaciones derivadas del tamano del modelo, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) deberia poder ejecutar las cuantizaciones GGUF mas compactas. Para cuantizaciones de mayor precision o k = 4, se recomienda RTX 4090 o superiores.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB o mas para cuantizaciones GGUF; en Apple Silicon existe edicion MLX.
- Opciones de despliegue: llama.cpp, Ollama (etiquetas explicitas en el repo), endpoints compatibles con API, y MLX para Apple Silicon. vLLM y TGI no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles. El modo de profundidad k = 1 sera mas rapido que k = 4; el autor sugiere k = 4 para tareas mas complejas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kairos Sophron 3.5 · 4B | ~3,98 B | no disponible | openmdw-1.1 | GGUF, MLX, llama.cpp, Ollama |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 | 4 B | no disponible | no disponible en la informacion | BF16 |
| Modelos de 4B orientados a codigo (por ejemplo, Qwen2.5-Coder-3B/7B, DeepSeek-Coder-1.3B) | 1,3-7 B | 32k-128k (varia) | Apache 2.0 en modelos abiertos tipicos | GGUF, safetensors |

La comparativa detallada con modelos equivalentes no esta disponible en la informacion proporcionada. El modelo base del que parte (Nemotron-Labs-Dory1.0-4B) es el punto de referencia mas directo: Kairos Sophron anade ajuste fino orientado a ingenieria de software, abstenicion calibrada y cuantizacion GGUF protegida.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. La especializacion en codigo y en ingles/portugues de Brasil implica un rendimiento previsiblemente inferior fuera de esos dominios e idiomas.
- Riesgo de alucinacion: reducido intencionadamente por el entrenamiento con abstenicion calibrada, pero no eliminado. En AA-Omniscience la precision real es del 4,0% con un 68,0% de absteniciones, lo que indica que el modelo acierta poco cuando responde.
- Limitaciones de contexto: la longitud de contexto no esta documentada. No se recomienda asumir ventanas largas sin verificar el maximo declarado en la model card o en el config del repositorio.
- Restricciones de licencia: openmdw-1.1 (Other). Antes de uso comercial es imprescindible revisar los terminos en openmdw.ai/license/1-1/ y confirmar que no imponen restricciones adicionales sobre el modelo base derivado.
- Caveats para produccion: IFBench Strict es bajo (28,7%), por lo que las instrucciones complejas de multiples restricciones pueden no cumplirse de forma fiable. La etiqueta region:us y el tamano del repo (15,5 GB) implican que las cuantizaciones GGUF abarcan varios niveles; conviene descargar solo el archivo GGUF adecuado para el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b
- Edicion MLX: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b-mlx
- Benchmark completo: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b/blob/main/BENCHMARK.md
- Dataset card y procedencia: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b/blob/main/DATASET_CARD.md
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Articulo relacionado (tag arxiv en el repo): https://arxiv.org/abs/2312.12450
