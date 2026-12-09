# netprojects/Qwen4-35B-A3B-AtomicChat-Pi-LayerFit-MLX-5bit

## Resumen

Qwen4-35B-A3B-AtomicChat-Pi-LayerFit-MLX-5bit es una distribucion cuantizada en formato MLX del adaptador LoRA AtomicChat Pi sobre el modelo Qwen4-35B-A3B de Qwen. El paquete lo publica el usuario netprojects y esta pensado para inferencia en Apple Silicon mediante la libreria MLX. El modelo combina una arquitectura MoE (mezcla de expertos) con capacidades multimodales de imagen a texto, ya que la pipeline declarada es image-text-to-text.

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B. El adaptador AtomicChat Pi introduce ajustes de atencion mediante LoRA que se fusionan antes de la cuantizacion. Esta exportacion concreta aplica la asignacion LayerFit con lookup n-gram de 4 bits y grupo 32, conservando los pesos MTP (multi-token prediction) en BF16 nativo.

La relevancia de esta ficha es doble: por un lado documenta un caso de empaquetado MLX orientado a hardware de Apple, con un runner especifico (oMLX 0.8.5) y un procesador incluido; por otro, ilustra las practicas de publicacion de variantes cuantizadas de modelos MoE con adaptadores fusionados, algo cada vez mas comun en el ecosistema open source. El repositorio tiene 39,5 GB y, en el momento de la consulta, cero descargas y cero likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (segun safetensors del repo) |
| Parametros activos | 3.000 millones (nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit MLX con asignacion LayerFit; lookup n-gram 4-bit grupo 32; pesos MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 39,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. Incorpora pesos MTP (multi-token prediction) en BF16 nativo, que en el modelo base habilitan decodificacion especulativa; en este runner la especulacion esta desactivada. La pipeline image-text-to-text indica que el modelo procesa imagenes ademas de texto, aunque la model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens.

El proceso de publicacion parte del adaptador AtomicChat/Qwen4-35B-A3B-Pi-LoRA (step 070), fusionado a escala externa 1. Segun la model card, las dos proyecciones de atencion BF16 del adaptador eran identicas byte a byte entre la fuente fijada y el checkpoint Qwen4 actualizado con MTP, por lo que se fusionaron antes de cuantizar. La exportacion reutiliza la asignacion LayerFit estandar del modelo base, con lookup n-gram de 4 bits y grupo 32. No se documentan detalles de RLHF, DPO ni composicion del corpus.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), validado con un fixture de vision sintetico segun la model card.
- Tool calling estructurado con continuacion de resultado, probado en el paquete offline.
- Soporte de pesos MTP para decodificacion especulativa en el modelo base, aunque desactivada en el runner incluido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Prototipado local en Mac con Apple Silicon: el formato MLX y el runner oMLX 0.8.5 permiten ejecutar el modelo sin GPU dedicada, usando memoria unificada del chip.
- Asistentes conversacionales con contexto multimodal: la pipeline image-text-to-text permite construir chat que reciba capturas o imagenes junto con texto.
- Integracion de tool calling en agentes: el paquete offline valida llamadas estructuradas con continuacion de resultado, lo que sirve como base para pipelines de agentes en local.
- Evaluacion de adaptadores LoRA fusionados: util para investigadores que quieran comparar el efecto del adaptador AtomicChat Pi frente al modelo base Qwen4-35B-A3B.
- Pruebas de cuantizacion LayerFit: sirve como referencia para medir la perdida de calidad de la asignacion 5-bit con lookup n-gram 4-bit frente a BF16.
- Despliegue de bajo consumo en estaciones de trabajo Apple: el tamano de 39,5 GB encaja en equipos con 64 GB o mas de memoria unificada, permitiendo inferencia sin servidor GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el paquete no constituye una prueba de cliente Pi, ni prueba de mejora en rendimiento de codigo, ni validacion de decodificacion especulativa.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 39,5 GB en safetensors; se requiere al menos esa cantidad de memoria unificada, recomendandose 64 GB o mas en Apple Silicon.
- GPU recomendadas: chips Apple M-series con memoria unificada amplia (M2 Ultra, M3 Max, M4 Max o superiores). No esta pensado para GPU NVIDIA.
- Cabe en consumer GPU: no en el sentido habitual; esta orientado a Apple Silicon, no a tarjetas graficas dedicadas.
- Opciones de despliegue: MLX con el runner oMLX 0.8.5 incluido (`python run_qwen4.py`), con procesador empaquetado y lookup n-gram mapeado en memoria.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AtomicChat-Pi-LayerFit-MLX-5bit | 56,8 B totales / 3 B activos | no disponible | MLX safetensors 5-bit | Apache 2.0 | Esta ficha; orientado a Apple Silicon |
| Qwen4-35B-A3B (base) | 35 B totales / 3 B activos | no disponible | safetensors BF16 | Apache 2.0 | Modelo original sin adaptador |
| AtomicChat/Qwen4-35B-A3B-Pi-LoRA | 35 B totales / 3 B activos | no disponible | LoRA + safetensors | Apache 2.0 | Adaptador fuente, con opciones GGUF |

## Limitaciones y advertencias

- La model card advierte que el paquete no es una prueba de cliente Pi, no demuestra mejora en codigo y no valida decodificacion especulativa.
- La especulacion con pesos MTP esta desactivada en el runner incluido, por lo que no se aprovecha esa capacidad.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion.
- El modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no es portable a CUDA sin reconversion.
- El numero de parametros del repo (56,8 B) difiere del nombre comercial (35B-A3B), probablemente por incluir pesos MTP y otras proyecciones; conviene verificar el desglose antes de planificar memoria.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisarse contra las condiciones del modelo base y del adaptador fuente.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-AtomicChat-Pi-LayerFit-MLX-5bit
- Adaptador fuente: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA
- Commit del adaptador: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA/tree/ae51b31112e4eb683e09bea57301e7ea4116f939
- Checkpoint Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Guia del paquete LayerFit 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
