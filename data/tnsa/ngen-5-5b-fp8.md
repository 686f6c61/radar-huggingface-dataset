# TNSA/NGen-5-5B-FP8

## Resumen

NGen-5 5B es un modelo de lenguaje de tipo transformer con backbone "looped" desarrollado por TNSA (The Neural Systems Alliance). Con 5.133.181.440 parametros, la arquitectura NGen5OW combina 22 capas fisicas de decodificador ejecutadas en dos pasadas (44 capas logicas equivalentes), atencion GQA con 48 cabezas de consulta y 8 de clave/valor, y una ventana de contexto declarada de 524K tokens.

El modelo incorpora dos innovaciones tecnicas destacadas: Tri-Flux Attention (TFA), una ruta lateral recurrente de memoria constante O(1) inyectada en las capas [3, 7, 11, 15, 19, 21] con unos 453M de parametros adicionales, y embeddings residuales dedicados (`model.extra_embed_tokens`, unos 510M de parametros) integrados mediante compuerta en el flujo residual de entrada.

La version publicada es un checkpoint cuantizado en FP8-E4M3 de aproximadamente 6,67 GB, con licencia Apache 2.0 y soporte declarado para ingles e hindi. La model card publica muestras de salida que evidencian degeneracion severa del texto (repeticiones del token "Einzelnach"), por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped (NGen5OW): 22 capas fisicas x 2 loops (44 logicas), GQA 48Q/8KV, head_dim=128, Tri-Flux Attention en capas [3, 7, 11, 15, 19, 21] |
| Parametros totales | 5.133.181.440 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 524K tokens (segun model card) |
| Tipos de cuantizacion | FP8-E4M3 (checkpoint publicado, ~6,67 GB) |
| Idiomas soportados | Ingles (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 6,7 GB) |

## Arquitectura y entrenamiento

NGen5OW es un transformer de backbone "looped": 22 capas fisicas de decodificador que se recorren dos veces, produciendo 44 capas logicas equivalentes con un coste de memoria de pesos menor que un transformer de 44 capas independientes. Emplea Grouped-Query Attention con 48 cabezas de consulta y 8 de clave/valor (ratio 6:1) y `head_dim=128`. Sobre esta base se anaden dos componentes propietarios: Tri-Flux Attention (TFA), una ruta lateral recurrente de memoria constante O(1) inyectada en seis capas concretas (3, 7, 11, 15, 19 y 21) que aporta unos 453M de parametros, y embeddings residuales dedicados (`model.extra_embed_tokens`, unos 510M de parametros) que se integran con compuerta en el flujo residual de entrada. La implementacion se distribuye en dos ficheros: `modeling_ngen5_ow.py` (OpenArchX) y `modeling_ngen5_ow_torch.py` (PyTorch).

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. Los unicos datos de entrenamiento publicados son las metricas comparativas entre el checkpoint "Pre-Tune" y el final: ARC-Challenge pasa de 42,0 a 44,0 (acierto en 50 preguntas), la perplejidad en Fable-5.1 Reasoning (held-out) baja de 85,742 a 8,484 y la perplejidad en WikiText-2 baja de 57,396 a 35,527. Estas cifras sugieren una fase de ajuste sobre un checkpoint base, pero sin mas detalle sobre el procedimiento.

## Capacidades

- Generacion de texto autoregresiva en ingles e hindi.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado en ARC-Challenge con 50 preguntas).
- Modelado de lenguaje general (perplejidad medida en WikiText-2 y en un conjunto held-out de razonamiento).
- Ventana de contexto declarada de 524K tokens, adecuada teoricamente para documentos largos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo "thinking", vision, audio ni otras modalidades.
- No se documenta capacidad multilingue mas alla de ingles e hindi.

## Casos de uso

