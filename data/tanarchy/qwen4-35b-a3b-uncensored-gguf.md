# tanarchy/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una version modificada (abliterated) del modelo Qwen/Qwen4-35B-A3B de Alibaba, publicada por el usuario tanarchy en Hugging Face. El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado para generacion de texto con soporte nativo de decodificacion especulativa mediante Multi-Token Prediction (MTP). La modificacion elimina el comportamiento de rechazo (refusal) proyectando direcciones de rechazo fuera de las capas de atencion, manteniendo el resto de los pesos byte a byte identicos a la conversion original.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning por edicion de pesos (no entrenamiento) sobre un modelo MoE de gran escala, con metricas cuantitativas de divergencia KL y tasas de rechazo. El autor reporta una reduccion del 90-93 % en rechazos (6-9 de cada 100 frente a 91 de cada 100 del original) con una divergencia KL de 0,075-0,079 respecto a una build sin editar. Solo 28 de 911 tensores se modifican: 27 escritores de atencion para la edicion de censura y la capa de salida para la correccion de idioma en filas de tokens CJK.

El repositorio ofrece builds de alta precision (BF16, Q8_K_XL, Q6_K_XL) en formato GGUF para llama.cpp, con un kit de injerto (graft kit) que permite aplicar la edicion a cualquier otro GGUF estandar del modelo base. La licencia es Apache 2.0 y el pipeline es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion lineal (SSM) y atencion completa, mas capa MTP para decodificacion especulativa |
| Parametros totales | 35B (aproximado; metadatos del Hub reportan 735.778.688 parametros de pesos completos, dato inconsistente con el nombre del modelo) |
| Parametros activos | A3B (aproximadamente 3B activos por token) |
| Longitud de contexto | Hasta 262K tokens en llama.cpp con KV en f16 (segun pruebas del autor); 196K en 24 GB con el injerto Unsloth |
| Tipos de cuantizacion | BF16, Q8_K_XL, Q6_K_XL (este repo); IQ3_XXS, IQ3_S en el repo GSQ-RCO; UD-IQ3_XXS experimental |
| Idiomas soportados | No disponible (la model card menciona correccion de idioma en filas CJK: chino, japones y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), layout GSQ-RCO de ISTA-DASLab |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 256 expertos enrutados, un experto compartido, router, embeddings, tabla de n-gramas y una capa MTP (Multi-Token Prediction) para decodificacion especulativa. Combina capas de atencion completa con capas de atencion lineal (denominadas ssm_out en la model card), lo que sugiere un diseno hibrido transformer-SSM. La decodificacion especulativa nativa funciona con el flag `--spec-type draft-mtp` en llama.cpp.

La modificacion de tanarchy no es un fine-tuning clasico: es una edicion de pesos por proyeccion de direcciones de rechazo (abliteration). Se editan las capas 8 a 34, con banda pico en las capas 16-21. Las fuerzas aplicadas a los escritores de atencion varian por rango: 2,7-3,5 en L16-21, 1,8-2,1 en L22-27 y 1,1-1,5 en L28-34; en L8-15 la fuerza es de 0,38-0,40. Las capas de atencion completa 19, 23, 27 y 31 reciben fuerza 1,26 (y 0,38 en la 31). Se aplican 1-3 direcciones por capa. Los expertos enrutados y el experto compartido quedan intactos desde la v1.2. La correccion de idioma se aplica solo a las filas de tokens CJK de `output.weight`.

El autor reporta que la edicion se almacena en BF16 con al menos el 98,7 % del cambio previsto en cada tensor editado. Las cuantizaciones GSQ-RCO conservan la banda principal casi intacta (98 % en capas 16-21 con IQ3_XXS) pero pierden la mayor parte de la parte ligera en capas 8-15 (28 %), por lo que los dos repositorios llevan ediciones efectivas ligeramente distintas.

## Capacidades

- Generacion de texto autoregresiva con contexto largo (hasta 262K tokens en configuraciones de 24 GB con KV f16).
- Razonamiento multi-paso y cadenas de pensamiento (capacidad heredada del modelo base; la model card no detalla si conserva etiquetas think).
- Generacion de codigo y matematicas (capacidad esperada del modelo base, no verificada en la informacion disponible).
- Decodificacion especulativa nativa mediante MTP (`--spec-type draft-mtp`), que acelera la inferencia.
- Comportamiento sin rechazos: 6-9 rechazos por cada 100 consultas frente a 91 del original.
- Soporte multilingue parcial: la correccion de idioma se limita a filas CJK de la capa de salida; el resto de idiomas depende del modelo base.
- No se menciona soporte de tool calling, function calling, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de rechazo en modelos MoE de gran escala comparando directamente las builds editadas y las originales, con metricas de divergencia KL y tasas de rechazo cuantificadas.
- Evaluacion de tecnicas de abliteration: sirve como referencia reproducible para medir el impacto de proyectar direcciones de rechazo en capas de atencion concretas (fuerzas por rango de capas, numero de direcciones), con un kit de injerto que permite aplicar la misma receta a otros GGUF.
- Generacion de texto creativo sin filtros: para aplicaciones donde se requiere contenido narrativo o de ficcion sin restricciones de rechazo, con la advertencia de que el modelo no tiene salvaguardas.
- Despliegue en llama.cpp con contexto largo: gracias a la decodificacion especulativa MTP y a la ventana de hasta 262K tokens, es adecuado para tareas de resumen o analisis de documentos extensos en entornos con 24 GB de VRAM.
- Comparacion de cuantizaciones: el repositorio incluye mediciones de KL frente a la build original para IQ3_XXS, IQ3_S y UD-IQ3_XXS, lo que permite elegir el compromiso entre tamano (13,4-17,3 GB) y fidelidad.
- Experimentacion con arquitecturas hibridas attention-SSM: al preservar el comportamiento nativo del modelo base (expertos, router, MTP), es util para probar la interaccion entre atencion lineal y atencion completa en modelos MoE.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si publica metricas de divergencia KL y tasas de rechazo:

