# Xylolabs/Hy-MT3-7B-MLX-4bit

## Resumen

Hy-MT3-7B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo de traduccion automatica tencent/Hy-MT3-7B, publicado por Xylolabs. El modelo base tiene 7.000 millones de parametros y esta orientado a traduccion multilingue en 102 idiomas, incluyendo espanol, chino, ingles, aleman, frances, japones, coreano, arabe, hindi y un largo etcetera de lenguas de baja representacion como cebuano, waray, yiddish o tibetano.

La relevancia de esta ficha radica en que permite ejecutar un modelo de traduccion de 7B en hardware Apple Silicon con un peso de solo 4,35 GB en disco, lo que lo hace viable en portatiles y equipos de sobremesa sin GPU dedicada. La cuantizacion se ha validado frente al modelo en BF16 midiendo divergencia KL en WikiText-2, chat y texto reservado, ademas de chrF++ en seis direcciones de WMT24++, con una perdida de calidad moderada (chrF++ medio de 43,69 frente a 43,75 en la version de 8 bits).

El modelo se distribuye bajo licencia Apache 2.0 y se integra con la libreria `mlx-lm` de Apple, lo que simplifica su despliegue en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hunyuan v1 dense (transformer decoder-only, segun el tag `hunyuan_v1_dense`) |
| Parametros totales | 7B (segun la model card; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe version 8-bit del mismo autor |
| Idiomas soportados | 102 idiomas, entre ellos zh, en, es, de, fr, it, pt, ja, ko, ru, ar, hi, vi, th, tr, nl, pl, uk, id, ms y lenguas de baja representacion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`), tamano del repo 4,4 GB |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-7B emplea la arquitectura Hunyuan v1 en variante densa, es decir, un transformer decoder-only sin mezcla de expertos. Esta cuantizacion concreta no ha sido reentrenada: es una conversion a 4 bits del modelo original mediante el pipeline de cuantizacion de MLX, tal como indica la relacion `base_model_relation: quantized` en la model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo tecnicas de RLHF o DPO. Tampoco se detalla si la cuantizacion usa group size o metodos especificos como GPTQ o AWQ; la model card solo indica que se trata de una conversion a MLX 4-bit compatible con `mlx-lm` version 0.32.2. La validacion de calidad se realizo comparando la salida de la version 4-bit frente al modelo en BF16 mediante divergencia KL y chrF++.

## Capacidades

- Traduccion automatica en 102 idiomas, con prompt instructivo en lenguaje natural ("Translate the following text into English...").
- Traduccion bidireccional verificada en seis direcciones: en-zh, zh-en, en-ko, ko-en, en-ja y ja-en.
- Soporte de instrucciones en prompt para controlar el idioma de destino y evitar explicaciones adicionales en la salida.
- Capacidad multilingue amplia, incluyendo lenguas de bajos recursos (cebuano, waray, tibetano, yiddish, kurdo sorani, etc.).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido; el pipeline declarado es exclusivamente `translation`.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede traducir manuales y articulos entre espanol, ingles, chino o japones ejecutandose en un Mac con Apple Silicon, sin enviar datos a servicios en la nube, gracias al formato MLX y al peso de 4,35 GB.
- Localizacion de interfaces de aplicacion: con prompts del tipo "Translate the following text into Spanish", se pueden traducir cadenas de UI en lotes, manteniendo coherencia terminologica mediante prompts de sistema, en un portatil con 8-16 GB de RAM unificada.
- Traduccion de atencion al cliente multilingue: el modelo cubre 102 idiomas, lo que permite atender consultas en lenguas poco frecuentes (cebuano, waray, tibetano) sin depender de APIs comerciales que no las soportan.
- Procesamiento por lotes de corpus en investigacion: la version 4-bit permite ejecutar traduccion masiva en equipos sin GPU dedicada, con chrF++ medio de 43,69 en WMT24++, suficiente para estudios comparativos o generacion de datos sinteticos.
- Traduccion integrada en pipelines de edicion: al ejecutarse con `mlx-lm` desde linea de comandos, se puede encadenar con scripts de procesamiento de texto para traducir articulos, correos o informes antes de su publicacion.
- Prototipado de sistemas de traduccion en macOS: desarrolladores que necesitan evaluar un modelo de traduccion de 7B sin infraestructura GPU pueden usar esta cuantizacion como baseline reproducible frente al modelo en BF16.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al modelo BF16 y chrF++ en WMT24++:

| Metrica | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| Tamano | 4,35 GB | 7,97 GB |
| WikiText-2 KL | 0,075343 | 0,001188 |
| WikiText-2 top-1 | 89,343 % | 98,922 % |
| Chat KL | 0,039120 | 0,000574 |
| Chat top-1 | 93,412 % | 99,373 % |
| Held-out KL | 0,085422 | 0,002071 |
| Held-out top-1 | 90,765 % | 98,725 % |
| chrF++ (media 6 direcciones) | 43,69 | 43,75 |

chrF++ por direccion:

| Direccion | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| en-zh | 35,45 | 35,57 |
| zh-en | 53,34 | 53,63 |
| en-ko | 35,64 | 35,58 |
| ko-en | 55,07 | 54,98 |
| en-ja | 32,59 | 32,48 |
| ja-en | 50,02 | 50,24 |

La perdida de calidad en chrF++ es inferior a 0,1 puntos respecto a 8-bit, mientras que la divergencia KL en WikiText-2 es aproximadamente 63 veces mayor en 4-bit que en 8-bit, lo que indica que la cuantizacion agresiva afecta mas a la distribucion de probabilidades que a la calidad final de traduccion medida por chrF++.

## Requisitos de hardware

- VRAM/RAM unificada: el repo ocupa 4,4 GB, por lo que se necesita al menos 6-8 GB de memoria unificada para cargar el modelo y generar con margen.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con al menos 8 GB de RAM unificada; el formato MLX no se ejecuta en GPUs NVIDIA o AMD.
- Cabe en consumer hardware: si, en cualquier Mac con 8 GB o mas de RAM unificada; no es compatible con GPUs de escritorio convencionales.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card), mediante `mlx_lm.generate`; tambien puede integrarse en aplicaciones Python que usen la API de `mlx-lm`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-MLX-4bit | 7B | no disponible | Apache 2.0 | MLX 4-bit, 4,35 GB | chrF++ medio 43,69 en WMT24++ (6 direcciones) |
| Xylolabs/Hy-MT3-7B-MLX-8bit | 7B | no disponible | Apache 2.0 | MLX 8-bit, 7,97 GB | chrF++ medio 43,75; KL muy inferior |
| tencent/Hy-MT3-7B (base) | 7B | no disponible | Apache 2.0 | safetensors BF16 | Modelo original, 102 idiomas, sin cuantizar |

No se dispone de datos de benchmarks frente a otros modelos de traduccion como NLLB-200, M2M-100 o SeamlessM4T en la informacion proporcionada, por lo que no se incluyen comparaciones numericas con ellos.

## Limitaciones y advertencias

- La cuantizacion a 4 bits incrementa la divergencia KL frente a BF16 (0,075 en WikiText-2), lo que puede degradar tareas distintas de la traduccion si el modelo se reutiliza fuera de su proposito declarado.
- El modelo esta especializado en traduccion; no se documentan capacidades de razonamiento, codigo o tool calling, y su uso como modelo general no esta respaldado por la model card.
- No se especifica la longitud de contexto soportada, lo que limita el diseno de aplicaciones con documentos largos.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no es portable a entornos Linux con GPU NVIDIA sin reconvertir el modelo.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la model card; al tratarse de un modelo de traduccion, el riesgo principal es la omision o invencion de contenido en lenguas de bajos recursos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los archivos `LICENSE.txt` y `NOTICE` del repositorio por si existen atribuciones adicionales.
- El recuento de parametros del repositorio no esta verificado; el dato de 7B procede de la model card del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-8bit
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit/blob/main/BENCHMARKS.md
