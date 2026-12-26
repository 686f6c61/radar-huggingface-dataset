# Xylolabs/Ornith-1.5-9B-MLX-8bit

## Resumen

Ornith-1.5-9B-MLX-8bit es una cuantizacion en 8 bits del modelo Ornith-1.5-9B (desarrollado por ornith-ai), publicada por Xylolabs y empaquetada en formato MLX para su ejecucion con mlx-lm sobre Apple Silicon. El modelo base es un transformer de 9.000 millones de parametros orientado a generacion de texto y conversacion, y esta version cuantizada reduce el peso en disco a 9,805 GB manteniendo una fidelidad alta respecto al BF16 original.

Su relevancia practica radica en que ofrece un equilibrio muy favorable entre tamano y fidelidad: segun la model card, la concordancia media de siguiente token con BF16 es del 98,0 %, frente al 91,1 % del archivo de 4 bits o el 83,0 % del de 3 bits. La divergencia KL media es de 0,0018, lo que lo convierte en la opcion mas fiable del catalogo MLX de Xylolabs para quienes necesitan comportamiento casi identico al modelo original dentro de un presupuesto de memoria de 16 a 24 GB unificados.

El modelo esta pensado para desarrolladores que trabajan en macOS con chips Apple y quieren inferencia local de un LLM de gama media-alta, incluyendo decodificacion especulativa MTP mediante oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5 segun las etiquetas de Hugging Face) |
| Parametros totales | 9B (segun nombre y modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; la model card recomienda 8K con 16 GB de memoria unificada y 32K con al menos 24 GB |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX); tamano del repo 9,8 GB; pesos de 9,805 GB |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Ornith-1.5-9B. Las etiquetas de Hugging Face lo asocian a la familia `qwen3_5` y el pipeline es `text-generation` con caracter conversacional. Por el nombre, el conteo de parametros de 9B y que no se declara como MoE, se trata previsiblemente de un transformer denso, pero no hay confirmacion explicita en la documentacion proporcionada.

La contribucion tecnica de esta ficha concreta es el proceso de cuantizacion a 8 bits realizado por Xylolabs, que segun la card utiliza un metodo propio (los archivos de 3 y 4 bits emplean menos de 4,5 bits por peso). Se evaluo la degradacion con tres conjuntos: WikiText-2, datos de chat y prosa reservada, midiendo divergencia KL y concordancia Top-1 con BF16. Tambien se ofrece soporte de decodificacion especulativa MTP, activable con `mtp_enabled = true` en oMLX >= 0.8.6rc1.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational`).
- Razonamiento y generacion de codigo: no se detallan capacidades especificas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: la card menciona uso con agentes de programacion, pero sin detallar capacidades de agente propias del modelo.
- Multilingue: no disponible (no se listan idiomas).
- Decodificacion especulativa MTP con oMLX >= 0.8.6rc1.
- Sin vision ni audio documentados.

## Casos de uso

- Asistentes conversacionales locales en Mac: con 8K de contexto y 16 GB de memoria unificada, el modelo puede gestionar dialogos multi-turno en un portatil Apple Silicon sin depender de la nube.
- Copiloto de programacion integrado en el IDE: el peso de 9,8 GB y la fidelidad del 98,0 % con BF16 permiten ejecutar un modelo de 9B localmente manteniendo calidad casi identica al original, util para autocompletado y generacion de funciones.
- Procesamiento de documentos de hasta 32K tokens: con 24 GB o mas de memoria unificada, se puede usar la ventana extendida para resumir informes, extraer informacion estructurada o responder preguntas sobre contratos largos.
- Generacion de codigo en pipelines de desarrollo: al ejecutarse con mlx-lm, puede integrarse en scripts de CI locales en runners macOS (por ejemplo, para generar descripciones de cambios o pruebas unitarias), sin GPU dedicada.
- Evaluacion de cuantizaciones y benchmarking de fidelidad: los datos de divergencia KL y Top-1 publicados permiten usar este archivo como referencia para comparar estrategias de cuantizacion frente a BF16.
- Inferencia de baja latencia con decodificacion especulativa: activando MTP en oMLX se puede acelerar la generacion en servidores Apple, util para demos interactivas o prototipos en produccion.
- Despliegue en entornos con restricciones de privacidad: al ser un modelo local con licencia MIT, encaja en escenarios donde los datos no pueden salir del dispositivo, como borradores legales o analisis interno.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad respecto al BF16 original (divergencia KL y concordancia Top-1 media), pero no resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.).

| Archivo | Tamano (GB) | KL media | KL WikiText-2 | KL chat | KL held-out | Top-1 media |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,126 | 0,1621 | 0,1716 | 0,1379 | 0,1769 | 83,0 % |
| Xylolabs MLX 4-bit | 5,431 | 0,0417 | 0,0463 | 0,0328 | 0,0461 | 91,1 % |
| ornith-ai MLX 6-bit | 7,276 | 0,0109 | 0,0135 | 0,0072 | 0,0119 | 95,6 % |
| Xylolabs MLX 6-bit | 7,566 | 0,0045 | 0,0055 | 0,0032 | 0,0048 | 97,3 % |
| **Xylolabs MLX 8-bit** | 9,805 | 0,0018 | 0,0027 | 0,0011 | 0,0015 | 98,0 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 9,805 GB; la card recomienda 16 GB de memoria unificada para 8K de contexto y al menos 24 GB para 32K.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante mlx-lm y oMLX.
- GPU NVIDIA/CUDA: este archivo en formato MLX no esta pensado para GPU NVIDIA; requeriria otra cuantizacion en formato compatible (GGUF, safetensors estandar).
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/Ornith-1.5-9B-MLX-8bit --prompt "Hello"`; descarga con `hf download`; servidor con `omlx serve --model-dir ./models`; decodificacion especulativa MTP con `mtp_enabled = true` en oMLX >= 0.8.6rc1.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Requiere un Mac con al menos 16 GB de memoria unificada para 8K de contexto; 24 GB o mas para 32K.