- Procesamiento de documentos extensos: la ventana declarada de 524K tokens permitiria, en teoria, resumir o consultar contratos, informes o expedientes completos sin troceado. Requiere validacion previa, dado que la calidad de generacion observada en la model card es deficiente.
- Investigacion sobre arquitecturas looped: el modelo es un caso de estudio util para medir el efecto de reutilizar 22 capas fisicas en dos pasadas frente a un transformer de profundidad equivalente, gracias a la disponibilidad de implementaciones en OpenArchX y PyTorch.
- Experimentacion con Tri-Flux Attention: la ruta recurrente O(1) en seis capas permite estudiar el compromiso entre memoria constante y capacidad de recuperacion de contexto largo en tareas controladas.
- Evaluacion de cuantizacion FP8: el checkpoint FP8-E4M3 de 6,67 GB sirve para comparar la degradacion de perplejidad frente a pesos de mayor precision en un modelo de 5B.
- Prototipado academico en hindi e ingles: con licencia Apache 2.0 y pesos abiertos, puede emplearse como base para estudios comparativos de perplejidad en ambos idiomas, siempre con evaluacion humana de las salidas.
- Despliegue en entornos con VRAM limitada: al ocupar unos 6,67 GB en FP8, cabe en GPUs de consumo de gama alta (24 GB) para inferencia local con llama.cpp u Ollama, segun los tags del repositorio.

## Benchmarks y rendimiento

| Benchmark | Pre-Tune | NGen-5 5B (final) | Delta |
|---|---|---|---|
| ARC-Challenge (50Q, acierto %) | 42,0 | 44,0 | +2,00 |
| Fable-5.1 Reasoning PPL (held-out, menor es mejor) | 85,742 | 8,484 | -77,26 |
| WikiText-2 PPL (menor es mejor) | 57,396 | 35,527 | -21,87 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La evaluacion de ARC-Challenge con solo 50 preguntas tiene un margen de error elevado, y la perplejidad en WikiText-2 de 35,527 es alta en terminos absolutos para un modelo de 5B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,67 GB solo para pesos en FP8-E4M3; con cache KV y overhead de runtime, entre 8 y 10 GB para contextos moderados. El contexto de 524K tokens exigiria tecnicas de atencion eficiente o memoria muy superior.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para contextos largos y despliegue en servidor; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia local con contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en FP8 (RTX 4070 Ti, RTX 4080, RTX 4090, RTX 3090), siempre que el runtime soporte FP8 o se aplique cuantizacion adicional.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta presente en el repo), vLLM y TGI no estan confirmados en la informacion disponible; el modelo requiere `trust_remote_code=True` por usar codigo personalizado (`custom_code`), lo que limita la compatibilidad directa con servidores que no permitan codigo remoto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NGen-5 5B FP8 (TNSA) | 5,13B | 524K | Apache 2.0 | Hugging Face | Looped transformer, FP8, codigo remoto obligatorio |
| Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community | Hugging Face | Transformer estandar, amplio ecosistema |
| Qwen2.5 7B | 7,61B | 128K | Apache 2.0 | Hugging Face | Transformer estandar, soporte multilingue amplio |
| Mistral 7B v0.3 | 7,24B | 32K | Apache 2.0 | Hugging Face | Transformer estandar, muy extendido en despliegues |

La comparativa se basa en tamano y categoria (modelos de lenguaje de 5-8B con pesos abiertos); no se dispone de benchmarks cruzados publicados entre NGen-5 y estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Las muestras de salida publicadas en la propia model card muestran degeneracion severa: repeticion masiva del token "Einzelnach" y texto incoherente ante una pregunta simple. Esto indica un riesgo alto de generacion inutilizable en produccion.
- La perplejidad en WikiText-2 (35,527) es elevada en terminos absolutos para un modelo de 5B, lo que sugiere una calidad de modelado del lenguaje limitada.
- El benchmark ARC-Challenge se evalua con solo 50 preguntas, insuficiente para conclusiones robustas.
- No hay informacion sobre sesgos, datos de entrenamiento, filtrado de toxicidad ni evaluaciones de seguridad.
- El soporte de idiomas se limita a ingles e hindi; el rendimiento en castellano no esta documentado.
- El modelo requiere `trust_remote_code=True` y ficheros de modelado personalizados (`modeling_ngen5_ow.py`, `modeling_ngen5_ow_torch.py`), lo que implica ejecutar codigo del autor y reduce la portabilidad entre frameworks.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de calidad y seguridad hace desaconsejable su uso en produccion sin validacion exhaustiva.
- El contexto declarado de 524K tokens no esta respaldado por pruebas publicadas de recuperacion en contexto largo (needle-in-a-haystack u similares).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TNSA/NGen-5-5B-FP8
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
