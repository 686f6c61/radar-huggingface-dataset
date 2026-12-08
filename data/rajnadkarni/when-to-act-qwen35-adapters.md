# rajnadkarni/when-to-act-qwen35-adapters

## Resumen

when-to-act-qwen35-adapters es un conjunto de adaptadores LoRA/QLoRA publicados por el usuario rajnadkarni sobre el modelo base Qwen/Qwen3.5-4B. El nombre del repositorio sugiere que el adaptador está orientado a enseñar al modelo a decidir cuándo invocar una herramienta (tool use), es decir, a discriminar entre responder directamente con conocimiento propio y ejecutar una llamada a función externa. No se trata de un modelo completo, sino de pesos delta que deben combinarse con el modelo base para su uso.

El artefacto se distribuye en formato PEFT con pesos safetensors y un tamaño de repositorio de 0,2 GB, coherente con un adaptador de rango bajo sobre un modelo de 4 mil millones de parámetros. El acceso está restringido (gated) y no se especifica licencia, idiomas ni pipeline de inferencia en la información disponible.

Su relevancia es acotada pero concreta: los adaptadores de decisión de tool calling son un componente habitual en pipelines de agentes, donde el coste de una llamada innecesaria o de una respuesta sin fundamento es alto. Al estar construido sobre Qwen3.5-4B, el resultado es un modelo pequeño y desplegable en hardware de consumo, lo que facilita experimentación y prototipado de agentes ligeros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/QLoRA) sobre transformer Qwen3.5-4B |
| Parámetros totales | No disponible (adaptador; el modelo base tiene 4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantización | No disponible (el adaptador se publica en safetensors; QLoRA implica entrenamiento cuantizado, no necesariamente pesos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores de bajo rango (LoRA) y, según las etiquetas, también configuraciones QLoRA, aplicados sobre el transformer Qwen3.5-4B. No se dispone de información sobre el rango, el alpha, los módulos objetivo ni la composición del dataset de entrenamiento. La etiqueta tool-use y el nombre "when-to-act" apuntan a un ajuste supervisado orientado a la clasificación de intención de llamada a herramienta, probablemente con ejemplos de pares consulta-respuesta donde se marca si procede invocar una función.

No se han publicado detalles sobre número de tokens de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas específicas. El tamaño del repositorio (0,2 GB) es consistente con un adaptador de dimensiones modestas, no con un ajuste completo del modelo base.

## Capacidades

- Decisión de invocación de herramientas: el adaptador está diseñado para que el modelo base discrimine cuándo debe llamar a una función externa y cuándo responder con sus propios conocimientos.
- Tool calling / function calling: capacidad implícita en el objetivo del adaptador, aunque no se documenta el formato exacto de llamada ni el esquema de herramientas soportado.
- Generación de texto y razonamiento: heredadas del modelo base Qwen3.5-4B, no evaluadas de forma independiente en el adaptador.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Capacidades de agente multi-paso: no documentadas.
- Modo thinking, visión o audio: no documentados.

## Casos de uso

- Enrutamiento de consultas en asistentes: el adaptador puede usarse como clasificador de intención para decidir si una consulta del usuario requiere una llamada a API (por ejemplo, consultar el tiempo o el estado de un pedido) o si puede resolverse con respuesta directa, reduciendo llamadas innecesarias y latencia.
- Agentes de atención al cliente: integrado en un pipeline con herramientas de CRM, el adaptador ayuda a determinar cuándo escalar a una consulta de base de datos frente a una respuesta conversacional, con un modelo de 4B desplegable en infraestructura modesta.
- Automatización de flujos RPA: en procesos donde cada acción externa tiene coste o efectos secundarios, la decisión previa de "actuar o no actuar" evita ejecuciones erróneas de herramientas.
- Prototipado de agentes en local: al ser un adaptador sobre un modelo de 4B, permite experimentar con lógica de tool use en una GPU de consumo antes de escalar a modelos mayores.
- Evaluación de políticas de invocación: útil como baseline para comparar estrategias de decisión (siempre responder, siempre llamar, decidir con el adaptador) en investigación sobre agentes.
- Filtrado previo en pipelines de function calling: colocado antes de un modelo mayor, el adaptador puede descartar consultas que no necesitan herramientas y reservar el modelo grande para los casos que sí las requieren, optimizando coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa unos 0,2 GB; el modelo base Qwen3.5-4B requiere aproximadamente 8 GB en FP16, 4-5 GB en cuantización de 8 bits y 2,5-3 GB en 4 bits (estimaciones estándar para 4B, no verificadas para este modelo concreto).
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para FP16; GPUs de consumo con 8 GB o más para cuantización.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y superiores, con cuantización.
- Opciones de despliegue: PEFT con transformers, vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusionan los pesos y se convierten a GGUF, TGI con adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| when-to-act-qwen35-adapters | Adaptador sobre 4B | No disponible | Decisión de tool use | No disponible | Gated en HF |
| Qwen3.5-4B (base) | 4B | No disponible | Modelo generalista | No disponible | Público en HF |
| Adaptadores tool-use genéricos | Variable | Variable | Tool calling | Variable | Variable |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El acceso es restringido: es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- No hay información sobre sesgos, dataset de entrenamiento ni evaluación, por lo que el riesgo de comportamiento erróneo en la decisión de invocación no está cuantificado.
- Riesgo de alucinación de llamadas: un adaptador de "cuándo actuar" puede producir falsos positivos (invocar herramientas innecesarias) o falsos negativos (omitir llamadas necesarias); sin benchmarks no puede estimarse la tasa.
- El adaptador hereda las limitaciones del modelo base Qwen3.5-4B, incluidas las de contexto e idioma, que no se detallan en el repositorio.
- El repositorio tiene 0 descargas y 1 like, lo que sugiere ausencia de validación por parte de la comunidad.
- No se documenta el formato de llamada esperado ni el esquema de herramientas, lo que complica su integración directa sin ingeniería inversa.

## Enlaces

- Hugging Face: https://huggingface.co/rajnadkarni/when-to-act-qwen35-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
