# Phpcool/fdemind

## Resumen

FdeMind es un modelo de lenguaje causal de arquitectura Mixture-of-Experts (MoE) disperso, desarrollado por Shenzhen Mingzhiyun Technology Co., Ltd. y publicado en el Hub de Hugging Face bajo el identificador `Phpcool/fdemind`. Se presenta como el primer modelo grande específicamente orientado al rol de Forward Deployed Engineer (FDE), es decir, ingenieros desplegados en las instalaciones cliente para entrevistar stakeholders, mapear procesos, priorizar casos de uso, integrar sistemas, ejecutar pruebas de aceptación y convertir la experiencia de entrega en activos reutilizables. Con unos 661 millones de parámetros totales y aproximadamente 208-210 millones activos por token, el modelo está diseñado para funcionar en una única GPU de consumo o de centro de datos, lo que facilita el despliegue privado en entornos de cliente.

El modelo no utiliza recuperación aumentada (RAG), internet, bases de conocimiento externas ni acceso a sistemas del cliente: responde exclusivamente desde su propio conocimiento y, cuando se le pregunta por información específica del cliente que no puede conocer (versiones de sistemas, definiciones de campos, personal interno, términos contractuales, métricas en tiempo real), declara explícitamente el límite y propone una vía de verificación. Su orientación principal es el chino, con soporte adicional de inglés. La model card destaca seis tipos de pregunta entrenados (explicación de conceptos, métodos paso a paso, juicio situacional, generación de plantillas, identificación de riesgos y aclaración de límites) sobre los nueve dominios de metodología de entrega FDE.

La relevancia actual del modelo radica en su combinación de licencia permisiva (Apache 2.0), tamaño reducido y enfoque vertical muy definido: frente a LLM de propósito general que a menudo se quedan en respuestas conceptuales sin pasos accionables o template, FdeMind incorpora metodología de entrega directamente en los pesos y mantiene una identidad estable.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM causal, MoE disperso (decoder), basado en la arquitectura de MiniMind |
| Parametros totales | ~661 millones (661.031.936 según metadatos del Hub) |
| Parametros activos | ~208-210 millones (2 de 8 expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye FP16) |
| Idiomas soportados | Chino e inglés (zh, en); los metadatos de idiomas del Hub indican "no disponibles" |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers `model.safetensors`) |

Configuración arquitectónica detallada según la model card:

| Componente | Configuración |
|---|---|
| Hidden size | 1024 |
| Capas | 16 |
| Atención | 16 cabezas Q, 8 cabezas KV (GQA), `head_dim=64` |
| Expertos | 8 expertos, 2 activos por token, tamaño intermedio 1536 |
| Normalización / activación | RMSNorm / SiLU |
| Codificación posicional | RoPE, `rope_theta=1e6` |
| Vocabulario | 6400 |
| Embeddings | Pesos de entrada y salida atados (tied) |
| Precisión | FP16, ~1,3 GB |

## Arquitectura y entrenamiento

FdeMind adopta la arquitectura de Mixture-of-Experts disperso de MiniMind, escalando su capacidad para tareas de dominio FDE. El decoder causal emplea atención con Grouped-Query Attention (16 cabezas de consulta y 8 de clave-valor, `head_dim=64`), RMSNorm y SiLU, codificación posicional RoPE con `rope_theta=1e6`, un vocabulario de 6.400 tokens y pesos de embedding atados. La capa MoE cuenta con 8 expertos (tamaño intermedio 1.536) de los cuales se activan 2 por token, lo que reduce los parámetros activos a unos 208 millones frente a los ~661 millones totales, una relación de activación de aproximadamente 2/8.

La model card indica que el modelo fue entrenado y evaluado frente a tres problemas concretos del rol FDE (respuestas que no pasan de lo conceptual sin pasos accionables o plantillas, invención de detalles en hechos propios del cliente y identidad inestable) e incorpora metodología de entrega FDE en los pesos. Se entrenó sobre seis tipos de pregunta (explicación de conceptos, métodos paso a paso, juicio situacional, generación de plantillas, identificación de riesgos y aclaración de límites) y nueve dominios de entrega. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; el único indicador de evaluación mencionado es la métrica `fde-bench`, sin valores numéricos publicados.

## Capacidades

