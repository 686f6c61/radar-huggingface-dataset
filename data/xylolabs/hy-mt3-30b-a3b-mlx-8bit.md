# Xylolabs/Hy-MT3-30B-A3B-MLX-8bit

## Resumen

Hy-MT3-30B-A3B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo de traduccion automatica tencent/Hy-MT3-30B-A3B, publicada por Xylolabs. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 30.064.719.872 parametros totales y unos 3.000 millones de parametros activos por token, disenado especificamente para traduccion multilingue en 102 idiomas. Esta version esta empaquetada para su uso con la libreria `mlx-lm` en hardware Apple Silicon, con un peso de repositorio de 32,0 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de traduccion de 30B parametros en equipos Mac con memoria unificada de 36 GB o superior, algo inviable con los pesos en BF16 (60,13 GB). La cuantizacion a 8 bits mantiene una fidelidad muy alta respecto al modelo original: la divergencia KL media frente a BF16 es de 0,035655 en WikiText-2 y la puntuacion chrF++ (media de seis direcciones sobre 1.200 segmentos de WMT24++) es de 43,91 frente a 43,80 del BF16, es decir, ligeramente superior.

El modelo hereda la licencia Apache 2.0 del modelo base y esta pensado para pipelines de traduccion de produccion en local, sin dependencia de APIs externas. Su arquitectura MoE con solo 3B parametros activos reduce el coste computacional por token, lo que se traduce en latencias razonables incluso en GPU integradas de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia Hy v3 |
| Parametros totales | 30.064.719.872 |
| Parametros activos | Aproximadamente 3.000 millones (segun denominacion A3B) |
| Longitud de contexto | Hasta 256K tokens segun memoria disponible (139K con 64 GB, 161K con 48 GB en 4-bit, 71K con 36 GB en 4-bit) |
| Tipos de cuantizacion | 8 bits (esta version); existe variante de 4 bits del mismo autor |
| Idiomas soportados | 102 idiomas, entre ellos es, en, zh, fr, de, ja, ko, ar, hi, ru, pt, it, entre otros |
| Licencia | Apache 2.0 (pesos); MIT para el codigo `hy_v3.py` |
| Formato de pesos | safetensors en formato MLX (cuantizado 8-bit) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-30B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) en el que, de los 30.064 millones de parametros totales, solo unos 3.000 millones se activan por token. Esta relacion de activacion reducida permite un throughput alto en inferencia manteniendo la capacidad representacional de un modelo de 30B. La familia Hy v3 esta especializada en traduccion automatica y cubre 102 idiomas, incluyendo lenguas de bajos recursos como yue (cantonés), ckb (kurdo sorani), war (waray), ceb (cebuano) o bo (tibetano).

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card de esta version cuantizada no documenta el proceso de entrenamiento del modelo original, solo el proceso de conversion a MLX y las metricas de fidelidad de la cuantizacion. La innovacion tecnica destacable de esta publicacion es la propia cuantizacion: se conserva el codigo del modelo en `hy_v3.py` (licencia MIT) y se ofrecen metricas de divergencia KL y chrF++ frente a BF16 para justificar la perdida minima de calidad.

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, con especial cobertura de lenguas asiaticas y de bajos recursos.
- Traduccion bidireccional entre pares como en-zh, zh-en, en-ko, ko-en, en-ja y ja-en, con puntuaciones chrF++ documentadas.
- Generacion de texto orientada a traduccion: la model card indica que el modelo debe producir solo el resultado traducido sin explicaciones adicionales cuando se le instruye asi.
- Soporte de instrucciones en lenguaje natural para controlar el formato de salida (por ejemplo, "Translate the following text into English...").
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.
- Capacidad multilingue amplia verificada por la lista de 102 idiomas de la model card.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede traducir manuales y guias entre cualquiera de los 102 idiomas soportados sin enviar datos a servicios externos, lo que es adecuado para empresas con requisitos de confidencialidad. La ventana de contexto de hasta 256K tokens permite procesar documentos largos en una sola pasada.
- Localizacion de productos de software: integracion en pipelines de CI/CD para traducir cadenas de interfaz y ficheros de recursos a multiples idiomas, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones.
- Subtitulado y traduccion de contenido audiovisual: el modelo puede traducir transcripciones y guiones con contexto largo, y su naturaleza MoE con 3B activos reduce el coste por token en comparacion con un modelo denso de 30B.
- Atencion al cliente multilingue: generacion de respuestas traducidas en tiempo real en centros de soporte que operan en decenas de idiomas, ejecutandose en un Mac Studio con 64 GB o mas.
- Investigacion en traduccion automatica de bajos recursos: el modelo cubre idiomas como ceb, war, yue o bo, lo que lo hace util para experimentos academicos sobre lenguas con pocos datos paralelos.
- Traduccion de correspondencia legal o medica: al ejecutarse en hardware propio, permite procesar documentos sensibles sin salir del perimetro de la organizacion, con la fidelidad de 8 bits documentada (KL de 0,035655 en WikiText-2).
- Prototipado rapido en Apple Silicon: desarrolladores que trabajan en Mac pueden probar un modelo de traduccion de 30B con `mlx-lm` sin necesidad de GPUs dedicadas, usando la variante de 4 bits (17,8 GB) en equipos de 36 GB.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a BF16, publicadas por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | chrF++ (6 dir.) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 17,76 GB | 0,083759 | 91,824% | 0,045647 | 93,941% | 0,115990 | 91,588% | 43,77 |
| MLX 8-bit | 31,96 GB | 0,035655 | 95,794% | 0,022650 | 96,863% | 0,066562 | 95,235% | 43,91 |
| BF16 | 60,13 GB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 43,80 |

