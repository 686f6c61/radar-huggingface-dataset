# WhiteMoonsoil-OmegaLab/omega-1b-5b-lookup-head-w8a8

## Resumen

Omega-1B mixed W8A8 es un checkpoint cuantizado en INT8 mixto del modelo Omega-1B Base, desarrollado por WhiteMoonsoil-OmegaLab. Se trata de un modelo de lenguaje recurrente basado en la arquitectura Tranquillitatis (静海), entrenado con 5.000 millones de tokens y sin fase de SFT (supervised fine-tuning). El checkpoint incorpora una corrección mediante lookup head y tres matrices de salida cuantizadas en W8A8, manteniendo un estado recurrente de 2.048 bytes por stream.

El modelo destaca por su enfoque en decodificación de alta velocidad: en una RTX PRO 6000 Blackwell Server Edition alcanzó 1.994,6 tokens de salida por segundo, y en una RTX 5070 Ti Laptop GPU entre 841,7 y 930,2 tokens por segundo con un tiempo hasta el primer token de 101,02 ms. Es relevante porque demuestra que una arquitectura recurrente cuantizada en INT8 puede competir en throughput con modelos transformer convencionales, con una huella de estado muy reducida (2 KB por stream).

La información pública es limitada: los pesos se mantienen privados, no se especifican parámetros totales, licencia ni idiomas soportados, y el modelo no tiene descargas ni likes en Hugging Face en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente (Tranquillitatis / 静海), con lookup correction y tres matrices de salida W8A8 |
| Parametros totales | no disponible (el nombre sugiere ~1B, no confirmado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (estado recurrente de 2.048 bytes por stream) |
| Tipos de cuantizacion | INT8 mixto (W8A8 en tres matrices de salida) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (pesos privados; runtime con SHA-256 `350efb86d182e07e1dd33f7117d68852b8631ba889fccea7cdce24d8d8e41d1d`; verificación ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura recurrente Tranquillitatis (静海), que sustituye la atención cuadrática de los transformers por un estado recurrente compacto de 2.048 bytes por stream. El checkpoint corresponde a Omega-1B Base, entrenado con 5.000 millones de tokens y sin SFT, lo que implica que es un modelo base sin alineamiento por instrucciones. Sobre esa base se aplica una corrección mediante lookup head y se cuantizan tres matrices de salida en W8A8 (activaciones y pesos en INT8).

No se dispone de información sobre la composición del dataset de entrenamiento, el uso de RLHF o DPO, ni innovaciones adicionales como decodificación especulativa. La verificación de calidad lingüística se realizó sobre 192 pares mínimos BLiMP filtrados por BabyLM en ocho fenómenos: la variante INT8 mixta prefirió la oración gramatical en 140/192 pares (72,9%), frente a 138/192 (71,9%) del control pre-cuantización. Además, una comprobación separada con ONNX Runtime en CPU coincidió con la referencia CUDA cuantizada en 128/128 elecciones greedy de token.

## Capacidades

- Generación de texto autoregresiva en modo streaming con decodificación greedy.
- Razonamiento de un solo paso limitado por ser un modelo base sin SFT (no se ha verificado seguimiento de instrucciones).
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo thinking: no disponible.
- Verificación de calidad lingüística limitada mediante BLiMP (72,9% de preferencia gramatical en el subconjunto evaluado).

## Casos de uso

- Decodificación de alta velocidad en servidores: el modelo alcanza 1.994,6 tokens/s en una RTX PRO 6000 Blackwell Server Edition, lo que lo hace adecuado para servicios de generación de texto con requisitos de throughput elevados y baja latencia (101 ms hasta el primer token en portátil).
- Inferencia en portátiles con GPU consumer: con 841,7–930,2 tokens/s en una RTX 5070 Ti Laptop GPU, puede ejecutarse localmente para prototipado y aplicaciones interactivas sin depender de la nube.
- Despliegue en CPU mediante ONNX Runtime: la verificación 128/128 frente a la referencia CUDA indica que el modelo es portable a entornos sin GPU, útil para edge computing o entornos con restricciones de hardware.
- Investigación en arquitecturas recurrentes: al ser un modelo base con estado de 2 KB por stream, sirve para estudiar eficiencia de memoria y comparar arquitecturas recurrentes frente a transformers en tareas de lenguaje.
- Evaluación de cuantización INT8: el checkpoint permite comparar el impacto de W8A8 en calidad lingüística (72,9% frente a 71,9% del control) y en velocidad, como referencia para pipelines de cuantización.
- Streaming de texto en tiempo real: el modo de decodificación greedy con streaming y el bajo tiempo hasta el primer token lo hacen apto para aplicaciones que requieren respuesta incremental, como autocompletado o generación continua.
- Benchmarking de hardware: el modelo se ha usado en pruebas comparativas de LocalMaxxing (ranking 1/11 en un snapshot filtrado), por lo que puede emplearse como carga de trabajo de referencia para medir rendimiento de GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Throughput de salida (RTX PRO 6000 Blackwell Server Edition) | 1.994,6 tok/s | INT8 mixto, batch 1 |
| Ranking LocalMaxxing | 1/11 | Snapshot filtrado del 9 de diciembre de 2026 (filtro parameter-size-1, batch 1, GPU discreta, 96 GB) |
| Throughput de salida (RTX 5070 Ti Laptop GPU) | 930,2 / 899,9 / 841,7 tok/s | Tres pruebas consecutivas, batch 1, greedy streaming, 5 peticiones de 256 tokens |
| Time to first token (RTX 5070 Ti Laptop GPU) | 101,02 ms | Mediana de las tres pruebas |
| Throughput tras generación continua de 1 minuto | 435,5 tok/s | RTX 5070 Ti Laptop GPU |
| BLiMP (192 pares mínimos, 8 fenómenos) | 140/192 (72,9%) | Variante INT8 mixta |
| BLiMP control pre-cuantización | 138/192 (71,9%) | Control |
| Consistencia ONNX Runtime CPU vs CUDA cuantizado | 128/128 elecciones greedy | Estado recurrente de 2.048 bytes por stream |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de ~1B parámetros en INT8 sugiere del orden de 1–2 GB de pesos, más el estado recurrente de 2.048 bytes por stream.
- GPU recomendadas: RTX PRO 6000 Blackwell Server Edition (medido a 1.994,6 tok/s) y RTX 5070 Ti Laptop GPU (medido a 841,7–930,2 tok/s).
- Cabe en GPU consumer: sí, según las mediciones en RTX 5070 Ti Laptop GPU con PyTorch CUDA en Windows.
- Opciones de despliegue: PyTorch CUDA (Windows) y ONNX Runtime en CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 101,02 ms hasta el primer token y 841,7–930,2 tok/s en portátil; 1.994,6 tok/s en servidor; 435,5 tok/s tras un minuto de generación continua.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos alternativos: la información proporcionada no incluye parámetros totales, contexto, licencia ni benchmarks estándar de este modelo, y no se citan modelos comparables en la documentación. La única referencia comparativa es el ranking LocalMaxxing (1/11 en un snapshot filtrado), que no detalla los modelos competidores.

## Limitaciones y advertencias

- Modelo base sin SFT: no ha sido alineado para seguir instrucciones, por lo que su comportamiento en tareas conversacionales o de agente no está garantizado.
- Pesos privados: el checkpoint no es descargable públicamente; solo se distribuye el runtime con un SHA-256 concreto, lo que limita la reproducibilidad y la auditoría.
- Licencia no disponible: no se especifican términos de uso comercial, por lo que no debe asumirse permiso para producción sin confirmación del autor.
- Idiomas no disponibles: no se documenta qué lenguas soporta ni su calidad fuera del inglés (los tests BLiMP son en inglés).
- Riesgo de alucinación: no evaluado; al ser un modelo base de 5B tokens de entrenamiento, la cobertura factual es limitada.
- Contexto no documentado: el estado recurrente de 2.048 bytes por stream no equivale a una ventana de contexto tradicional; no se indica la longitud efectiva de contexto.
- Evaluación lingüística limitada: el 72,9% en BLiMP se obtuvo sobre un subconjunto de 192 pares en ocho fenómenos, insuficiente para conclusiones generales.
- Rendimiento variable: el throughput cae de ~900 tok/s a 435,5 tok/s tras un minuto de generación continua en portátil, lo que sugiere degradación térmica o de caché.
- Fecha del modelo: el checkpoint está fechado en diciembre de 2026 y el informe asociado (edición pública 1.1) cubre checkpoints de continuación de 6B y 10B tokens cuyas mediciones no aplican a este modelo de 5B tokens.

## Enlaces

- Hugging Face: https://huggingface.co/WhiteMoonsoil-OmegaLab/omega-1b-5b-lookup-head-w8a8
- Terminología del proyecto: https://github.com/l2694923722-hash/omega-streaming-results#project-terminology
- Informe bilingüe Omega-1B (edición pública 1.1): https://doi.org/10.5281/zenodo.25222934
- Informe de benchmarks y tabla de ranking: https://github.com/l2694923722-hash/omega-streaming-results/blob/main/omega-benchmarks-2026-12-09.md
- Ejecución oficial en LocalMaxxing: https://www.localmaxxing.com/en/runs/cmxefq0d00031px01ofachbsa
- Datos de benchmarks: https://huggingface.co/datasets/WhiteMoonsoil-OmegaLab/omega-1b-streaming-results/blob/main/omega-benchmarks-2026-12-09.json
