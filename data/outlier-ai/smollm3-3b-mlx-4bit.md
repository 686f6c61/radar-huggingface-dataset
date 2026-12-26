# Outlier-Ai/SmolLM3-3B-MLX-4bit

## Resumen

SmolLM3-3B-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo SmolLM3-3B de Hugging Face TB (HuggingFaceTB), publicada por Outlier-Ai. El modelo base es un LLM pequeno de proposito general orientado a chat, llamada a funciones y despliegue en el borde ("edge"), y esta conversion lo adapta especificamente al ecosistema Apple Silicon (M1, M2, M3, M4), mediante la libreria MLX y el framework MLX-LM.

El objetivo de esta version es reducir el peso en disco y la memoria necesaria para ejecutar el modelo en Mac, de modo que pueda correr localmente sin nube. El repositorio ocupa 1,7 GB, y el modelo conserva la licencia Apache 2.0 heredada del modelo base. Incluye etiquetas orientadas a uso conversacional, function calling / tool use, ejecucion offline y privacidad en el dispositivo.

La ficha siguiente recoge unicamente los datos disponibles en la informacion publicada. Conviene tener en cuenta que el autor indica que las cifras internas citadas no provienen de sus pruebas de lanzamiento y que esta conversion no se distribuye dentro de su aplicacion Outlier. Existe tambien un aviso del propio recuento de parametros sin verificar, por lo que el tamano de pesos y la VRAM no se inferiran a partir del identificador del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base SmolLM3-3B; no se detalla la configuracion exacta en la informacion disponible) |
| Parametros totales | Identificador de modelo de 3B; recuento oficial no verificado. No se informa de parametros activos ni de si es MoE |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX, formato 4-bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX) |

Otros datos tecnicos: libreria `mlx` / `mlx-lm`; pipeline `text-generation`; tamano del repositorio 1,7 GB; modelo base `HuggingFaceTB/SmolLM3-3B`; relacion con el modelo base: cuantizado.

## Arquitectura y entrenamiento

La informacion disponible identifica esta publicacion como una conversion a 4 bits en MLX del modelo base SmolLM3-3B de Hugging Face TB. No se detallan en la ficha del autor los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

El trabajo realizado por Outlier-Ai consiste en cuantizar los pesos originales a 4 bits para su ejecucion en Apple Silicon a traves de MLX y MLX-LM, manteniendo la licencia y los campos del modelo base heredados del original (Apache 2.0). La model card indica que este modelo no se distribuye en la aplicacion Outlier y que las cifras mencionadas internamente no proceden de sus pruebas de lanzamiento.

## Capacidades

- Generacion de texto conversacional en ingles (etiquetas de chat, conversacional, instruct).
- Soporte indicado para function calling y uso de herramientas (etiquetas `function-calling`, `tool-use`).
- Uso local en el dispositivo y sin conexion a la nube (etiquetas `on-device`, `offline`, `no-cloud`, `private-ai`).
- Enfoque en modelos pequenos y despliegue en el borde (edge / edge-ai).
- Multiples ejemplos publicados: respuestas rapidas, definiciones breves y listas cortas.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido ("thinking") en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo esta empaquetado en MLX 4 bits para ejecutarse en Apple Silicon, permitiendo de forma directa un asistente de chat que no envia datos a servidores externos.
- Automatizacion de herramientas (tool calling): la etiqueta `tool-use` y `function-calling` indica que el modelo esta orientado a invocar funciones en aplicaciones locales, por ejemplo consultar calendarios o ficheros del propio equipo.
- Respuestas rapidas y definiciones: los ejemplos de la model card muestran el uso para preguntas cortas (capitales, definiciones de una frase, listas de tres elementos), adecuado para integraciones ligeras.
- Prototipado de agentes en local: al soportar function calling y ejecutarse con MLX-LM, sirve para experimentar con flujos de varios pasos sin costes de API y con privacidad.
- Educacion y demostraciones offline: al ser un modelo pequeno (4 bits, 1,7 GB de repositorio) y requerir solo MLX, permite demostrar inferencia en portatiles y Mac mini sin conexion.
- Comparacion de cuantizaciones: util a investigadores que quieren medir el impacto de la cuantizacion a 4 bits frente a la version original de SmolLM3-3B en rendimiento y calidad de respuesta.
- Generacion de texto en pipelines personales (CLI): la model card incluye un comando `mlx_lm.generate`, lo que facilita incorporarlo a scripts de linea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Orientado a Apple Silicon: M1, M2, M3 y M4 (etiquetas `apple-silicon`, `m1`, `m2`, `m3`, `m4`).
- Dispositivos indicados: Mac mini, Mac Studio, MacBook Air, MacBook Pro, Mac con macOS y Metal.
- Tamano del repositorio: 1,7 GB (pesos 4 bits en safetensors MLX). La VRAM exacta no ha sido publicada.
- Ejecucion mediante `mlx-lm` (instalable con `pip install mlx-lm`); tambien distribuible a traves de la aplicacion Outlier, aunque el autor indica que esta conversion no se distribuye en ella.
- Latencia y throughput: no disponibles.
- Rapidas de inferencia: los ejemplos de la model card no incluyen datos de rendimiento medidos por el autor para esta conversion.

## Comparativa con modelos similares

No se dispone de datos comparativos de rendimiento en la informacion proporcionada. Los modelos de referencia que pueden servir como punto de comparacion, segun el propio autor:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolLM3-3B-MLX-4bit (esta conversion) | ~3B (sin verificar) | No disponible | Apache 2.0 | Hugging Face (MLX) |
| SmolLM3-3B (original) | ~3B | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Outlier-Nano-4B (MLX 4-bit) | 4B | No disponible | No indicada | Hugging Face |
| Outlier-Lite-9B (MLX 4-bit) | 9B | No disponible | No indicada | Hugging Face |

No hay marcas de referencia ni contexto oficial en la informacion disponibles para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Solo idioma ingles declarado; el rendimiento en castellano no esta garantizado.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia de calidad en tareas concretas.
- Recuento de parametros sin verificar; el tamano exacto de activos y de memoria puede variar.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base original.
- Licencia Apache 2.0 (heredada): permite uso comercial, pero conviene comprobar las condiciones del modelo base y del empaquetado.
- El autor advierte de que esta conversion no se distribuye en su aplicacion Outlier y que las cifras internas no son resultados de sus pruebas de lanzamiento.
- El modelo esta orientado a entornos de borde; puede presentar limitaciones en tareas complejas o de razonamiento largo.
- Riesgo de alucinacion: no hay datos evaluados ni publicados para esta conversion.
- La model card incluye avisos de promocion y servicios externos que no deben interpretarse como recomendaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/SmolLM3-3B-MLX-4bit
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Aplicacion Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Datos de benchmarks de la aplicacion: https://outlier.host/data/?utm_source=huggingface&utm_medium=modelcard
- Conversion relacionada: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Conversion relacionada: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Conversion relacionada: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
- Conversion relacionada: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Conversion relacionada: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
