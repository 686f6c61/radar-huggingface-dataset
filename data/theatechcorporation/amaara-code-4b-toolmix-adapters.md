# theatechcorporation/amaara-code-4b-toolmix-adapters

## Resumen

Amaara Code 4B Toolmix Adapters es un repositorio de adaptadores (LoRA/adapters) en formato safetensors publicado por theatechcorporation, orientado a potenciar las capacidades de uso de herramientas (*tool calling*) de un modelo base de codigo de 4.000 millones de parametros. El nombre del repositorio y el aviso de licencia indican que el modelo subyacente es un derivado de Qwen (inferido como Qwen3-4B o similar de la familia Qwen de 4B), aunque el autor no lo declara de forma explicita en la model card.

El repositorio ocupa 0,5 GB, lo que es coherente con un conjunto de adaptadores de rango bajo sobre un modelo de 4B y no con pesos completos. El modelo resuelve un problema concreto: dotar a un modelo pequeno de codigo de la capacidad de emitir llamadas a funciones de forma fiable en mezclas de tareas (*toolmix*), algo habitual en pipelines de agentes y automatizacion.

Es relevante porque combina un tamano que cabe en GPU de consumo con un esquema de licencia permisivo para pequenas organizaciones (uso comercial gratuito por debajo de 10 millones de dolares de ingresos anuales) y porque se distribuye como adaptadores, lo que permite aplicarlos sobre el base sin redistribuir pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base inferida de la familia Qwen; no declarada explicitamente) |
| Parametros totales | 4B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | A-Tech Model License v1.0 (uso comercial gratuito para personas y organizaciones con ingresos anuales < 10 M USD; licencia enterprise obligatoria por encima). El modelo base upstream se distribuye bajo Apache 2.0 (Qwen) |
| Formato de pesos | safetensors (adaptadores; `LICENSE-APACHE` incluido en el repo) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura en la model card. Por el nombre del repositorio (`amaara-code-4b-toolmix-adapters`) y por el aviso de licencia, se trata de adaptadores de tipo LoRA/adapters entrenados sobre un modelo base de la familia Qwen de 4B parametros. La etiqueta `toolmix` sugiere que el entrenamiento combina datos de llamadas a herramientas (definiciones de funciones, JSON estructurado, decisiones de invocacion) con datos generales de codigo.

No hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal u otras). La model card unicamente documenta los terminos de licencia, no detalles de entrenamiento.

## Capacidades

- Generacion de codigo y asistencia de programacion (heredadas del base de 4B en dominio code).
- Llamada a herramientas (*tool calling* / *function calling*): el objetivo declarado del entrenamiento, segun el sufijo `toolmix`.
- Uso en flujos de agentes y razonamiento multi-paso cuando el base lo soporte; no confirmado de forma explicita.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento (*thinking*): no disponible.
- Vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo, aplicado sobre el base de 4B, puede generar respuestas y, con los adaptadores de toolmix, invocar APIs de consulta de pedidos o tickets; encaja en despliegues de bajo coste donde no es viable servir un modelo de 70B.
- Agentes de automatizacion de flujos internos: los adaptadores refuerzan la emision de JSON de llamada a funcion, util para orquestar acciones sobre CRMs, correo o sistemas de facturacion.
- Asistente de codigo en IDE o CLI: al ser un modelo de 4B derivado de Qwen, puede ejecutarse localmente en una GPU de consumo y dar autocompletado y generacion de funciones sin dependencia de la nube.
- Pipelines de CI/CD con acciones automatizadas: el modelo puede analizar logs o sugerir parches y emitir llamadas estructuradas a scripts de correccion dentro de un runner.
- Prototipado rapido de agentes sin coste de API: para equipos que quieren construir un agente propio y poseer los pesos (el posicionamiento del autor es explicitamente "own your models").
- Evaluacion e investigacion en adaptadores LoRA: al distribuirse como adaptadores, sirve como caso de estudio de aplicacion de LoRA sobre un base de 4B con foco en *tool calling*.
- Servicio de bajo coste en GPUs pequeñas: permite servir un asistente con llamadas a herramientas en una sola GPU consumer, con cuantizacion posterior si el usuario la genera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo completo (base 4B): aproximadamente 8-9 GB en bf16/fp16; en 4 bits (Q4) del orden de 3-4 GB. Los adaptadores anaden unos pocos cientos de MB en funcion del rango.
- GPU recomendadas: por sus 4B parametros, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) sobran para bf16; una RTX 4060 Ti 16 GB o RTX 4070 Ti superan holgadamente los requisitos en bf16.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o 12 GB usando cuantizacion de 4/8 bits; en 16 GB o mas sin cuantizar.
- Opciones de despliegue: llama.cpp, Ollama, vLLM o TGI una vez aplicados los adaptadores y exportados a un formato servible (safetensors + `PEFT`/`merge_and_unload`); el repo no publica formato GGUF directo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amaara Code 4B Toolmix Adapters | 4B | no disponible | no disponible | A-Tech License v1.0 + Apache 2.0 upstream | HF, 0 descargas al momento de la ficha |
| Qwen2.5-Coder-3B / 7B (referencia) | 3B/7B | hasta 32k (en la serie anterior) | benchmarks publicados por Alibaba | Apache 2.0 | ampliamente disponible |
| Llama 3.2 3B Instruct | 3B | 128k | benchmarks publicados por Meta | Llama Community License | muy disponible |
| Gemma 2 2B | 2B | 8k | benchmarks publicados por Google | Gemma Terms of Use | muy disponible |

Comparacion basada solo en relevancia de categoria; no hay datos de rendimiento publicados para este modelo que permitan una comparacion numerica.

## Limitaciones y advertencias

- No hay informacion sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de calidad; no puede inferirse su robustez frente a alucinaciones.
- Las capacidades exactas (idiomas, contexto, tool calling verificado) no estan documentadas en la model card; habria que probarlas antes de usarlo en produccion.
- El repositorio contiene adaptadores, no un modelo listo para servir: hay que combinar con el base Qwen correspondiente y, previsiblemente, fusionar (`merge_and_unload`) para desplegar en vLLM/TGI.
- El modelo base es inferido, no declarado; la compatibilidad con la version exacta de Qwen debe verificarse.
- La licencia A-Tech v1.0 exige licencia enterprise para organizaciones con ingresos anuales iguales o superiores a 10 M USD (agregando matriz, filiales y afiliados); la licencia Apache 2.0 del upstream permanece aplicable sobre el base.
- El repo no muestra descargas ni likes en la fecha de la ficha, lo que indica un modelo sin validacion comunitaria.
- Riesgo de cambios: el repositorio se actualizo el 2026-12-23 tras su creacion el 2026-11-19, pero no hay changelog publicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/theatechcorporation/amaara-code-4b-toolmix-adapters
- Licencia (A-Tech Model License v1.0): https://huggingface.co/theatechcorporation/amaara-code-4b-toolmix-adapters/blob/main/LICENSE
- Licenciamiento enterprise: https://theatechcorporation.com/enterprise
- Comunidad del autor (AI Owner's Club): https://www.skool.com/open-source-ai-builders-club/about
