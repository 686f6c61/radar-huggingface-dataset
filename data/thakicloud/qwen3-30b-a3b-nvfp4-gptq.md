# ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ

## Resumen

ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ es una version cuantizada a NVFP4 (4 bits en pesos y activaciones) del modelo MoE Qwen/Qwen3-30B-A3B, desarrollado por Qwen (Alibaba) y cuantizado por ThakiCloud. El checkpoint reduce el tamano en disco de 56,89 GB (bf16) a 18,11 GB, una factor de 3,14x, manteniendo el rendimiento en MMLU practicamente identico al original.

La cuantizacion se realizo con llm-compressor mediante GPTQ oneshot sobre 1.024 muestras de calibracion. La relevancia de esta publicacion reside en que ThakiCloud publica en paralelo una variante RTN (round-to-nearest) con el mismo bit width, lo que permite comparar directamente que aporta la receta GPTQ: aproximadamente 1 punto porcentual de MMLU a cambio de 23.730 s frente a 5.271 s de tiempo de cuantizacion.

El modelo esta disenado para servirse en GPUs Blackwell (B200, SM100) con el backend nativo FLASHINFER_TRTLLM de vLLM, donde sienta las bases de FP4 en hardware. Es importante senalar que en Hopper (H100/H200) no hay tensor cores FP4 y vLLM recurre a emulacion, lo que segun el autor reduce el rendimiento respecto a bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | no disponible (30B segun el nombre del modelo base; no verificado) |
| Parametros activos | no disponible (3B segun el nombre del modelo base; no verificado) |
| Longitud de contexto | no disponible para este checkpoint (configuracion recomendada de servicio: 8192 tokens con `--max-model-len`) |
| Tipos de cuantizacion | NVFP4 (4 bits en pesos y activaciones), GPTQ oneshot con llm-compressor, formato compressed-tensors |
| Idiomas soportados | ingles y coreano (segun la model card); otros idiomas no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano en disco | 18,11 GB (frente a 56,89 GB en bf16) |
| Motor de inferencia recomendado | vLLM 0.27.1 o superior |
| Hardware objetivo | NVIDIA Blackwell (B200, SM100); en Hopper usa emulacion Marlin |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen3-30B-A3B, que es un transformer de tipo Mixture of Experts (etiqueta `qwen3_moe`). El autor no documenta en la model card detalles sobre tokens de entrenamiento, composicion del dataset ni si el modelo base empeleo RLHF o DPO, por lo que esos datos figuran como no disponibles en esta ficha.

La innovacion tecnica relevante de este checkpoint es el proceso de cuantizacion. Se aplico GPTQ oneshot mediante llm-compressor sobre 1.024 muestras de calibracion, produce pesos y activaciones a 4 bits en formato NVFP4 (que incluye una escala float de bloque ademas de los valores FP4). La cuantizacion GPTQ requiere 23.730 s de computo, frente a los 5.271 s de la variante RTN del mismo tamano. En hardware Blackwell, vLLM ejecuta este checkpoint mediante el backend FLASHINFER_TRTLLM NvFp4 MoE, sin aviso de fallback a emulacion. El autor advierte expresamente que en Hopper (H200/H100) no existe soporte nativo de FP4 y vLLM emplea emulacion Marlin (weight-only), con un rendimiento medido de aproximadamente 0,85x respecto a bf16 en un modelo distinto al de esta ficha.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, segun la model card.
- Razonamiento y matematicas: evaluado con GSM8K-CoT en modo generativo 8-shot, con resultado de 0,8878 (estricto) en H200 y 0,8946/0,8961 en B200.
- Conocimiento general: evaluado con MMLU (loglikelihood, n=14.042), con resultado de 0,7743 en H200 y 0,7643 en B200.
- Soporte de tool calling / function calling y agentes: no evaluado ni declarado en la model card. Se indica como no disponible.
- Capacidades multilingues: solo se declaran ingles y coreano; no se ha medido el rendimiento en otros idiomas.
- Modo thinking: no declarado en la model card. No disponible.
- Vision y audio: no disponible.
- Ejecucion en vLLM: compatible con el pipeline `text-generation` y con endpoints compatibles, segun las etiquetas del repositorio.

## Casos de uso

