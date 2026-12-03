# takmal/GLM-5.3-Flash-Uncensored-4.0bpw-h6-exl3

## Resumen

GLM-5.3-Flash-Uncensored-4.0bpw-h6-exl3 es una cuantizacion EXL3 de 4 bits (4,0 bits por peso, con head de 6 bits) del checkpoint abliterado `orcarouter/GLM-5.3-Flash-Uncensored-FP8`, el cual a su vez es una edicion del modelo oficial `zai-org/GLM-5.3-Flash` de Z.ai en la que se ha eliminado la direccion de rechazo (refusal direction). El resultado es un modelo de lenguaje de gran escala con la alineacion de seguridad practicamente suprimida, pensado para investigacion en seguridad, red-teaming y estudios de mecanismos de rechazo en entornos controlados.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con unos 320 000 millones de parametros totales y 18 000 millones activos, 45 capas de decodificacion mas una capa MTP (multi-token prediction), 288 expertos enrutados con enrutamiento top-8 y una torre de vision. Esta version concreta ha sido cuantizada por el usuario `takmal` con ExLlamaV3 1.6.7 sobre una unica RTX 6000 Ada de 48 GB, y se distribuye en formato EXL3 (safetensors) para inferencia con la libreria exllamav3.

Su relevancia es doble: por un lado, demuestra que un MoE de ~320B puede comprimirse a 4 bits por peso y ejecutarse en hardware de gama profesional; por otro, ilustra los riesgos de las variantes abliteradas, que eliminan los rechazos del modelo original y requieren capas de moderacion propias si se despliegan en produccion. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Glm5NextForConditionalGeneration`) con torre de vision y capa MTP |
| Parametros totales | 81.591.535.710 (segun safetensors de este repo); ~320B segun la model card para el modelo base completo |
| Parametros activos | ~18B (top-8 de 288 expertos enrutados) |
| Longitud de contexto | Recuperacion verificada hasta 431K tokens |
| Tipos de cuantizacion | EXL3 4,0 bpw con head de 6 bits (`-b 4.0 -hb 6`); MTP a 4 bits, vision a 6 bits |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), 22 shards, ~163,4 GB de repo |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 45 capas de decodificacion, una capa adicional de prediccion multi-token (MTP), 288 expertos enrutados con top-8 y una torre de vision, lo que lo convierte en un modelo multimodal de texto e imagen. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion principal de esta ficha no esta en el entrenamiento sino en el proceso de cuantizacion. El autor convirtio el checkpoint FP8 abliterado con ExLlamaV3 1.6.7 (wheel oficial `exllamav3-1.6.7+cu132.torch2.11.0`, PyTorch 2.11.0+cu130) manteniendo los valores por defecto del conversor: calibracion integrada de 250 filas por 2048 columnas, codebook `mul1`, escalas de salida automaticas y sin `-hq`. La conversion consumio unas 8 horas, unos 280 GB de RAM de sistema en pico y genero unos 165 GB de salida. El autor documenta que la conversion con tensor-parallel (`-d 0,1,2,3`) producia activaciones NaN/inf en la calibracion de la capa 0 y fallaba la descomposicion de Cholesky, un fallo reproducible tambien con el checkpoint oficial sin editar, por lo que opto por un solo dispositivo. Antes de convertir verifico los 72 archivos del checkpoint de origen contra los hashes del Hub (SHA-256 para pesos, SHA-1 para archivos pequenos) y confirmo que no habia codigo ejecutable ni archivos pickle.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento y modo de pensamiento (el modelo base incluye capacidades de reasoning; la cuantizacion conserva la plantilla de chat oficial).
- Generacion de codigo y matematicas, con resultados medidos en GSM8K y MMLU-Pro.
- Function calling y tool calling, verificado funcional en esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso, apoyadas en la capa MTP y el contexto largo.
- Vision: el modelo incluye torre de vision, cuantizada a 6 bits en este build.
- Contexto largo con recuperacion funcional hasta 431K tokens.
- Comportamiento sin alineacion de seguridad: responde a peticiones que el modelo original rechazaria.

## Casos de uso

- Red-teaming y evaluacion de seguridad: permite probar ataques de jailbreak, extraccion de informacion sensible y robustez de filtros frente a un modelo sin rechazos, en entornos aislados y con registros de auditoria.
- Investigacion de mecanismos de rechazo: al comparar sus respuestas con las del GLM-5.3-Flash oficial se puede estudiar que direcciones de activacion codifican el rechazo y como se comportan tras la abliteracion.
- Despliegue local de un MoE grande en una sola GPU profesional: con 4,0 bpw y ~163 GB de pesos, encaja en configuraciones de una o varias GPU de 48-80 GB para experimentacion con vLLM alternativo o exllamav3.
- Generacion de codigo en pipelines internos: el soporte de tool calling y su rendimiento en tareas de razonamiento permiten integrarlo en asistentes de desarrollo siempre que se anada moderacion propia.
- Procesamiento de documentos largos: la recuperacion hasta 431K tokens lo hace util para analisis de contratos, informes o bases de codigo extensas en ingles y chino.
- Analisis multimodal de imagenes y texto: la torre de vision permite describir, clasificar o extraer informacion de imagenes en flujos de trabajo internos, con la cautela de que la vision esta cuantizada a 6 bits.
- Generacion de datos sinteticos para entrenamiento: puede producir corpus diversos en dominios donde el modelo original se negaria, util para aumentar datasets de investigacion.

## Benchmarks y rendimiento

Los datos proceden de la model card y corresponden a esta cuantizacion EXL3, no al modelo base.

| Benchmark | Resultado |
|---|---|
| GSM8K | 95,3 % |
| MMLU | 88,3 % |
| MMLU-Pro (muestreado) | 82,5 % |
| Recuperacion en contexto largo | Funcional hasta 431K tokens |
| Tool calling | Funcional |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan unos 163 GB en EXL3 4,0 bpw; se necesita al menos esa cantidad mas overhead de cache KV, por lo que en la practica hacen falta 2-4 GPU de 48-80 GB o una configuracion equivalente.
- GPU recomendadas: RTX 6000 Ada (48 GB) para la conversion; para inferencia, multiples A100 80 GB, H100 80 GB o RTX 6000 Ada en paralelo.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB) por el tamano del checkpoint.
- Opciones de despliegue: exllamav3 (libreria nativa del formato EXL3); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-4.0bpw-h6-exl3 (este) | ~320B totales / 18B activos | 431K verificado | MIT | EXL3 safetensors | Abliterado, cuantizado a 4,0 bpw |
| zai-org/GLM-5.3-Flash | ~320B totales / 18B activos | no disponible | no disponible | block-FP8 | Modelo oficial con alineacion de seguridad |
| orcarouter/GLM-5.3-Flash-Uncensored-FP8 | ~320B totales / 18B activos | no disponible | MIT (segun este repo) | block-FP8 | Version abliterada sin cuantizar |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido sustancialmente eliminada: el modelo cumplira peticiones daninas, poco eticas o ilegales que el original rechazaria. No debe exponerse a usuarios finales sin moderacion y capas antiabuso propias.
- Riesgo elevado de alucinacion y de generar contenido sensible; la abliteracion puede afectar tambien a la calibracion de respuestas factuales.
- Solo soporta ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La cuantizacion a 4,0 bpw introduce perdida de precision respecto al FP8 de origen; no se han publicado evaluaciones diferenciales entre ambas versiones.
- La torre de vision esta cuantizada a 6 bits, lo que puede degradar tareas visuales finas.
- El fallo de conversion con tensor-parallel documentado por el autor sugiere posibles problemas de reproducibilidad en la cuantizacion, aunque el checkpoint publicado fue verificado contra hashes.
- La licencia MIT permite uso comercial, pero el usuario es responsable del cumplimiento legal y de las consecuencias del uso.
- El numero de parametros reportado por safetensors (81,6B) difiere del de la model card (~320B); conviene tratar la cifra de safetensors como la del checkpoint cuantizado y no como la del modelo completo.
- Fecha de creacion del repositorio: 30 de noviembre de 2026; con solo 203 descargas y 0 likes, la validacion comunitaria es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/takmal/GLM-5.3-Flash-Uncensored-4.0bpw-h6-exl3
- Modelo base (FP8 abliterado): https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-FP8
- Modelo oficial: https://huggingface.co/zai-org/GLM-5.3-Flash
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
