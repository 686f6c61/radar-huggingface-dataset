# Q1337/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con solo 3.000 millones activos por token, disenado para inferencia eficiente en entornos locales y autoalojados. A estos parametros se suman 20.000 millones adicionales en embeddings n-gram y 2.000 millones en un modulo MTP (multi-token prediction), lo que eleva el total real del checkpoint a 56.376.690.560 parametros segun los safetensors publicados.

La arquitectura combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un layout hibrido de 40 capas, lo que permite una ventana de contexto nativa de 1.048.576 tokens con una huella de cache drasticamente reducida. Incorpora embeddings n-gram (bigramas y trigramas en la capa 2) que mejoran la calidad del modelo sin coste adicional de computo ni memoria de acelerador. El modelo esta orientado a tareas agenticas de largo horizonte, generacion de codigo, desarrollo frontend, modelado 3D y flujos de trabajo profesionales sostenidos.

Esta ficha describe la cuantizacion GGUF publicada por el usuario Q1337, derivada del modelo base Qwen/Qwen4-35B-A3B y generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs). El repositorio ocupa 744,4 GB e incluye las distintas variantes de cuantizacion, con soporte para decodificacion especulativa MTP integrada en cada quant y la posibilidad de descargar el Engram a SSD para reducir el uso de RAM/VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de vision; hibrido Gated DeltaNet (atencion lineal) + Qwen Sparse Attention; MoE con 256 expertos |
| Parametros totales | 56.376.690.560 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); incluye variante de 3 bits que corre con 18 GB de RAM |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea un transformer hibrido de 40 capas con un layout de 10 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, todas ellas combinadas con capas MoE. Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimension 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de query y 1 de key compartida) con presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. Incorpora ademas un residual con compuerta de 4 ramas y rango de cuello de botella 256.

La dimension oculta es 2048, el vocabulario de 248.320 tokens (con padding) y los embeddings n-gram alcanzan 10.000.000 de bigramas y trigramas inyectados en la capa 2. El modulo MTP consta de 1 capa entrenada con multiples pasos y se usa para decodificacion especulativa, acelerando la inferencia. El entrenamiento combina preentrenamiento y postentrenamiento (el modelo base declara ambas etapas); no se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion principal es la ventana de 1M tokens con cache reducida gracias a la atencion lineal y dispersa, junto con los embeddings n-gram que mejoran la calidad sin coste extra.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con niveles de esfuerzo de pensamiento (thinking) claramente separados y mas concisos.
- Capacidades de vision: el pipeline es image-text-to-text, por lo que acepta imagenes ademas de texto.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento agentico de largo horizonte: tareas sostenidas con multiples pasos e interacciones.
- Eficiencia de tokens mejorada: menos rondas de interaccion y pensamiento mas breve en cada nivel de esfuerzo.
- Soporte de contexto extremadamente largo (1M tokens) para documentos, repositorios y sesiones prolongadas.
- Decodificacion especulativa MTP integrada para acelerar la inferencia.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia de conocimiento de largo horizonte: el modelo puede mantener tareas profesionales sostenidas durante muchas interacciones gracias a su ventana de 1M tokens, adecuado para flujos de trabajo que requieren contexto acumulado de documentos y conversaciones previas.
- Desarrollo frontend y creativo: genera interfaces, componentes y logica de UI con soporte de vision para interpretar mockups o capturas, integrándose en pipelines de desarrollo asistido.
- Modelado 3D y desarrollo de videojuegos: el modelo declara mejoras especificas en estos dominios con software profesional, por lo que sirve como copiloto en herramientas de creacion de activos y logica de juego.
- Analisis de documentos extensos: con 1M tokens de contexto puede procesar repositorios completos, expedientes o libros tecnicos en una sola pasada sin truncar.
- Despliegue local en hardware de consumo: la variante de 3 bits corre con 18 GB de RAM gracias al offload del Engram a SSD, lo que permite inferencia privada en estaciones de trabajo sin GPU de datacenter.
- Automatizacion agentica multi-paso: su orientacion a tareas agenticas de largo horizonte lo hace adecuado para orquestar cadenas de acciones con multiples rondas y verificacion intermedia.
- Atencion al cliente con contexto largo: puede gestionar conversaciones multi-turno con historial extenso y adjuntos de imagen, manteniendo coherencia a lo largo de sesiones largas.
- Procesamiento de imagenes y texto combinados: al ser image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados dentro de un flujo conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de Qwen4-35B-A3B se estan finalizando y se actualizaran en esa seccion.

## Requisitos de hardware

- VRAM/RAM estimada: la variante de 3 bits de Unsloth corre con 18 GB de RAM gracias al offload del Engram a SSD; las cuantizaciones mayores requeriran mas memoria, aunque no se detallan cifras por quant en la informacion disponible.
- El repositorio completo ocupa 744,4 GB, por lo que conviene descargar solo la cuantizacion necesaria.
- GPU recomendadas: no disponibles de forma explicita; el enfasis del modelo es el despliegue local y autoalojado, no exclusivamente en datacenter.
- Cabe en GPU de consumo: si, al menos la variante de 3 bits con 18 GB de RAM; el resto de variantes no tiene cifras publicadas.
- Opciones de despliegue: llama.cpp y la aplicacion Unsloth Desktop; los GGUFs son compatibles con endpoints. vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; se declara inferencia mas rapida gracias a la atencion lineal/dispersa y a la decodificacion especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 56,4B totales / 3B activos | 1.048.576 | Apache 2.0 | GGUF en HF, base en Qwen |
| Qwen4-Max | No disponible | No disponible | No disponible | Blog de Qwen |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Mencionado como predecesor de la arquitectura Qwen4 |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a alternativas no esta verificado de forma independiente.
- Los sesgos conocidos no estan documentados en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se detallan mitigaciones especificas.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue ni calidad por idioma.
- El soporte de tool calling no esta confirmado explicitamente en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen4-35B-A3B por si anaden restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-11): es una publicacion reciente sin validacion de la comunidad.
- El autor Q1337 no es el equipo oficial de Qwen; se trata de una cuantizacion de terceros, por lo que la fidelidad respecto al modelo base depende del proceso de cuantizacion de Unsloth.
- El uso del Engram con offload a SSD requiere la aplicacion Unsloth Desktop o configuracion manual en llama.cpp; sin ella, el consumo de memoria sera mayor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Q1337/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guia de ejecucion de Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guia de GGUFs dinamicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guia del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guia de decodificacion especulativa MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicacion Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
