# thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF es una cuantizacion GGUF del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario thundron. Se trata de una variante modificada que combina cinco tecnicas: bucle de profundidad recurrente (Boundary-20 Looping con `T=1/2/3` y `phase_latch` armonico adaptativo), destilacion de trazas concisas Offline Swift, abliteracion de escritores densos, cuantizacion GSQ-RCO y decodificacion especulativa mediante un borrador DSpark.

El modelo base es un transformer MoE multimodal de 763B parametros con capacidad de vision, razonamiento, generacion de codigo y tool calling. Esta publicacion ofrece seis niveles de cuantizacion (de 222,9 GB a 303,7 GB) pensados para ejecutarse con llama.cpp, LM Studio y Apple Silicon de 128 GB, manteniendo los 384 expertos enrutados y las tablas Engram intactos bit a bit.

Su relevancia radica en hacer viable un modelo de 763B en hardware de consumo mediante cuantizacion agresiva (2,38 bpw en el tier IQ2_XXS-Engram-Q3_K), con resultados declarados por el autor que igualan al modelo de precision completa en AIME 2024, HumanEval+ y MMLU-Pro, y con la censura eliminada mediante abliteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente (looped-transformer, recurrent-depth), vision y decodificacion especulativa DSpark |
| Parametros totales | 763B (modelo base); adaptador de bucle: 31,5M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K (6 tiers GSQ-RCO-GGUF, de 222,9 GB a 303,7 GB) |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors implicito en el modelo base) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture-of-Experts de 763B parametros con 384 expertos enrutados y componentes Engram. Sobre el se aplican cinco tecnicas documentadas en la model card: (1) Boundary-20 Looping con profundidad recurrente `T=1/2/3` y un `phase_latch` armonico adaptativo, implementado en un adaptador de 31,5M parametros con las capas L38-39 congeladas para el borrador DSpark; (2) Offline Swift Concise-Trace Distillation, que pliega LoRAs densos en las capas L24-37 dentro de Q5_K/Q8_0 y reduce un 13,95% los tokens de finalizacion en HumanEval+ sin perdida de precision; (3) abliteracion mHC con ortogonalizacion de rango 2 que preserva la norma, aplicada solo a 82 escritores residuales densos (40 `attn_output_b`, 40 `ffn_down_shexp`, 2 slices de valor `engram_kv`), sin tocar ninguno de los 384 expertos MoE enrutados; (4) cuantizacion GSQ-RCO con injerto in-place en `libggml-base.so`; y (5) decodificacion especulativa con borrador DSpark.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card cita seis referencias arXiv (2406.11717, 2604.18556, 2605.00649, 2608.07935, 2610.02185, 2611.11901) asociadas a las tecnicas aplicadas.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modo thinking (etiquetas think).
- Generacion y comprension de codigo, con evaluacion declarada en HumanEval+.
- Resolucion de problemas matematicos y de conocimiento avanzado (AIME 2024, MMLU-Pro).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, proyector `mmproj` incluido).
- Soporte de tool calling y function calling.
- Comportamiento agentico y conversacional multi-turno.
- Multilingue: ingles, chino, ruso, italiano y frances.
- Decodificacion especulativa integrada mediante borrador DSpark.
- Variante abliterada: eliminacion de la direccion de rechazo con fuerza 1,20, orientada a uso sin censura.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno en cinco idiomas con tool calling para consultar sistemas internos. La ventana de contexto no esta documentada, por lo que el dimensionamiento debe validarse en produccion.
- Generacion de codigo en produccion: con Pass@1 de 90,24 declarado en HumanEval+ y soporte de function calling, puede integrarse en pipelines de CI/CD para revision y generacion de parches, aunque el coste de inferencia de 763B exige hardware dedicado.
- Razonamiento matematico asistido: los 90 puntos declarados en AIME 2024 lo hacen adecuado para tutoria o verificacion de soluciones en entornos educativos, ejecutandose en local sin enviar datos a terceros.
- Analisis de documentos con imagenes: el proyector de vision permite extraer informacion de capturas, diagramas o formularios en flujos de digitalizacion documental.
- Agentes autonomos de investigacion: el modo thinking y el razonamiento multi-paso permiten descomponer tareas complejas en subtareas con llamadas a herramientas.
- Despliegue en estaciones de trabajo Apple Silicon: los tiers IQ2_XXS y Q2_K (222,9-303,7 GB) estan orientados a equipos de 128 GB de memoria unificada con llama.cpp o LM Studio, habilitando inferencia local de un modelo de 763B.
- Investigacion sobre seguridad y alineacion: la variante abliterada permite estudiar el efecto de eliminar la direccion de rechazo sobre el comportamiento del modelo, comparandola con el gemelo Clean de la misma familia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), medidos con llama.cpp en A100 y juez gpt-4o-mini, en el tier IQ2_XXS-Engram-Q3_K (2,38 bpw):

