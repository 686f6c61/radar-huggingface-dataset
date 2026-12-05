# Xylolabs/gemma-4-31B-it-MLX-4bit

## Resumen

Gemma 4 31B IT es un modelo de lenguaje multimodal desarrollado por Google DeepMind, publicado con pesos abiertos bajo licencia Apache 2.0. Forma parte de la familia Gemma 4, que incluye variantes densas y Mixture-of-Experts en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). Esta ficha cubre la version cuantizada a 4 bits en formato MLX publicada por Xylolabs, derivada del checkpoint original `google/gemma-4-31B-it`.

El modelo base acepta entrada de texto e imagen (con audio nativo en los modelos E2B, E4B y 12B) y genera texto. Incorpora modos de razonamiento configurables (thinking), soporte nativo del rol `system`, function calling y una ventana de contexto de hasta 256K tokens en los modelos de tamano medio. Con 30.697 millones de parametros reales en safetensors, es un modelo denso orientado a estaciones de trabajo y servidores.

La version de Xylolabs convierte los pesos a MLX y los cuantiza a 4 bits, omitiendo la torre de vision. El resultado ocupa 17,974 GB y esta pensado para `mlx-lm` sobre Apple Silicon. Es relevante porque permite ejecutar un modelo de 31B en equipos con memoria unificada de 36 GB, con una fidelidad respecto a BF16 del 92,135% en top-1 y una divergencia KL de 0,061549 sobre conversaciones de plantilla de chat en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4; la familia incluye variantes densas y MoE) |
| Parametros totales | 30.697.345.280 (~30,7B) |
| Parametros activos | no disponible (variante densa, no MoE) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; en esta cuantizacion MLX, hasta 256K segun memoria disponible (73K con 36 GB, 181K con 48 GB, 256K con 96 GB o mas) |
| Tipos de cuantizacion | 4-bit (este repo) y 8-bit (repo hermano de Xylolabs) |
| Idiomas soportados | Mas de 140 idiomas segun el modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`); no se publican GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4, disenado por Google DeepMind con enfasis en razonamiento, codigo y capacidades agenticas. La familia combina variantes densas y Mixture-of-Experts; el 31B es una variante densa. Gemma 4 introduce soporte nativo del rol `system` en la plantilla de chat, modos de thinking configurables y function calling nativo. El informe tecnico asociado es arXiv:2607.02770.

Esta publicacion concreta no entrena el modelo: convierte los pesos de `google/gemma-4-31B-it` (commit 842da3794eaa) a MLX y los cuantiza a 4 bits, eliminando la torre de vision. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo original; esa informacion corresponde al informe tecnico de Google. La evaluacion de fidelidad se realizo contra los pesos MLX BF16 usando conversaciones en ingles y coreano con la plantilla de chat del modelo.

## Capacidades

- Generacion de texto y razonamiento con modos de thinking configurables (etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos, con mejoras notables en benchmarks de codigo segun el modelo base.
- Capacidades agenticas: function calling nativo y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue: mas de 140 idiomas en el modelo base.
- Vision: el modelo base procesa imagen con soporte de relacion de aspecto y resolucion variables; esta cuantizacion MLX omite la torre de vision, por lo que aqui solo hay texto.
- Audio: solo en E2B, E4B y 12B; no aplica al 31B.
- Conversacion multi-turno con contexto largo de hasta 256K tokens (limitado por memoria en esta version).

## Casos de uso

- Asistente local en Mac: con 36 GB de memoria unificada se puede ejecutar la version 4-bit con 73K de contexto mediante `mlx_lm.chat`, util para prototipado y uso personal sin conexion.
- Generacion de codigo en produccion: el function calling nativo y el modo thinking permiten integrar el modelo en pipelines de CI/CD para revision de parches, generacion de tests y explicacion de errores de compilacion.
- Agentes autonomos multi-paso: la ventana de 256K y el soporte de `system` facilitan orquestar tareas con herramientas externas y mantener estado de conversacion largo.
- Analisis de documentos extensos: con 181K o 256K de contexto segun hardware se pueden resumir o consultar contratos, informes y bases de codigo completas en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto amplio e instrucciones de sistema persistentes para mantener tono y politicas.
- Razonamiento matematico y analisis tecnico: el modo thinking permite cadenas de razonamiento explicitas para problemas de fisica, ingenieria o estadistica.
- Traduccion y procesamiento multilingue: cobertura de mas de 140 idiomas para localizacion de contenido y soporte en idiomas minoritarios.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion respecto a BF16, no resultados de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | KL de plantilla de chat | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135% |
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360% |
| lmstudio-community MLX 4-bit | 17,269 GB | 0,097658 | 90,147% |
| lmstudio-community MLX 8-bit | 32,617 GB | 0,003231 | 98,484% |
| mlx-community MLX 4-bit | 17,269 GB | 0,097116 | 90,234% |
| mlx-community MLX 8-bit | 32,617 GB | 0,003032 | 98,360% |
| Unsloth MLX 4-bit | 23,272 GB | 0,052122 | 93,042% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada para 4-bit: 17,974 GB de pesos; con overhead de contexto, 36 GB permiten 73K tokens y 48 GB permiten 181K.
- Para 8-bit: 32,617 GB de pesos; 64 GB permiten 149K de contexto y 96 GB o mas permiten 256K.
- GPU recomendadas: Apple Silicon con memoria unificada (Mac Studio M5 Max de 32 o 40 nucleos de GPU, M5 Ultra). No hay soporte CUDA en este repo al ser formato MLX.
- Cabe en GPU de consumo: si, en equipos Apple con 36 GB o mas de memoria unificada; no es compatible con RTX 4090 via MLX.
- Despliegue: `mlx-lm` version 0.32.2 o superior (`mlx_lm.generate`, `mlx_lm.chat`). Para CUDA habria que usar otras cuantizaciones del modelo base (no disponibles en este repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs gemma-4-31B-it MLX 4-bit | ~30,7B | 256K (segun memoria) | MLX safetensors | Apache 2.0 | Top-1 92,135%, KL 0,061549 |
| mlx-community gemma-4-31B-it MLX 4-bit | ~30,7B | 256K (segun memoria) | MLX safetensors | Apache 2.0 | Top-1 90,234%, KL 0,097116 |
| lmstudio-community gemma-4-31B-it MLX 4-bit | ~30,7B | 256K (segun memoria) | MLX safetensors | Apache 2.0 | Top-1 90,147%, KL 0,097658 |
| Unsloth gemma-4-31B-it MLX 4-bit | ~30,7B | 256K (segun memoria) | MLX safetensors | Apache 2.0 | Top-1 93,042%, KL 0,052122, pero 23,272 GB |

## Limitaciones y advertencias

- Esta cuantizacion omite la torre de vision: no procesa imagenes aunque el modelo base sea multimodal.
- Solo funciona con MLX sobre Apple Silicon; no es desplegable en CUDA, ROCm ni CPU convencional.
- La cuantizacion a 4 bits degrada la fidelidad: top-1 del 92,135% frente a BF16, con divergencia KL de 0,061549; para tareas sensibles a precision conviene la variante 8-bit.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de sesgo en esta publicacion.
- La lista concreta de idiomas soportados no esta disponible en esta ficha; el modelo base declara mas de 140.
- El contexto maximo real depende de la memoria disponible: 73K con 36 GB, 181K con 48 GB.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el fichero NOTICE del autor.
- La model card advierte de que las comparaciones de fidelidad se limitan a texto con plantilla de chat en ingles y coreano, no a todos los idiomas.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Model card upstream (commit fijado): https://huggingface.co/google/gemma-4-31B-it/blob/842da3794eaa0b77d5f08bae87a17459d91ff475/README.md
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
