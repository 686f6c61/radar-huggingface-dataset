# Xylolabs/gemma-4-31B-it-MLX-8bit

## Resumen

Gemma 4 31B IT MLX 8-bit es una conversión cuantizada a 8 bits del modelo instructivo google/gemma-4-31B-it, publicada por Xylolabs para su uso con la librería MLX en hardware Apple Silicon. El modelo original lo desarrolla Google DeepMind dentro de la familia Gemma 4, que incluye variantes densas y de mezcla de expertos (MoE) en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B), con soporte multimodal de texto e imagen y una ventana de contexto de hasta 256K tokens.

Esta ficha concreta corresponde a los pesos de texto en formato MLX cuantizados a 8 bits, con la torre de visión omitida según la model card del autor. El repositorio ocupa 32,6 GB y está pensado para ejecutarse con mlx-lm en equipos Mac con memoria unificada suficiente. La licencia declarada es Apache 2.0.

La relevancia de esta conversión radica en que permite ejecutar localmente un modelo de 31B en 8 bits sobre Apple Silicon con una degradación de calidad muy baja respecto a BF16: el autor reporta una KL de plantilla de chat de 0,003032 y un acuerdo top-1 del 98,360 % frente a BF16. No se dispone de datos verificados sobre el número de parámetros ni sobre la arquitectura interna del modelo base más allá de lo indicado en la model card upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Gemma 4; la familia incluye variantes densas y MoE). No se detalla la arquitectura interna del 31B en la informacion disponible |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se debe inferir del tamano de pesos) |
| Parametros activos | No aplica segun la informacion disponible (la variante MoE de la familia es 26B A4B, no el 31B) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; en esta conversion MLX, la tabla del autor indica 149K con 64 GB unificados y 256K desde 96 GB |
| Tipos de cuantizacion | 8 bits (esta publicacion); el autor ofrece tambien 6, 4 y 3 bits en repositorios separados |
| Idiomas soportados | Mas de 140 idiomas en el modelo base; no se detalla lista concreta en la informacion disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx-lm 0.32.2; sin torre de vision |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-31B-it es un modelo de Google DeepMind disenado como razonador con modos de pensamiento configurables, soporte nativo del rol `system` y capacidades mejoradas de codigo y uso de herramientas (function calling). La familia Gemma 4 combina arquitecturas densas y MoE; el 31B pertenece presumiblemente a la rama densa, aunque la model card no detalla el numero de capas, dimensiones ocultas ni el esquema de atencion. El contexto maximo del modelo base es de 256K tokens y el entrenamiento cubre mas de 140 idiomas.

Esta publicacion concreta no entrena el modelo: Xylolabs convierte los pesos originales a formato MLX y los cuantiza a 8 bits, omitiendo la torre de vision. El autor declara haber medido la fidelidad de la cuantizacion frente a BF16 sobre WikiText-2, plantilla de chat y texto reservado, usando mlx-lm sobre una NVIDIA H200. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think) en el modelo base.
- Generacion de codigo y capacidades agénticas mejoradas respecto a generaciones anteriores de Gemma.
- Soporte nativo de function calling y de conversaciones con rol `system`.
- Capacidades multilingues en mas de 140 idiomas.
- En el modelo base: entrada de imagen con relacion de aspecto y resolucion variables, y video; audio nativo solo en E2B, E4B y 12B. Esta conversion MLX omite la torre de vision, por lo que solo procesa texto.
- Conversacion multi-turno mediante plantilla de chat (la fidelidad de la plantilla se mide con KL en la tabla del autor).

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo de 31B en 8 bits con mlx-lm sobre un Mac Studio con 64 GB o mas de memoria unificada, manteniendo contextos de hasta 149K-256K tokens segun el equipo.
- Asistente de codigo en el escritorio: usar `mlx_lm.chat` para sesiones interactivas de programacion con contexto largo, aprovechando las mejoras de codigo del modelo base sin enviar datos a la nube.
- Procesamiento de documentos largos: resumir o extraer informacion de contratos, informes o bases de codigo que caben en la ventana de 149K-256K tokens.
- Agentes con herramientas en local: integrar el modelo en flujos con function calling para automatizar tareas de escritorio, siempre que se gestionen las herramientas desde el codigo del usuario.
- Prototipado de razonamiento: activar el modo de pensamiento para tareas de matematicas o analisis paso a paso durante el desarrollo, con la ventaja de privacidad del despliegue local.
- Evaluacion de cuantizaciones: comparar la salida de esta version 8 bits con las variantes 6, 4 y 3 bits del mismo autor para elegir el equilibrio entre memoria y fidelidad en un pipeline concreto.
- Generacion de texto multilingue en local: redactar o traducir contenido en varios idiomas sin depender de APIs externas, sujeto a la calidad real por idioma no verificada aqui.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a BF16 (no benchmarks de tareas):

| Cuantizacion | Tamano | KL plantilla de chat | Top-1 |
|---|---:|---:|---:|
| MLX 8-bit (esta) | 32,617 GB | 0,003032 | 98,360 % |
| MLX 6-bit | 24,943 GB | 0,007726 | 97,676 % |
| MLX 4-bit | 17,974 GB | 0,061549 | 92,135 % |
| MLX 3-bit | 14,726 GB | 0,215754 | 84,779 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta conversion.

## Requisitos de hardware

- Memoria: el repositorio ocupa 32,62 GB; se recomienda al menos 64 GB de memoria unificada para el modelo en 8 bits con contexto amplio.
- Equipos indicados por el autor: Mac Studio M5 Max de 40 nucleos GPU con 64 GB (contexto 149K), y Mac Studio M5 Ultra o M5 Max de 128 GB en adelante (contexto 256K). Con 36-48 GB se sugiere la variante 4-bit (17,97 GB).
- No cabe en GPU de consumo con VRAM discreta convencional mediante MLX; para CUDA habria que usar otras conversiones del modelo base.
- Despliegue: mlx-lm 0.32.2 (`mlx_lm.generate` y `mlx_lm.chat`). No se documentan opciones vLLM, llama.cpp, Ollama o TGI para estos pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-it MLX 8-bit | No disponible | 149K-256K segun memoria | MLX 8-bit | Apache 2.0 | Top-1 98,36 % vs BF16 |
| Xylolabs gemma-4-31B-it MLX 4-bit | No disponible | 73K-181K segun memoria | MLX 4-bit | Apache 2.0 | 17,97 GB; top-1 92,14 % |
| google/gemma-4-31B-it (BF16) | No disponible | 256K | Safetensors | Apache 2.0 | Referencia de calidad; incluye vision |

No se dispone de datos de rendimiento en tareas que permitan comparar con otras familias de modelos de tamano similar.

## Limitaciones y advertencias

- La torre de vision se ha omitido: esta conversion no procesa imagenes ni video, a diferencia del modelo base.
- La cuantizacion a 8 bits introduce una degradacion pequena pero medible (KL 0,003032; top-1 98,36 % frente a BF16); no es identica al modelo original.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir requisitos de memoria.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones especificas de sesgo en la informacion disponible.
- La calidad multilingue por idioma no se detalla; el soporte de 140 idiomas corresponde al modelo base, no se verifica en esta conversion.
- Dependencia de mlx-lm 0.32.2 y de hardware Apple Silicon; no hay soporte documentado para CUDA u otras plataformas con estos pesos.
- Aunque la licencia es Apache 2.0, conviene revisar el aviso NOTICE del autor y la licencia del modelo base para uso comercial en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio del autor (herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
