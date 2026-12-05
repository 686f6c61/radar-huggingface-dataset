# Xylolabs/Hy-MT3-30B-A3B-MLX-4bit

## Resumen

Hy-MT3-30B-A3B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo de traduccion automatica Hy-MT3-30B-A3B desarrollado por Tencent. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 30.064 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado especificamente para traduccion multilingue en 102 idiomas. Esta version, publicada por Xylolabs, convierte los pesos para que puedan ejecutarse en hardware Apple Silicon mediante la libreria mlx-lm.

El interes de esta ficha reside en que permite ejecutar un modelo de traduccion de 30B en equipos de consumo con memoria unificada, algo inviable con los pesos en BF16. La cuantizacion a 4 bits reduce el repositorio a 17,8 GB, lo que permite su despliegue en un Mac Studio con 36 GB de memoria unificada manteniendo una ventana de contexto efectiva de hasta 71K tokens. El modelo base esta liberado bajo licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia actual es doble: por un lado, cubre 102 idiomas con un unico modelo (incluyendo lenguas de bajos recursos como cebuano, waray, yiddish o tibetano); por otro, la cuantizacion MLX demuestra que es posible servir traduccion de alta calidad en local sin depender de APIs en la nube, con la consiguiente ventaja en privacidad y coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), variante hy_v3 |
| Parametros totales | 30.064.719.872 |
| Parametros activos | ~3.000 millones (A3B) |
| Longitud de contexto | Hasta 256K tokens (segun memoria disponible); 71K con 36 GB, 161K con 48 GB |
| Tipos de cuantizacion | 4-bit (esta version); existe version 8-bit del mismo autor |
| Idiomas soportados | 102 idiomas (ver lista en la model card) |
| Licencia | Apache 2.0 (pesos); codigo hy_v3.py bajo MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-30B-A3B es un transformer con capas de mezcla de expertos (MoE), con 30B parametros totales y aproximadamente 3B activos por token. Esta configuracion permite un coste computacional por token comparable a un modelo denso de 3B, manteniendo la capacidad representacional de un modelo de 30B. La arquitectura concreta se identifica en los tags como `hy_v3`, y el codigo de modelado (`hy_v3.py`) se distribuye en el propio repositorio bajo licencia MIT para su uso con `mlx-lm`.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo esta especializado en traduccion (pipeline_tag: translation) y cubre 102 idiomas, lo que sugiere un entrenamiento multilingue de gran escala, pero los detalles no estan disponibles. La innovacion tecnica destacable de esta version es la cuantizacion a 4 bits realizada por Xylolabs, que preserva la calidad de traduccion con una divergencia KL de 0,0838 frente a BF16 en WikiText-2 y un chrF++ medio de 43,77 en 1.200 segmentos de WMT24++ en seis direcciones.

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, incluyendo pares de bajos recursos (cebuano, waray, tibetano, yiddish, etc.).
- Traduccion bidireccional entre ingles y chino, coreano y japones con calidad medida (chrF++ de 34 a 53 segun direccion).
- Generacion de texto condicionada a instrucciones de traduccion (prompt-based), con salida controlada sin explicaciones adicionales.
- Capacidad de manejar contexto largo (hasta 256K tokens en configuraciones de alta memoria).
- No se documenta soporte de tool calling, function calling, agentes o vision en la informacion disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede traducir manuales y articulos largos aprovechando su contexto de hasta 71K tokens en un Mac Studio de 36 GB, sin enviar datos a la nube.
- Localizacion de productos multilingues: con 102 idiomas cubiertos, un unico modelo puede gestionar la localizacion de interfaces y textos de marketing para mercados asiaticos, europeos y africanos.
- Subtitulado y doblaje: la traduccion de segmentos cortos con salida limpia (sin explicaciones) encaja en pipelines de postproduccion que requieren texto listo para TTS o subtitulos.
- Atencion al cliente multilingue: el modelo puede traducir conversaciones multi-turno en tiempo real en un servidor Apple Silicon, manteniendo la privacidad de los datos del cliente.
- Investigacion linguistica: permite experimentar con pares de idiomas de bajos recursos (cebuano, waray, tibetano) sin depender de APIs comerciales que no los cubren.
- Traduccion offline en entornos air-gapped: al ejecutarse con mlx-lm en hardware Apple, puede desplegarse en entornos sin conexion, util en administraciones publicas o defensa.
- Procesamiento por lotes de corpus: la version 8-bit (32 GB) permite contextos de 256K en Mac Studio de 96 GB o mas, adecuada para traducir libros completos en una sola pasada.