- Generación de texto en chino (principal) e inglés, orientada a conversación multi-turno.
- Metodología de entrega FDE incorporada en los pesos, cubriendo nueve dominios: entrevistas con clientes, mapeo de procesos actuales, priorización de casos de uso, reconciliación de definiciones de conocimiento y datos, integración de sistemas, evaluación y aceptación, despliegue gradual, revisión de operaciones y captura de activos de entrega.
- Generación estructurada por defecto de checklists, procedimientos y plantillas cuando se requieren, en lugar de respuestas meramente conceptuales.
- Conciencia de límites de información: ante datos específicos del cliente que no puede conocer, declara la frontera y ofrece una ruta de verificación; puede proponer marcos generales etiquetados como hipótesis.
- Comprensión del propio rol FDE: define responsabilidades y flujo de proyecto, y diferencia el rol de preventa, implantación y gestión de entrega sin recurrir a una auto-presentación.
- Identidad estable: se identifica como FdeMind de Shenzhen Mingzhiyun Technology Co., Ltd. y no suplanta a otros modelos o empresas aunque se le induzca.
- No utiliza RAG ni accede a internet, bases de conocimiento o sistemas del cliente; opera sin recuperación externa.
- Funcionamiento ligero: 2 de 8 expertos activos por token, pensado para despliegue en una sola GPU de consumo o centro de datos.
- Tool calling / function calling: no disponible (no se documenta soporte).
- Capacidades de agentes y razonamiento multi-paso: no disponibles como capacidad documentada más allá del flujo de metodología FDE.
- Visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- **Entrevistas con clientes**: FdeMind genera guiones de entrevista, identifica stakeholders, propone marcos de preguntas, estructura notas de reunión y produce checklists de confirmación de requisitos, lo que acelera la fase inicial de descubrimiento en instalaciones cliente.
- **Mapeo del estado actual (As-Is)**: descompone procesos actuales, elabora mapas de roles y sistemas, y señala puntos de rotura y cuellos de botella; su formato estructurado por defecto encaja con entregables de consultoría.
- **Planificación de soluciones**: produce listas de casos de uso con criterios de valor y viabilidad, alcance de MVP y marcos de roadmap, útil para priorizar trabajo con el cliente in situ.
- **Gobernanza de datos y conocimiento**: genera checklists de definición de métricas, revisiones de datos maestros y diccionarios, y analiza problemas de calidad y permisos, un paso crítico antes de integrar sistemas.
- **Integración de sistemas**: prepara inventarios de interfaces, consideraciones de autenticación y redes, pasos de pruebas de integración y planes de excepción y rollback, reduciendo el trabajo manual en proyectos de integración.
- **Evaluación y aceptación**: diseña criterios de aceptación, conjuntos de evaluación, niveles de severidad de incidencias y marcos de informes de aceptación, estandarizando el cierre de fases.
- **Despliegue gradual y operaciones**: propone estrategias de rollout, checklists de release, métricas de monitorización, esquemas de revisión y seguimiento de mejoras.
- **Captura de activos de entrega**: genera plantillas de solución, SOP de entrega, estructuras de biblioteca de casos y resúmenes de lecciones aprendidas, convirtiendo cada proyecto en material reutilizable.
- **Asistente de definición del rol FDE**: explica definición, responsabilidades y flujo de proyecto, y distingue el rol de preventa, implantación y gestión de entrega, útil para formación interna o onboarding.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la métrica `fde-bench` en los metadatos, pero no se incluyen valores numéricos, comparativas ni detalle del conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, el modelo ocupa aproximadamente 1,3 GB de pesos (repo de 2,6 GB); con overhead de activaciones y caché KV se puede esperar un uso de unos 2-3 GB en FP16, aunque no se publican cifras exactas.
- Al ser un modelo de ~661 M totales y ~208 M activos, cabe con holgura en GPU de consumo (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en aceleradores de centro de datos (A100, H100, L4, T4).
- Despliegue: apto para inferencia en una sola GPU, adecuado para despliegue privado y entornos en cliente. No se documentan opciones de servidor concretas; al usar formato safetensors y la librería Transformers, es compatible con ecosistemas estándar como vLLM o TGI, aunque sin confirmación oficial ni conversiones GGUF/Ollama publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| FdeMind | ~661 M / ~208 M (MoE, 8 expertos) | no disponible | zh, en | Apache 2.0 | Dominio FDE, sin RAG |
| MiniMind (arquitectura base) | ~0,66 B (según la model card, FdeMind escala MiniMind) | no disponible | no disponible | no disponible | LLM generalista pequeño |
| Modelos generalistas pequeños (p. ej. Qwen3 MoE de tamaño similar) | ~0,66 B | no disponible | varios | Apache 2.0 | Propósito general |

No se dispone de datos de rendimiento comparativos (`fde-bench` sin valores) ni de otras alternativas de dominio FDE documentadas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo está entrenado principalmente en chino y su orientación al rol FDE puede limitar su utilidad fuera de ese dominio.
- Riesgo de alucinación: el modelo se ha entrenado para detectar límites de información y declarar cuándo no puede conocer datos del cliente, pero no hay evidencia publicada de su tasa de alucinación ni de su fiabilidad cuantitativa; la model card recomienda revisar las salidas frente a la situación real del cliente.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; el soporte principal es chino, con inglés como secundario; los metadatos del Hub no listan idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no sustituye juicio profesional en materia contractual, de cumplimiento, médica o legal, según indica el autor.
- No soporta RAG, internet ni acceso a sistemas del cliente: no puede consultar datos internos, versiones de sistemas, personal ni métricas en tiempo real; cualquier dato de cliente debe aportarse y verificarse externamente.
- Fuera de alcance: preguntas generales de conocimiento o tareas tipo examen, en las que el modelo no está entrenado específicamente.
- No se documentan soporte de tool calling, agentes, visión ni modo de razonamiento; en producción de agentes o función calling podría requerir adaptaciones.
- Número de descargas muy bajo (127) y 0 likes en el momento de la consulta: la validación comunitaria es mínima.
- No hay datos de benchmarks ni de latencia/throughput, lo que dificulta estimar rendimiento real en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Phpcool/fdemind
- Model card en chino (ModelScope): https://www.modelscope.cn/models/phpcool/fdemind
