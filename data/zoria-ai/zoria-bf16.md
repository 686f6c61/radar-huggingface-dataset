# zoria-ai/Zoria-BF16

## Resumen

Zoria-BF16 es la publicacion de los pesos completos en precision BF16 del modelo Zoria, un ajuste fino (finetune) del modelo multimodal google/gemma-4-31B-it desarrollado por el colectivo zoria-ai (tambien referenciado como zoria-lm en la model card). El modelo esta orientado a generacion de texto e image-text-to-text, con enfasis en razonamiento y en el idioma ucraniano, manteniendo el ingles como segundo idioma de soporte. Cuenta con 31.273.088.876 parametros totales (aproximadamente 31B) y una ventana de contexto declarada de 256K tokens.

Este repositorio concreto no es el checkpoint recomendado para inferencia: se trata de los pesos previos a la cuantizacion a FP8, pensados para reentrenamiento posterior, cuantizacion propia o despliegue en entornos donde FP8 no esta soportado. El autor remite explicitamente a zoria-lm/Zoria (FP8, aproximadamente 33 GB) como la version de uso general, y senala que todas las mediciones publicadas se realizaron sobre ese checkpoint FP8. El tamano del repositorio (62,6 GB) es coherente con pesos BF16 de 31B parametros.

La relevancia actual del modelo reside en su combinacion de licencia Apache 2.0 (heredada de Gemma 4), contexto muy largo (256K), capacidad multimodal de entrada imagen-texto y un enfoque linguistico poco habitual en modelos de este tamano: el ucraniano como idioma principal de entrenamiento. No obstante, la informacion publica disponible es escasa y no incluye resultados de benchmarks ni detalles del dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de google/gemma-4-31B-it; detalles internos no disponibles |
| Parametros totales | 31.273.088.876 (~31B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 256K tokens (declarado en la model card) |
| Tipos de cuantizacion | BF16 (este repositorio); FP8 en zoria-lm/Zoria; otras cuantizaciones no disponibles |
| Idiomas soportados | Ucraniano (uk) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de google/gemma-4-31B-it, un transformer multimodal capaz de procesar entradas de imagen y texto y generar texto. El modelo Zoria se obtiene mediante un finetune sobre ese checkpoint base, con un enfasis declarado en razonamiento y en el idioma ucraniano. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras etapas de alineacion adicionales.

El aspecto tecnico mas destacable documentado es la estrategia de publicacion en dos checkpoints: primero los pesos BF16 completos (~62 GB) y despues una version cuantizada a FP8 (~33 GB) que es la que el autor recomienda para inferencia y sobre la que se midieron los resultados reportados. Esta separacion permite reentrenar o recuantizar a partir de los pesos de precision completa sin depender de soporte hardware para FP8.

## Capacidades

- Generacion de texto conversacional en ucraniano e ingles.
- Razonamiento explicito (tag "reasoning" en la model card); el autor no detalla el formato exacto de las etiquetas think.
- Entrada multimodal imagen-texto (pipeline image-text-to-text), lo que permite describir imagenes, responder preguntas sobre ellas o extraer informacion visual.
- Procesamiento de contextos muy largos gracias a la ventana de 256K tokens.
- Capacidad de ajuste posterior y cuantizacion propia al distribuirse pesos BF16 completos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no documentadas explicitamente.
- Capacidades de audio: no disponibles.

## Casos de uso

- Procesamiento de documentos largos en ucraniano: el modelo puede resumir o extraer informacion de contratos, informes o expedientes de decenas de miles de tokens en una sola pasada gracias a su contexto de 256K, algo poco comun en modelos centrados en ese idioma.
- Atencion al cliente en ucraniano: gestion de conversaciones multi-turno con historial extenso, manteniendo coherencia a lo largo de sesiones largas y combinando texto e imagenes enviadas por el usuario (capturas, facturas).
- Analisis de imagenes con texto asociado: descripcion de imagenes, lectura de documentos escaneados o extraccion de datos de capturas, aprovechando la entrada image-text-to-text heredada de Gemma 4.
- Base para ajuste fino especializado: al ser pesos BF16 completos, es el punto de partida adecuado para equipos que quieran aplicar LoRA o fine-tuning completo en dominios concretos (legal, medico, administrativo ucraniano) sin partir de un checkpoint cuantizado.
- Cuantizacion propia para despliegue: organizaciones que necesiten formatos distintos de FP8 (GGUF, AWQ, GPTQ) pueden generarlos a partir de estos pesos y validar su calidad frente al original.
- Investigacion en modelos multilingues de baja representacion: util como referencia para estudiar como un finetune sobre un modelo grande mejora el rendimiento en ucraniano frente al base.
- Razonamiento asistido en entornos sin soporte FP8: despliegue en hardware que no acelera FP8 pero si BF16, usando estos pesos directamente con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que todas las mediciones del proyecto se realizaron sobre el checkpoint FP8 (zoria-lm/Zoria) y remite a esa ficha para consultar los resultados, pero no incluye cifras en este repositorio.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 62 GB solo para los pesos en BF16, mas memoria para KV cache y activaciones; con contexto de 32K el consumo adicional es significativo.
- GPU recomendadas: una GPU de 80 GB (A100 80GB, H100 80GB) permite cargar el modelo en una sola tarjeta; alternativamente, varias GPU menores con tensor parallelism (por ejemplo, `--tensor-parallel-size 2`).
- GPU de consumo: no cabe en tarjetas consumer de 24 GB (RTX 4090) ni de 32 GB en BF16; seria necesario recurrir a la version FP8 o a cuantizaciones de 4-8 bits generadas a partir de estos pesos.
- Opciones de despliegue: vLLM es el metodo documentado (`vllm serve zoria-lm/Zoria-BF16 --max-model-len 32768`); al estar en formato transformers/safetensors, tambien es compatible con TGI y con el ecosistema transformers estandar. Para llama.cpp u Ollama habria que convertir previamente a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Zoria-BF16 | ~31B | 256K | Texto + imagen | Apache 2.0 | Finetune de Gemma 4 orientado a ucraniano; pesos BF16 para reentrenamiento |
| google/gemma-4-31B-it | ~31B | no disponible en la informacion | Texto + imagen | Apache 2.0 | Modelo base; cobertura multilingue general, sin especializacion en ucraniano |
| zoria-lm/Zoria (FP8) | ~31B | 256K | Texto + imagen | Apache 2.0 | Mismo modelo cuantizado a FP8 (~33 GB); checkpoint recomendado para inferencia |

No se dispone de datos de rendimiento comparado que permitan establecer diferencias cuantitativas entre Zoria y su modelo base.

## Limitaciones y advertencias

- La informacion publica es muy limitada: no hay benchmarks, detalles del dataset de entrenamiento ni documentacion de sesgos, lo que dificulta evaluar su calidad real frente al base.
- Al ser un finetune especializado en ucraniano, el rendimiento en otros idiomas distintos de uk y en puede degradarse respecto a Gemma 4 original.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano; no se documentan medidas de mitigacion.
- Este repositorio no es el recomendado para produccion: el propio autor indica que la version FP8 es mas rapida y que sobre ella se midieron los resultados; usar BF16 implica el doble de memoria y posiblemente mayor latencia.
- Requiere hardware de gama alta (80 GB de VRAM o multi-GPU); no es viable en GPU de consumo sin cuantizacion adicional.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de uso del modelo base Gemma 4 de Google para usos comerciales concretos.
- No se documenta soporte de tool calling ni de flujos de agente, por lo que no deberia asumirse su disponibilidad en produccion sin validacion previa.
- La fecha de creacion del repositorio (2026-11-24) y la referencia a Gemma 4 no permiten contrastar la informacion con fuentes independientes en el momento de redactar esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zoria-ai/Zoria-BF16
- Checkpoint FP8 recomendado para inferencia: https://huggingface.co/zoria-lm/Zoria
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Canal de Telegram del proyecto: https://t.me/zoria_lm
- Logo del proyecto: https://huggingface.co/zoria-lm/Zoria/resolve/main/assets/logo.png
