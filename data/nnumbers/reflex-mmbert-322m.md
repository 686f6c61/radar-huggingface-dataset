# nnumbers/Reflex-mmBERT-322M

## Resumen

Reflex-mmBERT-322M es un punto de control de investigación publicado por el usuario nnumbers en Hugging Face, desarrollado como modelo de decisión orientado a agentes y uso de herramientas (*tool use*). Está construido como un ajuste fino del modelo base jhu-clsp/mmBERT-base, un encoder multilingüe de la familia XLM-R/ModernBERT, y se distribuye con la librería `laya` y pesos en formato safetensors.

Con 321.908.998 parámetros totales y un tamaño de repositorio de 0,7 GB, el modelo se plantea como una pieza ligera para clasificación de texto y toma de decisiones dentro de flujos agénticos, no como un modelo generativo de propósito general. Su relevancia actual reside en la tendencia a separar la "capa de decisión" (¿qué herramienta invocar?, ¿es necesario actuar?) de los modelos generativos grandes, lo que reduce coste y latencia en pipelines de agentes.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es la `nnumbers-open-model-license`, una licencia personalizada de tipo "other" que debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (familia mmBERT, derivada de ModernBERT/XLM-R) ajustado como modelo de decisión |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, es, pt |
| Licencia | nnumbers-open-model-license (tipo "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder multilingüe de la familia ModernBERT desarrollado por el grupo JHU-CLSP, caracterizado por atención eficiente con ventanas locales y globales, RoPE y una longitud de contexto ampliada respecto a BERT clásico. Sobre esa base, Reflex-mmBERT-322M se presenta como un *research checkpoint* ajustado para la tarea de clasificación de texto (`pipeline: text-classification`) con la etiqueta de "decision-model", es decir, un modelo entrenado para emitir decisiones discretas (por ejemplo, seleccionar una herramienta o determinar si una acción es necesaria) dentro de un sistema de agentes.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO o supervisión específica. El repositorio referencia el paper arXiv:2509.06888, que presumiblemente documenta el enfoque "Reflex", pero los detalles concretos de ese procedimiento no están disponibles en la información proporcionada. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal más allá de las propias del backbone mmBERT.

## Capacidades

- Clasificación de texto multilingüe en inglés, español y portugués.
- Toma de decisiones discretas orientada a agentes (selección de herramienta, enrutamiento de acciones).
- Soporte declarado de *tool calling* / *function calling* a nivel de decisión (según las etiquetas del repositorio).
- Integración en flujos agénticos de múltiples pasos como módulo de decisión ligero.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno por sí mismo.
- Capacidades de visión, audio o modo de razonamiento explícito ("thinking"): no disponibles.

## Casos de uso

- **Enrutamiento de herramientas en agentes**: el modelo clasifica la intención del usuario y decide qué herramienta invocar antes de pasar el control a un LLM generativo, reduciendo el número de llamadas costosas.
- **Filtro previo de acciones en pipelines agénticos**: determinar si una petición requiere actuación externa (API, base de datos) o puede resolverse sin herramientas, ahorrando latencia y tokens.
- **Clasificación de solicitudes de soporte en español, inglés y portugués**: aprovechando su cobertura trilingüe para etiquetar tickets por categoría o urgencia en entornos de atención al cliente.
- **Detección de intención en asistentes conversacionales**: como primera etapa de un pipeline de NLU que decide entre respuesta directa, recuperación documental o escalado a humano.
- **Módulo de decisión en sistemas multiagente**: asignar una tarea entrante al agente especializado correspondiente dentro de una arquitectura orquestada.
- **Evaluación de investigación sobre modelos de decisión**: punto de control reproducible para estudiar el enfoque Reflex descrito en arXiv:2509.06888 y comparar estrategias de *tool use*.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 321,9 M de parámetros, en FP16 el peso ocupa aproximadamente 0,65 GB; en FP32, unos 1,3 GB. Sumando activaciones y overhead, la inferencia cabe holgadamente en menos de 2 GB de VRAM.
- **GPU recomendadas**: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090). Para despliegue en servidor, A100, H100 o L4 no son necesarias pero funcionan sin problema.
- **Cabe en GPU consumer**: sí, en prácticamente cualquier GPU con más de 2 GB de VRAM; incluso puede ejecutarse en CPU con latencias aceptables para clasificación por lotes.
- **Opciones de despliegue**: la librería declarada es `laya`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no ser un modelo generativo estos motores no son el objetivo natural. El despliegue habitual sería vía `transformers` o el runtime propio de `laya`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reflex-mmBERT-322M | 321,9 M | no disponible | Clasificacion / decision para agentes | nnumbers-open-model-license | Gated en Hugging Face |
| jhu-clsp/mmBERT-base | ~307 M (base) | ampliado (familia ModernBERT) | Encoder multilingüe general | MIT (según el repositorio base) | Abierto |
| XLM-RoBERTa base | ~278 M | 512 tokens | Encoder multilingüe general | MIT | Abierto |
| mDeBERTa-v3-base | ~278 M | 512 tokens | Encoder multilingüe general | MIT | Abierto |

El punto diferencial de Reflex-mmBERT-322M frente a los encoders multilingües genéricos es su especialización declarada en decisión y *tool use*, aunque no hay datos públicos de rendimiento que permitan cuantificar la mejora. Frente al modelo base mmBERT, añade el ajuste específico para la tarea de decisión a cambio de una licencia más restrictiva y acceso condicionado.

## Limitaciones y advertencias

- **Acceso restringido**: el repositorio es *gated*; es imprescindible aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede bloquear automatizaciones de CI/CD.
- **Licencia personalizada**: `nnumbers-open-model-license` (tipo "other"); no se han detallado en la información disponible las restricciones concretas para uso comercial, por lo que debe revisarse el texto completo de la licencia antes de desplegar en producción.
- **Modelo de investigación**: etiquetado como *research-checkpoint*, sin métricas publicadas ni validación externa conocida; no debe asumirse robustez en producción sin evaluación propia.
- **No generativo**: no produce texto libre; su uso requiere combinarlo con un modelo generativo o con lógica de negocio que interprete sus etiquetas.
- **Cobertura lingüística limitada**: solo inglés, español y portugués; no hay soporte declarado para otras lenguas.
- **Contexto no documentado**: se desconoce la longitud máxima de entrada efectiva, lo que impide planificar entradas largas con seguridad.
- **Riesgo de sesgo y alucinación**: al ser un clasificador, el riesgo se traslada a falsos positivos/negativos en la selección de herramientas; no se han publicado análisis de sesgo.
- **Sin adopción comunitaria**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni issues resueltos.

## Enlaces

- Hugging Face: https://huggingface.co/nnumbers/Reflex-mmBERT-322M
- Paper referenciado (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
