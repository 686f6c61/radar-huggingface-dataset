# RedHatAI/GLM-5.3-speculator.dflash2-preview

## Resumen

GLM-5.3-speculator.dflash2-preview es un modelo borrador (draft model) para decodificacion especulativa, no un modelo de lenguaje autonomo. Lo publica RedHatAI como complemento de zai-org/GLM-5.3, el modelo verificador al que esta acoplado. Su funcion es proponer varios tokens candidatos por paso de decodificacion que el modelo grande verifica en una sola pasada, reduciendo el coste por token generado sin alterar la distribucion de salida del verificador.

Tecnicamente es un backbone tipo Qwen3 de 5 capas con 2.037.834.368 parametros, serializado en safetensors y BF16, que implementa el algoritmo de decodificacion especulativa DFlash2. La configuracion registrada admite hasta 1.048.576 posiciones, aunque la evaluacion publicada se realizo con un contexto de servicio de 131.072 tokens. El modelo se entrena especificamente contra GLM-5.3 y debe desplegarse junto a el; por si solo no genera respuestas utiles.

La relevancia es operativa: la aceptacion de tokens del borrador determina directamente el ahorro en latencia y coste de inferencia del verificador. Las tablas publicadas miden aceptacion, no calidad de respuesta, y muestran una longitud de aceptacion de hasta 5,99 tokens en GSM8K a temperatura 0, lo que da una idea del margen de aceleracion alcanzable en cargas de razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel sobre backbone Qwen3 de 5 capas (modelo borrador para decodificacion especulativa) |
| Parametros totales | 2.037.834.368 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 posiciones en configuracion; 131.072 tokens en evaluacion de servicio |
| Tipos de cuantizacion | BF16 (pesos del borrador); el verificador usa pesos FP8 nativos con computo y KV cache en BF16 |
| Idiomas soportados | no disponible (heredados del verificador GLM-5.3) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo verificador | zai-org/GLM-5.3 (arquitectura GlmMoeDsaForCausalLM) |
| Algoritmo | DFlash2, propuesta greedy con 8 tokens especulativos |
| Libreria | speculators 0.8.0.dev222 (segun config serializada) |
| Tamano del repo | 12,2 GB |
| Hardware de validacion | 8 x NVIDIA H200 (TP8); curvas historicas en 4 x NVIDIA B300 (TP4) |

## Arquitectura y entrenamiento

El borrador es un transformer denso de 5 capas con backbone Qwen3, denominado DFlash2DraftModel, entrenado para predecir los siguientes tokens que GLM-5.3 aceptara durante la verificacion. El algoritmo DFlash2 propone 8 tokens especulativos por paso en modo greedy; el verificador valida el prefijo aceptado y descarta el resto. La configuracion permite verificacion adaptativa, que ajusta dinamicamente cuantos tokens se proponen segun la tasa de aceptacion observada, y se compara tambien con el mecanismo MTP nativo de GLM-5.3.

No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo borrador, el objetivo de entrenamiento es la imitacion de la distribucion del verificador, no la alineacion conversacional. El modelo base es zai-org/GLM-5.3 y el entrenamiento se realizo con computo proporcionado por Verda. La model card fija la plantilla de chat de GLM-5.3 y expone el endpoint `/v1/chat/completions`, lo que indica que el borrador se sirve de forma transparente dentro del mismo servicio que el verificador.

## Capacidades

- Aceleracion de decodificacion del verificador GLM-5.3 mediante propuesta especulativa de tokens; no genera respuestas por si solo.
- Propuesta greedy de 8 tokens por paso, con soporte de verificacion adaptativa.
- Mayor aceptacion en tareas de razonamiento matematico y generacion de codigo (longitud de aceptacion de 5,99 en GSM8K y 5,14 en HumanEval a temperatura 0).
- Aceptacion medida en categorias diversas de SPEED-Bench: coding, humanities, math, qa, rag, reasoning, stem, writing, multilingual, summarization y roleplay.
- Integracion con vLLM mediante `--speculative-config` con metodo `dflash`.
- Metricas por peticion de decodificacion especulativa (`--per-request-spec-decode-metrics summary`).
- Soporte de contexto largo en servicio hasta 131.072 tokens evaluados.
- Capacidades multilingues, de tool calling o de agentes: no disponibles como capacidades propias del borrador; dependen integramente de GLM-5.3.

