# Xylolabs/GLM-4.6V-Flash-Text-GGUF

## Resumen

GLM-4.6V-Flash-Text-GGUF es una cuantizacion en formato GGUF del modelo zai-org/GLM-4.6V-Flash, publicada por Xylolabs. El modelo base es un transformer multimodal de la familia GLM-4.6V de Zhipu AI (zai-org), pero esta version concreta se ha convertido a una variante "text-only": se ha eliminado la torre de vision para que pueda ejecutarse con llama.cpp como un modelo puramente de generacion de texto. El resultado es un modelo de aproximadamente 9.400 millones de parametros (9,4 B) con licencia MIT, distribuido en multiples niveles de cuantizacion que van desde IQ1_S (3,1 GB) hasta Q8_0 (10 GB).

El interes practico de esta ficha reside en que ofrece un modelo de 9,4 B con ventana de contexto de 128K tokens segun la tabla de recomendacion de hardware del autor, ejecutable en GPU de consumo como una RTX 4090 o incluso en equipos con memoria unificada (Mac Studio, DGX Spark). La cuantizacion principal, IQ4_XS-imat, ocupa 5,262 GB y segun la model card mantiene un 93,534 % de top-1 frente al BF16 en WikiText-2, con una divergencia KL de 0,019683.

Es relevante ahora porque combina tres factores poco habituales en modelos de este tamano: licencia MIT (permisiva para uso comercial), contexto largo (128K) y un ecosistema de cuantizaciones amplio y verificado con metricas de fidelidad. No obstante, conviene senalar que la model card es escueta en cuanto a arquitectura interna, datos de entrenamiento y benchmarks de capacidades, por lo que muchos datos tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia GLM-4.6V); variante text-only derivada del modelo multimodal base |
| Parametros totales | 9.400.279.040 (9,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, Q2_K, Q3_K_M, Q4_K_S, Q4_K_M, IQ4_NL, IQ4_XS-imat, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, ko (segun metadatos; el modelo base podria soportar mas, no confirmado) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Por la nomenclatura GLM-4.6V y los metadatos (tag `glm4`), se trata de un transformer de la familia GLM-4 de Zhipu AI, originalmente multimodal (con torre de vision). Esta publicacion concreta es una conversion "text-only": se ha descartado la parte visual y se ha conservado unicamente el decoder de lenguaje, cuantizado a GGUF para su uso con llama.cpp. El numero de parametros del safetensors (9,4 B) corresponde al modelo resultante.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La cuantizacion se ha realizado con un fichero imatrix (`GLM-4.6V-Flash-Text.imatrix`, 11,02 MB) para la variante IQ4_XS, lo que indica un proceso de calibracion con importance matrix para preservar la fidelidad en cuantizaciones bajas. El autor declara que la mayoria de las variantes (Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ2_S, IQ3_M, etc.) estan "pending" y que sus tipos de tensor se han ajustado al tamano de cuantizaciones publicas de referencia, no necesariamente optimizadas con imatrix.

## Capacidades

- Generacion de texto conversacional en ingles y coreano (idiomas declarados).
- Razonamiento y generacion de codigo (capacidad esperable en la familia GLM-4, aunque no verificada en la model card).
- Ejecucion local con llama.cpp mediante `llama-cli` con el flag `--jinja`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No incluye vision: la variante es explicitamente text-only, aunque el modelo base sea multimodal.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.
- No se documentan capacidades de agentes multi-paso ni audio.

## Casos de uso

- Asistente conversacional local en ingles o coreano: con 9,4 B y cuantizacion IQ4_XS de 5,3 GB, puede desplegarse en una RTX 4090 (24 GB) o en un Mac con memoria unificada, gestionando conversaciones multi-turno con hasta 128K tokens de contexto.
- Procesamiento de documentos largos: la ventana de 128K permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada, sin fragmentacion.
- Generacion de codigo en entornos sin conectividad: al ejecutarse con llama.cpp de forma local, es adecuado para equipos de desarrollo que no pueden enviar codigo a APIs externas.
- Prototipado rapido de aplicaciones LLM: la licencia MIT y la disponibilidad de multiples cuantizaciones facilitan la integracion en demos y pruebas de concepto sin coste de licencia.
- Despliegue en hardware de gama alta con memoria unificada: la tabla del autor lo valida para DGX Spark (128 GB) y Mac Studio M5 Max (128 GB), lo que permite servir el modelo con contexto completo en una sola maquina.
- Traduccion y generacion de contenido en ingles-coreano: al declarar ambos idiomas, puede usarse para tareas de localizacion o atencion al cliente bilingue, aunque la cobertura real de idiomas no esta verificada.
- Fine-tuning ligero o adaptacion: al derivar de un modelo base con licencia MIT, es posible reentrenar o adaptar con LoRA sobre la version safetensors original (no sobre el GGUF).

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente al BF16, no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.).

| Metrica | IQ4_XS-imat | Tamano |
|---|---|---|
| WikiText-2 KL | 0,019683 | 5,262 GB |
| WikiText-2 top-1 | 93,534 % | 5,262 GB |
| Held-out KL | 0,073105 | 5,262 GB |
| Held-out top-1 | 92,078 % | 5,262 GB |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3,1 GB (IQ1_S) hasta ~10 GB (Q8_0); la recomendada IQ4_XS-imat ocupa 5,262 GB de pesos.
- GPU recomendadas segun el autor: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 5090 y modelos con 24 GB o mas, con contexto de 128K segun la tabla del autor.
- Memoria unificada: validado para DGX Spark (128 GB) y Mac Studio M5 Max (128 GB).
- Opciones de despliegue: llama.cpp (build especifico enlazado en la model card o superior), con `llama-cli -m <fichero> --jinja`. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de capacidades del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Text (esta ficha) | 9,4 B | 128K | MIT | GGUF | Text-only, cuantizaciones verificadas con KL |
| zai-org/GLM-4.6V-Flash (base) | 9,4 B | no disponible | MIT | safetensors | Multimodal, incluye vision |
| Alternativas de ~9 B | no disponible | no disponible | no disponible | no disponible | No se identifican comparables concretos en la informacion disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un derivado de GLM-4.6V, hereda los sesgos del modelo base, no evaluados aqui.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de veracidad ni de tasas de alucinacion.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta verificado y podria ser deficiente.
- La mayoria de las cuantizaciones (Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ2_S, IQ3_M, etc.) figuran como "pending" y sus tipos de tensor se han ajustado a tamanos de referencia, no optimizados con imatrix; solo IQ4_XS-imat tiene metricas de fidelidad publicadas.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1, IQ2, IQ3, Q2_K, Q3_K_M) estan marcadas por el autor como "para uso con memoria limitada", lo que implica perdida de calidad no cuantificada en la ficha.
- Licencia MIT: permite uso comercial, pero conviene revisar los terminos del modelo base zai-org/GLM-4.6V-Flash por si impone condiciones adicionales.
- Al ser text-only, no puede procesar imagenes aunque el modelo base sea multimodal.
- No se documenta soporte de tool calling ni de modo de razonamiento; no asumir estas capacidades en produccion sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF/blob/main/BENCHMARKS.md
- Paper referenciado en metadatos (arXiv:2507.01006): https://arxiv.org/abs/2507.01006