chrF++ por direccion de traduccion:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 36,42 | 52,27 | 36,40 | 53,60 | 34,28 | 49,62 |
| MLX 8-bit | 36,33 | 52,40 | 36,91 | 53,97 | 34,37 | 49,50 |
| BF16 | 35,93 | 52,45 | 36,60 | 53,99 | 34,35 | 49,47 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo esta especializado en traduccion y el autor solo reporta metricas de fidelidad de cuantizacion y chrF++.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 32,0 GB para la version de 8 bits; 17,8 GB para la version de 4 bits.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card detalla configuraciones de Mac Studio M5 Max (32 y 40 nucleos de GPU) y M5 Ultra (80 nucleos de GPU).
- Cabe en consumer GPU de Apple: Mac Studio M5 Max con 36 GB (solo version 4-bit, contexto 71K), 48 GB (4-bit, contexto 161K), 64 GB (8-bit, contexto 139K), 96 GB (8-bit, contexto 256K), 128 GB (8-bit, contexto 256K), 256 GB (8-bit, contexto 256K) y 512 GB (8-bit, contexto 256K).
- No se documenta soporte para GPUs NVIDIA (A100, H100, RTX 4090) en esta version MLX; para esas plataformas habria que usar el modelo base en otro formato.
- Opciones de despliegue: `mlx-lm` version 0.32.2 o superior, con `--trust-remote-code` para cargar `hy_v3.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta version.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-MLX-8bit (este) | 30B totales, 3B activos | Hasta 256K | Apache 2.0 | MLX safetensors 8-bit | Traduccion en 102 idiomas, optimizado para Apple Silicon |
| Hy-MT3-30B-A3B-MLX-4bit | 30B totales, 3B activos | Hasta 161K | Apache 2.0 | MLX safetensors 4-bit | Misma familia, menor huella (17,8 GB), chrF++ 43,77 |
| tencent/Hy-MT3-30B-A3B (BF16) | 30B totales, 3B activos | No disponible | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar, 60,13 GB, chrF++ 43,80 |

No se dispone de informacion sobre otros modelos de traduccion comparables (por ejemplo, NLLB, M2M-100 o SeamlessM4T) en la documentacion proporcionada, por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una divergencia respecto a BF16 (KL de 0,035655 en WikiText-2 y 0,066562 en texto no visto), lo que puede afectar a traducciones de dominios muy especializados.
- El modelo esta especializado en traduccion; no se documentan capacidades de razonamiento general, codigo o matematicas, por lo que no es adecuado como modelo de proposito general.
- Riesgo de alucinacion en traduccion de textos ambiguos o con terminologia muy tecnica, especialmente en idiomas de bajos recursos donde los datos de entrenamiento son escasos.
- La licencia Apache 2.0 permite uso comercial, pero el codigo `hy_v3.py` esta bajo licencia MIT, lo que requiere revisar ambos ficheros (`LICENSE.txt`, `NOTICE` y `LICENSE.mlx-lm`) antes de redistribuir.
- Esta version esta limitada a hardware Apple Silicon con `mlx-lm`; no es portable a CUDA sin reconversion.
- La longitud de contexto efectiva depende de la memoria disponible: con 36 GB solo se alcanzan 71K tokens y con la version de 8 bits se necesitan al menos 64 GB para 139K tokens.
- No se documentan sesgos especificos del modelo en la informacion proporcionada, pero al cubrir 102 idiomas es probable que existan disparidades de calidad entre lenguas de altos y bajos recursos.
- El repositorio tiene muy pocas descargas (143) y cero likes en el momento de la consulta, lo que sugiere poca validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Variante de 4 bits: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Grafico de chrF++: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-8bit/resolve/main/accuracy-chrf-dark.png
