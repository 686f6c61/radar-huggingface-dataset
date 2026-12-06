# xenoautomaton/Qwen3.8-27B-abliterated-cyber-preview-W8A16

## Resumen

Qwen3.8-27B-abliterated-cyber-preview-W8A16 es un checkpoint cuantizado en INT8 (weight-only, formato compressed-tensors) del modelo hotdogs/Qwen3.8-27B-abliterated-cyber-preview, un derivado "abliterated" (sin rechazo) de la familia Qwen3.5 orientado a tareas de ciberseguridad. Lo publica el usuario xenoautomaton y su aportacion principal no es el modelo en si, sino el artefacto de cuantizacion: un checkpoint nativo para vLLM que evita el plugin experimental GGUF y que ha sido validado funcionalmente en una A100 de 40 GB.

El modelo base cuenta con 27.781.427.952 parametros (aproximadamente 27,8 mil millones), arquitectura transformer de la familia qwen3_5 con capacidades multimodales de imagen a texto, y un contexto nativo de 262.144 tokens. Esta version W8A16 mantiene activaciones en 16 bits y pesos en INT8 con grupos simetricos de 128, lo que reduce el peso del repositorio a unos 31,62 GB.

Es relevante para desarrolladores que necesitan desplegar un modelo grande con contexto muy largo en hardware de una sola GPU sin recurrir a GGUF ni a plugins no soportados. La model card documenta el comando exacto de vLLM, el uso de decodificacion especulativa MTP y metricas de throughput medidas, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia qwen3_5, multimodal imagen-texto, con tensor MTP (multi-token prediction) |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; 32.768 tokens en la configuracion de servicio probada; hasta 99.008 tokens ajustados por memoria en A100 40 GB |
| Tipos de cuantizacion | INT8 weight-only (W8A16), grupos simetricos de 128, activaciones de 16 bits; RTN sin datos (data-free) |
| Idiomas soportados | no disponible (la model card menciona pruebas de traduccion al chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (INT8); existe una variante GGUF Q6_K/Q4_K_M separada |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia qwen3_5 con soporte de entrada de imagen y texto, e incluye tensores MTP (multi-token prediction) que permiten decodificacion especulativa. La cuantizacion se realizo con llmcompressor 0.15.0 y compressed-tensors 0.20.1 mediante RTN (round-to-nearest) sin datos de calibracion, con grupos simetricos de 128 y activaciones en 16 bits. Se mantuvieron sin cuantizar los pesos de vision, los embeddings, el lm_head, los tensores MTP y las proyecciones de control GDN pequenas; el archivo quantization-provenance.json documenta las exclusiones completas y la revision de origen (2fbed4d2a8cbf450797dfdcd65bb5ccef74569df).

No se realizo RL ni fine-tuning adicional durante la cuantizacion. El autor advierte que el proceso es con perdida (lossy). La innovacion tecnica destacable es el uso de decodificacion especulativa MTP con un token especulativo, que en las pruebas eleva el throughput de 39,8 a 56,4 tok/s con prompts de 4.832 tokens. La model card no detalla la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO en su origen.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 262.144 tokens nativos).
- Razonamiento con modo thinking, gestionado en vLLM mediante el parser qwen3.
- Generacion de codigo, incluyendo ejecucion de funciones Python generadas (verificado en las pruebas funcionales).
- Tool calling / function calling, con soporte de eleccion automatica de herramienta en vLLM (parser qwen3_coder).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), aunque la inferencia de vision no fue probada por el autor.
- Capacidades multilingues: se verifico una traduccion al chino, aunque no se documenta la lista de idiomas.
- Decodificacion especulativa MTP para acelerar la generacion.
- Comportamiento "abliterated": el modelo base ha sido modificado para reducir los rechazos, lo que afecta a su comportamiento ante contenido sensible.

## Casos de uso

- Analisis de ciberseguridad sobre documentos extensos: el contexto nativo de 262.144 tokens permite procesar informes de incidentes, logs o codigo fuente completo en una sola pasada, algo adecuado para triaje y correlacion de evidencias.
- Asistencia en revision de codigo y generacion de scripts: el modelo genera funciones Python ejecutables (verificado) y soporta tool calling, por lo que puede integrarse en pipelines de CI/CD para tareas de analisis estatico asistido.
- Despliegue de API compatible con OpenAI: la model card proporciona un comando de vLLM con parsers de herramientas y razonamiento, lo que permite exponer el modelo como servicio con autenticacion por clave.
- Recuperacion aumentada sobre corpus largos: con hasta 99.008 tokens ajustados en una A100 40 GB y una prueba de recuperacion de 98.376 tokens superada, sirve para preguntas sobre bases documentales amplias.
- Traduccion y procesamiento multilingue: las pruebas incluyen traduccion al chino, por lo que es utilizable en tareas de localizacion, con la cautela de que la lista de idiomas no esta documentada.
- Prototipado en Google Colab: el notebook restore_colab.ipynb permite levantar vLLM con MTP en una A100 40 GB de Colab sin recuantizar, util para demos y evaluacion rapida.
- Investigacion sobre modelos sin rechazo: util para estudiar el comportamiento de variantes abliterated en entornos controlados, con las advertencias eticas correspondientes.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Solo incluye mediciones de throughput en una A100-SXM4-40GB con contexto de 32.768 tokens, una secuencia, temperatura 0 y thinking desactivado:

