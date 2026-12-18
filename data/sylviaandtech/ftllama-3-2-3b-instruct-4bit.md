# SylviaAndTech/FTLlama-3.2-3B-Instruct-4bit

## Resumen

FTLlama-3.2-3B-Instruct-4bit es un ajuste fino (fine-tuning) del modelo Llama-3.2-3B-Instruct en version cuantizada a 4 bits para el framework MLX de Apple, publicado por el usuario SylviaAndTech en Hugging Face. El modelo base es `mlx-community/Llama-3.2-3B-Instruct-4bit`, una conversion a MLX del Llama-3.2-3B-Instruct de Meta, y el resultado es un checkpoint de apenas 0,1 GB de tamano en el repositorio.

La relevancia de esta ficha es limitada: el repositorio no incluye model card descriptiva (solo el frontmatter con licencia y modelo base), no registra descargas ni likes, y no se han publicado detalles sobre el dataset de ajuste, el procedimiento de entrenamiento ni evaluaciones. Se trata, por tanto, de un experimento personal o derivado sin documentacion tecnica asociada.

A efectos practicos, las caracteristicas funcionales del modelo heredan las del Llama-3.2-3B-Instruct original (arquitectura transformer decoder-only de 3.210 millones de parametros y contexto de 128.000 tokens), pero el ajuste fino concreto no esta documentado y su impacto en el rendimiento es desconocido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.210 millones (modelo base Llama-3.2-3B); no disponible para el ajuste |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | no disponible (el modelo base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | MIT |
| Formato de pesos | MLX (pesos cuantizados a 4 bits para Apple Silicon) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Llama-3.2-3B-Instruct, un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado por Meta con datos multilingues y ajustado con tecnicas de alineacion (RLHF/DPO) para seguir instrucciones. La version utilizada como base, `mlx-community/Llama-3.2-3B-Instruct-4bit`, es una conversion comunitaria a MLX con cuantizacion de 4 bits, disenada para ejecutarse en chips Apple Silicon (serie M).

Sobre ese checkpoint, SylviaAndTech ha aplicado un ajuste fino adicional del que no se documenta nada: ni el dataset, ni el numero de tokens, ni la tecnica (LoRA, QLoRA, ajuste completo), ni hiperparametros, ni evaluacion posterior. Tampoco se indica si el ajuste se realizo en MLX o en otro framework y se convirtio despues. Sin esa informacion, no es posible evaluar si el ajuste mejora, degrada o mantiene las capacidades del modelo base.

## Capacidades

- Generacion de texto en ingles y varios idiomas (heredadas del modelo base Llama-3.2-3B-Instruct).
- Razonamiento basico y respuesta a instrucciones conversacionales.
- Generacion de codigo y resolucion de tareas sencillas de programacion.
- Soporte de tool calling y function calling segun el formato de Llama 3.2 Instruct.
- Capacidad de seguir system prompts y mantener conversaciones multi-turno.
- Ejecucion local en Apple Silicon mediante MLX.
- No se documentan capacidades adicionales especificas del ajuste fino (ni vision, ni audio, ni modo de razonamiento extendido).

## Casos de uso

- Prototipado local en macOS: el modelo puede cargarse con MLX en un Mac con chip de la serie M para probar flujos de generacion de texto sin depender de la nube, gracias a su cuantizacion de 4 bits y su tamano reducido.
- Asistentes conversacionales ligeros: su contexto de 128.000 tokens permite mantener conversaciones largas con historial extenso en aplicaciones de escritorio o notebooks.
- Generacion de codigo en entornos de desarrollo locales: puede integrarse en editores o scripts para autocompletar y explicar fragmentos de codigo en maquinas Apple Silicon.
- Experimentacion academica con ajuste fino: sirve como punto de partida para investigadores que quieran reproducir o comparar tecnicas de fine-tuning sobre un checkpoint ya cuantizado.
- Clasificacion y extraccion de informacion: tareas de resumen, etiquetado o extraccion de entidades sobre documentos de hasta 128.000 tokens en pipelines offline.
- Evaluacion de despliegues MLX: util para medir latencia y consumo de memoria de un modelo de 3B en 4 bits dentro de una aplicacion macOS o iOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye evaluaciones del ajuste fino ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,8-2 GB para los pesos en 4 bits (0,1 GB de repositorio no refleja el total real de pesos; el checkpoint MLX de 4 bits de Llama-3.2-3B ocupa en torno a 1,8 GB).
- Memoria unificada recomendada: 8 GB o mas en Apple Silicon para cargar el modelo con margen para el contexto.
- GPU compatibles: chips Apple M1, M2, M3 y M4 (requisito de MLX); no esta pensado para GPU NVIDIA en su formato actual.
- Cabe en equipos de consumo: si, en cualquier Mac con Apple Silicon y 8 GB de RAM unificada o superior.
- Opciones de despliegue: MLX (mlx-lm), mlx-lm.server para servir una API compatible con OpenAI, y conversion a GGUF mediante herramientas comunitarias si se quiere usar con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FTLlama-3.2-3B-Instruct-4bit | 3,2 B | 128.000 | MLX 4 bits | MIT | Hugging Face (0 descargas) |
| mlx-community/Llama-3.2-3B-Instruct-4bit | 3,2 B | 128.000 | MLX 4 bits | Llama 3.2 Community License | Hugging Face (modelo base) |
| Llama-3.2-3B-Instruct (Meta) | 3,2 B | 128.000 | safetensors | Llama 3.2 Community License | Hugging Face oficial |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | safetensors, GGUF | Apache 2.0 | Hugging Face |

La diferencia principal frente al modelo base es la licencia: el ajuste se publica bajo MIT, mientras que el modelo original de Meta usa la Llama 3.2 Community License, con restricciones de uso comercial y de atribucion. No hay datos de rendimiento que permitan comparar la calidad del ajuste con el modelo base ni con alternativas.

## Limitaciones y advertencias

- Ausencia total de documentacion: no se describe el dataset, el procedimiento de entrenamiento ni las evaluaciones, por lo que no hay garantia de que el ajuste mejore el modelo base.
- Riesgo de alucinacion: inherente a los modelos de 3B parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Sesgos: no evaluados; el modelo hereda los sesgos del Llama-3.2-3B-Instruct de Meta.
- Limitacion de idioma: el modelo base esta oficialmente orientado a ocho idiomas; el ajuste no especifica si preserva ese soporte.
- Restriccion de licencia: aunque el repositorio declara MIT, el modelo deriva de Llama 3.2, cuya licencia original impone condiciones adicionales (uso comercial restringido para empresas con mas de 700 millones de usuarios mensuales, requisitos de atribucion y politicas de uso aceptable). Conviene revisar la compatibilidad antes de un uso comercial.
- Dependencia de plataforma: el formato MLX solo se ejecuta de forma nativa en Apple Silicon; usarlo en otros entornos requiere conversion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusion que permitan validar su calidad.
- No apto para produccion sin evaluacion previa: al no existir benchmarks ni pruebas de regresion, su uso en sistemas criticos no esta justificado.

## Enlaces

- Hugging Face: https://huggingface.co/SylviaAndTech/FTLlama-3.2-3B-Instruct-4bit
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Llama-3.2-3B-Instruct-4bit
- Llama 3.2-3B-Instruct oficial: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