| Metrica | Valor |
|---|---|
| Rechazos (este modelo) | 6-9 de cada 100 |
| Rechazos (original) | 91 de cada 100 |
| Reduccion de rechazos | 90-93 % |
| Divergencia KL vs original | 0,075-0,079 |
| Tensores modificados | 28 de 911 |

Tabla de divergencia KL por cuantizacion (wikitext, 16 x 2048 tokens, tabla n-gram BF16):

| Archivo | Tamano | KL vs original |
|---|---|---|
| ISTA IQ3_XXS, sin editar | 15,5 GB | 0,125 |
| GSQ-RCO IQ3_XXS (T) | 15,5 GB | 0,139 |
| GSQ-RCO IQ3_S (T) | 16,6 GB | 0,115 |
| Unsloth UD-IQ3_XXS, sin editar | 17,2 GB | 0,077 |
| Unsloth UD-IQ3_XXS + edicion (injerto) | 17,3 GB | 0,094 |

El autor cita que los benchmarks de ISTA sitúan el IQ3_XXS sin editar en el 100,2 % del promedio de tareas del modelo base.

## Requisitos de hardware

- VRAM estimada: las builds de este repo ocupan 31-72 GB (BF16, Q8_K_XL, Q6_K_XL), por lo que requieren GPUs de 40-80 GB. Las cuantizaciones GSQ-RCO (13,4-16,6 GB) caben en GPUs de 16-24 GB.
- GPU recomendadas: A100 80 GB, H100, o GPUs de 24 GB (RTX 4090, RTX 3090) con las cuantizaciones GSQ-RCO.
- Cabe en consumer GPU: si, con las cuantizaciones IQ3_XXS/IQ3_S (13,4-16,6 GB) en GPUs de 16-24 GB. Con el injerto Unsloth UD-IQ3_XXS (17,3 GB) se necesita aproximadamente 2,4 GiB mas de VRAM.
- Opciones de despliegue: llama.cpp (formato GGUF, con soporte de `--spec-type draft-mtp` para decodificacion especulativa). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el injerto Unsloth es aproximadamente un 8 % mas lento en prosa corta que las builds GSQ en el equipo de pruebas del autor (Strata). No se publican cifras absolutas de tokens por segundo.
- Contexto en 24 GB: 262K tokens con KV en f16 para las builds GSQ; 196K para el injerto Unsloth. El injerto IQ3_S fallo a 262K en llama.cpp incluso con expertos de 8 capas en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face (tanarchy) |
| Qwen4-35B-A3B-Uncensored-GGUF (este repo) | 35B totales / 3B activos | Hasta 262K en llama.cpp | Apache 2.0 | Hugging Face (tanarchy) |

La diferencia principal entre este repo y el GSQ-RCO es la precision de la edicion: este repo almacena la edicion en BF16 (al menos 98,7 % del cambio previsto), mientras que las cuantizaciones GSQ-RCO conservan la banda principal pero pierden parte de la edicion ligera en capas 8-15. El modelo original tiene comportamiento de rechazo en 91 de cada 100 consultas frente a 6-9 del editado.

## Limitaciones y advertencias

- El modelo elimina deliberadamente el comportamiento de rechazo; no dispone de salvaguardas de seguridad y puede generar contenido danino o inapropiado. No es apto para produccion sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; la edicion de pesos puede afectar la coherencia en dominios sensibles.
- La correccion de idioma se limita a filas CJK de la capa de salida; el rendimiento en otros idiomas no esta documentado.
- Las cuantizaciones GSQ-RCO pierden parte de la edicion en capas 8-15 (28 % retenido con IQ3_XXS), por lo que la edicion efectiva difiere entre repositorios.
- El injerto Unsloth UD-IQ3_XXS es experimental: el IQ3_S fallo a 262K de contexto en llama.cpp.
- Los metadatos del Hub reportan 735.778.688 parametros de pesos completos, dato inconsistente con el nombre del modelo (35B) y no aclarado en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria del comportamiento.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazos en produccion exige evaluacion legal y de seguridad propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GSQ-RCO: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Version v1.1 del GSQ-RCO: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF/tree/v1.1
- Version v1.0 del GSQ-RCO: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF/tree/v1.0
- Perfil del autor: https://huggingface.co/tanarchy
- Colecciones del autor: https://huggingface.co/tanarchy/collections
- Apoyo al autor: https://ko-fi.com/tanarchy