| Variante / motor | Tokens de prompt | Tokens de salida | tok/s extremo a extremo | tok/s en streaming |
|---|---:|---:|---:|---:|
| W8A16 / vLLM 0.34.0 MTP=0 | 4.832 | 256 | 39,8 | 41,5 |
| W8A16 / vLLM 0.34.0 MTP=0 | 32 | 256 | 41,0 | 41,9 |
| W8A16-MTP / vLLM 0.34.0 MTP=1 | 4.832 | 256 | 56,4 | 60,0 |
| W8A16-MTP / vLLM 0.34.0 MTP=1 | 32 | 256 | 66,0 | 68,8 |

Las cifras son medianas excluyendo calentamientos. Con el limite de contexto ampliado se mantuvieron aproximadamente 69 tok/s en el benchmark de entrada corta y 60 tok/s en el de entrada de 4,8K. El autor indica explicitamente que son pruebas funcionales y de rendimiento limitadas, no una evaluacion exhaustiva de calidad.

## Requisitos de hardware

- VRAM estimada: aproximadamente 34,4 GiB observados en una A100 de 40 GB con contexto de 32K y una secuencia; el peso de los pesos es de unos 31,62 GB.
- GPU recomendadas: NVIDIA A100 40 GB (validada por el autor); se requiere al menos 40 GB para el contexto probado. GPU de 24 GB no son suficientes para este checkpoint.
- Consumer GPU: no cabe en tarjetas de consumo de 24 GB o menos en esta configuracion; para esos casos seria necesario recurrir a la variante GGUF Q4_K_M del mismo autor.
- Opciones de despliegue: vLLM 0.34.0 con PyTorch 2.14.0+cu130 (comando documentado con --language-model-only, --enable-auto-tool-choice, --tool-call-parser qwen3_coder, --reasoning-parser qwen3 y --speculative-config con method mtp). No requiere el plugin GGUF experimental.
- Latencia y throughput: entre 39,8 y 66,0 tok/s segun MTP y longitud de prompt (ver tabla anterior). El ajuste automatico de contexto del launcher de Colab alcanza 99.008 tokens al 95% de utilizacion en A100 40 GB.
- Memoria KV: el ajuste nativo de 262.144 tokens fallo la comprobacion de memoria KV en la A100 de 40 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| xenoautomaton/Qwen3.8-27B-abliterated-cyber-preview-W8A16 | 27,8 B | 262.144 nativo; 32.768 probado | INT8 compressed-tensors | apache-2.0 | Validado en vLLM con MTP |
| xenoautomaton/Qwen3.8-27B-abliterated-cyber-preview-MTP-GGUF | 27,8 B (base) | no disponible | GGUF Q6_K / Q4_K_M | apache-2.0 | Requiere plugin GGUF experimental en vLLM; menor huella en disco |
| hotdogs/Qwen3.8-27B-abliterated-cyber-preview | 27,8 B | 262.144 | BF16 original | apache-2.0 | Modelo base sin cuantizar; mayor requisito de VRAM |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es con perdida (lossy); el autor no publica una evaluacion de calidad que cuantifique la degradacion respecto al modelo base.
- No se realizo RL ni fine-tuning adicional sobre el checkpoint cuantizado.
- La inferencia de vision no fue probada, aunque el pipeline declare image-text-to-text.
- Las pruebas de validacion son seis comprobaciones funcionales (aritmetica, ordenacion, traduccion al chino, ejecucion de una funcion Python, generacion de tool call y recuperacion), no un benchmark exhaustivo.
- El modelo base es "abliterated", lo que reduce los rechazos ante contenido sensible; implica riesgos de uso indebido y requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- La lista de idiomas soportados no esta disponible; solo se verifico una traduccion al chino.
- El contexto nativo de 262.144 tokens no cabe en una A100 40 GB; el maximo practico medido ronda los 99.008 tokens.
- Licencia apache-2.0, lo que permite uso comercial, pero se deben respetar los creditos y terminos upstream del modelo base.
- El servicio publico desplegado por el autor exige clave de API en las rutas de inferencia y control; conviene usar una clave separada al exponer el modelo.
- El modelo tiene muy poca traccion (76 descargas, 0 likes) y fue publicado recientemente, por lo que carece de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/xenoautomaton/Qwen3.8-27B-abliterated-cyber-preview-W8A16
- Modelo base: https://huggingface.co/hotdogs/Qwen3.8-27B-abliterated-cyber-preview
- Variante GGUF: https://huggingface.co/xenoautomaton/Qwen3.8-27B-abliterated-cyber-preview-MTP-GGUF
- Notebook de recuperacion en Colab: deployment/restore_colab.ipynb (dentro del repositorio)
- Detalles de recuperacion: deployment/COLAB_RESTORE.md (dentro del repositorio)
- Procedencia de la cuantizacion: quantization-provenance.json (dentro del repositorio)
