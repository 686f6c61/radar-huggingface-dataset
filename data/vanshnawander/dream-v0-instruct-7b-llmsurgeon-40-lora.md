# vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40-LoRA

## Resumen

Dream-v0-Instruct-7B-LLMSurgeon-40-LoRA es un checkpoint derivado del modelo Dream-v0-Instruct-7B (modelo de difusion para generacion de texto, del tipo Dream), publicado por el usuario de Hugging Face vanshnawander. El checkpoint parte de una version previamente podada con LLM Surgeon (vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40) y anade un adaptador LoRA entrenado de forma secuencial sobre tres conjuntos de datos: WikiText-2, luego C4 y finalmente Alpaca. El adaptador final se fusiona en el checkpoint podado y los factores LoRA se enmascaran para que las filas y columnas podadas permanezcan exactamente a cero, replicando el comportamiento del LoRA propio de LLM Surgeon.

El interes de este modelo es metodologico: documenta un flujo de trabajo de poda estructurada (LLM Surgeon) combinada con ajuste fino secuencial mediante LoRA sobre un modelo de difusion de texto de 7B de parametros nominales. Incluye un manifiesto de ajuste fino (finetune_manifest.json) con la configuracion y las revisiones de origen, y una evaluacion completa de benchmarks para el checkpoint podado.

La publicacion es reciente (diciembre de 2026), con 130 descargas y ningun like en el momento de la consulta. La licencia, los idiomas soportados y la longitud de contexto no se indican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para generacion de texto (familia Dream), transformador con codigo personalizado (custom_code) |
| Parametros totales | 7B nominales segun el nombre del modelo; recuento no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; las evaluaciones se realizaron en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamano del repo: 15,5 GB) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Dream, un modelo de difusion para generacion de texto que decodifica secuencias mediante pasos de eliminacion de ruido (denoising) en lugar de decodificacion autorregresiva token a token. Sobre una version del checkpoint podada previamente con LLM Surgeon (poda estructurada con Leviathan/Ma y colaboradores), se entrena un adaptador LoRA secuencialmente sobre tres conjuntos de datos en este orden: WikiText-2, C4 y Alpaca. El adaptador final se fusiona en el checkpoint podado y los factores LoRA se enmascaran de forma que las filas y columnas eliminadas por la poda permanecen exactamente a cero.

Este enmascaramiento reproduce el esquema de LoRA utilizado por LLM Surgeon, que permite recuperar capacidad tras la poda sin reintroducir pesos en las estructuras eliminadas. Los adaptadores intermedios y el final estan disponibles en el directorio adapters/, y la configuracion completa (hiperparametros, revisiones de origen) se registra en finetune_manifest.json. La verificacion de recarga y paso hacia adelante (forward) se declara superada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en la model card publicada.

La carga se realiza con transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True), lo que implica ejecutar codigo personalizado del repositorio.

## Capacidades

- Generacion de texto mediante decodificacion por difusion (denoising iterativo), no autorregresiva.
- Evaluacion en tareas de comprension y razonamiento ligero (ARC, BoolQ, OpenBookQA, PIQA, WinoGrande).
- Capacidad de resolucion de problemas aritmeticos basicos (tinyGSM8k en modo few-shot, aunque con rendimiento bajo).
- Ajuste fino posterior sobre instrucciones (Alpaca) como parte del pipeline de entrenamiento secuencial.
- Compatibilidad con el ecosistema transformers mediante trust_remote_code.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion sobre poda de modelos de difusion: el checkpoint y el manifiesto permiten reproducir el flujo de poda LLM Surgeon seguido de LoRA secuencial sobre un modelo de difusion de 7B, para estudiar la recuperacion de capacidad tras la poda.
- Comparacion de paradigmas de decodificacion: sirve para experimentar con generacion paralela por difusion frente a decodificacion autorregresiva en tareas controladas (perplejidad en WikiText-2 y C4, tareas de eleccion multiple).
- Estudio de enmascaramiento de LoRA: el repositorio documenta como mantener a cero las filas y columnas podadas durante el ajuste fino, util para disenar tecnicas de fine-tuning estructurado.
- Evaluacion de modelos comprimidos en entornos academicos: los JSON de evaluacion publicados permiten analizar el deterioro de tareas especificas (ARC, BoolQ, etc.) tras poda y ajuste.
- Base para analisis de robustez multilingue o de dominio: al estar entrenado secuencialmente sobre WikiText-2, C4 y Alpaca, puede usarse para estudiar el olvido catastrofico entre dominios.
- Pruebas de integracion con transformers personalizado: util para validar pipelines que cargan modelos con custom_code y pesos safetensors.
- Prototipado de generacion de texto en entornos de investigacion donde se prioriza el estudio de la difusion frente a la calidad final del texto.

## Benchmarks y rendimiento

