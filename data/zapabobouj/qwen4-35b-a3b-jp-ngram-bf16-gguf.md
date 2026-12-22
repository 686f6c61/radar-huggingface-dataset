# zapabobouj/Qwen4-35B-A3B-JP-ngram-BF16-GGUF

## Resumen

Qwen4-35B-A3B-JP-ngram-BF16-GGUF es un paquete GGUF publicado por el usuario zapabobouj a partir de `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated`, una version abliterada y ajustada al japones del modelo Qwen4-35B-A3B de Qwen. El modelo original es un transformer de mezcla de expertos (MoE) con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token, disenado para generacion de texto conversacional en japones e ingles.

La particularidad de este empaquetado es que mantiene en BF16 la tabla n-grama / Engram (`per_layer_token_embd.weight`, con dimensiones [128, 160003584]) y las proyecciones PLE, mientras que el tronco principal del modelo se cuantiza a UD-IQ4_NL. El archivo principal ocupa 33,1 GB y se acompana de un proyector multimodal BF16 de 861 MB para entrada de imagen. Esta pensado para ejecutarse en el motor Strata (Hakua), que lee la tabla PLE fila a fila desde el shard correspondiente.

El paquete es relevante para quienes necesitan un modelo MoE de gran tamano con capacidades de vision y sin direccion de rechazo (abliterated), ejecutable en GPU NVIDIA consumer con cuantizacion agresiva del tronco pero preservando precision en la tabla Engram. La licencia es la Qwen Community License, con la abliteracion como obra derivada de Huihui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla n-grama / Engram (PLE) |
| Parametros totales | 56 376 690 560 (metadatos del Hub); ~35B segun la model card |
| Parametros activos | ~3B por token (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_NL (tronco), BF16 (tabla Engram y proyecciones PLE) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Qwen Community License (license: other) |
| Formato de pesos | GGUF v3 (archivo principal de 33,1 GB) + mmproj BF16 de 861 MB |
| Tamano del repositorio | 34,0 GB |
| Modelo base | huihui-ai/Huihui-Qwen4-35B-A3B-abliterated |
| Descargas / likes | 447 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B de parametros totales y unos 3B activos por token, derivado de Qwen4-35B-A3B. Sobre esa base, Huihui aplico abliteracion (eliminacion de la direccion de rechazo en el espacio de activaciones) y un ajuste adicional para japones. El paquete de zapabobouj anade una tabla n-grama / Engram denominada `per_layer_token_embd.weight`, con forma [128, 160003584], que el motor Strata lee fila a fila mediante su lector PLE (`ngram/ple_reader.hpp`).

La cuantizacion es mixta: el tronco MoE se cuantiza a UD-IQ4_NL (unos 4 bits por peso), mientras que la tabla Engram y las proyecciones PLE se conservan en BF16 para no degradar la recuperacion de tokens por n-grama. El paquete incluye ademas un proyector multimodal BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`, 861 MB) para entrada de imagen. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento y codigo (capacidades heredadas de Qwen4-35B-A3B, sin datos especificos publicados en esta ficha).
- Entrada de imagen mediante el proyector multimodal `mmproj` BF16, en motores que lo soporten.
- Recuperacion de tokens mediante tabla n-grama / Engram (PLE) en BF16.
- Salida sin direccion de rechazo (abliterated), lo que permite respuestas sin filtros de seguridad del modelo original.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de texto en japones con calidad cercana al modelo original: el ajuste JP de Huihui y la tabla Engram en BF16 permiten mantener precision en la recuperacion de tokens japoneses, adecuado para asistentes conversacionales en ese idioma.
- Entrada multimodal en local: el proyector `mmproj` BF16 permite procesar imagenes en motores compatibles (Strata, llama.cpp con soporte de mmproj), util para descripcion de imagenes o extraccion de informacion visual en entornos sin API externa.
- Investigacion sobre abliteracion: el modelo permite estudiar el efecto de eliminar la direccion de rechazo en un MoE de 35B, comparando con el modelo base no abliterado.
- Evaluacion de cuantizacion mixta: sirve para medir el impacto de cuantizar el tronco a IQ4_NL manteniendo la tabla Engram en BF16, frente a cuantizaciones uniformes.
- Despliegue en GPU consumer con 24 GB: el archivo de 33,1 GB en IQ4_NL permite cargar el modelo en tarjetas como RTX 4090 o RTX 3090 con offload parcial o completo segun el motor, para prototipos de generacion de texto en japones.
- Generacion de codigo y texto tecnico sin filtros: al estar abliterado, puede usarse en pipelines internos donde se requiere salida sin censura, con revision humana obligatoria.
- Experimentacion con el motor Strata (Hakua): el paquete esta preparado especificamente para el lector PLE de ese motor, lo que lo convierte en banco de pruebas para el streaming de la tabla Engram.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se afirma ningun numero de precision, velocidad o calidad, y que la comprobacion en hardware del publicador es una prueba de humo, no un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal ocupa 33,1 GB en disco; en GPU se requiere al menos ~34 GB de VRAM para carga completa, o menos con offload parcial a CPU/RAM.
- GPU recomendadas: NVIDIA con CUDA 13.5, generaciones `sm_86` (RTX 30xx) y `sm_120` (RTX 50xx) segun la model card; A100 (80 GB) y H100 (80 GB) permiten carga completa sin offload.
- GPU consumer: cabe en RTX 4090 (24 GB) solo con offload parcial; no cabe completo en ninguna consumer actual de 24 GB.
- Opciones de despliegue: zapabob/Strata (Hakua), Niko1221/Strata; el formato GGUF v3 es compatible con llama.cpp y motores derivados, aunque la model card solo verifica Strata.
- CPU-only: posible pero mucho mas lento, segun la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-JP-ngram-BF16-GGUF (este) | 35B totales / ~3B activos | no disponible | Qwen Community License | GGUF (IQ4_NL + BF16 Engram) | Abliterado, JP, tabla Engram BF16, mmproj incluido |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / ~3B activos | no disponible | Qwen Community License | safetensors (base) | Modelo base sin cuantizar del que deriva este paquete |
| Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Qwen Community License | safetensors | Modelo original de Qwen, sin abliterar ni ajuste JP |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta abliterado: se ha eliminado la direccion de rechazo, por lo que la salida es sin censura y debe revisarse antes de cualquier uso en produccion.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion; la cuantizacion IQ4_NL del tronco puede degradar la precision respecto al modelo en BF16.
- La cuantizacion agresiva (IQ4_NL) pierde mas precision que cuantizaciones mayores; la model card lo advierte explicitamente.
- Idiomas limitados a japones e ingles; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no disponible; no se puede planificar el uso en tareas de contexto largo sin verificarla.
- Licencia Qwen Community License: redistribucion y uso comercial sujetos a sus terminos; la abliteracion es obra derivada de Huihui y debe respetarse su licencia.
- El paquete solo ha sido verificado en hardware por el publicador con Strata (Hakua); no hay reproduccion independiente de precision ni velocidad.
- El motor Strata requiere GPU NVIDIA de generacion soportada (sm_86, sm_120); el uso en CPU es posible pero mucho mas lento.
- El proyector multimodal solo es necesario para entrada de imagen; las rutas de texto no lo requieren.

## Enlaces

- Hugging Face: https://huggingface.co/zapabobouj/Qwen4-35B-A3B-JP-ngram-BF16-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen Community License: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata (Hakua): https://github.com/zapabob/Strata (referencia citada en la model card)
- Motor Strata upstream: https://github.com/Niko1221/Strata (referencia citada en la model card)