## Casos de uso

- Servicio de chat de baja latencia: desplegar GLM-5.3 con este borrador en vLLM reduce el numero de pasos de verificacion por respuesta; en MT-Bench a temperatura 0 la longitud de aceptacion es de 3,45, lo que se traduce en menos llamadas al modelo grande por turno.
- Razonamiento matematico en produccion: para cargas tipo GSM8K o MATH500, la aceptacion de 5,99 y 5,81 tokens respectivamente permite amortizar el coste del verificador en pipelines de resolucion de problemas.
- Generacion de codigo asistida: con una longitud de aceptacion de 5,14 en HumanEval a temperatura 0, es adecuado para autocompletado y generacion de funciones donde el borrador acierta con frecuencia los tokens iniciales.
- Recuperacion aumentada (RAG): la categoria rag de SPEED-Bench muestra la mayor aceptacion cualitativa (4,97), por lo que encaja en sistemas de pregunta-respuesta sobre documentos con contexto largo.
- Resumen de documentos extensos: aceptacion de 4,63 en summarization y contexto de servicio de 131.072 tokens, util para resumir contratos, informes o transcripciones en una sola pasada.
- Despliegue con presupuesto de GPU ajustado: al ser un borrador de 2,04 mil millones de parametros en BF16, se puede alojar junto al verificador en el mismo nodo multi-GPU (TP8 en H200 o TP4 en B300) sin duplicar el coste de memoria del modelo grande.
- Evaluacion comparativa de estrategias de decodificacion: las tablas de aceptacion por posicion permiten decidir entre DFlash2 con verificacion adaptativa y el MTP nativo de GLM-5.3 segun la carga real.

## Benchmarks y rendimiento

Las cifras publicadas son estadisticas de aceptacion del borrador, no puntuaciones de calidad ni factores de aceleracion medidos. Longitud de aceptacion = 1 + tokens aceptados / pasos especulativos; tasa de aceptacion = 100 x aceptados / propuestos.

| Dataset (temperatura 0) | Longitud de aceptacion | Tasa de aceptacion | Pos 1 | Pos 4 | Pos 8 |
|---|---:|---:|---:|---:|---:|
| GSM8K | 5,9862 | 62,33% | 90,62% | 63,93% | 39,56% |
| MATH500 | 5,8052 | 60,06% | 89,70% | 60,85% | 37,07% |
| HumanEval | 5,1355 | 51,69% | 86,42% | 51,33% | 28,52% |
| MT-Bench | 3,4521 | 30,65% | 74,36% | 26,50% | 9,03% |

| Dataset (temperatura 1) | Longitud de aceptacion | Tasa de aceptacion | Pos 1 | Pos 4 | Pos 8 |
|---|---:|---:|---:|---:|---:|
| GSM8K | 5,7376 | 59,22% | 88,11% | 60,13% | 37,36% |
| MATH500 | 5,2272 | 52,84% | 84,69% | 53,09% | 30,34% |
| HumanEval | 4,6999 | 46,25% | 82,06% | 45,13% | 24,16% |
| MT-Bench | 3,0878 | 26,10% | 68,87% | 21,42% | 6,59% |

| SPEED-Bench cualitativo (temperatura 0) | Longitud de aceptacion | Tasa de aceptacion |
|---|---:|---:|
| rag | 4,9694 | 49,62% |
| summarization | 4,6290 | 45,36% |
| reasoning | 4,5232 | 44,04% |
| qa | 4,2508 | 40,64% |
| coding | 4,0971 | 38,71% |
| multilingual | 3,9722 | 37,15% |
| math | 3,9028 | 36,28% |
| stem | 3,8932 | 36,17% |
| humanities | 3,8826 | 36,03% |
| writing | 3,1636 | 27,04% |
| roleplay | 2,9572 | 24,47% |

