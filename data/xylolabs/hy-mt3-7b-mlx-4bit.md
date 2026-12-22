# Xylolabs/Hy-MT3-7B-MLX-4bit

## Resumen

Hy-MT3-7B-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo de traducción tencent/Hy-MT3-7B, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer denso de 7.000 millones de parámetros especializado en traducción automática, con soporte declarado para 102 idiomas, y esta variante reduce el peso del repositorio a 4,4 GB (4,35 GB de pesos) para facilitar la inferencia en equipos con memoria unificada limitada.

El interés de esta ficha radica en que permite ejecutar un modelo de traducción multilingüe de 7B en portátiles y equipos de sobremesa con chip M-series de Apple, sin depender de GPUs dedicadas ni de servicios en la nube. La model card publica métricas de degradación por cuantización (KL frente a BF16, top-1 y chrF++ en WMT24++) que permiten evaluar el coste de precisión del paso a 4 bits frente a la variante de 8 bits del mismo autor.

La licencia Apache 2.0 y la disponibilidad de pesos en safetensors dentro del ecosistema MLX lo hacen apto para uso comercial, siempre que se respeten las condiciones de atribución de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo `hunyuan_v1_dense`, segun el tag del repositorio) |
| Parametros totales | 7B (indicado en la model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | 102 idiomas, entre ellos zh, en, es, fr, de, it, pt, ja, ko, ru, ar, hi, vi, tr, nl, pl, uk, ca, etc. |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-7B es un transformer denso de 7.000 millones de parámetros orientado a traducción automática multilingüe, con 102 idiomas declarados. El tag `hunyuan_v1_dense` del repositorio indica que deriva de la familia Hunyuan de Tencent en su variante densa, no MoE. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO.

La variante aquí descrita es una cuantización a 4 bits realizada por Xylolabs con su pipeline Tensix BFP-GPTQ, convertida a MLX para su ejecución con `mlx-lm` (versión 0.32.2 en el ejemplo de uso). La model card documenta una corrección de pesos el 2 de diciembre de 2026 que redujo el KL en WikiText-2 de 0,1670 a 0,0753, lo que indica que las versiones anteriores del repositorio tenían una degradación notablemente mayor. No se mencionan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Traducción automática entre 102 idiomas, con instrucciones en lenguaje natural del tipo "Translate the following text into English..." y salida restringida al texto traducido.
- Pares de traducción documentados con métricas: en-zh, zh-en, en-ko, ko-en, en-ja y ja-en (media de seis direcciones sobre 1.200 segmentos de WMT24++).
- Cobertura de idiomas de bajos recursos y variedades lingüísticas: yue (cantonés), ckb (kurdo sorani), sd (sindhi), bo (tibetano), ug (uiguan), war (waray), ceb (cebuano), entre otros.
- Generación de texto condicionada por prompt; el ejemplo de la model card usa un prompt de traducción con instrucción explícita de no añadir explicaciones.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Traducción de documentación técnica en local: el modelo puede traducir ficheros Markdown o textos de referencia entre inglés, chino, español y otros idiomas soportados ejecutándose íntegramente en un Mac con chip M-series, sin enviar contenido confidencial a servicios externos.
- Localización de interfaces de producto: con 102 idiomas declarados, incluidos pares poco habituales como en-ceb o en-war, sirve para generar cadenas de interfaz en mercados secundarios donde los servicios comerciales tienen cobertura desigual.
- Traducción por lotes en pipelines de datos: el formato MLX y el tamaño de 4,35 GB permiten procesar corpus en un equipo de sobremesa Apple, integrando el modelo en scripts de preprocesado o enriquecimiento de datasets multilingües.
- Atención al cliente multilingüe en entornos con requisitos de privacidad: al ejecutarse en local, se puede desplegar como componente de traducción en un sistema de soporte que no puede externalizar conversaciones a APIs de terceros.
- Traducción de contenido editorial y subtítulos: los pares en-ja, ja-en, en-ko y ko-en tienen métricas chrF++ publicadas (32,59 a 55,07 en 4-bit), lo que permite estimar la calidad esperada antes de adoptarlo en flujos de subtitulado o localización de vídeo.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas KL y top-1 frente a BF16 en WikiText-2, chat y texto reservado, útiles para decidir entre la variante 4-bit (4,35 GB) y la 8-bit (7,97 GB) según la memoria disponible y la pérdida de calidad aceptable.
- Prototipado de investigación en traducción automática: al ser Apache 2.0 y estar disponible en safetensors, se puede usar como punto de partida para experimentos de ajuste fino o evaluación en idiomas de bajos recursos.

## Benchmarks y rendimiento

La model card publica métricas de degradación por cuantización frente a BF16, con KL en WikiText-2, chat y texto reservado, top-1 de coincidencia, y chrF++ como media de seis direcciones sobre 1.200 segmentos de WMT24++.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,35 GB | 0,075343 | 89,343% | 0,039120 | 93,412% | 0,085422 | 90,765% | 43,69 |
| Xylolabs MLX 8-bit | 7,97 GB | 0,001188 | 98,922% | 0,000574 | 99,373% | 0,002071 | 98,725% | 43,75 |

chrF++ por dirección:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 35,45 | 53,34 | 35,64 | 55,07 | 32,59 | 50,02 |
| Xylolabs MLX 8-bit | 35,57 | 53,63 | 35,58 | 54,98 | 32,48 | 50,24 |

La diferencia de chrF++ entre 4-bit y 8-bit es de 0,06 puntos en la media de seis direcciones, mientras que el KL en WikiText-2 es unas 63 veces mayor en 4-bit (0,075343 frente a 0,001188) y el top-1 cae unos 9,6 puntos porcentuales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos en 4-bit ocupan 4,35 GB; el repositorio completo mide 4,4 GB. Hay que sumar la memoria del contexto y de las activaciones, no cuantificada en la información disponible.
- Hardware objetivo: chips Apple Silicon con MLX (`mlx-lm` 0.32.2). No hay soporte documentado para GPU NVIDIA ni para CUDA en esta variante.
- Encaje en equipos de consumo: 4,35 GB de pesos caben en equipos Apple con 8 GB de memoria unificada, aunque el margen para contexto largo es reducido; con 16 GB o más el margen es amplio.
- Opciones de despliegue: `mlx-lm` mediante `mlx_lm.generate`; también es ejecutable a través de la guía Model Zoo de Xylolabs. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-MLX-4bit | 7B | No disponible | MLX safetensors 4-bit | Apache 2.0 | 4,35 GB; chrF++ medio 43,69; 102 idiomas |
| Xylolabs/Hy-MT3-7B-MLX-8bit | 7B | No disponible | MLX safetensors 8-bit | Apache 2.0 | 7,97 GB; chrF++ medio 43,75; top-1 98,9% en WikiText-2 |
| tencent/Hy-MT3-7B | 7B | No disponible | safetensors (BF16) | Apache 2.0 | Modelo base sin cuantizar; referencia de calidad |

No se dispone en la información proporcionada de comparativas frente a otros modelos de traducción de tamaño similar (por ejemplo, familias NLLB o M2M), por lo que no se incluyen datos de esos sistemas.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una degradación medible: el top-1 en WikiText-2 baja al 89,343% frente al 98,922% de la variante 8-bit, y el KL es unas 63 veces mayor. Para tareas sensibles a la fidelidad exacta de la salida conviene evaluar la 8-bit.
- La model card registra una corrección de pesos el 2 de diciembre de 2026 que redujo el KL de 0,1670 a 0,0753; versiones anteriores del repositorio tenían peor calidad. Conviene verificar la fecha de descarga de los pesos.
- El modelo está especializado en traducción: el prompt de ejemplo exige instruir explícitamente la dirección y restringir la salida. No hay evidencia en la información disponible de buen desempeño en tareas generales de razonamiento o generación abierta.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- La longitud de contexto no está publicada; no se puede garantizar el comportamiento en documentos largos.
- La variante está empaquetada exclusivamente para MLX, lo que limita su despliegue a hardware Apple Silicon; para servidores con GPU NVIDIA habría que recurrir al modelo base en otro formato.
- Aunque la licencia es Apache 2.0, el repositorio incluye ficheros `LICENSE.txt` y `NOTICE` que deben revisarse y conservarse en caso de redistribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Variante 8-bit: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-8bit
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-7b-mlx-4bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Pipeline Tensix BFP-GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit/blob/main/BENCHMARKS.md
