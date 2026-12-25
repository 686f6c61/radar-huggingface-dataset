# Xylolabs/gemma-4-31B-MLX-8bit

## Resumen

Xylolabs/gemma-4-31B-MLX-8bit es una versión cuantizada a 8 bits en formato MLX del modelo google/gemma-4-31B, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El repositorio almacena los pesos en safetensors con una ocupación total de 32,6 GB, lo que permite ejecutar un modelo de aproximadamente 31.000 millones de parámetros en equipos con memoria unificada de 64 GB o superior en el ecosistema macOS.

El modelo base es multimodal (etiqueta de pipeline `image-text-to-text`), aunque esta conversión concreta distribuye únicamente pesos de texto para `mlx-lm`, según indica la propia model card. La cuantización a 8 bits preserva una fidelidad muy alta frente a los pesos BF16 de referencia: la divergencia KL media sobre WikiText-2 es de 0,001769 con un 97,853 % de coincidencia top-1, y los valores de las pruebas de chat crudo y texto apartado se mantienen en el mismo orden de magnitud.

Su relevancia radica en que ofrece una alternativa práctica para Mac Studio de gama alta (64 GB a 512 GB de memoria unificada) con contexto de 32K y cuantización de 8 bits, un punto intermedio que la versión de 4 bits (17,7 GB) no cubre en términos de fidelidad: frente a un 93,3 % de coincidencia top-1 en 4 bits, la versión de 8 bits supera el 97,8 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-31B; el detalle de capas y atencion no esta disponible) |
| Parametros totales | No disponible; el ID y el modelo base indican 31B, sin recuento verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de recomendaciones de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (repo principal); JL 4 bits disponible en Xylolabs/gemma-4-31B-MLX-4bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; libreria `mlx-lm` 0.32.2 |
| Tamano del repo | 32,6 GB |
| Modalidades del repo | Solo texto (la pipeline base es image-text-to-text, pero la model card indica "Text-only MLX weights") |
| Libreria | mlx |
| Descargas / likes | 411 descargas / 0 likes |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base google/gemma-4-31B. Lo que se sabe por el repositorio es que se trata de una cuantizacion a 8 bits de los pesos originales, realizada para el runtime MLX de Apple mediante `mlx-lm` en su versión 0.32.2. La pipeline etiquetada del modelo base es `image-text-to-text`, pero los pesos publicados aquí son únicamente de texto, sin el torreón de visión ni los componentes multimodales, según la propia descripción.

La infrastructura de evaluación de Xylolabs compara los pesos cuantizados contra los pesos MLX BF16 del mismo modelo base en tres conjuntos de prueba (WikiText-2, chat crudo y texto apartado). Los resultados apenas varían entre conjuntos, lo que sugiere que la cuantización a 8 bits introduce un error mínimo en la distribución de salida. La versión de 4 bits reduce el tamaño a 17,734560 GB a costa de elevar la divergencia KL aproximadamente un orden de magnitud (0,031330 frente a 0,001769 en WikiText-2) y rebajar la coincidencia top-1 al 93,275 %. El repositorio de Xylolabs referencia un repositorio GitHub (`tensix-bfp-gptq`) donde puede encontrarse información sobre la metodología de cuantizacion, aunque la model card no proporciona detalles adicionales.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se utilizaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en un único turno o conversaciones multi-turno, con contexto de hasta 32K tokens.
- Capacidades multimodales del modelo base declaradas a nivel de metadatos (`image-text-to-text`), pero los pesos publicados aquí son solo de texto: la entrada de imagen no está soportada en esta conversión.
- Generación de código y resolución de problemas matemáticos según las capacidades generales del modelo base (sin documentación de detalles concretos en el repositorio).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales, como modo de razonamiento extendido o etiquetas think: no disponible.

## Casos de uso

- Inferencia local en Mac Studio: el modelo permite desplegar un LLM de ~31B parámetros en memoria unificada de 64 GB o más con `mlx-lm`, sin necesidad de GPU dedicada ni servidores en la nube. Es adecuado para equipos de desarrollo con Mac Studio M5 Max de 64 GB o M5 Ultra de 96 GB.
- Asistentes de desarrollo en un entorno Apple Silicon: integrado mediante `mlx_lm.generate` o las API de Python de `mlx-lm`, sirve como base para un asistente de programación local con contexto de 32K, apto para editar ficheros y mantener conversaciones largas de refinamiento de código.
- Procesamiento por lotes en local de textos de hasta 32K tokens: por su tamaño y su alta fidelidad frente a BF16 (97,853 % top-1 en WikiText-2), puede utilizarse en tareas de resumen, traducción automática o análisis documental donde la precisión de la cuantización importa más que la latencia.
- Análisis exploratorio de modelos en investigación: al preservar una coincidencia top-1 superior al 97,8 % con los pesos BF16, este checkpoint sirve para reproducir resultados de investigación en un Mac sin tener que acceder a infraestructura con GPU NVIDIA.
- Sustitución económica de la versión 4 bits en caso de que esta no alcance el umbral de calidad requerido: cuando la coincidencia top-1 del 93,3 % de los 4 bits no sea suficiente, esta versión de 8 bits mejora la fidelidad a cambio de 14,9 GB adicionales de memoria.
- Aplicaciones de análisis de datos y generación de informes en un bucle de chat: con contexto de 32K, el modelo puede mantener en memoria documentos extensos e interactuar de forma iterativa con el usuario, siempre que la aplicación no requiera entrada de imagen.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Lo único disponible es la comparación de fidelidad de cuantización frente a los pesos BF16 del modelo base:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat crudo KL | Chat crudo top-1 | Texto apartado KL | Texto apartado top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Xylolabs MLX 8-bit** | 32,600 GB | 0,001769 | 97,853 % | 0,002050 | 98,275 % | 0,002043 | 98,000 % |
| Xylolabs MLX 4-bit | 17,734560 GB | 0,031330 | 93,275 % | 0,026509 | 93,784 % | 0,032655 | 93,255 % |

