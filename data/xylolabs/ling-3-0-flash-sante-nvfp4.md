# Xylolabs/Ling-3.0-flash-Sante-NVFP4

## Resumen

Ling-3.0-flash-Sante-NVFP4 es una version cuantizada a FP4 (formato `modelopt_fp4`, esquema `W4A16_NVFP4`) del modelo inclusionAI/Ling-3.0-flash-Sante, realizada por Xylolabs. El modelo base es un MoE hibrido de 124.000 millones de parametros totales con 5,1B activos por token, especializado en razonamiento medico, investigacion sanitaria, deep research y flujos asistidos por herramientas, manteniendo las capacidades generales de Ling-3.0-flash.

La cuantizacion reduce el checkpoint a 77,02 GB (71,73 GiB), de modo que cabe en una sola NVIDIA H200 (141 GB), una RTX PRO 6000 (96 GB) o un DGX Spark de 128 GB. Solo se cuantizan a FP4 los expertos enrutados de las capas 2 a 41 y la capa MTP 42; el resto de componentes (capas densas 0 y 1, atencion, expertos compartidos, routers, normas, embeddings y `lm_head`) permanecen en BF16/F32, lo que limita la perdida de precision.

Es relevante ahora porque permite desplegar un modelo de 124B con contexto de hasta 256K en hardware unico de gama alta para centros de datos o estaciones de trabajo, con una degradacion medida frente al BF16 original de 0,0244 de KL medio en WikiText-2, chat y texto reservado. La licencia MIT del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido lineal: Kimi Delta Attention (KDA) + gated MLA + capas MoE dispersas, con capa MTP (multi-token prediction); `bailing_hybrid` |
| Parametros totales | 124B (modelo base) |
| Parametros activos | 5,1B por token |
| Longitud de contexto | 256K tokens (entrenamiento extendido) |
| Tipos de cuantizacion | NVFP4 `W4A16_NVFP4` (`modelopt_fp4`); componentes no cuantizados en BF16/F32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 77,1 GB) |
| Tamano de pesos | 77,02 GB (71,73 GiB) |
| Libreria | transformers (requiere `trust-remote-code`) |
| Backend recomendado | vLLM con `--quantization modelopt_fp4` y `--moe-backend marlin` en Hopper/Blackwell |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-flash-Sante emplea una arquitectura híbrida que combina atencion lineal Kimi Delta Attention (KDA), atencion gated MLA y capas MoE dispersas. Con 124B parametros totales y 5,1B activos por token, busca un equilibrio entre capacidad de razonamiento y coste de inferencia. El entrenamiento se extendio hasta 256K tokens de contexto para analisis de documentos largos, sintesis de evidencia e investigacion multi-paso. El modo de razonamiento (thinking) esta activado por defecto y el modelo soporta tool calling a traves de frameworks de servicio compatibles.

La version NVFP4 de Xylolabs aplica cuantizacion W4A16 solo a los expertos enrutados de las capas 2 a 41 y a la capa MTP 42. Las capas densas 0 y 1, la atencion, los expertos compartidos, los routers, las normas, los embeddings y el `lm_head` se mantienen en BF16/F32. En el despliegue con vLLM se recomienda `--moe-backend marlin` en Hopper y Blackwell para aplicar los clamps SwiGLU por capa (4 en capas enrutadas 35-41; 5 en capas compartidas 34-39; 7 en capas compartidas 40-41). Se admite decodificacion especulativa mediante MTP con `num_speculative_tokens: 1`. No se dispone de datos sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Razonamiento medico y conocimiento sanitario en tareas profesionales, razonamiento clinico complejo y seguridad sanitaria.
- Modo de razonamiento (thinking) activado por defecto; el parser de razonamiento de vLLM se invoca como `ling3`.
- Tool calling y function calling mediante frameworks de servicio compatibles.
- Flujos de deep research, sintesis de evidencia y analisis de documentos largos gracias a contexto de 256K tokens.
- Colaboracion multi-agente y razonamiento multi-paso.
- Capacidades generales heredadas de Ling-3.0-flash (generacion de texto conversacional, codigo, matematicas) segun declara el autor, sin benchmarks especificos aportados.
- Decodificacion especulativa nativa mediante capa MTP (multi-token prediction).
- Capacidades multilingues: no disponible (idiomas soportados no publicados).

## Casos de uso

