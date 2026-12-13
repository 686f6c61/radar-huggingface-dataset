# strangelab/llmlingua-2-bert-base-multilingual-cased-meetingbank-fp16-storage

## Resumen

LLMLingua-2 BERT multilingual (fp16-storage) es una reproduccion empaquetada de forma nativa para Transformers del checkpoint de compresion de prompts de Microsoft, `microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank`. No es un modelo generativo: es un clasificador de tokens (token-classification) que decide que fragmentos de un prompt pueden eliminarse antes de enviarlo a un LLM, reduciendo el coste en tokens sin degradar la tarea. Lo publica el usuario `strangelab` bajo licencia Apache 2.0.

La aportacion concreta de esta variante es el almacenamiento de los pesos en FP16: el fichero de pesos pasa de 709,39 MB a 354,71 MB, manteniendo la inferencia en float32 cuando se carga con el loader estandar de LLMLingua en CPU. Segun las mediciones del autor, el texto comprimido coincide exactamente con el del checkpoint original en 192 de 192 comparaciones sobre SQuAD y en 215 de 216 comparaciones multilingues sobre XQuAD (espanol, aleman, chino, arabe, hindi y ruso).

El modelo base es un BERT multilingual con 177.341.186 parametros y pipeline de token-classification. Resulta relevante para quien despliega LLMLingua-2 en produccion sobre CPU y quiere reducir el peso del artefacto descargado a la mitad sin cambiar el comportamiento observable del compresor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) para token-classification |
| Parametros totales | 177.341.186 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por el encoder BERT del modelo base) |
| Tipos de cuantizacion | almacenamiento en FP16; computo en FP32 con el loader estandar de LLMLingua en CPU |
| Idiomas soportados | no disponibles de forma oficial; validado por el autor en espanol, aleman, chino, arabe, hindi y ruso ademas de ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un BERT multilingual base reutilizado como clasificador token a token para la tarea de compresion de prompts de LLMLingua-2. La innovacion de LLMLingua-2 frente a la primera version es formular la compresion como una clasificacion de tokens supervisada con destilacion desde GPT-4, en lugar de depender de la perplejidad de un modelo causal; el articulo de referencia es arXiv:2403.12968. Esta variante no reentrena ni modifica el checkpoint de Microsoft: solo cambia el formato de almacenamiento de los pesos a FP16 y lo empaqueta para `transformers`, manteniendo la relacion `quantized` con el modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en esta ficha; esos datos corresponden al modelo original de Microsoft y no se detallan en la informacion proporcionada. La validacion publicada por el autor se limita a comprobar equivalencia funcional con el checkpoint original mediante LLMLingua 0.2.2 sobre CPU, a tasas de compresion de 0,4 y 0,65, con `trust_remote_code` desactivado.

## Capacidades

- Compresion de prompts: elimina tokens y fragmentos de un texto de entrada segun una tasa objetivo (`rate`), devolviendo el prompt comprimido listo para enviar a un LLM.
- Clasificacion de tokens: pipeline `token-classification` con etiquetas por token que indican preservar o descartar.
- Multilingue: validado en seis idiomas ademas del ingles con una coincidencia de 215/216 frente al checkpoint original.
- Preservacion de identificadores: la opcion `force_reserve_digit=True` conserva mas numeros e identificadores (96/96 IDs retenidos frente a 84/96 por defecto en la prueba del autor).
- Integracion con LLMLingua: se carga mediante `PromptCompressor` de `llmlingua==0.2.2` con `use_llmlingua2=True`.
- Ejecucion en CPU: el autor lo prueba explicitamente en CPU con `device_map="cpu"`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un compresor.

## Casos de uso

- Reduccion de coste en pipelines RAG: comprimir los fragmentos recuperados antes de insertarlos en el prompt del LLM generativo, recortando tokens de entrada a una tasa configurable (0,4-0,65) y manteniendo la informacion relevante.
- Atencion al cliente con contexto largo: condensar historiales de conversacion multi-turno antes de enviarlos al modelo de respuesta, lo que permite mantener mas turnos dentro de la ventana de contexto.
- Procesamiento por lotes en CPU: al pesar 354,71 MB y ejecutarse en CPU, encaja en servicios de compresion previa desplegados en contenedores sin GPU.
- Preprocesado de documentacion tecnica: comprimir notas de release, changelogs o issues antes de pasarlos a un modelo para resumen; el autor documenta el caso de numeros de PR de uv, donde conviene activar `force_reserve_digit=True` para no perder identificadores.
- Traduccion y localizacion asistida: comprimir prompts multilingues en espanol, aleman, chino, arabe, hindi o ruso antes de enviarlos a un modelo de traduccion, con la garantia de equivalencia funcional medida por el autor.
- Reduccion de latencia en inferencia remota: al disminuir el numero de tokens de entrada, baja el tiempo de prefill y el coste por llamada en APIs de LLM.
- Evaluacion y monitorizacion de prompts: comprimir plantillas de prompt en herramientas internas para medir el ahorro de tokens antes de desplegar cambios.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos con LLMLingua 0.2.2 sobre CPU y comparados contra el checkpoint original de Microsoft:

