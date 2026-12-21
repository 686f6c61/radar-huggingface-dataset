# yagizyaman/Akort-Muse-Glimmer-1.5-30B-GGUF

## Resumen

Akort-Muse-Glimmer-1.5-30B-GGUF es una coleccion de seis archivos GGUF cuantizados del modelo base meta-models/Muse-Glimmer-1.5-30B, preparada por el usuario yagizyaman bajo la herramienta Akort para su uso con llama.cpp. La cuantizacion emplea una matriz de importancia (imatrix) generada a partir de texto mayoritariamente en turco, lo que orienta la asignacion de bits hacia los pesos mas sensibles en ese idioma. El modelo base cuenta con 27.854.794.240 parametros y un contexto de 8.192 tokens segun la model card.

La relevancia de esta publicacion radica en que ofrece variantes cuantizadas de 30B con calidad medida frente al original en BF16 sobre texto de traduccion ingles-turco, algo poco habitual en repositorios GGUF. El repositorio incluye el archivo imatrix, un JSON con las metricas de calidad y sumas SHA256, y compara sus resultados con las cuantizaciones de 4 bits de unsloth y de Meta sobre el mismo texto.

Se trata exclusivamente de una version de texto: el codificador de percepcion (vision) del modelo original no esta incluido. No es un lanzamiento oficial de Meta y su uso queda sujeto tanto a la licencia Apache 2.0 como a la politica de uso del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion por capas (solo dos cabezas key/value por capa; ventana de 2.048 tokens en 39 de sus 52 capas) |
| Parametros totales | 27.854.794.240 (etiquetado como 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (ventana completa; 2.048 en 39 de 52 capas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (por defecto), IQ4_XS, Q3_K_M |
| Idiomas soportados | Ingles (en) y turco (tr) |
| Licencia | Apache 2.0, sujeta ademas a Muse Glimmer 1.5 Usage Policy |
| Formato de pesos | GGUF (convertido desde safetensors BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27.854.794.240 parametros con una configuracion de atencion peculiar: solo dos cabezas key/value por capa y una ventana de 2.048 tokens en 39 de las 52 capas. Esta configuracion reduce de forma notable el coste de la cache KV: segun la model card, 8.192 tokens de contexto ocupan aproximadamente 0,2 GB con cache F16 por defecto (calculado a partir de la configuracion, no medido). No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

La contribucion de este repositorio no es el entrenamiento, sino la cuantizacion: los pesos se convirtieron de safetensors BF16 a GGUF con llama.cpp build b13355 y se cuantizaron con una imatrix derivada de texto mayoritariamente turco. No se entreno ni se fusiono ningun peso. Cada archivo se comparo con la referencia BF16 sobre el mismo texto de traduccion ingles-turco, midiendo divergencia KL media, coincidencia del token top y perplejidad.

## Capacidades

- Generacion de texto conversacional en ingles y turco.
- Traduccion ingles-turco, evaluada explicitamente en la model card como conjunto de medicion de calidad.
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada.
- Matematicas: no disponible en la informacion proporcionada.
- Vision: no incluida; el codificador de percepcion del original se ha omitido en estas conversiones.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y turco segun los metadatos.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion automatica ingles-turco en produccion: el modelo esta cuantizado con una imatrix de texto turco y su calidad se ha medido precisamente sobre texto de traduccion EN-TR, por lo que es la tarea para la que existen datos de validacion directos.
- Atencion al cliente en turco con llama.cpp: el contexto de 8.192 tokens y el bajo coste de cache KV (unos 0,2 GB) permiten mantener conversaciones multi-turno largas en equipos con memoria limitada.
- Despliegue local en estaciones de trabajo con GPU de consumo: la variante Q4_K_M (16,94 GB) o IQ4_XS (15,22 GB) cabe en GPUs de 24 GB como la RTX 4090, habilitando asistencia de escritura o resumen en turco sin conexion.
- Servicio de generacion de texto en servidores con RAM amplia: las variantes Q3_K_M (13,68 GB) e IQ4_XS permiten inferencia en CPU con llama.cpp cuando no hay GPU disponible, a costa de una mayor divergencia respecto a BF16.
- Evaluacion de cuantizaciones como referencia tecnica: el repositorio incluye imatrix, JSON de calidad y sumas SHA256, lo que lo convierte en material util para reproducir y comparar metodologias de cuantizacion con imatrix en turco frente a las de unsloth y Meta.
- Generacion de texto bilingue EN-TR en pipelines de datos: el modelo puede emplearse para normalizar, parafrasear o ampliar corpus en turco dentro de un pipeline por lotes con llama.cpp.
- Prototipado de asistentes conversacionales: la etiqueta conversational y la compatibilidad con endpoints permiten integrarlo rapidamente en pruebas de concepto de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si proporciona metricas de fidelidad de cuantizacion frente a BF16 sobre texto de traduccion ingles-turco:

| Archivo | Tamano | KLD media ↓ | Mismo token top ↑ | PPL ↓ | Notas |
|---|---:|---:|---:|---:|---|
| Q8_0 | 29,61 GB | 0,0005 | 99,1 % | 6,129 | Practicamente sin perdida |
| Q6_K | 22,87 GB | 0,0028 | 97,4 % | 6,138 | Calidad muy alta |
| Q5_K_M | 19,81 GB | 0,0047 | 97,1 % | 6,137 | Calidad alta |
| Q4_K_M (por defecto) | 16,94 GB | 0,0118 | 95,6 % | 6,159 | Calidad buena; opcion habitual |
| IQ4_XS | 15,22 GB | 0,0158 | 94,5 % | 6,177 | Cercano a Q4_K_M, mas pequeno |
| Q3_K_M | 13,68 GB | 0,0441 | 91,0 % | 6,357 | Calidad inferior; para memoria limitada |

Comparacion con otras cuantizaciones de 4 bits medidas sobre el mismo texto y con los mismos ajustes:

| Archivo | Tamano | KLD media ↓ | Mismo token top ↑ | PPL ↓ |
|---|---:|---:|---:|---:|
| Este repo: Q4_K_M | 16,94 GB | 0,0118 | 95,6 % | 6,159 |
| unsloth: UD-Q4_K_XL | 15,69 GB | 0,0379 | 92,9 % | 6,279 |
| Meta: INT4-Q4_K | 15,69 GB | 0,0385 | 92,7 % | 6,282 |

La propia model card advierte que Q4_K_M es 1,25 GB mayor que las otras dos variantes, que IQ4_XS (0,47 GB menor) obtiene KLD 0,0158 en el mismo texto y que la KLD mide la cercania a BF16, no el rendimiento en una tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,68 GB (Q3_K_M) y 29,61 GB (Q8_0) solo para los pesos; la model card recomienda dejar aproximadamente 1 GB adicional para contexto y buffers de llama.cpp.
- Cache KV: unos 0,2 GB para 8.192 tokens con cache F16 por defecto, segun calculo de la configuracion.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, Q4_K_M (16,94 GB) e IQ4_XS (15,22 GB) encajan en GPUs de 24 GB como la RTX 4090 con margen para contexto; Q8_0 y Q6_K requieren GPUs de 32 GB o superiores (A100 40 GB, H100).
- Cabe en GPU de consumo: si, en RTX 4090 o modelos con 24 GB usando Q4_K_M o inferiores; Q3_K_M (13,68 GB) puede caber en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (build b13355 usado para la conversion), con soporte de endpoints compatibles; otras herramientas como vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Akort-Muse-Glimmer-1.5-30B-GGUF (este repo) | 27,85B | 8.192 | GGUF (6 cuantizaciones) | Apache 2.0 + politica de uso | Imatrix en turco; calidad medida frente a BF16 |
| Muse-Glimmer-1.5-30B-INT4-Q4_K (Meta) | 27,85B | 8.192 | GGUF | Apache 2.0 + politica de uso | 15,69 GB; KLD 0,0385 en el mismo texto |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL (unsloth) | 27,85B | 8.192 | GGUF | Apache 2.0 + politica de uso | 15,69 GB; KLD 0,0379 en el mismo texto |
| Modelos de ~30B de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sin vision: el codificador de percepcion del modelo original no esta incluido; estas conversiones son solo de texto.
- Idiomas limitados: solo ingles y turco; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: no se aportan datos especificos, pero al ser un modelo de lenguaje generativo de 30B sin evaluacion de benchmarks publicada, el riesgo existe y debe mitigarse en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache 2.0, pero el uso queda ademas sujeto a la Muse Glimmer 1.5 Usage Policy, que puede imponer restricciones adicionales al uso comercial.
- No es un lanzamiento oficial de Meta; el repositorio no cuenta con su respaldo ni soporte.
- La calidad de las cuantizaciones se ha medido unicamente sobre texto de traduccion ingles-turco; el comportamiento en otras tareas (codigo, matematicas, razonamiento) no esta validado.
- La imatrix se genero con texto mayoritariamente turco, lo que puede sesgar la asignacion de bits hacia ese idioma en detrimento del ingles.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario.
- La model card original aparece truncada en la informacion proporcionada, por lo que pueden faltar detalles sobre arquitectura y entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yagizyaman/Akort-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion de unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Cuantizacion de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Herramienta Akort: https://github.com/Yaman-yagiz/akort
- llama.cpp build b13355: https://github.com/ggml-org/llama.cpp/releases/tag/b13355
