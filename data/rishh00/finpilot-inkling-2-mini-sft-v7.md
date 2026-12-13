# Rishh00/finpilot-inkling-2-mini-sft-v7

## Resumen

FinPilot v7 es un adaptador LoRA de atención (attention LoRA) construido sobre el modelo base Inkling-2-Mini de Thinking Machines Lab, desarrollado por el equipo de Rishh00 (liderado por @Rish-it) para la competición WhiteCircle Halo (`ft-inkling`). El adaptador añade al modelo base capacidades específicas de finanzas: uso de calculadora y formateo de moneda india (INR), orientadas a tareas de razonamiento financiero y respuesta a preguntas sobre informes.

El entrenamiento se realizó con Halo 1.3.0, con rango 16, alpha 32, semilla 34 y una tasa de aprendizaje máxima de 3e-5 durante 150 pasos sobre 5.708 ejemplos, continuando el trabajo del adaptador v6. El adaptador se publica bajo licencia Apache-2.0, aunque el modelo base Inkling-2-Mini mantiene su propia licencia. El repositorio tiene un tamaño de 0,0 GB, lo que es coherente con un adaptador LoRA de pequeño tamaño en lugar de un modelo completo.

La relevancia del modelo es acotada: se trata de un adaptador experimental de competición, no de un modelo de producción generalista. Su interés principal reside en la metodología de evaluación (comparaciones emparejadas con modelos financieros como DianJin-R1-7B, Fin-R1 y Fino1-14B) y en su enfoque de tool calling con calculadora para tareas de FinQA, TAT-QA y ConvFinQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de atención sobre transformer (modelo base Inkling-2-Mini) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no especifica cifra en la información) |
| Parametros activos | No disponible (no es MoE según la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (adaptador); el modelo base y materiales de terceros conservan sus licencias |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atención aplicado sobre Inkling-2-Mini en la revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. Se entrenó con Halo 1.3.0 (Halo Hopper 1.3.0 para reproducción) con rango 16, alpha 32, semilla 34 y pico de learning rate de 3e-5 durante 150 pasos sobre 5.708 ejemplos. El pipeline de Halo lanza trabajos, ejecuta sondas de checkpoint, exporta adaptadores y evalúa modelos; el entrenador de Halo realiza el fine-tuning. El adaptador continúa el trabajo del v6.

Los datos de entrenamiento provienen del dataset `Rishh00/finpilot-sft-v7-data` (bundle de reconstrucción que excluye tablas FinTabNet y filas de informes derivadas). Se usaron modelos profesor en la generación de datos: DeepSeek-V4-Pro-0813 vía Baseten (123 filas retenidas en v7) y Qwen3.8-27B vía Nebius Token Factory (121 filas retenidas en v7), además de un bake-off de 40 muestras vía OpenRouter. El entrenamiento principal se realizó en H200 (Modal y HF Jobs). No se especifica en la información el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Uso de calculadora como herramienta (tool calling) para operaciones aritméticas en contextos financieros.
- Formateo de moneda india (INR) en las respuestas.
- Razonamiento financiero y respuesta a preguntas sobre informes (FinQA, TAT-QA, ConvFinQA).
- Tool calling evaluado con BFCL v4 (subconjunto oficial): 1.240/1.390 (89,2%) frente a 919/1.390 (66,1%) del modelo base.
- Capacidad de modo thinking desactivable (las evaluaciones de India usaron thinking off).
- Capacidades multilingües: no disponibles en la información (el foco es India y finanzas en inglés).
- Capacidades de visión o audio: no disponibles en la información.

## Casos de uso

- Asistente educativo de cálculo financiero: el adaptador añade uso de calculadora, por lo que puede resolver operaciones aritméticas paso a paso en contextos de informes financieros, adecuado para entornos de formación donde se requiere mostrar el cálculo.
- Extracción y respuesta sobre informes financieros: entrenado y evaluado en FinQA, TAT-QA y ConvFinQA, puede responder preguntas numéricas sobre tablas y textos de informes cuando se le proporciona la herramienta de calculadora.
- Formateo de importes en rupias indias: útil en aplicaciones dirigidas al mercado indio que necesitan presentar cifras en INR de forma consistente.
- Evaluación de pipelines de tool calling: sirve como referencia para comparar estrategias de function calling en dominios financieros frente a modelos como Fin-R1 o DianJin-R1-7B.
- Prototipado de agentes financieros multi-paso: el adaptador demuestra integración de herramientas externas (calculadora) en flujos de razonamiento, replicable con el stack Halo.
- Investigación en fine-tuning con LoRA de atención: el adaptador y sus artefactos de reconstrucción permiten reproducir el entrenamiento y estudiar el efecto de LoRA de rango 16 sobre un modelo base pequeño.
- Auditoría de seguridad en respuestas financieras: el equipo reporta auditorías de consejo personal inapropiado (24 respuestas v7 frente a 10 del base), lo que permite usar el modelo como caso de estudio en filtrado de consejos financieros.

## Benchmarks y rendimiento

| Evaluacion | Semilla de items | Resultado v7 | Base |
|---|---:|---|---|
| India held-out calculator, batch 16 | 3 | 200/200 | 166/200 (en cada una de tres ejecuciones) |
| G1 strict global holdout (`ccf13dba`) | 9101 | 479/600 (Common 188/250, US 132/150, EU/UK 72/100, India 87/100) | No disponible (timeout) |
| Pool empaquetado BFCL v4 + FinQA/TAT-QA/ConvFinQA con calculadora | 33 | 1.692/2.018 | No disponible |
| BFCL v4 subconjunto oficial | 33 | 1.240/1.390 (89,2%) | 919/1.390 (66,1%) |
| Seis holdouts de departamento | 27 | 221/240 | No disponible |
| Pool fresco India/BFCL/FinQA/TAT-QA/ConvFinQA | 9131 | 214/254 | 124/254 |
| Diagnóstico finanzas sin herramientas (628 items) | — | 380/628 | 194/628 |
| Comparaciones emparejadas entre pares (7 tareas, 3 modelos) | 33 / 3 | 21/21 victorias tras corrección Holm | — |

El estudio entre pares comparó DianJin-R1-7B (`2c22344c`), Fin-R1 (`026768c4`) y Fino1-14B (`391bfcff`) sobre 1.456 items por modelo (FinQA 256, TAT-QA 256, ConvFinQA 116 con y sin calculadora, más India 200). La referencia India de v7 usó batch 8 y pasó 199/200. Las configuraciones de serving y plantillas difirieron entre modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al ser un adaptador LoRA, requiere cargar el modelo base Inkling-2-Mini más el adaptador. El tamaño del adaptador es despreciable (repo de 0,0 GB).
- GPU utilizadas en evaluación: una H200 con thinking off para las ejecuciones de India batch 16.
- GPU recomendadas: H200 (usada en entrenamiento y evaluación); no se especifican otras.
- Cabe en GPU consumer: no disponible en la información.
- Opciones de despliegue: el pipeline propio `finpilot.eval_agent` (con `--model`, `--adapter`, `--thinking off`, `--batch-size`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el estudio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinPilot v7 (adaptador) | No disponible (LoRA sobre Inkling-2-Mini) | No disponible | 21/21 victorias emparejadas tras Holm | Apache-2.0 | Hugging Face |
| DianJin-R1-7B | 7B | No disponible | Comparado en 1.456 items | No disponible | Repo `2c22344c` |
| Fin-R1 | No disponible | No disponible | Comparado en 1.456 items | No disponible | Repo `026768c4` |
| Fino1-14B | 14B | No disponible | Comparado en 1.456 items | No disponible | Repo `391bfcff` |

La comparación entre pares se realizó con configuraciones de serving y plantillas distintas, lo que limita la comparabilidad directa. No se dispone de cifras desglosadas por modelo en la información proporcionada.

## Limitaciones y advertencias

- El modelo base Inkling-2-Mini y materiales de terceros conservan sus propias licencias; la Apache-2.0 solo cubre el adaptador, el código original de FinPilot, los artefactos de reconstrucción y el archivo de sesiones.
- El bundle de reconstrucción excluye tablas FinTabNet y filas de informes derivadas, por lo que no reproduce el dataset completo.
- White Circle marcó consejo personal inapropiado en 24 respuestas de v7 frente a 10 del base: el adaptador puede dar consejos financieros inadecuados.
- Puede cometer errores numéricos; requiere las implementaciones de herramientas de FinPilot para funcionar correctamente.
- Los datos de validación comparten contextos de informes con el entrenamiento, lo que puede inflar los resultados.
- Las filas de G1, pool empaquetado y departamentos del modelo base no tienen puntuación válida (timeout el 13 de diciembre), por lo que esas comparaciones son solo de v7.
- Las configuraciones de serving y plantillas difirieron entre modelos en el estudio entre pares, lo que introduce sesgo de comparación.
- No hay información sobre sesgos, idiomas soportados ni calidad fuera del dominio financiero indio.
- El repositorio no tiene descargas ni likes y el pipeline no está definido: es un artefacto de competición, no un modelo validado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rishh00/finpilot-inkling-2-mini-sft-v7
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de reconstrucción: https://huggingface.co/datasets/Rishh00/finpilot-sft-v7-data
- Archivo de sesiones: https://huggingface.co/datasets/Rishh00/finpilot-trajectories
- Fork público de Halo (rama work): https://github.com/Rish-it/halo/tree/work
- Resultados India repetidos: https://github.com/Rish-it/halo/blob/work/competition/results/india-repeats.json
- Resultados de evaluación v7: https://github.com/Rish-it/halo/blob/work/competition/results/v7-evaluation.json
- Notas de release: https://github.com/Rish-it/halo/blob/work/competition/RELEASE.md
- Halo 1.3.0: https://github.com/whitecircle/halo
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
