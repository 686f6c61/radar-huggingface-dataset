# SZLHOLDINGS/KHIPU-R2

## Resumen

KHIPU-R2 es un adaptador QLoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, orientado a un experimento de reentrenamiento de abstención (*abstain-retrain*). El repositorio se presenta explícitamente como un artefacto de investigación (*research-only*, *proposal-only*, *governed-agent*) con las puertas de publicación y autonomía cerradas (`publication_eligible: false`, `autonomy_eligible: false`). No es un modelo nuevo entrenado desde cero, sino un ajuste fino de bajo rango sobre un checkpoint ya existente.

El interés técnico del artefacto reside en su trazabilidad: la model card documenta recibos de entrenamiento, evaluación y fusión (`training_receipt.json`, `eval_measured.json`, `eval_verified_2026-09-13.json`, `merge_receipt.json`) con hashes SHA-256, además de un pasaporte de evidencia con revisión fechada. El resultado de abstención registrado es de 3/6, que el propio autor declara explícitamente como no superado. El repositorio incluye tanto el adaptador LoRA como un checkpoint fusionado en precisión completa (`model.safetensors` + `config.json`), aunque el adaptador es el artefacto de referencia para todas las cifras.

Su relevancia es limitada para producción: se trata de un experimento de gobernanza de agentes y abstención con documentación exhaustiva, no de un modelo con cualificación de rendimiento independiente. El tamaño del repositorio es de 0,1 GB y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-1.5B-Instruct) con adaptador QLoRA/LoRA (PEFT) |
| Parametros totales | No disponible (el recuento de parámetros del Hub no está verificado; el modelo base es Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | QLoRA (cuantización durante el entrenamiento del adaptador); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT y checkpoint fusionado `model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador QLoRA de bajo rango sobre Qwen/Qwen2.5-1.5B-Instruct, cargado mediante la librería PEFT. El repositorio incluye además un checkpoint fusionado en precisión completa obtenido mediante una fusión en CPU del adaptador sobre su base declarada, documentada en `merge_receipt.json`. La model card advierte que la referencia de base en el momento de la fusión no constituye una identidad inmutable y que el checkpoint fusionado no cuenta con una cualificación separada en held-out.

El entrenamiento se enmarca en un experimento de reentrenamiento de abstención (*abstain-retrain*) con un identificador de trabajo (`job_id: 6a91bf11984507d9db4ea104`) y un error previo registrado (`job_prior_error: 6a91ba2c45686a1580c12020`). La documentación declara `evals: MEASURED`, `weights: AVAILABLE` y `gpu: UNAVAILABLE`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card subraya que la pérdida de entrenamiento no equivale a rendimiento en held-out y que un recibo copiado no cualifica una cuantización ni un checkpoint fusionado.

## Capacidades

- Generación de texto en inglés sobre la base de Qwen2.5-1.5B-Instruct.
- Comportamiento de abstención entrenado explícitamente (resultado registrado: 3/6, no superado).
- Encuadre como agente gobernado (*governed-agent*) y *proposal-only*: el artefacto está pensado para proponer, no para actuar de forma autónoma.
- Capacidades heredadas del modelo base (razonamiento, código, matemáticas, tool calling) no están verificadas ni cualificadas en este adaptador.
- No se declara soporte de visión, audio, modo de razonamiento extendido ni etiquetas think en la información disponible.
- Multilingüismo: limitado al inglés según el campo `language`.

## Casos de uso

- Investigación sobre abstención en agentes: el adaptador sirve como caso de estudio reproducible para medir cuándo un modelo declina responder; los recibos con hash permiten auditar el experimento, aunque el resultado 3/6 no alcanza un umbral de aprobación.
- Auditoría de artefactos de IA: el pasaporte de evidencia y los ficheros JSON con SHA-256 permiten practicar flujos de verificación de integridad documental en pipelines de gobernanza.
- Prototipado de agentes con política *proposal-only*: útil para diseñar sistemas donde el modelo solo genera propuestas sujetas a revisión humana, dado que `autonomy_eligible` es falso.
- Evaluación comparativa de adaptadores LoRA: el repositorio ofrece un ejemplo completo de adaptador PEFT con checkpoint fusionado, útil para estudiar el proceso de fusión y sus limitaciones de cualificación.
- Docencia y formación en trazabilidad de modelos: los recibos de entrenamiento, evaluación y fusión constituyen material didáctico sobre evidencia reproducible en publicaciones de modelos.
- Experimentos de bajo coste en GPU de consumo: al partir de un modelo de 1,5B con adaptador LoRA, es viable ejecutar pruebas locales, siempre con la advertencia de que no hay cualificación de rendimiento para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica registrada es la tasa de abstención de 3/6, que el autor declara explícitamente como no superada y que no constituye una puerta de aprobación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El Hub advierte que no se debe inferir el tamaño de pesos ni la VRAM a partir del recuento de parámetros sin verificar. Como referencia del modelo base (Qwen2.5-1.5B-Instruct), un checkpoint de 1,5B en FP16 ocuparía del orden de 3 GB de pesos, pero este dato no está confirmado para el artefacto.
- GPU recomendadas: no disponible. La model card declara `gpu: UNAVAILABLE` en los metadatos del trabajo.
- GPU de consumo: no confirmado; el tamaño del repositorio (0,1 GB) sugiere que el adaptador es ligero, pero el checkpoint fusionado en precisión completa puede ser mayor.
- Opciones de despliegue: el adaptador es compatible con PEFT; el checkpoint fusionado es cargable con `transformers`. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KHIPU-R2 (adaptador sobre Qwen2.5-1.5B-Instruct) | No disponible (base 1,5B) | No disponible | Abstención 3/6; sin benchmarks publicados | Apache 2.0 | Hugging Face, research-only |
| Qwen2.5-1.5B-Instruct (modelo base) | 1,5B | No disponible en esta ficha | Benchmarks publicados por el autor del base (no incluidos aquí) | Apache 2.0 | Hugging Face |
| SZL-Khipu-1.5B (artefacto previo del mismo autor) | No disponible | No disponible | No disponible | No disponible | Hugging Face; KHIPU-R2 no lo reemplaza |

La comparación con alternativas de la misma categoría (adaptadores de abstención) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefacto exclusivamente de investigación: `publication_eligible: false` y `autonomy_eligible: false`; no está cualificado para uso en producción.
- El resultado de abstención registrado es 3/6 y el propio autor indica que no supera la puerta de evaluación.
- El checkpoint fusionado carece de cualificación separada en held-out; el adaptador es el único artefacto de referencia para las cifras.
- La referencia de base en el momento de la fusión no es una identidad inmutable.
- No se han descargado pesos ni ejecutado evaluaciones en la revisión documentada; la verificación de bytes de pesos y la identidad de firmantes independientes no están cubiertas.
- La pérdida de entrenamiento no equivale a rendimiento en held-out; la evidencia ausente no debe interpretarse como puntuación cero.
- Idioma limitado al inglés; no se declara soporte multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero las restricciones declaradas por el autor (research-only, proposal-only) deben respetarse como condición de uso del artefacto.
- Compatibilidad con proveedores de inferencia: se solicitó soporte el 4 de octubre de 2026, sin proveedor listado en la observación fechada del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/KHIPU-R2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Command Lab (Space): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Fuente canónica (GitHub): https://github.com/szl-holdings/szl-forge/tree/main/khipu-r2
- Evidencia revisada (README): https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu-r2/card/README.md
- Snapshot inmutable del repositorio: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/tree/3a698a0f9a96eb80c38b11a77e114f318f6e4820
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/raw/3a698a0f9a96eb80c38b11a77e114f318f6e4820/training_receipt.json
- Evaluación medida: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/raw/3a698a0f9a96eb80c38b11a77e114f318f6e4820/eval_measured.json
- Evaluación verificada (2026-09-13): https://huggingface.co/SZLHOLDINGS/KHIPU-R2/raw/3a698a0f9a96eb80c38b11a77e114f318f6e4820/eval_verified_2026-09-13.json
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/raw/3a698a0f9a96eb80c38b11a77e114f318f6e4820/merge_receipt.json
- Discusión de soporte de proveedores: https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/12786
