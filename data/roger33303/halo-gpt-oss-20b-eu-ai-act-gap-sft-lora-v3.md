# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3 es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario roger33303 en el contexto de la competición White Circle Halo (track `ft-gpt-oss`). El modelo está especializado en la evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): recibe la documentacion de un sistema de IA, razona en su canal de analisis sobre si el sistema es de alto riesgo conforme al articulo 6 y que requisitos le aplican, y devuelve un informe JSON estricto con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).

El metodo sigue la etapa SFT de Deliberative Alignment: el modelo aprende a razonar sobre las reglas antes de responder, empleando etiquetas think para el canal de deliberacion. Se trata de un experimento superado (superseded): forma parte de las 10 ejecuciones SFT detras de la entrada del autor en la competicion, y el modelo finalmente enviado fue la v5 Charlie. Aun asi, la ficha documenta una variante concreta con interes tecnico por su enfoque de alineamiento deliberativo aplicado a razonamiento legal y su formato de salida estructurado.

El modelo base gpt-oss-20b es un transformer de tipo mixture-of-experts (MoE) de OpenAI con licencia Apache 2.0, lo que permite uso comercial. El adaptador anade un LoRA de rango 64 sobre atencion y expertos, con entrenamiento del router mediante bias_update, y se distribuye como repositorio PEFT con pesos safetensors y una version fusionada en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base gpt-oss-20b) con adaptador LoRA |
| Parametros totales | no disponible (el base gpt-oss-20b es de 20B nominales; el adaptador LoRA anade un subconjunto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye BF16 fusionado y adaptador PEFT) |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA y modelo fusionado BF16 en `merged/checkpoint-150/`) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, un transformer con capas de mezcla de expertos (MoE) segun la nomenclatura del base. Sobre el se aplica un adaptador LoRA de rango 64 y alpha 128 sobre las capas de atencion y los expertos, con el router entrenado mediante bias_update. El ajuste se realizo con la libreria Halo 1.3.0 sobre 2 GPU H200 (job HF Jobs `6b141499`), con learning rate 5e-5 y seleccion del checkpoint-150 por menor perdida de evaluacion (0.6015).

Los datos de entrenamiento provienen de charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix (tag v1.0.0), que combina ejemplos de evaluacion de brechas del EU AI Act con filas de chat general tomadas de las respuestas del modelo base. Estas filas de chat se anadieron para corregir el bucle degenerativo observado en la v2; el bucle se detuvo, pero la v3 no supero a la v2 en el split de evaluacion (0.860 frente a 0.871), por lo que nunca se ejecuto sobre el split de test. El enfoque metodologico es la etapa SFT de Deliberative Alignment (arXiv 2412.16339): el modelo aprende a razonar sobre las reglas en su canal de analisis antes de emitir la respuesta final en JSON estricto.

## Capacidades

- Generacion de texto y razonamiento deliberativo sobre normativa: analiza documentacion de sistemas de IA y razona sobre el Reglamento (UE) 2024/1689.
- Clasificacion de riesgo conforme al articulo 6 del EU AI Act (sistema de alto riesgo o no).
- Evaluacion de brechas de cumplimiento con salida JSON estricta y un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).
- Razonamiento multi-paso mediante etiquetas think en el canal de analisis.
- Capacidades generales de chat heredadas del base gpt-oss-20b (se anadieron filas de chat general en el entrenamiento).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Auditoria interna de cumplimiento del EU AI Act: el modelo recibe la documentacion de un sistema de IA y devuelve un informe JSON con el estado de cada requisito, lo que permite integrar el resultado en un pipeline de governance automatizado.
- Triaje de sistemas de IA de alto riesgo: clasifica segun el articulo 6 y determina que requisitos aplican, util para equipos legales que deben priorizar revisiones.
- Generacion de informes de brechas estructurados: la salida JSON estricta facilita su consumo por herramientas de reporting y dashboards de compliance.
- Asistencia a equipos de privacidad y legal tech: como primer borrador de evaluacion que un jurista humano revisa, reduciendo el tiempo de analisis inicial.
- Formacion y simulacion: permite generar casos de evaluacion y respuestas de referencia para entrenar a equipos en la aplicacion del reglamento.
- Investigacion en alineamiento deliberativo: sirve como punto de comparacion para estudiar como el razonamiento previo a la respuesta afecta a tareas de razonamiento legal normativo.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card). El task score es una puntuacion determinista del Examiner del autor (JSON valido, estado correcto por requisito, reglas de informe), de 0 a 1, sin juez LLM.

