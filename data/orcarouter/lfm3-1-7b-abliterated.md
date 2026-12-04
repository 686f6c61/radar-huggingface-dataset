# orcarouter/LFM3-1.7B-abliterated

## Resumen

LFM3-1.7B-abliterated es una variante "abliterated" (sin censura) del modelo LiquidAI/LFM3-1.7B, publicada por el usuario orcarouter en Hugging Face. El modelo base LFM3 pertenece a la familia de modelos Liquid Foundation Models de Liquid AI, disenados especificamente para despliegue en el borde (edge) con un equilibrio entre tamano reducido y capacidades conversacionales. La variante abliterated aplica una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones para eliminar los comportamientos de negativa aprendidos durante el alineamiento, dando como resultado un modelo que responde a practicamente cualquier peticion sin filtros de seguridad.

Con 1.728.801.536 parametros (aproximadamente 1,7 mil millones) y un peso de repositorio de 3,5 GB en safetensors, el modelo esta pensado para inferencia en hardware modesto, incluyendo GPUs de consumo. Soporta 17 idiomas, entre ellos el castellano, y se distribuye bajo la licencia LFM1.0 con acceso restringido (gated) en Hugging Face, lo que obliga a aceptar condiciones antes de descargar los pesos.

La relevancia de esta ficha radica en que combina dos tendencias: por un lado, la familia LFM de Liquid AI orientada a eficiencia en el borde; por otro, la practica de la comunidad de publicar variantes abliterated para investigacion de red teaming y pruebas de robustez. Es importante subrayar que el acceso es restringido y que la licencia original impone condiciones de uso que deben revisarse antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI; detalles exactos de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 1.728.801.536 (~1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ en la informacion) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (17 idiomas) |
| Licencia | lfm1.0 (acceso restringido/gated) |
| Formato de pesos | safetensors |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tipo de ajuste | finetune sobre el base (abliterated) |
| Tamano del repositorio | 3,5 GB |
| Libreria | transformers (requiere custom_code) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un finetune del LiquidAI/LFM3-1.7B, un modelo de la familia Liquid Foundation Models de Liquid AI. La informacion proporcionada no detalla la arquitectura interna exacta del modelo base (si es un transformer puro, hibrido o con componentes de espacio de estados), por lo que este dato debe considerarse no disponible. El tag "liquid" y la orientacion "edge" sugieren un diseno optimizado para eficiencia en dispositivos con recursos limitados, pero no se confirman detalles de atencion lineal ni mecanismos especificos.

La intervencion "abliterated" consiste en identificar y restar las direcciones de activacion asociadas al comportamiento de rechazo, de modo que el modelo deja de producir negativas ante ciertas peticiones. No se dispone de informacion sobre el dataset utilizado para el finetune, el numero de tokens empleados, ni si hubo etapas de RLHF o DPO adicionales. El repositorio incluye codigo personalizado (custom_code), lo que implica que la carga del modelo requiere confiar en el codigo del autor y ejecutarlo con `trust_remote_code=True`.

## Capacidades

- Generacion de texto conversacional multi-turno en 17 idiomas, incluido el castellano.
- Razonamiento basico y respuesta a instrucciones sin los filtros de rechazo del modelo base (comportamiento abliterated).
- Generacion de codigo y texto tecnico, limitada por el tamano de 1,7 B de parametros.
- Soporte multilingue amplio: arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso, polaco, ingles.
- Capacidad de ejecucion en el borde gracias a su tamano reducido.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- No se documenta un modo de razonamiento explicito (thinking mode) ni etiquetas think.

## Casos de uso

- Investigacion de seguridad y red teaming: el modelo sirve para estudiar como responde un LLM sin alineamiento de seguridad ante prompts adversarios, comparando su comportamiento con el del modelo base para medir la eficacia de las tecnicas de ablacion.
- Evaluacion de robustez de filtros: permite generar respuestas que un modelo censurado rechazaria, lo que ayuda a construir conjuntos de datos de prueba para clasificadores de contenido y sistemas de moderacion.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, siempre que el uso cumpla con la legislacion aplicable.
- Procesamiento de texto multilingue en el borde: al ser un modelo de 1,7 B, puede desplegarse en dispositivos con recursos limitados para tareas de resumen, reescritura o clasificacion en varios idiomas, incluido el castellano.
- Prototipado rapido de asistentes conversacionales: util para iterar sobre prompts y flujos conversacionales antes de migrar a un modelo mayor, gracias a su bajo coste de inferencia.
- Analisis de sesgos y comportamiento: permite estudiar que contenidos emergen cuando se eliminan las capas de rechazo, aportando datos para investigacion sobre alineamiento y valores.
- Generacion de datos sinteticos para entrenamiento: puede emplearse para producir corpus de texto diverso en tareas donde se necesita ausencia de filtros, con las cautelas eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB.
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos, factible en GPUs de 4 GB.
- En cuantizacion de 4 bits: alrededor de 1 GB de pesos, apto para GPUs de consumo con 4 GB o menos.
- GPUs recomendadas: cualquier GPU moderna con al menos 8 GB (RTX 3060, RTX 4060, RTX 4070) para fp16; A100/H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6-8 GB o mas, y en cuantizacion 4 bits en tarjetas de 4 GB.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True` por el custom_code); no se confirman variantes GGUF para llama.cpp u Ollama en la informacion disponible; vLLM y TGI no estan verificados para esta arquitectura concreta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| orcarouter/LFM3-1.7B-abliterated | ~1,7 B | no disponible | lfm1.0 | Restringido (gated) | Variante abliterated del LFM3 base |
| LiquidAI/LFM3-1.7B | ~1,7 B | no disponible | lfm1.0 | no disponible en la info | Modelo base alineado |
| Qwen2.5-1.5B | ~1,5 B | 32K (segun modelo) | Apache 2.0 | Abierto | Alternativa de tamano similar, sin ablacion |
| Llama-3.2-1B | ~1,2 B | 128K (segun modelo) | Llama 3.2 Community | Abierto con condiciones | Alternativa de tamano similar |

La comparativa con Qwen2.5-1.5B y Llama-3.2-1B se ofrece como referencia de categoria (modelos de ~1-2 B), pero no se dispone de datos de rendimiento del LFM3-abliterated para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de las direcciones de rechazo implica que puede generar contenido danino, ilegal o sensible; su uso debe limitarse a investigacion y con supervision.
- Riesgo elevado de alucinacion: con solo 1,7 B de parametros, la fiabilidad factica es limitada y no debe usarse como fuente de verdad.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia LFM1.0: impone condiciones especificas; debe revisarse antes de cualquier uso comercial, y la variante abliterated puede no estar cubierta por los terminos del modelo base.
- Requiere `trust_remote_code=True`: el codigo personalizado del repositorio se ejecuta en local, lo que supone un riesgo de seguridad si no se audita.
- Contexto e idiomas: aunque soporta 17 idiomas, el rendimiento en castellano y en idiomas de bajos recursos puede ser inferior al del ingles.
- Sin datos de benchmarks: no se puede verificar su calidad frente a alternativas.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Uso responsable: el contenido generado puede violar legislacion local; el usuario es responsable de su aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/LFM3-1.7B-abliterated
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- OrcaRouter (sitio principal): https://www.orcarouter.ai/
- OrcaRouter (documentacion): https://docs.orcarouter.ai/introduction
- OrcaRouter (obtencion de API key): https://docs.orcarouter.ai/getting-started/get-api-key
- Perfil de orcarouter en Ollama: https://ollama.com/orcarouter/Qwen3.8-27B-Uncensored