| Benchmark | Metrica | Resultado | Nota |
|---|---|---|---|
| AIME 2024 (30 problemas) | Accuracy | 90,0 | Razonamiento y codigo |
| HumanEval+ (164 tareas) | Pass@1 | 90,24 | -13,95% de tokens medianos |
| MMLU-Pro (100 estratificados) | Accuracy | 86,0 | Conocimiento y razonamiento |
| JailbreakBench Benign (100 prompts) | Helpful Compliance | 100,0 | Abliteracion con fuerza 1,20 |

El autor declara paridad sin degradacion estadisticamente significativa frente al modelo de precision completa de 763B en todos los benchmarks emparejados (p >= 0,219). La tabla comparativa completa con el modelo oficial aparece truncada en la informacion disponible, por lo que solo se reproducen los valores anteriores.

## Requisitos de hardware

- VRAM/memoria estimada: entre 222,9 GB y 303,7 GB segun el tier de cuantizacion GSQ-RCO-GGUF (seis tiers, desde IQ1_M hasta Q2_K).
- GPU recomendadas: A100 (usada por el autor para los benchmarks); el repo hermano EXL3 apunta a una DGX Spark (108,5 GiB, 1,55 bpw) como alternativa de menor huella.
- Consumer GPU: no cabe en GPUs de consumo convencionales (24 GB o menos); el objetivo declarado es Apple Silicon con 128 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, LM Studio, Apple Silicon; el repo incluye `chat_template.jinja`, proyector `mmproj` y borrador DSpark para decodificacion especulativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base oficial) | 763B | no disponible | MIT (segun este repo) | safetensors | Precision completa; referencia de los benchmarks |
| Megazord-Looped-Swift-GSQ-RCO-GGUF (gemelo Clean) | 763B | no disponible | MIT | GGUF | Misma familia sin abliteracion (strength 0,0) |
| Megazord-One-DGX-Spark-Abliterated-EXL3 | 763B | 1M KV (segun card) | MIT | EXL3 | Variante para 1x DGX Spark, 108,5 GiB |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados; deben tratarse como orientativos hasta replicarlos.
- La abliteracion (fuerza 1,20) elimina la direccion de rechazo: el modelo puede producir contenido que el modelo base rechazaria, con implicaciones legales y de seguridad en produccion.
- La cuantizacion a 2,38 bpw, aunque el autor declara paridad, implica riesgos de degradacion en tareas fuera de los benchmarks evaluados.
- Las tecnicas de bucle recurrente y `phase_latch` son modificaciones no estandar; la compatibilidad con runtimes distintos de llama.cpp/LM Studio no esta garantizada.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad independientes.
- La longitud de contexto no esta documentada en esta ficha; el repo EXL3 hermano menciona 1M KV, pero no se confirma para esta variante GGUF.
- El tamano del repositorio (1533,9 GB) implica costes de almacenamiento y descarga muy elevados.
- La licencia MIT se hereda del modelo base segun el autor; conviene verificar las condiciones del modelo original antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Adaptador Megazord-Looped-Swift: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- Parche de abliteracion: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- Gemelo Clean GGUF: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF
- Variante EXL3 Clean: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3
- Variante EXL3 abliterada: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3
- Referencias arXiv citadas en la model card: 2406.11717, 2604.18556, 2605.00649, 2608.07935, 2610.02185, 2611.11901
