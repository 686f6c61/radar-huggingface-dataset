# Outlier-Ai/Outlier-Core-27B-MLX-4bit

## Resumen

Outlier Core 27B (MLX 4-bit) es una conversion cuantizada a MLX de 4 bits del modelo Qwen3.6-27B, publicada por la organizacion Outlier-Ai. Segun la model card, no se ha aplicado ningun fine-tuning ni fusion: los pesos son los del modelo base, unicamente transformados al formato MLX para ejecutarse en Apple Silicon mediante la libreria mlx-lm. Forma parte del tier Core de la aplicacion Outlier para macOS, que descarga exactamente estos ficheros.

El modelo esta orientado a inferencia local y privada en Mac (M1 a M4), con un tamano de descarga de 15,13 GB y un minimo declarado de 24 GB de memoria unificada. La model card indica que es un modelo de solo texto con capacidades declaradas de razonamiento, modo thinking y uso de herramientas. Es relevante para desarrolladores que necesitan un LLM de nivel medio-alto ejecutado sin nube en hardware Apple, con licencia Apache 2.0 y soporte multilingue en 15 idiomas.

La informacion disponible no detalla la arquitectura interna ni el entrenamiento del modelo base, por lo que esta ficha se limita a los datos declarados por el autor y a los campos inferibles de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.6-27B (no se detalla en la informacion disponible) |
| Parametros totales | Modelo base etiquetado como 27B; la model card no verifica el recuento de parametros |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX 4-bit) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 (licencia del modelo base) |
| Formato de pesos | Safetensors en formato MLX; libreria mlx; tamano de repo 15,2 GB |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo base Qwen3.6-27B ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card indica explicitamente que la conversion es unicamente de formato y cuantizacion: corresponde a Qwen3.6-27B, solo texto, convertido a MLX 4-bit sin fine-tuning ni merge de pesos.

La innovacion destacable de esta publicacion no es arquitectonica, sino de despliegue: se trata de una cuantizacion a 4 bits en formato MLX, pensada para el stack de Apple (Metal y memoria unificada), con el objetivo de ejecutar un modelo de escala 27B en Macs con al menos 24 GB de memoria unificada. La model card tambien menciona el uso de etiquetas think y de un modo de razonamiento, sin detallar la tecnica concreta de decodificacion.

## Capacidades

- Generacion de texto conversacional e instructivo, segun las etiquetas de la publicacion (chat, conversational, instruct).
- Razonamiento con modo thinking, mencionado en etiquetas y en la model card (etiquetas think).
- Generacion de codigo: la model card reporta una medicion con HumanEval.
- Uso de herramientas y function calling (etiquetas function-calling y tool-use).
- Capacidades multilingues en 15 idiomas: ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Ejecucion 100% local y sin nube en hardware Apple Silicon, orientada a privacidad (etiquetas no-cloud, offline, on-device, private-ai).
- Solo texto: la publicacion no declara capacidades de vision ni de audio.

## Casos de uso

- Asistencia de desarrollo en local en un Mac: el modelo puede generar y revisar codigo sin enviar propietario a servicios en la nube, lo que resulta adequado para entornos con requisitos de confidencialidad estrictos.
- Integracion de function calling en agentes locales: las etiquetas tool-use y function-calling indican soporte para que el modelo invoque herramientas, integrable en scripts propios con mlx-lm o en la aplicacion Outlier.
- Chat multilingue de uso personal con 15 idiomas declarados, util para equipos que trabajan con contenidos en espanol, ingles, japones o arabe en un mismo flujo.
- Analisis y redaccion de documentos confidenciales sin salida a internet, aprovechando la ejecucion offline sobre Apple Silicon y la licencia Apache 2.0 para uso interno.
- Prototipado e investigacion academica: la licencia permisiva y la disponibilidad en Hugging Face permiten experimentar con cuantizacion de 4 bits en MLX y medir degradacion frente al modelo base.
- Automatizacion de tareas de escritorio en Mac (macOS) mediante el tier Core de la aplicacion Outlier, que descarga y ejecuta estos pesos como parte de la suscripcion Pro.
- Evaluacion de despliegues edge en equipos Mac Mini o Mac Studio con al menos 24 GB de memoria unificada, donde no existe GPU NVIDIA ni acceso a la nube.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index de la model card; figuran como no verificados.

