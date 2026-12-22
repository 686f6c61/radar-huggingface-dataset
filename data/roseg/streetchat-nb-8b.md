# RoseG/StreetChat-NB-8B

## Resumen

StreetChat-NB-8B es un fine-tune completo (full fine-tune) de 8.030.261.248 parametros construido sobre `meta-llama/Llama-3.1-8B` (o su variante Instruct) por TRiADiC Intelligence Labs, un laboratorio independiente fundado por Rose G. Loops. El modelo alimenta StreetChat, una plataforma de LLM y RAG orientada a labores de defensa (advocacy) y navegacion de recursos para personas sin hogar en el condado de Orange, California.

A diferencia de los pipelines habituales de post-entrenamiento, no se emplea RLHF ni ningun otro metodo basado en recompensa: el ajuste de tono, seguridad y rapport relacional se consigue exclusivamente mediante SFT supervisado de parametros completos con datos curados. El entrenamiento se realizo con SFT Studio Pro, la plataforma propia de sintesis de datos y fine-tuning del laboratorio.

Su relevancia radica en el nicho: es un modelo de dominio muy especifico (reduccion de danos, enfoque informado en trauma, navegacion de vivienda y el sistema CES) disenado para funcionar acoplado a una capa RAG sobre una base de conocimiento local. La ficha del Hub registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Llama 3.1 8B) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.1 8B soporta 128K tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en precision completa; el repo ocupa 32,1 GB) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Meta Llama 3.1 Community License (`llama3.1`) |
| Formato de pesos | Safetensors fragmentado (sharded safetensors, almacenamiento Xet) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Llama 3.1 8B: un transformer causal denso de aproximadamente 8.000 millones de parametros. El modelo se ha sometido a un fine-tune completo de todos los parametros (no LoRA ni adaptadores), sin etapa posterior basada en recompensa. La tokenizacion utiliza la plantilla de chat de Llama 3.1 con los tokens especiales `<|begin_of_text|>`, `<|start_header_id|>` y `<|end_header_id|>`, aplicando mascara de perdida solo sobre los tokens del asistente (-100 en el prompt).

El dataset de SFT consta de 5.016 ejemplos en JSONL pretokenizado, con 2.890.201 tokens totales de `input_ids` y 1.552.233 tokens objetivo supervisados. La longitud de secuencia media es de 576,2 tokens, con un minimo de 197 y un maximo de 3.255. El proceso de sintesis y curacion de datos lo realiza SFT Studio Pro, que segun el autor impone unicidad de ejemplos, control de calidad y condicionamiento conductual intencional. No se documenta el numero de pasos, la tasa de aprendizaje ni el hardware de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles con tono de apoyo entre pares.
- Razonamiento conversacional orientado a navegacion de recursos sociales y de vivienda.
- Soporte de RAG: disenado para operar junto a una capa de recuperacion (StreetChat usa Neon serverless Postgres) que aporta reglas de elegibilidad, acceso a albergues, conceptos del Coordinated Entry System (CES), derechos de las personas usuarias y servicios locales de salud conductual.
- Enfoque informado en trauma y de reduccion de danos en la formulacion de respuestas.
- Formato de chat compatible con la plantilla de Llama 3.1 y con `text-generation-inference` y `endpoints_compatible` (segun las etiquetas del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Atencion y acompanamiento en navegacion de vivienda: el modelo gestiona conversaciones multi-turno en las que explica reglas de elegibilidad de albergues y conceptos de intake del CES, apoyandose en la capa RAG para mantener la informacion local actualizada y evitar respuestas genericas.
- Defensa en lenguaje claro (plain-language advocacy): traduce procedimientos administrativos y requisitos de elegibilidad a un registro accesible para personas sin hogar, con el tono de apoyo entre pares que el SFT busca imponer.
- Derivacion a servicios de salud conductual: integrado con la base de conocimiento local (por ejemplo, Be Well OC), el modelo orienta sobre servicios comunitarios disponibles y criterios de acceso.
- Soporte entre pares con enfoque de reduccion de danos: conversaciones de acompanamiento con poblaciones especificas (mujeres, jovenes) en las que el modelo mantiene un registro informado en trauma y evita juicios moralizantes.
- Asistencia en almacenamiento digital de documentacion: el modelo ayuda a explicar que documentos conviene conservar y como organizarlos, dentro del flujo de la plataforma StreetChat.
- Formacion y simulacion para personal de servicios sociales: permite generar escenarios de conversacion realistas para entrenar a trabajadores sociales en la atencion a personas sin hogar, aprovechando la longitud maxima de secuencia observada en entrenamiento (3.255 tokens).
- Base para experimentos de alineacion por SFT: el pipeline documentado (SFT Studio Pro, mascara solo en el turno del asistente) sirve como referencia reproducible para proyectos que quieran alinear comportamiento sin RLHF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia por tamano, un modelo denso de 8B en FP16/BF16 requiere aproximadamente 16 GB de VRAM solo para pesos; el repo publicado ocupa 32,1 GB en safetensors fragmentado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es apto para GPU de datacenter como A100 o H100 en precision completa y para GPU de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) en precision completa o cuantizado.
- Cabe en GPU de consumo: si, en funcion de la cuantizacion; no se publican ficheros GGUF ni cuantizaciones en el repo.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference`) y endpoints compatibles (etiqueta `endpoints_compatible`). No se documentan soportes de vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StreetChat-NB-8B | ~8B | no disponible (base 128K) | Full SFT, 5.016 ejemplos | Llama 3.1 Community | Hub de Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct | ~8B | 128K | RLHF + SFT | Llama 3.1 Community | Hub de Hugging Face, muy extendido |
| Fine-tunes comunitarios de Llama 3.1 8B | ~8B | 128K | LoRA o full SFT segun proyecto | Llama 3.1 Community | Hub de Hugging Face |

La comparativa con modelos de dominio (asistencia social, reduccion de danos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo esta entrenado exclusivamente con datos en ingles y con un contexto geografico muy acotado (condado de Orange, California), por lo que su comportamiento fuera de ese dominio no esta validado.
- Riesgo de alucinacion: es un modelo de 8B sin etapa de RLHF; en consultas factuales sobre elegibilidad, plazos o servicios puede inventar datos si la capa RAG no aporta contexto.
- Limitaciones de contexto e idioma: solo ingles declarado; la longitud de contexto efectiva de entrenamiento esta acotada por el maximo observado de 3.255 tokens, muy inferior a los 128K del modelo base.
- Restricciones de licencia: Meta Llama 3.1 Community License; el uso comercial requiere cumplir sus terminos (incluida la clausula de usuarios con mas de 700 millones de usuarios activos mensuales).
- Caveats para produccion: no se publican benchmarks, evaluaciones de seguridad ni ficheros cuantizados; el modelo tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026, por lo que no existe validacion externa. Debe desplegarse siempre con la capa RAG y con supervision humana para decisiones de derivacion o elegibilidad.
- La model card declara el modelo base como `meta-llama/Llama-3.1-8B` o `meta-llama/Llama-3.1-8B-Instruct` sin concretar cual se uso, lo que impide reproducir exactamente el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/RoseG/StreetChat-NB-8B
- Web del laboratorio: https://rosegloops.cfd
- Plataforma SFT Studio Pro: https://sftstudio.pro
- Aplicacion StreetChat: https://streetchat.help
- Portfolio en Devpost: https://devpost.com/thekloakedsignal
- Perfil de Hugging Face: https://huggingface.co/RoseG
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
