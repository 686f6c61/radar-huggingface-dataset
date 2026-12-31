# reaperdoesntknow/GPT-X2-125M-CIx-Long-Context

## Resumen

GPT-X2-125M-CIx-Long-Context es un checkpoint de investigacion derivado de AxiomicLabs/GPT-X2-125M, publicado por el usuario reaperdoesntknow en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de lenguaje causal decoder-only de 126 millones de parametros (126.006.398 segun los metadatos del Hub) orientado a experimentos de contexto largo, codificacion posicional y optimizacion heterogenea. El modelo esta implementado con codigo personalizado de Transformers (model_type `gptx2`), por lo que requiere `trust_remote_code=True` para cargarse.

La arquitectura es un transformer compacto de 30 bloques con hidden size de 576, 9 cabezas de atencion de consulta y 3 cabezas key/value (Grouped-Query Attention, GQA), head_dim de 64, MLP SwiGLU con intermediate_size de 1536, RMSNorm y embeddings de entrada/salida atados. La longitud maxima de posiciones configurada es de 32.768 tokens, con RoPE (theta 100.000) y soporte opcional de escalado YaRN. El vocabulario es de 32.768 tokens y el unico idioma declarado es ingles.

Su relevancia es fundamentalmente de investigacion: incorpora un mecanismo experimental llamado Symplectic Metric-RoPE Governor, que modula las frecuencias rotacionales mediante un estado de reloj hamiltoniano global y por capa, inicializado de forma que reproduce el comportamiento RoPE estandar antes de aprender desviaciones. El entrenamiento se diseno alrededor de CIxOpt, un optimizador heterogeneo que enruta distintos tipos de parametros (matrices de proyeccion, normalizaciones, embeddings, parametros del governor) a reglas de actualizacion diferentes (AdamW, Lion, AdaMax, ASGD). No es un modelo para produccion: es un checkpoint para ablaciones de arquitectura, estudios de codificacion posicional y fine-tuning posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, estilo GPT-X2, con GQA, RoPE y SwiGLU |
| Parametros totales | 126.006.398 (126M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (max_position_embeddings); soporte opcional de escalado YaRN |
| Tipos de cuantizacion | No disponible (el repo solo publica pesos safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere codigo personalizado) |

Configuracion detallada del modelo:

| Campo | Valor |
|---|---|
| model_type | gptx2 |
| vocab_size | 32.768 |
| hidden_size | 576 |
| num_hidden_layers | 30 |
| num_attention_heads | 9 |
| num_key_value_heads | 3 |
| head_dim | 64 |
| intermediate_size | 1.536 |
| max_position_embeddings | 32.768 |
| rope_theta | 100.000,0 |
| rms_norm_eps | 1e-6 |
| tie_word_embeddings | true |

## Arquitectura y entrenamiento

El modelo sigue un diseno decoder-only con 30 bloques transformer. La atencion usa Grouped-Query Attention con 9 cabezas de consulta y 3 cabezas key/value (ratio 3:1), lo que reduce el coste de memoria de la cache KV frente a atencion multi-cabeza completa. Cada cabeza tiene dimension 64, de modo que la dimension total de atencion es 576, coincidente con el hidden size. Las capas feed-forward son SwiGLU con dimension intermedia de 1.536 (ratio 2,67x respecto al hidden size), y la normalizacion emplea RMSNorm con epsilon 1e-6. Los embeddings de entrada y la cabeza de salida estan atados, lo que ahorra 32.768 x 576 parametros. La implementacion incluye cache dinamica para generacion, manejo de position IDs compatible con left-padding y comportamiento seguro de la perdida de modelado causal cuando las etiquetas estan enmascaradas.

La innovacion principal es el Symplectic Metric-RoPE Governor, un mecanismo opcional que anade un estado de reloj global de estilo hamiltoniano, un estado de reloj simplectico local por capa, modulos de proyeccion metrica y deltas de masa y espin que modulan las frecuencias rotacionales de RoPE en funcion del contexto. Las proyecciones del governor se inicializan a cero para que el modelo arranque con comportamiento RoPE estandar y aprenda desviaciones solo si aportan. Incluye reordenamiento del estado de reloj compatible con beam search, diagnosticos de reloj y terminos opcionales de regularizacion. El entrenamiento se diseno con CIxOpt, un optimizador heterogeneo que combina actualizaciones AdamW, momentum de signo estilo Lion, enrutado AdaMax y promediado estilo ASGD, con vectorizacion foreach, centralizacion de gradientes, weight decay desacoplado, filtrado de cautela para actualizaciones de signo, hooks de decaimiento sensibles a activaciones y estado del optimizador en fp32 para seguridad con parametros fp16/bf16. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto causal en ingles con contexto de hasta 32.768 tokens.
- Razonamiento basico y continuacion de texto; el modelo es de 126M de parametros, por lo que su capacidad de razonamiento complejo es limitada.
- Codigo y matematicas: no se documentan capacidades especificas ni resultados que las respalden.
- Tool calling / function calling: no disponible; no se menciona soporte.
- Agentes y razonamiento multi-paso: no disponible; no se menciona soporte.
- Multilingue: solo ingles declarado.
- Capacidades especiales: soporte opcional de escalado YaRN para RoPE, governor simplectico experimental para modulacion de frecuencias posicionales, cache dinamica para generacion y diagnosticos de reloj.
- Fine-tuning posterior: el checkpoint esta pensado explicitamente para continuar el entrenamiento y realizar ablaciones de arquitectura.

## Casos de uso

- Investigacion de codificacion posicional: el modelo permite comparar RoPE estandar frente a RoPE modulado por el governor simplectico en tareas de contexto largo, gracias a la inicializacion a cero que garantiza paridad inicial.
- Estudio de optimizadores heterogeneos: sirve como banco de pruebas para CIxOpt, enrutando matrices de proyeccion a actualizaciones de signo, normalizaciones a AdamW y embeddings a AdaMax, y comparando convergencia frente a AdamW estandar.
- Ablaciones de arquitectura en modelos compactos: con 126M de parametros y 30 capas, es viable entrenar variantes en una sola GPU consumer para medir el efecto de GQA, SwiGLU, RMSNorm o el ratio de cabezas KV.
- Experimentos de contexto largo: la ventana de 32.768 tokens permite probar tecnicas de extension de contexto (YaRN, ajuste de rope_theta) y medir degradacion de perplejidad a distintas longitudes.
- Fine-tuning de instrucciones a pequena escala: el checkpoint base puede adaptarse con datasets pequenos para prototipos de generacion local, siempre que se acepte su limitada capacidad.
- Prototipos locales de generacion de texto: al ser un modelo de 126M, cabe en CPU o en GPU consumer y sirve para validar pipelines de inferencia con codigo personalizado antes de escalar a modelos mayores.
- Docencia y formacion: util para explicar en detalle GQA, RoPE, SwiGLU, RMSNorm y optimizadores personalizados sobre un modelo cuyo codigo es inspeccionable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "Benchmark results are not yet included".

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 126M de parametros ocupan aproximadamente 504 MB; en fp16/bf16, unos 252 MB; en cuantizacion de 8 bits, unos 126 MB; en 4 bits, unos 63 MB. A esto hay que sumar la cache KV, que con 30 capas, 3 cabezas KV de dimension 64 y contexto de 32.768 tokens en fp16 ronda los 360 MB por secuencia, por lo que el contexto largo domina el consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para contexto moderado; para contexto completo de 32.768 tokens se recomienda al menos 8 GB. GPU de datacenter como A100 o H100 no son necesarias y estarian infrautilizadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para contextos cortos.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser codigo personalizado y no publicarse GGUF, el despliegue se limita en la practica a transformers.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GPT-X2-125M-CIx-Long-Context | 126M | 32.768 | Apache 2.0 | Codigo personalizado, governor simplectico experimental, solo ingles |
| AxiomicLabs/GPT-X2-125M (base) | 125M (aprox.) | No disponible | No disponible | Modelo base del que deriva este checkpoint |
| GPT-2 (124M) | 124M | 1.024 | MIT | Arquitectura clasica, sin GQA ni RoPE, ampliamente soportado |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Modelo compacto moderno con soporte en ecosistema estandar |

La comparativa con GPT-2 y SmolLM-135M es orientativa: este checkpoint destaca por su ventana nominal de 32.768 tokens y por los mecanismos experimentales, pero carece de benchmarks publicados y de soporte en herramientas de inferencia estandar, a diferencia de los modelos citados.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte que puede inventar hechos, fechas, citas o detalles tecnicos.
- Sesgos conocidos: no se documentan evaluaciones de sesgo; al derivar de un modelo base de 125M entrenado presumiblemente en ingles, es esperable sesgo hacia contenido en ingles y limitaciones de cobertura cultural.
- Limitaciones de contexto e idioma: solo ingles; el soporte de contexto largo no garantiza razonamiento preciso a larga distancia, segun la propia model card.
- Restricciones de licencia: Apache 2.0, pero sujeta a los terminos del modelo base y de los datasets upstream si estos imponen restricciones adicionales.
- Caracter experimental: el governor simplectico y el optimizador CIxOpt son mecanismos de investigacion; el comportamiento puede diferir de lineas base entrenadas con AdamW.
- Seguridad no evaluada: la model card indica que el comportamiento de seguridad no se ha evaluado completamente.
- Uso fuera de alcance: no debe usarse como autoridad unica ni tomador de decisiones autonomo en contextos de alto riesgo (medico, legal, financiero, emergencias, seleccion de personal, infraestructura critica, vigilancia, ciberoperaciones autonomas).
- Dependencia de codigo personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio y revisarlo antes de usar en entornos de produccion.
- Sin benchmarks: no hay resultados publicados que permitan comparar su rendimiento real con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/GPT-X2-125M-CIx-Long-Context
- Modelo base: https://huggingface.co/AxiomicLabs/GPT-X2-125M
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