| Test | Resultado | Metodologia declarada |
|---|---|---|
| MMLU | 89,5 % (179/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24 |
| HumanEval | 95,1 % pass@1 (156/164) | Los 164 problemas completos, pruebas oficiales, build 1.11.804, 2026-08-24 |

La model card advierte de que, con n=200, una cifra de MMLU puede variar hasta 7 puntos en cualquier direccion, y que el test publico antiguo de HumanEval probablemente forma parte de los datos de entrenamiento. Tambien indica que la aplicacion descargable es una build posterior a la medida y que estas cifras no se han vuelto a ejecutar sobre ella.

## Requisitos de hardware

- Memoria unificada minima declarada: 24 GB (Apple Silicon).
- Tamano de descarga: 15,13 GB en disco (repo de 15,2 GB).
- Hardware objetivo: Mac con chip Apple M1, M2, M3 o M4 (MacBook Air, MacBook Pro, Mac Mini, Mac Studio).
- No hay soporte declarado para GPU NVIDIA ni CUDA; el formato MLX esta ligado al stack de Apple (Metal y memoria unificada).
- Opciones de despliegue: mlx-lm (`python -m mlx_lm.generate --model Outlier-Ai/Outlier-Core-27B-MLX-4bit`) y la aplicacion Outlier para macOS, que descarga exactamente estos ficheros como tier Core.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier Core 27B (MLX 4-bit) | 27B (modelo base) | No disponible | MMLU 89,5 %; HumanEval 95,1 % pass@1 | Apache 2.0 | Hugging Face + app Outlier (tier Pro) |
| Outlier Quick 26B (MoE, MLX 4-bit) | 26B (MoE) | No disponible | No disponible | No disponible en la informacion | Mismo autor, tier Pro |
| Outlier Lite 9B (MLX 4-bit) | 9B | No disponible | No disponible | No disponible en la informacion | Mismo autor, tier gratuito |
| Outlier Nano 4B (MLX 4-bit) | 4B | No disponible | No disponible | No disponible en la informacion | Mismo autor, tier gratuito |
| Qwen3.6-27B (modelo base) | 27B | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de datos de contexto ni de benchmarks de las alternativas dentro de la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- La model card confirma que no hay fine-tuning: el modelo es Qwen3.6-27B cuantizado, por lo que sus sesgos y errores son los del modelo base.
- La cuantizacion a 4 bits puede introducir degradacion de calidad respecto al modelo en precision completa; no se ofrecen mediciones comparativas en la informacion disponible.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; el autor advierte que el test HumanEval publico probablemente forma parte del entrenamiento, lo que infla la cifra de codigo.
- Las cifras de MMLU proceden de una muestra de solo 200 preguntas, con un margen advertido de hasta 7 puntos; no estan verificadas.
- Alcance limitado a Apple Silicon: no hay soporte para CUDA, GPU NVIDIA ni CPU no-Mac declarado en este repo.
- Licencia Apache 2.0 permisiva, sin restricciones adicionales declaradas; el autor precisa que la conversion de pesos es suya y el modelo es obra de los autores del modelo base.
- Requiere al menos 24 GB de memoria unificada, lo que excluye Macs de gama de entrada con 8 o 16 GB.
- No se dispone de informacion sobre longitud de contexto, comportamiento en tareas de codigo largas ni estabilidad de agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Aplicacion Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Datos de benchmarks del tier: https://outlier.host/data/outlier-tier-benchmarks-2026-08/?utm_source=huggingface&utm_medium=modelcard
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B (MoE): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Qwen3.5-397B-A17B-4bit (conversion comunitaria): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Qwen3.8-27B-4bit (conversion comunitaria): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.6-27B
