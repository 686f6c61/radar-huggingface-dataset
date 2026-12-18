# savealamb/Qwen3.5-4B-mobile-turbo

## Resumen

Qwen3.5-4B-mobile-turbo es una conversión cuantizada en formato GGUF del modelo Qwen3.5-4B, publicada por el usuario savealamb. Se trata de una extracción solo de texto del modelo base (se omite el codificador de visión y la capa auxiliar de predicción multi-token) cuantizada a IQ3_M mediante llama.cpp, con el objetivo de ejecutar chat local en dispositivos con almacenamiento limitado.

El artefacto ocupa 2,2 GB y contiene 378 tensores, el tokenizador y la plantilla de chat del modelo original. No se ha aplicado fine-tuning ni ablación adicional: los pesos proceden directamente de Qwen/Qwen3.5-4B, propiedad del equipo Qwen y publicado bajo licencia Apache 2.0.

Su relevancia radica en que permite desplegar un modelo de 4.205.751.296 parámetros en entornos móviles o de baja memoria mediante llama.cpp, sacrificando la modalidad de visión y la capa de predicción especulativa a cambio de un tamaño de archivo reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Qwen3.5, según el modelo base; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la model card; el autor recomienda empezar con 2.048 tokens |
| Tipos de cuantizacion | IQ3_M (única publicada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qwen3.5-4B-mobile-turbo-IQ3_M.gguf, 2,20 GB) |

## Arquitectura y entrenamiento

La ficha describe únicamente el proceso de conversión, no el entrenamiento del modelo base. Según la model card, la conversión se realizó con llama.cpp build 12870: se convirtió el modelo de lenguaje a F16 omitiendo el codificador de visión y la capa auxiliar de predicción multi-token, y después se cuantizó a IQ3_M usando pesos de importancia recogidos de una copia Q8_0 con 20 fragmentos de calibración de 512 tokens. Se eliminaron los metadatos de calibración y se verificó que los 378 tensores, el tokenizador y la plantilla de chat permanecieran idénticos byte a byte respecto a la build IQ3_M probada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card menciona que el modelo base incluye una capa auxiliar de predicción multi-token (multi-token prediction), una técnica de decodificación especulativa, pero esa capa se omite en esta conversión.

## Capacidades

- Generación de texto conversacional en un solo turno o multi-turno, con plantilla de chat incluida.
- Modo de razonamiento (thinking) presente en el modelo base, desactivable mediante la opción `--reasoning off` de llama.cpp.
- Capacidad de respuesta a preguntas de opción múltiple (verificado en ARC-Challenge con 90/100 en una muestra de 100 preguntas).
- Aritmética básica y preguntas factuales simples (verificado por el autor con una suma y una capital).
- Capacidades de visión: no disponibles en esta conversión (el codificador de visión se omitió).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Chat local en dispositivos móviles: el archivo de 2,20 GB cabe en almacenamiento de teléfonos de gama media y se ejecuta con llama.cpp mediante `llama-cli -m Qwen3.5-4B-mobile-turbo-IQ3_M.gguf -c 2048 --reasoning off`, pensado para respuestas cortas sin modo thinking.
- Asistentes conversacionales sin conexión: al incluir tokenizador y plantilla de chat, puede integrarse en aplicaciones que soporten la arquitectura Qwen3.5 y la cuantización IQ3_M para conversaciones privadas en local.
- Evaluación de preguntas de opción múltiple: el autor validó el modelo con ARC-Challenge restringiendo la respuesta a una letra entre A y D, por lo que es adecuado para prototipos de clasificación de respuesta cerrada.
- Despliegue en entornos con poca VRAM: al ser una cuantización de ~3 bits, permite inferencia en CPU o GPU de gama baja, útil para pruebas de concepto y demostraciones.
- Integración en pipelines de texto solo: al haberse eliminado el codificador de visión, el modelo es apropiado para tareas exclusivamente textuales donde no se necesite entrada de imagen.
- Verificación de integridad en producción: la model card proporciona el SHA-256 del archivo (74a0b32030745c1ab0aaf3f88f8e65a9d8a5e1993d72df162f205f922432f3a7), lo que facilita la validación del artefacto antes de desplegarlo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ARC-Challenge (primeras 100 preguntas, test split) | 90/100 | llama.cpp en CPU Linux, thinking desactivado, respuesta restringida a una letra A-D |

El propio autor advierte que esta muestra pequeña no establece la calidad general del chat. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible. Tampoco hay mediciones de velocidad, consumo de batería ni memoria pico en teléfono.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo pesa 2,20 GB y el autor indica que hay que reservar memoria adicional para el runtime y la caché.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; el autor probó la build en CPU Linux, no en GPU.
- Opciones de despliegue: llama.cpp (comando proporcionado en la model card). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor declara no tener mediciones de velocidad en teléfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-mobile-turbo (este) | 4.205.751.296 | No disponible (recomienda 2.048) | Apache 2.0 | GGUF IQ3_M | Solo texto, sin capa MTP |
| Qwen/Qwen3.5-4B (base) | 4.205.751.296 | No disponible | Apache 2.0 | No disponible | Incluye visión y capa MTP |
| Otras cuantizaciones de Qwen3.5-4B | No disponible | No disponible | Apache 2.0 | GGUF | No disponibles en la información |

No se dispone de datos de benchmarks comparativos ni de otros modelos cuantizados de la misma familia en la información proporcionada.

## Limitaciones y advertencias

- La cuantización IQ3_M puede alterar las respuestas respecto al modelo original; el autor advierte que el modelo puede cometer errores factuales o aritméticos.
- El resultado de 90/100 en ARC-Challenge procede de una muestra de 100 preguntas y no establece la calidad general del chat.
- No hay mediciones de rendimiento, consumo de batería ni memoria pico en dispositivos móviles; el comportamiento real depende del dispositivo y de la aplicación.
- La conversión omite el codificador de visión y la capa auxiliar de predicción multi-token, por lo que no hay capacidades de imagen ni decodificación especulativa.
- El contexto recomendado inicial es de 2.048 tokens; no se especifica la longitud máxima real del modelo base.
- No se dispone de información sobre sesgos, idiomas soportados ni capacidades de tool calling.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el artefacto cuantizado.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, por lo que se trata de una conversión independiente sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/savealamb/Qwen3.5-4B-mobile-turbo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión del modelo base citada: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
