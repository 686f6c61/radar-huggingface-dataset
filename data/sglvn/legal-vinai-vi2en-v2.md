# Sglvn/legal-vinai-vi2en-v2

## Resumen

`Sglvn/legal-vinai-vi2en-v2` es un modelo de traduccion automatica neuronal vietnamita-ingles especializado en documentos legales. Lo desarrolla el usuario Sglvn de Hugging Face y parte del modelo base `vinai/vinai-translate-vi2en-v2` de VinAI, sobre el que se ha realizado un ajuste fino supervisado con un corpus de documentos legales vietnamitas e ingleses.

El modelo emplea una arquitectura mBART (transformer encoder-decoder) con 423.266.517 parametros en total, segun los metadatos del Hub, y 423.199.744 segun la model card. Su tarea es la traduccion bidireccional de direccion vietnamita a ingles (vi2en) en el dominio juridico, donde la terminologia tecnica y las estructuras oracionales largas suelen degradar el rendimiento de los modelos generalistas.

Es relevante para desarrolladores que necesiten traducir contratos, normativa o expedientes legales entre vietnamita e ingles con un modelo ligero (1,7 GB en pesos safetensors, cuantificable en GPU de consumo) y una licencia AGPL-3.0 que debe revisarse antes de uso comercial cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mBART (transformer encoder-decoder) |
| Parametros totales | 423.266.517 (metadatos Hub); 423.199.744 (model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en, vi |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `vinai/vinai-translate-vi2en-v2`, que a su vez deriva de mBART, un transformer encoder-decoder multilingue. La arquitectura completa tiene 423 millones de parametros y trabaja con tokenizacion SentencePiece de mBART, con tokens de idioma (`en_XX` como token de inicio del decodificador para la salida en ingles).

El entrenamiento consistio en un ajuste fino supervisado sobre el fichero `en-vi-train.csv`, que cubre 7 dominios legales y se divide mediante `StratifiedGroupKFold` sin fuga de datos (leak-free). La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base citado (VinAI Translate, INTERSPEECH 2022) se entreno con datos paralelos a gran escala; el fine-tuning legal hereda esa representacion y la especializa en vocabulario juridico.

## Capacidades

- Traduccion de texto de vietnamita a ingles (direccion vi2en, segun el nombre del modelo).
- Traduccion especializada en dominio legal: contratos, normativa, expedientes y documentos juridicos.
- Soporte de batch de frases en formato texto plano (pipeline `translation` de transformers).
- Manejo de oraciones largas y estructuras complejas propias del lenguaje juridico, aunque la longitud maxima real no esta declarada en la model card.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada a los dos idiomas declarados: ingles y vietnamita.

## Casos de uso

- Traduccion de contratos mercantiles vietnamitas al ingles para due diligence: se pasa el texto al pipeline de traduccion con `decoder_start_token_id` fijado a `en_XX` y se obtiene una version inglesa con terminologia legal coherente.
- Localizacion de normativa regulatoria para equipos internacionales: el modelo permite traducir textos normativos vietnamitas a ingles antes de su revision por asesores externos.
- Preprocesado en pipelines de e-discovery juridico: traduccion masiva de expedientes en vietnamita a ingles para indexarlos y buscarlos con motores de recuperacion en ingles.
- Generacion de borradores bilingues en herramientas de gestion documental: integracion como paso previo a la revision humana, reduciendo el coste de traduccion manual.
- Traduccion de sentencias y resoluciones judiciales en contextos de arbitraje internacional: el ajuste en 7 dominios legales reduce errores terminologicos frente a modelos generalistas.
- Analisis comparativo de contratos entre filiales vietnamitas y matrices angloparlantes: el modelo permite alinear clausulas traduciendo el texto vietnamita y comparandolo con la version inglesa existente.
- Soporte a sistemas de atencion juridica automatizada: traduccion de consultas de usuarios vietnamitas a ingles para que el sistema downstream procese la peticion con modelos entrenados en ingles.

## Benchmarks y rendimiento

La model card reporta el SacreBLEU sobre el conjunto de validacion con la firma 13a:

| Metrica | Valor |
|---|---|
| SacreBLEU (13a) | 44,13 |
| Precision (n-gramas 1/2/3/4) | 76,9 / 52,1 / 36,0 / 26,3 |
| BP | 1,000 |
| Ratio | 1,032 |
| Longitud hipotesis / referencia | 685.165 / 663.977 tokens |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se comparan resultados con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB para los pesos, mas overhead de activaciones; alrededor de 2-3 GB en total.
- VRAM estimada en fp16/bf16: aproximadamente 0,9 GB para los pesos, con 1,5-2 GB totales.
- VRAM estimada en cuantizacion int8: aproximadamente 0,5 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100, H100 y L4 son suficientes.
- Cabe sin problema en GPU de consumo: si, en GTX 1660, RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers (`pipeline("translation")`), TorchServe, TGI (con soporte para seq2seq) y ONNX Runtime. llama.cpp y Ollama no son adecuados porque el modelo es encoder-decoder y no esta convertido a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sglvn/legal-vinai-vi2en-v2 | 423 M | no disponible | AGPL-3.0 | Hugging Face, 0 descargas |
| vinai/vinai-translate-vi2en-v2 | ~275 M (mBART fine-tune) | no disponible | MIT (modelo base de VinAI; revisar) | Hugging Face; modelo base generalista vi2en |
| VietAI/envit5-translation | ~275 M | no disponible | MIT | Hugging Face; cobertura multilingue ampliada, no especializado en legal |
| google/mt5-small | ~300 M | no disponible | Apache 2.0 | Hugging Face; multilingue generalista, menor calidad en vietnamita legal |

La ventaja diferencial de este modelo es la especializacion en 7 dominios legales frente a los generalistas; como contrapartida, tiene menos descargas y validacion comunitaria que los modelos base de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste fino se realizo sobre un corpus legal de origen y composicion no detallados, por lo que el modelo puede heredar sesgos terminologicos o estilisticos de ese corpus.
- Riesgo de alucinacion en traduccion: como cualquier modelo generativo seq2seq, puede omitir, repetir o inventar informacion cuando el fragmento de entrada supera la longitud de contexto o contiene ruido; es obligatoria la revision humana en textos legales.
- Limitaciones de contexto e idioma: solo se declara direccion vi2en y los idiomas en/vi; la longitud maxima de contexto no esta declarada en la model card.
- Restricciones de licencia: AGPL-3.0 implica que la distribucion del modelo o de servicios derivados que se ofrezcan por red obliga a liberar el codigo correspondiente; para uso comercial cerrado hay que consultar con el departamento legal.
- Caveat de produccion: se debe fijar manualmente `decoder_start_token_id` al token de idioma destino (`en_XX`) porque no es el valor por defecto en mBART.
- La model card muestra una plantilla con el campo `YOUR_HF_USER` sin sustituir, lo que sugiere que el README no ha terminado de pulirse; conviene verificar los metadatos antes de confiar en la reproducibilidad del checkpoint.
- La fecha de creacion y actualizacion del modelo es 2027-01-01, con 0 descargas en el momento de la consulta: no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Sglvn/legal-vinai-vi2en-v2
- Modelo base: https://huggingface.co/vinai/vinai-translate-vi2en-v2
- Repositorio VinAI Translate: https://github.com/VinAIResearch/VinAI_Translate
- Paper de referencia (INTERSPEECH 2022): https://arxiv.org/abs/2204.03730
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.txt