| Metrica | Valor |
|---|---|
| Task score, eval split (EU AI Act Gap Cases) | 0.860 |
| Task score, test split | no ejecutado |
| MMLU validation | no ejecutado |
| MMLU test | no ejecutado |
| AIReg-Bench kappa (120 items) | 0.624 |
| Perdida de evaluacion minima | 0.6015 (checkpoint-150) |

Comparativa con otras ejecuciones del mismo autor (mismo dataset y metodologia):

| Run | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0.411 | 0.896 | 0.840 | 0.744 |
| v2 | 75 | 0.871 | 0.857 | no fiable (bucles) | no ejecutado | -0.286 (3/120 parseados) |
| v3 (este modelo) | 150 | 0.860 | no ejecutado | no ejecutado | no ejecutado | 0.624 |
| v5 Charlie (enviado) | 300 | 0.875 | 0.887 | 0.847 | 0.794 | 0.761 |

Nota del autor: el split de test nunca se entreno, pero se vio durante la seleccion, por lo que sus puntuaciones son algo optimistas.

## Requisitos de hardware

- El adaptador LoRA en si es ligero, pero requiere cargar el modelo base gpt-oss-20b para inferencia.
- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio incluye un modelo fusionado BF16 de gran tamano (73.7 GB en el repo), lo que sugiere despliegue en GPU de datacenter.
- GPU recomendadas: el autor ejecuto evaluacion con vLLM sobre 1x H200; el entrenamiento se hizo sobre 2x H200. Para BF16 se recomienda H100/H200 o A100 de 80 GB.
- Cabe en GPU consumer: no disponible; con cuantizacion del base (p. ej. GGUF) podria intentarse en GPUs de 24 GB, pero no hay datos publicados por el autor.
- Opciones de despliegue: vLLM (usado por el autor, con `--recount_summary`, temperature 0.3, `reasoning_effort` low, max_tokens 16000); llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3 (este) | base 20B + LoRA | no disponible | eval 0.860; AIReg-Bench kappa 0.624 | apache-2.0 | Hugging Face (142 descargas) |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c (mismo autor) | base 20B + LoRA | no disponible | eval 0.875; test 0.887; kappa 0.761 | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B | no disponible | test 0.411; MMLU test 0.840; kappa 0.744 | apache-2.0 | Hugging Face / OpenAI |

No se dispone de comparacion con modelos de razonamiento legal de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo superado: el autor indica explicitamente que la v5 Charlie es la version enviada y que la v3 no supero a la v2 en el split de evaluacion; no debe usarse como referencia de rendimiento final.
- Riesgo de bucles degenerativos: aunque las filas de chat general detuvieron el bucle de la v2, el autor documenta este problema en la familia de ejecuciones; conviene monitorizar salidas largas.
- Rendimiento en tareas generales degradado: no se ejecutaron MMLU ni otras pruebas generales para esta variante, y en ejecuciones cercanas (v4, v6) el MMLU cae respecto al base (p. ej. 0.785/0.760 en v4), lo que sugiere perdida de capacidades generales por el ajuste.
- Riesgo de alucinacion en razonamiento legal: la salida JSON estricta puede dar falsa apariencia de rigor; el modelo no sustituye la revision juridica humana.
- Idioma: solo ingles segun la model card; no apto para documentacion en castellano sin validacion adicional.
- Contexto: longitud no documentada; los casos de documentacion extensa pueden exceder la ventana del base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos del autor deben verificarse por separado; el autor no ofrece garantias de idoneidad para produccion.
- Puntuaciones de test no disponibles para esta variante y, en general, optimistas segun el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset SFT: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix
- Dataset de casos: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup / demo: https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Modelo enviado (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
