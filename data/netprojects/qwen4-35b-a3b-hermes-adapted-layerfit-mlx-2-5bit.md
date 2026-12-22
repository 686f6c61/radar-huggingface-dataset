# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit es una cuantización de 2,5 bits en formato MLX del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del identificador) con el adaptador Hermes de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 22 de diciembre de 2026 y está pensado exclusivamente para Apple Silicon, con un tamaño de repositorio de 27,8 GB y sin necesidad de cargar un adaptador aparte.

El adaptador Hermes ajusta Qwen4 para funcionar como el modelo subyacente del agente Hermes de Nous Research en todos los niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`). El interés de esta build concreta es que aplica la receta LayerFit de NetProjects: mantiene en 8 bits las rutas siempre activas (atención, atención lineal, expertos compartidos, hiperconexiones) y baja a 2,5 bits los expertos enrutados, además de una tabla n-gram de 12,8 GB en 4 bits que se puede mapear en memoria. El resultado es un modelo multimodal (texto e imagen) con tool calling y cabeza MTP que cabe en Macs de gama alta.

La ficha se basa únicamente en la model card del autor; no hay benchmarks del build cuantizado publicados por NetProjects.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención lineal y cabeza MTP |
| Parametros totales | 35B (según nomenclatura del identificador; el autor indica que el recuento no está verificado) |
| Parametros activos | 3B (según nomenclatura A3B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit MLX 2,5 bits (rutas siempre activas en 8 bits, expertos enrutados en 2,5 bits, tabla n-gram de 12,8 GB en 4 bits); existen builds hermanas de 3 y 4 bits y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |
| Tamano del repo | 27,8 GB |
| Modelo base | harness-hub/Qwen4-35B-A3B-hermes-adapted (revisión `0f0d0679`), a su vez derivado de Qwen/Qwen4-35B-A3B (revisión `e45bb952`) |
| Pipeline | image-text-to-text |
| Hardware objetivo | Apple Silicon (runtime Qwen4 de oMLX 0.8.5) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con atención lineal además de atención estándar, hiperconexiones, expertos compartidos y una cabeza MTP (multi-token prediction). La cuantización LayerFit asigna precisión según la sensibilidad medida: las rutas que se ejecutan en cada token (atención, atención lineal, expertos compartidos, hiperconexiones) permanecen en 8 bits, mientras que los expertos enrutados se comprimen a 2,5 bits. La tabla n-gram de 12,8 GB se almacena en 4 bits y admite mapeo en memoria.

El adaptador Hermes de Harness Hub se fusionó en los pesos BF16 de Qwen4 mediante la operación W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atención que entrena. Según Harness Hub, medido sobre el modelo sin cuantizar bajo Hermes, el adaptador reduce entre un 24 y un 29 % los tokens de salida por intento resuelto en SWE-bench Pro con una precisión dentro de 3 puntos del base (+2,6 / +2,6 / −0,7 en `low` / `high` / `xhigh`), y entre un 12 y un 38 % en Terminal-Bench 2.1 con cambios de precisión de −1,0 / −5,0 / −1,5 puntos. Son cifras del autor del adaptador; NetProjects no ha evaluado el build cuantizado. No se detallan el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento en tres niveles de esfuerzo (`low`, `high`, `xhigh`) gracias al ajuste Hermes.
- Entrada de imagen y texto (pipeline `image-text-to-text`).
- Tool calling y function calling estructurado; la model card indica que el paquete pasó una llamada a herramienta estructurada y el uso del resultado.
- Comportamiento de agente multi-paso orientado al Hermes Agent de Nous Research.
- Cabeza MTP incluida en los pesos para decodificación especulativa.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación en local sobre Mac: el ajuste Hermes reduce tokens de salida por tarea resuelta en SWE-bench Pro, lo que abarata y acelera bucles agénticos de edición de código ejecutados en Apple Silicon sin depender de la nube.
- Automatización de terminal y operaciones: el adaptador está evaluado en Terminal-Bench 2.1 y el modelo soporta tool calling, por lo que encaja en agentes que ejecutan comandos y leen su salida.
- Asistente multimodal de escritorio: al aceptar imagen y texto, puede responder preguntas sobre capturas de pantalla o documentación escaneada en aplicaciones locales para macOS.
- Prototipado de agentes con Hermes Agent: al estar fusionado el adaptador, basta con servir el modelo con oMLX y apuntar el agente a él, sin gestión separada de LoRA.
- Inferencia offline en portátiles con poca memoria: los ajustes `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar parte de la tabla n-gram y de los expertos a SSD en Macs más pequeñas.
- Servicio local de chat y RAG con imágenes: el formato MLX y el mapeo en memoria de la tabla n-gram facilitan mantener el modelo residente en un Mac de sobremesa para consultas internas.
- Evaluación de cuantización: útil para investigadores que quieran medir el impacto de 2,5 bits frente a las builds de 3 y 4 bits del mismo modelo con el mismo adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del build cuantizado en la información disponible. El autor sí publica métricas de fidelidad frente a los pesos BF16 fusionados con Hermes, usando los mismos token ids en ambos lados:

