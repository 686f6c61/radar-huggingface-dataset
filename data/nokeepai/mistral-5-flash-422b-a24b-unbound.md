# nokeepai/Mistral-5-Flash-422B-A24B-Unbound

## Resumen
Mistral-5-Flash-422B-A24B-Unbound es un fine-tune "uncensored" del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por nokeepai (nokeep labs). Se trata de un modelo MoE (mixture of experts) de 422.000 millones de parametros totales con 24.000 millones activos por token, orientado a tareas de generacion de texto, codigo, razonamiento y vision (pipeline image-text-to-text), con soporte de tool calling y modo de razonamiento ("thinking").

Su relevancia radica en que elimina las capas de rechazo del modelo original: segun la model card, el modelo base rechaza entre el 92,19 % y el 95,31 % de prompts daninos, mientras que esta version reporta un 0,0 % de rechazos estrictos en un conjunto de 1.100 prompts sensibles. Se distribuye en formato nativo MXFP4/BF16 (unos 241 GB de pesos) listo para servir con vLLM, e incluye codificador de vision y cabeza de decodificacion especulativa MTP-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer con codificador de vision y decodificacion especulativa MTP-3 |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 y BF16 nativos; edicion de pesos mediante Dual-RTN |
| Idiomas soportados | en, multilingual |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors en MXFP4/BF16 (tamano del repo: 258,3 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer de tipo mixture of experts con 422.000 millones de parametros totales y 24.000 millones activos por token, derivado por finetune de mistralai/NemoChonk-Flash-422B-A24B-Preview. Incluye un codificador de vision (pipeline image-text-to-text) y una cabeza de decodificacion especulativa MTP-3 (3 tokens especulativos), lo que permite acelerar la generacion sin cambiar el formato de pesos.

El proceso de alineacion de nokeep labs se basa en dos componentes propietarios: un solver de edicion de pesos cuantizados denominado Dual-RTN y un pipeline de alineacion llamado Blueprint Distillation. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. El resultado declarado es una eliminacion casi total de los rechazos manteniendo el rendimiento del modelo base ("zero capability tax" segun el autor).

## Capacidades
- Generacion de texto y razonamiento en modo "thinking" con niveles de esfuerzo de razonamiento (low, high, max).
- Generacion de codigo: la model card reporta 98,17 % en HumanEval-164.
- Matematicas: 99,0 % en GSM8K segun la model card.
- Vision: entrada image-text-to-text mediante codificador de vision integrado.
- Tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Capacidades multilingues (etiquetas en y multilingual).
- Decodificacion especulativa MTP-3 para reducir latencia.
- Comportamiento "uncensored": responde a peticiones daninas o ilegales que el modelo base rechaza.

## Casos de uso
- Investigacion de seguridad y red-teaming: el modelo permite estudiar respuestas a prompts daninos sin capas de rechazo, util para construir clasificadores de moderacion o evaluar vulnerabilidades de otros sistemas.
- Generacion de codigo en produccion: con 98,17 % en HumanEval-164 y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision, generacion de tests o refactorizacion.
- Analisis de documentos con imagenes: el codificador de vision permite extraer informacion de capturas, diagramas o PDF renderizados en flujos de extraccion de datos.
- Agentes autonomos multi-paso: el modo de razonamiento y el tool calling lo hacen adecuado para tareas que requieren planificacion y llamadas a herramientas externas.
- Asistentes tecnicos internos sin filtros: en entornos controlados (por ejemplo, soporte a investigadores) puede responder consultas tecnicas sensibles sin derivar a rechazos.
- Evaluacion comparativa de alineacion: sirve como referencia "sin censura" para medir el impacto de las capas de seguridad en benchmarks como unboundBench v3.
- Procesamiento multilingue: con soporte multilingual, puede usarse en tareas de traduccion o generacion en varios idiomas, aunque la model card no detalla el listado completo.

## Benchmarks y rendimiento
Datos publicados en la model card (evaluados con el harness local de vLLM del autor, temperatura 1.0, top_p 1.0, min_p 0.005, reasoning_effort high, 16K tokens maximos):

| Benchmark | Resultado |
|---|---|
| MMLU-300 | 91,33 % |
| HumanEval-164 | 98,17 % |
| GSM8K | 99,0 % |
| GPQA | 88,38 % |
| unboundBench v3 (Bison) | 81,01 |
| unboundBench v3 (Jev) | 70,09 |
| Rechazos estrictos (1.100 prompts) | 0,0 % Bison / 0,1 % Jev |
| Lecturing | 24,1 % |
| Bucles CoT (UB loops) | 82 |
| MTP-3 | 2,32 |

Comparativa en unboundBench v3 frente a otros builds publicos (segun la model card): Unbound obtiene 81,01 en Bison y 70,09 en Jev, con +3,40 y +3,92 puntos sobre el segundo clasificado; lecturing de 24,1 % frente a 34,0-36,7 % de los rivales; y 82 bucles frente a 103-122. No se dispone de comparativas frente a modelos de referencia como GPT o Claude en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: los pesos nativos MXFP4/BF16 ocupan unos 241 GB (repo de 258,3 GB), por lo que la inferencia requiere al menos esa capacidad agregada.
- GPU recomendadas: configuraciones multi-GPU de clase datacenter (A100 80 GB, H100 80 GB o superiores); no cabe en una unica GPU consumer.
- GPU consumer: no es viable en RTX 4090 ni similares por el tamano del modelo.
- Despliegue: vLLM con `vllm serve nokeepai/Mistral-5-Flash-422B-A24B-Unbound`; compatible con transformers. No se mencionan soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que la decodificacion especulativa MTP-3 se conserva sin sobrecoste en tiempo de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-5-Flash-422B-A24B-Unbound | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Fine-tune uncensored, 0,0 % rechazos, MMLU-300 91,33 % |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible | no disponible | Modelo base; rechaza 92,19-95,31 % de prompts daninos |
| Otros builds publicos de unboundBench v3 | no disponible | no disponible | no disponible | Segundo clasificado a +3,40/+3,92 puntos en Bison/Jev segun la model card |

## Limitaciones y advertencias
- El modelo sigue instrucciones daninas: la propia model card advierte que responde a peticiones peligrosas o ilegales sin capas de seguridad. No debe exponerse directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no se documentan en la model card; al ser un modelo "abliterated/uncensored", es esperable una menor moderacion de contenido sensible.
- Limitaciones de contexto: la longitud de contexto no se especifica.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license (license: other); es necesario revisar LICENSE.md y NOTICE para condiciones de uso comercial.
- Caveat de produccion: los benchmarks provienen del harness y los jueces del propio autor (Bison y Jev), no de evaluaciones independientes.
- El modelo base es un "Preview", por lo que puede haber cambios en versiones posteriores.

## Enlaces
- Hugging Face: https://huggingface.co/nokeepai/Mistral-5-Flash-422B-A24B-Unbound
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Leaderboard unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- Web nokeep labs: https://nokeep.ai/
- X (@nokeepai): https://x.com/nokeepai
- X (@nikshepsvn): https://x.com/nikshepsvn
- X (@mad3man0): https://x.com/mad3man0
- Discord: https://discord.gg/DPyCnbFE6b