Las métricas KL y top-1 comparan las salidas del modelo cuantizado frente a los pesos MLX BF16 del propio google/gemma-4-31B. No se publican comparaciones con otros modelos distintos del propio modelo base.

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB o más para el checkpoint de 8 bits (32,6 GB de pesos). En la tabla de la model card se recomienda ajustar de la siguiente forma:
  - Mac Studio M5 Max 32-core o 40-core con 36 GB o 48 GB: usar la versión 4-bit (17,7 GB).
  - Mac Studio M5 Max 40-core con 64 GB, 128 GB o 256 GB: 8-bit (32,6 GB) con 32K de contexto.
  - Mac Studio M5 Ultra con 96 GB o más: 8-bit con 32K de contexto.
- GPU recomendadas: ninguna GPU NVIDIA está soportada; el checkpoint está pensado para el backend MLX, es decir, hardware Apple Silicon. No se recomienda su uso en RTX 4090, A100 ni H100.
- Cabe en equipos de consumo: sí, pero dentro de la línea Apple Silicon de gama alta (M5 Max y M5 Ultra). Un MacBook o Mac Mini con 16 GB o 32 GB no puede cargar el checkpoint de 8 bits.
- Opciones de despliegue: `mlx-lm` 0.32.2 (`mlx_lm.generate`) en Mac. No hay soporte oficial declarado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es safetensors MLX y no GGUF.
- Latencia y throughput: no disponibles en la model card.
- Guía rápida: `pip install mlx-lm==0.32.2` y `mlx_lm.generate --model Xylolabs/gemma-4-31B-MLX-8bit --prompt "The history of the printing press began"`, o bien indicarle al agente de código el prompt citado en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Xylolabs/gemma-4-31B-MLX-8bit | ~31B (no verificado) | 32K | 8 bits | KL 0,001769 / top-1 97,853 % (WikiText-2 frente a BF16) | Apache 2.0 | MLX (`mlx-lm`), 411 descargas |
| Xylolabs/gemma-4-31B-MLX-4bit | ~31B (no verificado) | 32K | 4 bits | KL 0,031330 / top-1 93,275 % (WikiText-2 frente a BF16) | Apache 2.0 | MLX (`mlx-lm`), referenciado en la model card |
| google/gemma-4-31B | ~31B (no verificado) | No disponible (la cuantizacion MLX soporta 32K) | BF16 (modelo base) | Referencia en las métricas de fidelidad | No disponible en la información | Hugging Face |

No se han encontrado comparativas con otros modelos de arquitectura similar en la información disponible.

## Limitaciones y advertencias

- El modelo base no está documentado en la model card en términos de sesgos conocidos, datos de entrenamiento ni procesos de alineación (RLHF/DPO).
- Riesgo de alucinación inherente a los modelos de lenguaje: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación.
- Idiomas soportados no disponibles en la información proporcionada; no se puede confirmar cobertura multilingüe.
- Aunque la pipeline base es `image-text-to-text`, esta conversión contiene únicamente pesos de texto: cualquier promesa de capacidad multimodal del modelo base no es aplicable a este checkpoint.
- Licencia Apache 2.0: permisiva para uso comercial, con obligación de conservar los avisos de copyright y el archivo `NOTICE` que incluye el repositorio. No obstante, al ser una cuantizacion de google/gemma-4-31B, el usuario debe verificar las condiciones del modelo base antes de su uso comercial, dado que la licencia original del modelo base no aparece documentada en el repositorio.
- Este checkpoint depende de `mlx-lm==0.32.2`: versiones distintas de la librería pueden no ser compatibles o cambiar el comportamiento de carga.
- El tamaño de parámetros no está verificado y no debe inferirse del tamaño de los pesos ni de la VRAM necesaria, según la información disponible.
- El contexto descrito de 32K proviene de la tabla de hardware de la model card; no se detallan técnicas de extrapolación ni límites de rendimiento a contextos mayores.
- No se han publicado benchmarks comparativos con modelos de referencia, por lo que no es posible valorar la calidad intrínseca del modelo base frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Versión 4 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-mlx-8bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados del repositorio: `BENCHMARKS.md` (en la raíz del repositorio de Hugging Face)