| Conjunto | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 77,4 % | 0,270 |
| Respuestas de chat (12 prompts) | 451 | 82,3 % | 0,345 |

Las cifras de SWE-bench Pro y Terminal-Bench 2.1 citadas en la sección de arquitectura corresponden al modelo sin cuantizar bajo Hermes, según Harness Hub, no a este build.

## Requisitos de hardware

- Tamaño de pesos: 27,8 GB en disco; el autor no infiere VRAM a partir del recuento de parámetros y no da una cifra de memoria en inferencia.
- Hardware objetivo: Apple Silicon; el runtime es el de Qwen4 incluido en oMLX 0.8.5 instalado vía Homebrew (`jundot/omlx/omlx`).
- En Macs con menos memoria unificada se recomienda activar `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled`, que descargan a SSD parte de la tabla n-gram y de los expertos.
- Despliegue: oMLX como servidor, o el runner offline incluido `run_qwen4.py` con `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Existe una build GGUF del mismo modelo y adaptador para llama.cpp, pero no está pensada para el runtime MLX.
- Latencia y throughput: no disponibles. No se indica compatibilidad con vLLM, TGI ni Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit | 35B totales / 3B activos (según identificador) | MLX 2,5 bits | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit | 35B / 3B | MLX 3 bits | no disponible | Apache 2.0 | Hugging Face |
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit | 35B / 3B | MLX 4 bits | no disponible | Apache 2.0 | Hugging Face |
| netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF | 35B / 3B | GGUF | no disponible | Apache 2.0 | Hugging Face |
| harness-hub/Qwen4-35B-A3B-hermes-adapted | 35B / 3B | BF16 | no disponible | Apache 2.0 | Hugging Face |

Las builds de 3 y 4 bits son las alternativas naturales: más fidelidad al BF16 a cambio de mayor tamaño en disco. La build GGUF cubre entornos llama.cpp fuera de Apple Silicon. No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,5 bits introduce deriva medible: 77,4 % de acuerdo top-1 en texto y código y 82,3 % en chat frente al BF16, con KL media de 0,270 y 0,345 respectivamente.
- El autor no ha evaluado el build cuantizado en SWE-bench Pro ni Terminal-Bench 2.1; las mejoras de eficiencia citadas son del adaptador sobre el modelo sin cuantizar.
- El recuento de parámetros no está verificado, según la propia información de Hugging Face.
- Depende de un runtime específico (Qwen4 en oMLX 0.8.5) y de Apple Silicon; no es directamente portable a CUDA ni a servidores Linux convencionales.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide valorar su comportamiento multilingüe o en ventanas largas.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; al ser un modelo de 35B con expertos a 2,5 bits, la compresión puede acentuar errores en dominios poco representados.
- Licencia Apache 2.0, igual que Qwen4 y el adaptador; permite uso comercial con atribución. NetProjects no está afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni a Nous Research.
- La tabla n-gram de 12,8 GB en 4 bits es un componente propietario de la receta LayerFit (marca registrada de NetProjects); conviene revisar su comportamiento antes de desplegarla en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermes Agent (Nous Research): https://github.com/NousResearch/hermes-agent
- LayerFit (receta de cuantización): https://github.com/internet-projects/layerfit
- Build MLX 2,5 bits sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Build MLX 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit
- Build MLX 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- NetProjects: https://netprojects.com
