# Xylolabs/Spark-X2.6-4B-MLX-8bit

## Resumen

Spark-X2.6-4B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo XHToken/Spark-X2.6-4B, publicada por Xylolabs para su ejecucion nativa en Apple Silicon. El modelo base cuenta con 4.112.079.360 parametros (aproximadamente 4,1 mil millones) y esta orientado a generacion de texto y conversacion. Esta version emplea cuantizacion afin de 8 bits con grupo de 64 y mantiene normas, escalas y sesgos en BF16, lo que preserva la fidelidad numerica respecto al modelo original.

La relevancia de esta ficha radica en que ofrece una ruta de despliegue local en hardware de consumo de Apple: segun la model card, el modelo cabe en equipos con 16 GB de memoria unificada y soporta una ventana de contexto de 32K tokens. El repositorio ocupa 4,4 GB y la libreria de referencia es mlx, lo que lo hace directamente utilizable con `mlx_lm`.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La model card no detalla la arquitectura interna del modelo base, los datos de entrenamiento ni los idiomas soportados, por lo que varios apartados tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base XHToken/Spark-X2.6-4B; sin detalle en la model card) |
| Parametros totales | 4.112.079.360 (4,1 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (afin, grupo de 64, normas/escalas/sesgos en BF16); existe variante 4 bits OBS en el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura del modelo base XHToken/Spark-X2.6-4B: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni se detallan capas, atencion o innovaciones de decodificacion. Lo unico confirmado es el recuento de parametros (4,1 B) y que el pipeline es text-generation con etiqueta conversational.

En cuanto al proceso de cuantizacion, Xylolabs aplica cuantizacion afin de 8 bits con tamano de grupo 64 y mantiene en BF16 las normas, escalas y sesgos. La model card reporta una evaluacion de divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, numero de tokens, composicion ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Ventana de contexto de 32K tokens segun la tabla de hardware de la model card.
- Cuantizacion de alta fidelidad: 96,30 % de acuerdo top-1 en WikiText-2 y 97,61 % en prosa reservada frente a BF16.
- Ejecucion nativa en Apple Silicon mediante MLX.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto en equipos con 16 GB de memoria unificada, lo que permite ejecutarlo sin conexion y sin coste de API.
- Prototipado rapido en portatiles Apple: con `mlx_lm.generate` se puede desplegar en minutos en un MacBook Air o Mac mini, ideal para validar ideas antes de pasar a produccion.
- Generacion de texto en aplicaciones de escritorio: integrable en apps nativas de macOS que requieran resumenes, redaccion o reescritura de parrafos con baja latencia.
- Sustituto de bajo coste en pipelines de inferencia: al mantener un 96-97 % de acuerdo top-1 respecto a BF16, sirve como aproximacion fiel para tareas donde no se dispone de GPU dedicada.
- Experimentacion en investigacion: la disponibilidad de variantes 4 bits y 8 bits con metricas KL publicadas permite estudiar el impacto de la cuantizacion en la calidad de salida.
- Educacion y demos: su tamano (4,4 GB) y licencia Apache 2.0 lo hacen adecuado para talleres y entornos docentes con hardware de consumo.
- Despliegue en Mac Studio para cargas mayores: con 64-256 GB de memoria unificada se puede servir con contexto completo de 32K y mayor concurrencia.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1 frente a BF16), no benchmarks de tareas como MMLU o HumanEval.

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 4,37 GB | 2,4 GB |
| WikiText-2 KL | 0,008919 | 0,12564778839928972 |
| WikiText-2 top-1 | 96,30 % | 84,17156862745098 % |
| Held-out KL | 0,002754 | 0,06126580094400092 |
| Held-out top-1 | 97,61 % | 87,44117647058823 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB (MacBook Air / Mac mini) para la variante 8 bits con contexto de 32K.
- Equipos compatibles segun la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica de forma nativa, ya que el formato es MLX para Apple Silicon; no se documenta soporte en CUDA.
- Tamano en disco: 4,4 GB de repositorio; pesos de 4,37 GB en 8 bits.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`); no se documenta soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Spark-X2.6-4B-MLX-8bit (esta ficha) | 4,1 B | 32K | 8 bits MLX | Apache 2.0 | Hugging Face, 64 descargas |
| Spark-X2.6-4B-MLX-4bit (mismo autor) | 4,1 B | 32K | 4 bits OBS MLX | Apache 2.0 | Hugging Face |
| XHToken/Spark-X2.6-4B (modelo base) | 4,1 B | no disponible | BF16 | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con modelos de la misma categoria; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 4,1 B, cabe esperar menor fiabilidad factica que modelos de mayor tamano.
- Idiomas soportados no declarados: no se puede garantizar calidad fuera del idioma o idiomas de entrenamiento del modelo base.
- La cuantizacion 8 bits introduce una divergencia pequena pero no nula respecto a BF16 (KL de 0,008919 en WikiText-2); para tareas de alta precision puede ser preferible el modelo base.
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU generica.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia y condiciones del modelo base XHToken/Spark-X2.6-4B antes de uso comercial.
- El repositorio tiene pocas descargas (64) y ningun like, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante 4 bits: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-4bit
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