- Servicio de generacion de texto en produccion sobre Blackwell: el checkpoint permite desplegar Qwen3-30B-A3B con vLLM (`vllm serve ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ --max-model-len 8192`) consumiendo 18,11 GB frente a 56,89 GB en bf16, lo que permite alojarlo en una unica B200 con menos presion de memoria y con backend nativo FLASHINFER_TRTLLM.
- Evaluacion de cuantizacion GPTQ frente a RTN: al existir una variante RTN espejo publicada por el mismo autor con igual tamano y bit width, este checkpoint sirve como referencia para decidir si la diferencia de aproximadamente 1 punto en MMLU justifica 5,1 horas adicionales de cuantizacion.
- Razonamiento aritmetico y problemas de palabras: el resultado de GSM8K-CoT estricto (0,8878 en H200, 0,8946-0,8961 en B200) permite usar el modelo en tareas de resolucion de problemas matematicos con cadena de pensamiento, con la cautela de que las diferencias frente a bf16 no son estadisticamente separables del ruido de muestreo.
- Inferencia con restricciones de VRAM en centros de datos con B200: el formato NVFP4 con backend nativo busca optimizar el consumo energetico de decodificacion; el autor reporta 46,8 tok/J para la variante RTN frente a 27,4 tok/J para bf16 en una carga decode-dominant (con la advertencia de que la saturacion del GPU no era completa).
- Prototipado de pipelines de IA generativa en ingles y coreano: el modelo declara soporte para ambos idiomas, por lo que es adecuado para asistentes conversacionales o generacion de contenido en estos idiomas, si bien el rendimiento especifico por idioma no ha sido medido.
- Referencia para investigacion en cuantizacion FP4: la publicacion de dos recetas (GPTQ y RTN) con metricas medidas bajo el mismo GPU, motor y harness (H200, vLLM 0.27.1, lm-eval 0.4.12, conjuntos completos, sin `--limit`) facilita la reproducibilidad de estudios sobre cuantizacion a 4 bits en modelos MoE.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card. Todas las filas se ejecutaron sobre el mismo hardware, motor y harness, por lo que las columnas son comparables entre si.

Mediciones en H200 (Hopper, vLLM 0.27.1, lm-eval 0.4.12, conjuntos completos, 1 ejecucion por build):

| Build | Receta | Tamano | MMLU | GSM8K (estricto) |
|---|---|---|---|---|
| Qwen/Qwen3-30B-A3B (bf16) | — | 56,89 GB | 0,7779 | 0,8741 |
| ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ | llm-compressor, GPTQ | 18,11 GB | 0,7743 (-0,36 pp) | 0,8878 |
| ThakiCloud/Qwen3-30B-A3B-NVFP4-RTN | llm-compressor, RTN | 18,11 GB | 0,7676 (-1,03 pp) | 0,8999 |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | RTN | 16,88 GB | 0,7675 (-1,04 pp) | 0,8939 |

Correccion publicada por el autor el 2026-12-14: las filas anteriores se etiquetaron en su momento como ejecutadas en B200, pero se realizaron en H200. Al remedir en una B200 (SM100, backend FLASHINFER_TRTLLM NVFP4 MoE, vllm-openai v0.27.1, lm-eval 0.4.12, 2 ejecuciones por build):

| Build | MMLU (B200) | GSM8K-CoT estricto (B200) |
|---|---|---|
| bf16 | 0,7779 | 0,8757 |
| GPTQ (este checkpoint) | 0,7643 | 0,8946 / 0,8961 |
| RTN | 0,7619 | 0,8438 |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | 0,7611 | 0,8954 |

El autor anota un error estandar del harness de +/-0,0034 en MMLU. En Blackwell, GPTQ queda 1,36 pp por debajo de bf16 y 0,24 pp por encima de RTN. Los valores z en H200 tratan las ejecuciones como independientes, lo que el autor considera conservador porque el conjunto de evaluacion es compartido.

Consumo energetico (single B200, carga decode-dominant, solo GPU, host y refrigeracion excluidos):

| Build | tok/J |
|---|---|
| bf16 | 27,4 |
| RTN NVFP4 | 46,8 |

El autor advierte que en esa ejecucion el throughput no estaba saturado (utilizacion de GPU entre 54 % y 85 %, prompts de 29 tokens) y retira cualquier afirmacion de throughput basada en ella.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 18,1 GB; el autor no publica una cifra de VRAM de inferencia. Como referencia, el peso del checkpoint es de 18,11 GB y en bf16 ascendia a 56,89 GB.
- GPU objetivo: NVIDIA Blackwell (B200, SM100) con backend FLASHINFER_TRTLLM NVFP4 MoE en vLLM 0.27.1. Verificado sin aviso de fallback a emulacion.
- Hopper (H100/H200): vLLM recurre a emulacion Marlin (weight-only). El autor reporta que la emulacion rendia aproximadamente 0,85x respecto a bf16 en un modelo distinto (Qwen3.6-27B denso, H200 NVL), y no recomienda NVFP4 en SM90, donde la opcion que gana es FP8.
- Guias de consumo y tarjetas de consumo (RTX 4090, etc.): no disponible en la informacion proporcionada. El checkpoint esta pensado para Blackwell y no se documenta soporte en otras arquitecturas.
- Despliegue: vLLM (`vllm serve ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ --max-model-len 8192`). No se documenta despliegue en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible de forma fiable. El autor retira expresamente las afirmaciones de throughput de sus mediciones de consumo por no estar saturadas.
- Comprobacion en el log de servicio: debe aparecer la linea `Using 'FLASHINFER_TRTLLM' NvFp4 MoE backend`. Si aparece MARLIN o un aviso de falta de soporte nativo, se esta midiendo emulacion, no FP4.

