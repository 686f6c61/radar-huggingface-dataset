# stobinet/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una coleccion de cuantizaciones GGUF derivadas de Qwen/Qwen3.8-27B, publicada por stobinet a partir del trabajo de huihui-ai. El modelo aplica "abliteration", una tecnica que elimina o atenua direcciones en el espacio de activaciones responsables de las respuestas de rechazo, con el objetivo de obtener un asistente conversacional con menos negativas y mayor apertura tematica. El pipeline declarado es image-text-to-text, lo que indica que conserva la torre visual del modelo base y admite entradas de imagen junto con texto.

El repositorio es inusualmente grande (865,3 GB) porque agrupa multiples familias de cuantizaciones: BF16, series UD, UD-DW, GSQ-RCO, Ternary, Swift, Underdog-Saluki y un parche denominado patch-unsloth que anade 27 pesos nuevos para compatibilidad con las cuantizaciones actualizadas de unsloth. La arquitectura del modelo base es de atencion hibrida, con componentes de estado (etiquetas ssm_out en los tensores) y una longitud de contexto muy elevada: la model card documenta una configuracion de 1.048.576 tokens con escalado RoPE tipo YaRN sobre una ventana original de 262.144.

La relevancia practica es doble: por un lado, ofrece un modelo de 27B con contexto de un millon de tokens ejecutable en local mediante llama.cpp; por otro, la variante Ternary (2 bits) apunta a inferencia on-device con kernels especificos de atencion ternaria. La licencia Apache 2.0 permite uso comercial, aunque el propio autor califica la abliteracion como un "proof-of-concept" y las variantes mas recientes como "test/validation".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (componentes de estado tipo SSM y atencion, segun la nomenclatura de tensores: ssm_out, attn_output) y torre visual; MTP presente |
| Parametros totales | 27B (segun la denominacion del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens documentados con YaRN (ventana original 262.144, factor de escala 4) |
| Tipos de cuantizacion | BF16, Q2_K_L, Q3_K_L, Q4_K_L, Q5_K_L, Q6_K_L, Q8_0_L, UD-IQ1_S hasta BF16, series GSQ-RCO, Ternary (2 bits), Swift, Underdog-Saluki, ademas de patch-all-5 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo etiquetado tambien con transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que combina capas de atencion con capas de estado recurrente (estilo SSM/Mamba-hybrid), lo que reduce el coste de memoria del cache KV en contextos muy largos frente a un transformer puramente atencional. La model card confirma la presencia de tensores ssm_out junto a attn_output y ffn_down, y menciona MTP (multi-token prediction), un mecanismo de decodificacion especulativa que permite generar varios tokens por paso. El contexto se extiende hasta 1.048.576 tokens mediante RoPE con escalado YaRN (scale 4 sobre 262.144 originales), con cache K y V en bf16.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible: no hay datos sobre numero de tokens, composicion del dataset ni si se aplico RLHF o DPO. Lo que si se detalla es el proceso de abliteracion: se identifican y modifican pesos especificos (token_embd, output, ffn_down, ssm_out, attn_output) para suprimir respuestas de rechazo. Las primeras 15 capas se mantienen sin ablacionar en la version principal, y en las series UD, UD-DW, GSQ-RCO, Swift y Underdog-Saluki solo se ablacionan las capas 22 a 52 (indice base 0). La torre visual y MTP no se modifican. En las cuantizaciones inferiores a Q8_0, los pesos objetivo de ablacion se convierten a Q8_0 (sufijo K_L) para mejorar la calidad de respuesta; en Q8_0 pasan a BF16 (sufijo Q8_0_L). La serie Ternary proviene de prism-ml/Ternary-Bonsai-2-27B-gguf y requiere el fork PrismML-Eng/llama.cpp, ya que llama.cpp estandar no ejecuta esos ficheros.

## Capacidades

- Generacion de texto conversacional multilingue (idiomas concretos no documentados).
- Comprension de imagen y texto (pipeline image-text-to-text, con fichero mmproj para llama-server).
- Razonamiento de multiples pasos y conversacion multi-turno con contexto de hasta 1M tokens.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen3.8, sin benchmarks publicados en la informacion disponible).
- Modo de pensamiento (thinking) segun las etiquetas think del modelo base; no se detalla su comportamiento tras la ablacion.
- Ejecucion local en CUDA y Metal, incluida inferencia on-device con cuantizaciones de 2 bits.
- Servidor compatible con la API de endpoints (etiqueta endpoints_compatible) via llama-server con plantillas Jinja.
- Decodificacion especulativa por MTP (no modificada por la ablacion).

## Casos de uso