No se han publicado resultados de MMLU ni de otras pruebas de calidad en la informacion disponible. Los resultados de aceptacion corresponden al paso 8090 con AIPerf 0.13.0, ocho tokens borrador greedy y verificacion adaptativa desactivada.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 4,1 GB en BF16 (2,04 mil millones de parametros); el repo ocupa 12,2 GB, por lo que conviene revisar si incluye pesos adicionales o artefactos de entrenamiento.
- El borrador no es autonomo: requiere GLM-5.3 como verificador, cuyos pesos FP8 y KV cache en BF16 dominan el consumo de memoria.
- Configuracion de validacion: 8 x NVIDIA H200 con tensor parallel 8; curvas historicas de velocidad en 4 x NVIDIA B300 con TP4.
- No cabe en una GPU de consumo de forma aislada porque el servicio completo necesita el verificador; el borrador por si solo si cabria en una RTX 4090 o similar, pero seria inutil sin GLM-5.3.
- Despliegue recomendado con vLLM, pasando `--speculative-config` con metodo `dflash`, `num_speculative_tokens` 7 y `enable_adaptive_verification` activado.
- Parametros de servicio de referencia: `--max-model-len 131072`, `--max-num-seqs 128`, `--max-num-batched-tokens 16384`, `--gpu-memory-utilization 0.9`, sin prefix caching.
- Latencia y throughput medidos: no disponibles; la model card solo publica estadisticas de aceptacion y graficas historicas de velocidad sin cifras en el texto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Funcion | Licencia |
|---|---|---:|---|---|---|
| RedHatAI/GLM-5.3-speculator.dflash2-preview | Borrador DFlash2 | 2,04 B | 1.048.576 (config) / 131.072 (servicio) | Acelerar GLM-5.3 | no disponible |
| MTP nativo de GLM-5.3 | Borrador integrado | no disponible | el del verificador | Acelerar GLM-5.3 | la de GLM-5.3 |
| zai-org/GLM-5.3 | Verificador MoE | no disponible | no disponible | Generacion | no disponible |

La comparacion directa con otros borradores publicos (por ejemplo, variantes EAGLE o Medusa para familias Llama o Qwen) no esta disponible en la informacion proporcionada, ya que las tasas de aceptacion solo son comparables dentro del mismo verificador y la misma configuracion de propuesta.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: sin GLM-5.3 como verificador no produce salidas utiles; desplegar ambos conjuntamente es obligatorio.
- Las cifras publicadas miden aceptacion de tokens, no calidad de respuesta ni factor de aceleracion real; no deben citarse como mejora de rendimiento sin medicion propia.
- La aceptacion cae de forma marcada en categorias creativas y conversacionales: 2,96 en roleplay y 3,16 en writing a temperatura 0, frente a 5,99 en GSM8K.
- A temperatura 1 la aceptacion se reduce en todas las categorias evaluadas, lo que limita el ahorro en cargas de muestreo.
- La configuracion de referencia usa 7 tokens especulativos en el comando de vLLM aunque las tablas se generaron con 8; conviene validar la configuracion antes de extrapolar cifras.
- El estado es preview: el modelo puede cambiar y la version de libreria registrada (0.8.0.dev222) es de desarrollo.
- Sesgos conocidos y riesgo de alucinacion: no disponibles como propiedad del borrador; heredados del verificador GLM-5.3.
- Licencia no declarada en la informacion disponible: verificar condiciones antes de uso comercial.
- Idiomas soportados no declarados; dependen del verificador.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/GLM-5.3-speculator.dflash2-preview
- Modelo base / verificador: https://huggingface.co/zai-org/GLM-5.3
- Verda (computo de entrenamiento): https://verda.com/
