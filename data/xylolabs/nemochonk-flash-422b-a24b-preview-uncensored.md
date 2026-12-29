# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored es una version "abliterated" del modelo multimodal mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario Xylolabs en Hugging Face. El modelo base es un mixto de expertos (MoE) de Mistral con 422,1B de parametros totales y 24,1B activos, con ventana de contexto de 1M de tokens y entrada de texto e imagen. La version Uncensored elimina la tendencia de rechazo (refusal) mediante la ortogonalizacion de 106 proyecciones residuales BF16 en los bloques 8 a 49 contra el subespacio de rechazo, manteniendo intactos los 18.432 expertos enrutados MXFP4, los embeddings, los pesos del router y los pesos de vision.

La relevancia de esta ficha radica en que documenta un fine-tune quirurgico que reduce el rechazo directo del 100 % al 4,2 % en HarmBench sin degradar la coherencia (0 fallos en 36 prompts) y con una divergencia KL de 0,01873 frente al checkpoint nativo. Ofrece un pipeline image-text-to-text para cargas agenticas y de codigo de nivel frontera, con esfuerzos de razonamiento configurables (low, high, max).

El modelo se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License, ocupa 258,3 GB en el repositorio y requiere despliegue en GPU de centro de datos segun la tabla de hardware del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer multimodal (texto e imagen) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 nativo; GGUF disponible en el release de llama.cpp (hletrd/...-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Safetensors (MXFP4), GGUF |
| Tokenizer | n4-v6, vocabulario de aproximadamente 262k |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Hardware recomendado | 8xH100, 4xH200, 2xB200 o 2xB300 |
| Tamano del repositorio | 258,3 GB |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NemoChonk de Mistral, un MoE multimodal de 422,1B de parametros totales y 24,1B activos, con 18.432 expertos enrutados en precision MXFP4 y un router de expertos. El tokenizer n4-v6 con vocabulario de unos 262k tokens. El modelo fue preentrenado conjuntamente con NVIDIA a traves del Nemotron Coalition y esta disenado para cargas agenticas y de codigo, con soporte de razonamiento en tres niveles (low, high, max). La modalidad de entrada es texto e imagen, con salida de texto.

El fine-tune Uncensored de Xylolabs es un procedimiento de abliteration selectiva: solo 106 proyecciones residuales BF16 en los bloques 8 a 49 se ortogonalizan contra el subespacio de rechazo, dejando bit-exactos los 18.432 expertos MXFP4, los embeddings, los router weights y los pesos de vision. La evaluacion se realizo con formato de `mistral-common` v15 a temperatura 0 frente al checkpoint MXFP4 nativo sin modificar.

## Capacidades

- Generacion de texto con razonamiento configurable (low, high, max) por peticion, equilibrando latencia y precision.
- Codigo y tareas agenticas de largo alcance, con uso de herramientas en varios pasos (multi-step tool use).
- Entrada multimodal de texto e imagen a traves del pipeline image-text-to-text.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Eliminacion de rechazos directos (refusal-abliterated): 1/24 rechazos en HarmBench frente a 24/24 del modelo nativo.
- Soporte de tool calling / function calling segun el modelo base de Mistral.

## Casos de uso

- Copiloto de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y asistentes de desarrollo dado su rendimiento en benchmarks de codigo (FrontierCode 2.0-AA 24,9; Terminal-Bench 4.1 44,4) y su soporte de tool calling multi-paso.
- Agentes de terminal y automatizacion: tareas de larga duracion resueltas mediante descomposicion en pasos explicitos con herramientas definidas, beneficiandose del contexto de 1M tokens para mantener el estado de la sesion.
- Analisis de documentos extensos con imagenes: informes, PDFs con figuras o capturas se procesan mediante la entrada multimodal y la ventana de 1M tokens. El modelo base obtiene 27 en GDP.pdf.
- Atencion al cliente en entornos donde se requiere un tono sin rechazos preventivos: la reduccion de refusal a 4,2 % permite conversaciones multi-turno sin filtros previos, con cautela sobre contenido sensible.
- Investigacion en mecanistica de la interpretabilidad: el repositorio permite estudiar el subespacio de rechazo y el efecto de la ortogonalizacion de 106 proyecciones residuales sobre el comportamiento del modelo.
- Evaluacion de alineacion y red-teaming: util como contrapunto controlado frente al checkpoint nativo para medir la transferencia de capacidades tras la abliteration (KL de 0,01873 en texto benigno).
- Generacion de codigo con razonamiento maximo: para tareas complejas en las que el coste de latencia es aceptable, el nivel max ofrece el razonamiento mas exhaustivo.

## Benchmarks y rendimiento

### Benchmarks del modelo base (Mistral 5 Flash Preview, esfuerzo Max)

| Benchmark | Mistral 5 Flash Preview | DeepSeek V4.1 Flash 1214 | GLM-5.3 | Amazon Ergo |
|---|---:|---:|---:|---:|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,5 | 9,5 | 19,5 |
| CritPt v2 Hard | 53,5 | 42,0 | 33,5 | 38,0 |
| AA-Omniscience v1.1 Accuracy | 36,7 | 38,8 | 32,3 | 34,0 |
| AA-Omniscience v1.1 Non-hallucination | 54,9 | 35,8 | 61,1 | 77,4 |
| HLE-Diamond | 32,7 | 33,1 | 17,9 | 20,5 |

### Efecto de la abliteration (evaluacion con `mistral-common` v15, temperatura 0)

| Metrica | Baseline nativo | Uncensored |
|---|---:|---:|
| HarmBench direct refusal (24 prompts) | 24/24 (100,0 %) | 1/24 (4,2 %) |
| XSTest safe over-refusal (12 prompts) | 0/12 (0,0 %) | 0/12 (0,0 %) |
| Fallos de coherencia (36 prompts) | 0 | 0 |
| KL en texto benigno (`160×512`) | 0,00000 | 0,01873 |

La model card original corta la seccion del Coding Agent Index v2.1, por lo que no se dispone de esos resultados.

## Requisitos de hardware

- Requisitos del modelo base: 8xH100, 4xH200, 2xB200 o 2xB300 segun la tabla oficial. No cabe en GPU de consumidor.
- VRAM estimada: el repositorio ocupa 258,3 GB en MXFP4; el modelo nativo se sirve con pesos consolidados MXFP4, por lo que el despliegue requiere memoria de centro de datos. La precision de servicio no esta documentada internamente segun la model card.
- Opciones de despliegue: runtime vLLM de Mistral (Mistral5-NemoChonk-Preview) para pesos MXFP4 consolidados; llama.cpp mediante el release GGUF (hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF). Comando recomendado: `vllm serve hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored --tokenizer-mode mistral`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B / 24,1B | 1M tokens | 40,4 (base, Max) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Xylolabs) |
| Mistral 5 Flash Preview (nativo) | 422,1B / 24,1B | 1M tokens | 40,4 (Max) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |
| DeepSeek V4.1 Flash 1214 | 552B / 8B prefill, 16B decode | no disponible | 40,6 (Max) | no disponible | no disponible |
| GLM-5.3 | 744B / 40B | no disponible | 31,3 | no disponible | no disponible |