- Procesamiento de documentos extensos en local: con 1.048.576 tokens de contexto, se puede cargar un libro tecnico completo o un repositorio de codigo y hacer preguntas sobre el sin troceado, usando llama-server con YaRN activado.
- Analisis de imagenes con descripcion y extraccion de texto: el fichero mmproj permite pasar capturas, diagramas o paginas escaneadas junto a una pregunta; util en pipelines de digitalizacion de archivо.
- Asistente de investigacion sin restricciones tematicas: la abliteracion reduce los rechazos en consultas sensibles (seguridad, analisis de contenido malicioso con fines defensivos), lo que resulta util en entornos controlados de red team y evaluacion de riesgos.
- Despliegue on-device con cuantizacion ternaria: la serie Ternary (2 bits) y los kernels de PrismML-Eng/llama.cpp permiten ejecutar un 27B en hardware con poca memoria, por ejemplo portatiles con GPU integrada o Apple Silicon.
- Generacion de codigo en pipelines de CI/CD: el modelo puede integrarse como servidor local compatible con OpenAI endpoints para revision de pull requests o generacion de tests, evitando enviar codigo propietario a la nube.
- Chatbot de atencion al cliente con memoria larga: el contexto de 1M tokens permite mantener el historial completo de una sesion o de un cliente recurrente sin resumenes intermedios.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio agrupa UD, UD-DW, GSQ-RCO, K_L y Ternary sobre el mismo base, lo que facilita medir el impacto de cada esquema en calidad y tamano.
- Fine-tuning y experimentacion academica: la licencia Apache 2.0 y el formato GGUF permiten adaptar el modelo con LoRA y redistribuir derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el recuento de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el.
- Configuracion de referencia documentada por el autor: 2x RTX 6000 Pro para BF16 con contexto de 1.048.576 tokens, -ngl 99, flash attention activada, cache K/V en bf16, batch 4096 y ubatch 1024.
- GPU recomendadas: RTX 6000 Pro (configuracion de referencia); para cuantizaciones bajas (Q2_K_L, Q3_K_L, Ternary) cabe en GPUs consumer con 16-24 GB, aunque el autor no publica cifras concretas.
- Opciones de despliegue: llama.cpp / llama-server (CUDA y Metal), con --jinja, --rope-scaling yarn, --rope-scale 4, --yarn-orig-ctx 262144 y --override-kv qwen2.context_length=int:1048576. La serie Ternary exige el fork PrismML-Eng/llama.cpp. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| stobinet/Huihui-Qwen3.8-27B-abliterated-GGUF | 27B (sin verificar) | 1.048.576 con YaRN | Apache 2.0 | Abliterado, GGUF, multimodal, multiples esquemas de cuantizacion |
| Qwen/Qwen3.8-27B | 27B | 262.144 nativo (1M con YaRN) | Apache 2.0 | Modelo base original, con rechazos intactos |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | 1.048.576 con YaRN | Apache 2.0 | Repositorio fuente de la abliteracion; stobinet lo redistribuye con variantes adicionales |
| unsloth/Qwen3.8-27B-GGUF | 27B | 262.144 nativo | Apache 2.0 | Cuantizaciones UD de referencia, no abliteradas |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | no disponible | Cuantizacion ternaria de 2 bits, requiere fork de llama.cpp |

## Limitaciones y advertencias

- La abliteracion es un "proof-of-concept" segun el propio autor: puede degradar capacidades de razonamiento, seguridad y coherencia en comparacion con el modelo base, sin que se publiquen mediciones.
- Las series Swift, Underdog-Saluki, Ternary y GSQ-RCO solo ablacionan las capas 22 a 52 y el autor las describe como "test/validation"; su calidad no esta validada.
- Los ficheros con sufijo K_L y Q8_0_L no son cuantizaciones estandar: Q2_K_L puede ocupar mas que Q3_K o Q4_K, lo que complica la planificacion de almacenamiento.
- La serie Ternary no funciona con llama.cpp estandar; requiere PrismML-Eng/llama.cpp y puede presentar advertencias de descargo al cargar.
- El contexto de 1M tokens depende de YaRN con factor 4 sobre 262.144 originales; la calidad en ventanas extremas no esta verificada y el coste de memoria crece con el cache K/V.
- No hay datos de idiomas soportados ni de sesgos; se recomienda evaluar el comportamiento en castellano antes de desplegar en produccion.
- La supresion de rechazos implica mayor riesgo de generar contenido danino o inexacto: en produccion conviene anadir filtros de salida y politicas de uso.
- El repositorio ocupa 865,3 GB; descargar solo la variante necesaria, no el repo completo.
- La fecha de creacion del repositorio (2026-12-20) y la ausencia de descargas y likes indican que no hay validacion comunitaria en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stobinet/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio fuente de la abliteracion: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Directorio patch-unsloth: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
- README del parche: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/blob/main/patch-unsloth/README-patch-unsloth.md
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Cuantizaciones GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Serie Ternary: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp para Ternary: https://github.com/PrismML-Eng/llama.cpp
- Serie Swift: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Serie Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Herramienta de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
