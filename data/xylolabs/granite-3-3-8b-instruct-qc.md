# Xylolabs/granite-3.3-8b-instruct-QC

## Resumen

Granite-3.3-8B-Instruct-QC es una version cuantizada del modelo instructivo de IBM Granite 3.3 de 8.000 millones de parametros, publicada por Xylolabs como proyecto comunitario independiente. El paquete contiene contextos QNN (Qualcomm Neural Network) compilados para la NPU Hexagon de Qualcomm, con pesos en W4A16 (4 bits de peso, 16 bits de activacion) y KV cache en UINT8, sobre un decoder de 40 capas con atencion GQA.

El modelo resuelve un problema muy concreto: ejecutar un LLM instructivo de 8B dentro de plataformas embebidas y edge con NPU Qualcomm (por ejemplo, la placa DragonWing QCS6490), donde no es viable cargar los pesos en FP16 ni depender de una GPU discreta. El repo ocupa 9,0 GB e incluye binarios de contexto QNN listos para `onnxruntime-qnn`.

Su relevancia radica en que demuestra un flujo completo de cuantizacion y despliegue en NPU con metricas publicadas: 54,53 tokens/s en prefill (`pp128`) y 2,46 tokens/s en generacion (`tg32`) sobre QCS6490 con `ctx_len=1024`. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 40 capas con GQA (Grouped Query Attention) |
| Parametros totales | 8.000 millones (modelo base Granite 3.3 8B Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en los binarios QNN publicados (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + KV cache UINT8 |
| Idiomas soportados | Ingles (en) y coreano (ko) segun metadatos del repo; el modelo base de IBM soporta mas idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (Qualcomm Hexagon NPU), libreria `onnxruntime` / `onnxruntime-qnn` |

## Arquitectura y entrenamiento

El modelo base es Granite 3.3 8B Instruct de IBM, un transformer decoder de 40 capas con atencion GQA entrenado por IBM con datos propietarios y publicos, seguido de fases de alineacion instructiva. La version QC no reentrena el modelo: aplica cuantizacion de pesos a 4 bits (W4A16) y KV cache a UINT8, y compila los grafos a binarios de contexto QNN para la NPU Hexagon (HTP v68 en el hardware de referencia).

La innovacion tecnica del paquete es el formato de despliegue: contextos QNN precompilados que se ejecutan con `onnxruntime-qnn` sobre la NPU, con dos variantes de binario segun el ratio de atencion (`AR=1` de 4,41 GB y `AR=64` de 4,23 GB). El script `run_qnn_llm.py` incluido en el repo gestiona la carga y la generacion. No se detallan en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto instructiva en ingles y coreano (idiomas declarados en el repo).
- Razonamiento, codigo y matematicas heredados del modelo base Granite 3.3 8B Instruct.
- Ejecucion en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`, sin GPU discreta.
- Inferencia local en dispositivos edge con ventana de contexto de 1024 tokens.
- Dos perfiles de binario (`AR=1` y `AR=64`) para balancear memoria y rendimiento en atencion.
- No se declara soporte de tool calling, agentes, vision ni audio en la informacion disponible de esta version cuantizada.

## Casos de uso

- Asistentes locales en dispositivos edge con NPU Qualcomm: el modelo cabe en 4,2-4,4 GB de binario y se ejecuta sobre Hexagon, lo que permite respuestas generativas en placas como QCS6490 sin GPU ni conexion a la nube.
- Clasificacion y resumen de texto en el dispositivo: con 1024 tokens de contexto y 54,53 tokens/s de prefill, es adecuado para procesar documentos cortos (correos, tickets, notas) en local.
- Generacion de codigo asistida en entornos embebidos: el modelo base rinde en tareas de codigo y la cuantizacion W4A16 mantiene la funcionalidad en un paquete desplegable en hardware de bajo consumo.
- Chatbots de atencion al cliente en kioscos o terminales industriales: la ventana de 1024 tokens limita el historial, pero es suficiente para dialogos cortos de soporte con contexto acotado.
- Traduccion y asistencia bilingue ingles-coreano: los dos idiomas declarados permiten tareas de traduccion y generacion en esos pares dentro de aplicaciones de movilidad o retail.
- Prototipado de pipelines de IA en el borde para investigacion: el repo incluye benchmarks y script de ejecucion, util para medir latencia, consumo y temperatura (52,0 °C, RSS 386 MB) antes de llevar un modelo a produccion.
- Evaluacion de cuantizacion W4A16 frente a FP16: sirve como referencia para estudiar la perdida de calidad de la cuantizacion en NPU con KV cache UINT8.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4,41 GB / 4,23 GB | 54,53 | 2,46 | 386 MB / 52,0 °C |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para esta version cuantizada. El autor remite a `BENCHMARKS.md` del repositorio para el desglose completo de precision.

## Requisitos de hardware

- NPU Qualcomm Hexagon (HTP v68 en el hardware de referencia QCS6490 DragonWing); los binarios QNN son especificos de la arquitectura Hexagon.
- Memoria del binario: 4,41 GB (`AR=1`) o 4,23 GB (`AR=64`); el repo completo ocupa 9,0 GB.
- RSS medido en ejecucion: 386 MB; temperatura del dispositivo: 52,0 °C.
- No esta pensado para GPU consumer (RTX 4090, etc.): el formato QNN no se ejecuta en CUDA.
- Despliegue mediante `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repo.
- Throughput medido: 54,53 tokens/s en prefill (`pp128`) y 2,46 tokens/s en generacion (`tg32`).
- No se dispone de datos de latencia para otros SoC Qualcomm distintos de QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.3-8b-instruct-QC | 8B | 1024 (en binarios QNN) | QNN / onnxruntime-qnn | Apache-2.0 | Hugging Face, proyecto comunitario |
| ibm-granite/granite-3.3-8b-instruct | 8B | Mayor que 1024 (segun model card de IBM) | safetensors / transformers, GGUF | Apache-2.0 | Hugging Face, oficial de IBM |
| Alternativas edge de 7-8B cuantizadas (p. ej. Llama 3.1 8B Instruct en GGUF) | 8B | Depende del runtime | GGUF / llama.cpp | Licencia propia de Meta | Amplia disponibilidad |

La diferencia clave frente al modelo base es el runtime: la version QC esta optimizada para NPU Hexagon con contexto reducido a 1024 tokens, mientras que el modelo original de IBM se ejecuta en GPU o CPU con mayor ventana. No se dispone de comparativas de calidad publicadas entre ambas versiones en la informacion proporcionada.

## Limitaciones y advertencias

- La ventana de contexto de los binarios QNN es de 1024 tokens, muy inferior a la del modelo base; no apta para tareas que requieran contexto largo.
- Solo se declaran ingles y coreano en los metadatos del repo, aunque el modelo base soporta mas idiomas; el comportamiento multilingue tras la cuantizacion no esta verificado.
- La cuantizacion W4A16 y el KV cache UINT8 pueden degradar la calidad respecto al modelo en FP16; no hay benchmarks de calidad publicados que lo cuantifiquen.
- Los binarios son especificos de la NPU Hexagon de Qualcomm; no son portables a GPU NVIDIA, AMD ni CPU generica.
- El rendimiento de generacion es bajo (2,46 tokens/s en `tg32`), lo que limita su uso interactivo en tiempo real.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base, con aviso adicional en `NOTICE`; revisar dicho archivo antes de uso comercial.
- Riesgo de alucinacion inherente a los modelos de 8B; no se han publicado evaluaciones de seguridad o sesgos para esta version cuantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Revision del modelo base referenciada: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct/tree/51dd4bc2ade4059a6bd87649d68aa11e4fb2529b
- Repositorio del proyecto Tensix BFP GPTQ (activos y referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Script de ejecucion: `run_qnn_llm.py` dentro del repositorio de Hugging Face