## Comparativa con modelos similares

| Modelo | Tamano en disco | MMLU (H200) | MMLU (B200) | GSM8K estricto (H200) | Receta | Licencia |
|---|---|---|---|---|---|---|
| Qwen/Qwen3-30B-A3B (bf16) | 56,89 GB | 0,7779 | 0,7779 | 0,8741 | — | Apache 2.0 (modelo base) |
| ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ | 18,11 GB | 0,7743 | 0,7643 | 0,8878 | GPTQ | Apache 2.0 |
| ThakiCloud/Qwen3-30B-A3B-NVFP4-RTN | 18,11 GB | 0,7676 | 0,7619 | 0,8999 | RTN | Apache 2.0 |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | 16,88 GB | 0,7675 | 0,7611 | 0,8939 | RTN | no disponible en la informacion proporcionada |

Notas: en H200, la brecha MMLU del checkpoint GPTQ frente a bf16 es de -0,36 pp (z = -0,8, considerada estadisticamente indistinguible por el autor) y frente a RTN de aproximadamente 1 pp. El autor reproduce el modelo de RedHatAI con su RTN propio hasta 0,01 pp de MMLU, lo que usaron para concluir que la receta de RedHatAI es RTN y no GPTQ.

## Limitaciones y advertencias

- Restriccion de hardware: el soporte nativo FP4 es solo para Blackwell (SM100). En Hopper el checkpoint se ejecuta mediante emulacion Marlin, mas lenta que bf16 (aproximadamente 0,85x en un modelo distinto). NVFP4 no es una ventaja de velocidad en SM90; el autor recomienda FP8 en esa generacion.
- Diferencia de calidad en Blackwell: en B200, el MMLU de GPTQ es 1,36 pp inferior al de bf16 (0,7643 frente a 0,7779), y solo 0,24 pp por encima de RTN. Las afirmaciones de "estadisticamente indistinguible" aplican solo a las ejecuciones en H200.
- GSM8K no debe interpretarse como mejora: el autor senala que el GSM8K superior al bf16 en todos los builds de 4 bits no es separable del ruido de muestreo (z entre 1,1 y 2,1 sobre 1.319 muestras generativas). La afirmacion defendible es ausencia de degradacion medible en GSM8K.
- Evaluacion incompleta: no se han evaluado codigo, capacidades multilingues ni comportamiento en contexto largo. Cualquier uso en esos ambitos carece de validacion por parte del autor.
- Idiomas: solo se declaran ingles y coreano. No hay datos de rendimiento por idioma.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card. Se aplican los sesgos heredados del modelo base Qwen3-30B-A3B y el riesgo generico de alucinacion en modelos de lenguaje, que no se ha medido para este checkpoint.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-30B-A3B para confirmar la compatibilidad.
- Naturaleza experimental del ecosistema FP4: el propio autor documenta una correccion de etiquetado de hardware (H200 frente a B200) en versiones anteriores de la model card, lo que sugiere que las cifras pueden cambiar conforme se validen nuevos backends y versiones de vLLM.
- Reproducibilidad dependiente del motor: las metricas dependen de vLLM 0.27.1 y lm-eval 0.4.12. Versiones distintas del motor pueden resolver el kernel de forma distinta (emulacion frente a nativo) y cambiar tanto rendimiento como resultados.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Variante RTN del mismo autor: https://huggingface.co/ThakiCloud/Qwen3-30B-A3B-NVFP4-RTN
- Modelo comparable de RedHatAI: https://huggingface.co/RedHatAI/Qwen3-30B-A3B-NVFP4
- Repositorio llm-compressor (mencionado en la model card): no se proporciona URL en la informacion disponible
- vLLM (motor de inferencia recomendado): no se proporciona URL en la informacion disponible
- Articulos, blogs y demos: no disponible en la informacion proporcionada