Resultados publicados para el checkpoint podado (revision de pesos abfc2ebc2ea5), en BF16, semilla 42, MC=128, batch size 32, zero-shot excepto tinyGSM8k en few-shot (5 ejemplos incorporados); HumanEval y tinyGSM8k con 512 tokens generados y 512 pasos de denoising:

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplejidad | 34,560510 |
| ppl:wikitext2 | perplejidad | 19,419488 |
| task:arc_challenge | acc | 0,406997 |
| task:arc_challenge | acc_norm | 0,451365 |
| task:arc_easy | acc | 0,658249 |
| task:arc_easy | acc_norm | 0,649832 |
| task:boolq | acc | 0,768807 |
| task:openbookqa | acc | 0,256000 |
| task:openbookqa | acc_norm | 0,368000 |
| task:piqa | acc | 0,647443 |
| task:piqa | acc_norm | 0,649075 |
| task:tinyGSM8k | exact_match (strict-match) | 0,096670 |
| task:tinyGSM8k | exact_match (flexible-extract) | 0,096670 |
| task:winogrande | acc | 0,583268 |

Notas de la model card: los benchmarks ausentes estan pendientes, no son puntuaciones cero; se indica que HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising (en LLaDA, un bloque de 512 tokens). No se han publicado resultados comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo (15,5 GB) corresponde a pesos en safetensors, presumiblemente en BF16 para un modelo de 7B nominales; una inferencia en BF16 requeriria del orden de 14-16 GB de VRAM mas memoria para activaciones, pero este dato no esta confirmado en la informacion disponible.
- GPU recomendadas: no disponibles. Por tamano de pesos, una RTX 4090 (24 GB) podria alojar el modelo en BF16 sin cuantizacion adicional; no obstante, no hay datos confirmados de latencia ni de compatibilidad.
- Cabe en GPU consumer: probablemente en GPU con 24 GB o mas (por ejemplo RTX 3090, RTX 4090, RTX 4090D) en BF16, pero no verificado en la informacion disponible.
- Opciones de despliegue: carga mediante transformers.AutoModel.from_pretrained(..., trust_remote_code=True). No se documentan soporte para vLLM, llama.cpp, Ollama o TGI; dado el uso de codigo personalizado y decodificacion por difusion, la compatibilidad con esos motores no esta garantizada.
- Latencia y throughput estimados: no disponibles. La generacion por difusion con 512 pasos de denoising es intensiva en computo; los ajustes de evaluacion indican 512 pasos para 512 tokens en HumanEval y tinyGSM8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40-LoRA | 7B nominales (no verificado) | No disponible | Difusion + poda LLM Surgeon + LoRA secuencial | No disponible | Hugging Face |
| vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40 | No disponible | No disponible | Difusion + poda LLM Surgeon | No disponible | Hugging Face (modelo base) |
| Dream-v0-Instruct-7B (modelo base nominal) | 7B nominales | No disponible | Difusion de texto | No disponible en la informacion | No disponible en la informacion |
| LLaDA (referenciado en la evaluacion) | No disponible | No disponible | Difusion en bloques | No disponible | No disponible |

No se dispone de datos cuantitativos ni de licencias de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica fiable.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial libre; es necesario consultar la licencia del modelo base y del repositorio antes de cualquier uso en produccion.
- Idiomas no declarados: no hay evidencia de soporte multilingue; los entrenamientos sobre WikiText-2, C4 y Alpaca son predominantemente en ingles.
- Riesgo de alucinacion: es un modelo de difusion de texto de 7B con decodificacion no autorregresiva; no se ha documentado ninguna mitigacion.
- Requiere ejecutar codigo personalizado (trust_remote_code=True), lo que implica una superficie de riesgo adicional en entornos de produccion.
- Rendimiento bajo en tareas aritmeticas: tinyGSM8k exact_match de 0,096670 (9,67 %) en few-shot, muy por debajo de modelos autorregresivos del mismo tamano.
- Perplejidades relativamente altas (C4 34,56; WikiText-2 19,42) en el checkpoint podado evaluado, lo que sugiere degradacion tras la poda.
- La evaluacion publicada corresponde al checkpoint podado (revision abfc2ebc2ea5), no necesariamente al estado final con LoRA fusionado; los pesos evaluados estan fijados en la model card.
- Ausencia de resultados en HumanEval y otros benchmarks en el momento de la consulta (pendientes, no cero).
- Los recuentos de parametros no estan verificados; el tamano de pesos y los requisitos de VRAM no deben inferirse del nombre del modelo.
- No hay garantia de compatibilidad con motores de despliegue estandar (vLLM, TGI, llama.cpp) al tratarse de un modelo con codigo personalizado y decodificacion por difusion.
- No se documentan capacidades de tool calling, agentes ni seguimiento de instrucciones robusto fuera del ajuste sobre Alpaca.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40-LoRA
- Modelo base (checkpoint podado): https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40
- Directorio de adaptadores: adapters/ dentro del repositorio del modelo
- Manifiesto de ajuste fino: finetune_manifest.json dentro del repositorio del modelo
- Resultados de evaluacion (JSON): directorio eval/ del repositorio, con rutas por revision de pesos
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos enlazados.