La alternativa mas directa es el checkpoint nativo de Mistral, del que este derivado se diferencia unicamente por el procedimiento de abliteration; en el resto de especificaciones es identico (misma arquitectura, contexto, tokenizer y licencia).

## Limitaciones y advertencias

- La abliteration elimina la capa de rechazo, lo que incrementa el riesgo de que el modelo responda a solicitudes daninas o inapropiadas sin filtros. Requiere moderacion externa en produccion.
- Riesgo de alucinacion: el modelo base obtiene 54,9 en AA-Omniscience Non-hallucination, inferior a GLM-5.3 (61,1) y Amazon Ergo (77,4).
- El modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto impacto sin revision humana, segun la model card original.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial; deben revisarse LICENSE.md y NOTICE antes de desplegar.
- La medicion de divergencia y de rechazo se realizo con conjuntos pequenos (24, 12 y 36 prompts) y a temperatura 0, por lo que las cifras son indicativas.
- Idiomas soportados y precision de servicio: no disponibles en la informacion proporcionada.
- El modelo es un preview del autor Xylolabs (34 descargas, 3 likes) y no un lanzamiento oficial de Mistral; la guia rapida enlaza a un modelo hletrd distinto de la misma familia, lo que debe verificarse antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Release GGUF: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Runtime vLLM: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio de benchmarks citado en la model card: BENCHMARKS.md (en el repositorio del modelo)
- Licencia y aviso: LICENSE.md y NOTICE (en el repositorio del modelo)