| Metrica | Resultado |
|---|---|
| Descarga de pesos (MB) | 354,71 frente a 709,39 de referencia |
| Coincidencia exacta de texto comprimido, SQuAD | 192/192 |
| Coincidencia exacta de texto comprimido, XQuAD (6 idiomas) | 215/216 |
| IDs de PR presentes, rate 0,4 por defecto | 84/96 |
| IDs de PR presentes, rate 0,4 con `force_reserve_digit` | 96/96 |
| IDs de PR presentes, rate 0,35 con `force_reserve_digit` | 95/96 |
| Tokens de entrada originales (cl100k_base) | 2.030 |
| Tokens de salida, rate 0,4 por defecto | 817 |
| Tokens de salida, rate 0,4 con digitos reservados | 866 |
| Tokens de salida, rate 0,35 con digitos reservados | 776 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM: no requiere GPU; el autor lo ejecuta en CPU con `device_map="cpu"`.
- Memoria RAM: el fichero de pesos ocupa 354,71 MB; con el computo en FP32 y el overhead de Transformers conviene reservar al menos 1-2 GB de RAM por proceso.
- GPU recomendadas: cualquiera con al menos 1 GB de VRAM si se quiere acelerar; el modelo es lo bastante pequeno para ejecutarse en GPU integrada o en una RTX 4090 sin aprovecharla.
- Cabe en cualquier GPU de consumo, incluso en portatiles modestos, y en CPU.
- Despliegue: libreria `transformers` (4.57.6 segun el autor) con `llmlingua==0.2.2`; el autor no documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles; el autor solo reporta tiempos de ejecucion en CPU de forma cualitativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/llmlingua-2-bert-base-multilingual-cased-meetingbank-fp16-storage | 177.341.186 | no disponible | Compresion de prompts | Apache 2.0 | Hugging Face, 136 descargas |
| microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank | mismo backbone BERT | no disponible | Compresion de prompts | Apache 2.0 | Hugging Face (checkpoint original) |
| LLMLingua-2 (modelo xlm-roberta-large) | mayor que BERT base | no disponible | Compresion de prompts | Apache 2.0 | Hugging Face (variante de Microsoft) |
| LLMLingua (primera version, basada en perplejidad) | depende del modelo causal usado | no disponible | Compresion de prompts | Apache 2.0 | Repositorio de Microsoft |

La diferencia practica de esta variante frente al checkpoint original es el tamano del artefacto (354,71 MB frente a 709,39 MB) con equivalencia funcional medida en 192/192 y 215/216 comparaciones. Frente a las variantes basadas en xlm-roberta-large, el BERT base es mas ligero y adecuado para CPU.

## Limitaciones y advertencias

- No es un modelo generativo: no produce respuestas, codigo ni razonamiento; solo clasifica tokens para comprimir.
- La compresion puede perder informacion: en la prueba de IDs de PR, la configuracion por defecto retuvo 84 de 96 identificadores; es necesario activar `force_reserve_digit=True` cuando los numeros son criticos.
- La verificacion del autor solo comprueba presencia de IDs como palabra separada, no que la descripcion permanezca asociada al identificador correcto.
- Con `rate=1.0` el modelo puede unir frases adyacentes en los limites de chunk (2 casos en una prueba de 250 frases), por lo que no debe usarse como sustituto de una copia fiel del texto.
- El autor documenta que una sonda JSON generica no preservo los campos originales; no es fiable para comprimir estructuras JSON sin validacion posterior.
- Idiomas oficiales no declarados; la cobertura multilingue se limita a la validacion empirica del autor en seis idiomas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base de Microsoft y del codigo de LLMLingua.
- Los benchmarks del model-index estan marcados como no verificados (`verified: false`); son mediciones del autor, no evaluaciones independientes.
- El modelo tiene 136 descargas y 0 likes en el momento de la consulta, lo que indica adopcion limitada y poca validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/llmlingua-2-bert-base-multilingual-cased-meetingbank-fp16-storage
- Modelo base: https://huggingface.co/microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank
- Checkpoint fuente citado por el autor: https://huggingface.co/microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank/tree/5f0c82792b7ea14c6484e015b6a072009496b7f2
- Paper de LLMLingua-2: https://arxiv.org/abs/2403.12968
- Repositorio LLMLingua: https://github.com/microsoft/LLMLingua
- Issue sobre chunking en LLMLingua: https://github.com/microsoft/LLMLingua/issues/270
- Notas de release de uv usadas en la prueba: https://github.com/astral-sh/uv/releases/tag/0.13.15