## Benchmarks y rendimiento

Los datos publicados por el autor (Xylolabs) en la model card son los siguientes:

| Metrica | Xylolabs MLX 4-bit |
|---|---|
| Tamano | 17,76 GB |
| WikiText-2 KL | 0,083759 |
| WikiText-2 top-1 | 91,824% |
| Chat KL | 0,045647 |
| Chat top-1 | 93,941% |
| Held-out KL | 0,115990 |
| Held-out top-1 | 91,588% |
| chrF++ (media 6 direcciones) | 43,77 |

chrF++ por direccion:

| Direccion | chrF++ |
|---|---|
| en-zh | 36,42 |
| zh-en | 52,27 |
| en-ko | 36,40 |
| ko-en | 53,60 |
| en-ja | 34,28 |
| ja-en | 49,62 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo, dado que su proposito es la traduccion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,8 GB para la version 4-bit; 32,0 GB para la version 8-bit.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card detalla Mac Studio M5 Max (32 o 40 nucleos GPU) y M5 Ultra.
- Cabe en consumer GPU: no aplica directamente, ya que el formato MLX esta optimizado para Apple Silicon; para GPU NVIDIA seria necesario convertir a otro formato (no documentado en la informacion disponible).
- Opciones de despliegue: `mlx-lm` version 0.32.2 o superior, con `--trust-remote-code` para cargar `hy_v3.py`.
- Contexto maximo segun memoria: 71K con 36 GB, 161K con 48 GB, 256K con 96 GB o mas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-30B-A3B-MLX-4bit | 30B totales / 3B activos | Hasta 256K | Apache 2.0 | MLX safetensors 4-bit | Version cuantizada para Apple Silicon |
| tencent/Hy-MT3-30B-A3B | 30B totales / 3B activos | No disponible | Apache 2.0 | safetensors BF16 | Modelo base original |
| Xylolabs/Hy-MT3-30B-A3B-MLX-8bit | 30B totales / 3B activos | Hasta 256K | Apache 2.0 | MLX safetensors 8-bit | Mayor precision, 32 GB |

No se dispone en la informacion proporcionada de comparativas con otros modelos de traduccion (por ejemplo, NLLB, M2M-100 o SeamlessM4T), por lo que no se incluyen datos de rendimiento cruzado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo multilingue de gran escala, es probable que herede sesgos de sus datos de entrenamiento, pero no hay evidencia concreta.
- Riesgo de alucinacion: inherente a los modelos generativos; en traduccion puede producir contenido no presente en el texto fuente, especialmente en idiomas de bajos recursos.
- Limitaciones de contexto: la ventana efectiva depende de la memoria disponible; con 36 GB se limita a 71K tokens, insuficiente para documentos muy largos.
- Limitaciones de idioma: aunque cubre 102 idiomas, la calidad varia sustancialmente; los chrF++ publicados solo cubren seis direcciones (en/zh/ko/ja), sin datos para el resto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el codigo `hy_v3.py` esta bajo MIT; es necesario conservar los avisos de licencia (`LICENSE.txt`, `NOTICE`, `LICENSE.mlx-lm`).
- Caveat de produccion: el formato MLX solo se ejecuta en Apple Silicon; no es portable a GPU NVIDIA sin conversion adicional no documentada.
- La cuantizacion a 4 bits introduce una divergencia KL medible (0,0838 en WikiText-2) que puede degradar la calidad en textos especializados o idiomas de bajos recursos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Repositorio MLX: https://github.com/ml-explore/mlx
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