- Analisis de historiales clinicos extensos: el contexto de 256K tokens permite ingerir notas clinicas, informes y articulos completos en una sola pasada para resumir y sintetizar evidencia antes de una revision humana.
- Investigacion medica asistida (deep research): combinar tool calling con razonamiento multi-paso para consultar bases bibliograficas, comparar estudios y elaborar sintesis de evidencia con trazabilidad de fuentes.
- Asistentes de soporte a profesionales sanitarios: respuestas con modo de razonamiento para consultas de farmacologia o guias clinicas, siempre con revision cualificada y sin sustituir el juicio medico.
- Extraccion estructurada de informes: procesar lotes de documentos medicos y devolver campos estructurados mediante function calling, integrable en pipelines de datos hospitalarios bajo cumplimiento normativo.
- Sistemas multi-agente de triaje documental: un agente orquestador delega en instancias del modelo tareas de clasificacion, resumen y verificacion cruzada, aprovechando la capa MTP para reducir latencia en generaciones largas.
- Despliegue de investigacion en una sola GPU: el checkpoint NVFP4 de 77 GB cabe en una H200 o RTX PRO 6000, lo que permite servir el modelo en un nodo unico para prototipos de investigacion sin infraestructura multi-GPU.
- Evaluacion comparativa de calidad tras cuantizacion: los scripts y CSVs de precision permiten reproducir la comparacion frente al BF16 original (KL y top-1) en WikiText-2, chat y texto reservado.

## Benchmarks y rendimiento

Precision de la cuantizacion NVFP4 (W4A16) medida en NVIDIA H200 frente al checkpoint BF16 original:

| Build | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 77,02 GB | 0,0086 | 97,04% | 0,0551 | 94,48% | 0,0093 | 96,09% | 0,0244 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card del modelo base menciona buen rendimiento en benchmarks sanitarios profesionales sin cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: 77,02 GB (71,73 GiB) de pesos; con overhead de contexto KV y activaciones, se recomienda un minimo de ~80-96 GB segun longitud de contexto.
- GPU recomendadas: 1x NVIDIA H200 (141 GB), 1x NVIDIA RTX PRO 6000 (96 GB) o un NVIDIA DGX Spark de 128 GB, segun la model card.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en configuraciones por debajo de 96 GB en una sola tarjeta.
- Despliegue: vLLM con `--quantization modelopt_fp4`, `--moe-backend marlin` (Hopper/Blackwell), `--trust-remote-code`, `--reasoning-parser ling3` y configuracion especulativa MTP (`num_speculative_tokens: 1`). No se documentan otros backends (llama.cpp, Ollama, TGI) para este formato NVFP4.
- Latencia y throughput: no disponibles (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Ling-3.0-flash-Sante-NVFP4 (Xylolabs) | 124B totales / 5,1B activos | 256K | MIT | Hugging Face | KL frente a BF16: 0,0244 medio |
| Ling-3.0-flash-Sante (inclusionAI) | 124B totales / 5,1B activos | 256K | MIT | Hugging Face, ModelScope | Referencia BF16 sin cuantizar |
| Ling-3.0-flash (inclusionAI) | No disponible | No disponible | No disponible | Hugging Face | No disponible |
| Alternativas sanitarias del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo de investigacion, no un dispositivo medico: las salidas pueden ser incompletas o incorrectas y no deben usarse como sustituto de consejo, diagnostico o tratamiento profesional.
- El uso en entornos de alto riesgo exige revision humana cualificada, verificacion independiente y cumplimiento de normativa de privacidad, seguridad y sanidad.
- La cuantizacion FP4 introduce degradacion frente al BF16 (KL medio de 0,0244; top-1 del 94,48% en chat), aceptable para prototipos pero evaluable caso a caso en produccion.
- Riesgo de alucinacion propio de modelos de lenguaje; no se documenta mitigacion especifica en la informacion disponible.
- El modelo requiere codigo remoto (`--trust-remote-code`) y un backend especifico (`modelopt_fp4` con backend marlin en Hopper/Blackwell); el despliegue fuera de vLLM no esta verificado en la documentacion.
- Los clamps SwiGLU por capa (4, 5 y 7 segun capa) deben aplicarse correctamente; omitirlos puede alterar la fidelidad numerica.
- Los idiomas soportados no estan publicados, por lo que el rendimiento fuera del ingles o chino no se puede garantizar.
- Licencia MIT del modelo base: permite uso comercial, pero el aviso sanitario y la responsabilidad de validacion recaen en el desplegador.
- El repo ocupa 77,1 GB y la descarga e inferencia exigen hardware de gama alta (H200, RTX PRO 6000 o DGX Spark).

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Revision base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante/tree/f74bd27bd26ffc71a50dd847805f8f7666ff0b43
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.0-flash-Sante
- Guia de ejecucion Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/ling-3.0-flash-sante-nvfp4/
- Repo de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Vercel AI Gateway: https://vercel.com/ai-gateway/models/ling-3.0-flash-sante
- InclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Documentacion de benchmarks y CSVs: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-NVFP4/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-NVFP4/blob/main/accuracy-by-size.csv