## Comparativa con modelos similares

| Modelo | Tamano (GB) | KL media | Top-1 media | Formato | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| Xylolabs MLX 8-bit (este) | 9,805 | 0,0018 | 98,0 % | MLX safetensors | MIT | HF (Xylolabs) |
| Xylolabs MLX 6-bit | 7,566 | 0,0045 | 97,3 % | MLX safetensors | MIT | HF (Xylolabs) |
| ornith-ai MLX 6-bit | 7,276 | 0,0109 | 95,6 % | MLX safetensors | no disponible | HF (ornith-ai) |
| Xylolabs MLX 4-bit | 5,431 | 0,0417 | 91,1 % | MLX safetensors | MIT | HF (Xylolabs) |

Los cuatro archivos derivan del mismo modelo base Ornith-1.5-9B. La comparativa se centra en fidelidad y tamano porque no hay datos de benchmarks de tarea ni modelos comparables de otros proveedores documentados en la ficha.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo base ni del proceso de entrenamiento.
- Riesgo de alucinacion: no documentado, pero inherente a los modelos de 9B; al ser una cuantizacion hay una degradacion minima (0,0018 de KL media) que puede afectar a tareas sensibles a exactitud numerica.
- Contexto: la card no declara la longitud maxima del modelo; las recomendaciones de 8K/32K son orientativas segun memoria disponible.
- Idiomas: no disponibles; no se puede garantizar buen rendimiento en castellano sin verificacion empirica.
- Licencia MIT en este archivo derivado, pero la licencia del modelo base no esta documentada en la ficha; conviene verificar las condiciones de ornith-ai/Ornith-1.5-9B antes de un uso comercial en gran escala.
- Dependencia de macOS/Apple Silicon: el formato MLX no se ejecuta en CUDA ni en CPU sin conversion previa.
- La informacion de rendimiento (KL, Top-1) proviene de la propia model card del cuantizador y no de evaluacion independiente.

## Enlaces

- [Hugging Face: Xylolabs/Ornith-1.5-9B-MLX-8bit](https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit)
- [Modelo base: ornith-ai/Ornith-1.5-9B](https://huggingface.co/ornith-ai/Ornith-1.5-9B)
- [Run guide de Xylolabs](https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-8bit/)
- [BENCHMARKS.md en el repositorio](https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit/blob/main/BENCHMARKS.md)
- Variantes relacionadas: [Xylolabs MLX 3-bit](https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit), [Xylolabs MLX 4-bit](https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit), [Xylolabs MLX 6-bit](https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit)
- [Repositorio de Xylolabs en GitHub](https://github.com/XylolabsInc)
