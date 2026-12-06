# urakozz/flint-40B-A2.5B-W4A16-g64-AutoRound-GPTQ

## Resumen

Flint 40B-A2.5B es un modelo de lenguaje de tipo mezcla de expertos (MoE) dispersa desarrollado por RecursiveSI, distribuido aquí en una versión cuantizada por el usuario urakozz. La nomenclatura "40B-A2.5B" indica un modelo con aproximadamente 40.000 millones de parámetros totales de los cuales se activan unos 2.500 millones por token, lo que lo sitúa en la categoría de MoE de activación muy dispersa: mucha capacidad almacenada pero un coste computacional por token reducido. La arquitectura consta de 49 capas, 256 expertos y enrutamiento top-6.

Este repositorio concreto no contiene los pesos originales en BF16, sino una cuantización W4A16 (pesos en INT4 simétrico, activaciones en 16 bits) generada con AutoRound de Intel y exportada en formato `auto_round:auto_gptq`. El objetivo es reducir el espacio en disco y la memoria de inferencia manteniendo la calidad del modelo base, lo que permite desplegarlo en hardware más modesto que la versión completa.

Es relevante ahora porque combina dos tendencias: arquitecturas MoE de activación mínima (que abaratan la inferencia por token) y cuantización de 4 bits con calibración consciente de la cuantización (AutoRound), que mitiga la degradación típica de los esquemas GPTQ clásicos. El resultado es un checkpoint de 22,4 GB en disco que puede ejecutarse en GPUs de gama alta de consumo con suficiente VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa, 49 capas, 256 expertos, enrutamiento top-6 |
| Parametros totales | 6.221.131.552 reportados en safetensors (la nomenclatura del modelo indica 40B totales; discrepancia no aclarada en la informacion disponible) |
| Parametros activos | ~2.500 millones por token (según nomenclatura A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16, INT4 simétrico con grupo de tamaño 64, exportado en `auto_round:auto_gptq` |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Flint es un transformer de mezcla de expertos con 49 capas, 256 expertos por capa y enrutamiento top-6, lo que implica que por cada token se activan seis expertos de los 256 disponibles. Las puertas del enrutador de expertos en las capas 2 a 48 se conservan en precisión de 16 bits en esta exportación, un detalle relevante porque el enrutador es especialmente sensible a la cuantización: un error pequeño en la selección de expertos degrada mucho la salida. Mantener las puertas en BF16/FP16 es una práctica habitual en la cuantización de MoE.

El checkpoint es una cuantización post-entrenamiento, no un modelo entrenado desde cero. AutoRound realizó la calibración con 512 muestras del dataset `opencode-instruct` de NVIDIA, longitud de secuencia de 2.048 tokens y 200 iteraciones de optimización, partiendo de pesos fuente en BF16. No hay información en la model card sobre el número de tokens de preentrenamiento, la composición del corpus original, ni si el modelo base recibió RLHF o DPO; la model card únicamente describe el proceso de cuantización.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento (etiquetado como `reasoning` en los tags del repositorio).
- Generación de código, dado que la calibración se hizo con un dataset de instrucciones de código (`opencode-instruct`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local: con 22,4 GB de pesos cuantizados y activación de ~2,5B parámetros por token, el modelo puede ejecutarse en una estación de trabajo con una GPU de 24-48 GB para autocompletado y generación de funciones, aprovechando que la calibración se realizó sobre instrucciones de código.
- Despliegue en servidores con VRAM limitada: al ser una cuantización W4A16, permite servir el modelo en GPUs que no admitirían la versión BF16 completa, reduciendo el coste por instancia en proveedores cloud.
- Prototipado de agentes de razonamiento: el tag `reasoning` sugiere uso en tareas de razonamiento paso a paso; útil para experimentar con pipelines de cadena de pensamiento antes de escalar a modelos mayores.
- Evaluación de la degradación por cuantización: este checkpoint sirve como referencia para medir cuánto pierde el modelo base al pasar a INT4 con AutoRound, comparándolo con el original `RecursiveSI/flint`.
- Generación de documentación técnica y explicaciones de código: el modelo puede redactar comentarios, docstrings y guías a partir de fragmentos de código, dado su ajuste sobre datos de instrucciones de programación.
- Investigación sobre MoE dispersa: con 256 expertos y top-6, es un banco de pruebas para estudiar el comportamiento del enrutamiento bajo cuantización y para experimentos de análisis de activaciones de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 22,4 GB en disco; en VRAM se necesita al menos ese tamaño más overhead de activaciones y caché KV. Con contexto corto, un mínimo práctico de 24 GB es ajustado; 32-48 GB es más seguro para contextos medios.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX A6000 (48 GB). En consumer, RTX 4090 (24 GB) puede funcionar con contexto reducido y sin concurrencia.
- ¿Cabe en consumer GPU? Sí, en RTX 4090/3090 (24 GB) de forma ajustada; en GPUs de 16 GB o menos no es viable sin offloading a CPU/RAM.
- Opciones de despliegue: transformers con soporte de la arquitectura Flint y `trust_remote_code=True`. La compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible; el formato `auto_round:auto_gptq` requiere un runtime que soporte ese empaquetado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| flint-40B-A2.5B-W4A16 (este) | ~40B totales / ~2,5B activos (MoE) | no disponible | Apache 2.0 | Hugging Face |
| RecursiveSI/flint (base) | ~40B totales / ~2,5B activos (MoE) | no disponible | Apache 2.0 | Hugging Face |
| Alternativas MoE de activación baja | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés según el campo `language`; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad factual.
- La cuantización W4A16 introduce degradación respecto al modelo base BF16; no se documenta la magnitud de esa pérdida.
- Discrepancia de parámetros: la nomenclatura indica 40B totales, pero el recuento real de safetensors reporta 6.221.131.552. Conviene verificar el modelo base antes de asumir capacidades.
- Requiere `trust_remote_code=True` y una build de transformers con soporte de la arquitectura Flint; el código remoto debe auditarse antes de ejecutarlo.
- La compatibilidad con frameworks de inferencia populares (vLLM, TGI) no está confirmada; el empaquetado `auto_round:auto_gptq` puede no estar soportado por todos los runtimes.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el repositorio upstream por si impone condiciones adicionales.
- Repositorio con muy poca tracción (95 descargas, 0 likes) y sin validación comunitaria; tratar como experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/urakozz/flint-40B-A2.5B-W4A16-g64-AutoRound-GPTQ
- Modelo base: https://huggingface.co/RecursiveSI/flint
- AutoRound (Intel): https://github.com/intel/auto-round
- Dataset de calibración NVIDIA OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
