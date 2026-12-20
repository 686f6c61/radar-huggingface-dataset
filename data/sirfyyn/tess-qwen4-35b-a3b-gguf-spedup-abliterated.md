# sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated

## Resumen

Tess v2 Abliterated es una cuantización GGUF del modelo Swift-Qwen4-35B-A3B (ukisai, Apache-2.0), un Qwen4-35B-A3B post-entrenado que se distribuye en tres variantes de tamaño (22,95 GiB, 19,06 GiB y 14,47 GiB) optimizadas para tarjetas gráficas de 32, 24 y 16 GB respectivamente. El autor, sirfyyn, aplica un LoRA sobre atención, atención lineal y experto compartido, entrena con trayectorias de agentes y herramientas puntuadas por un juez, fusiona los pesos con Tess v1 al 50 % y finalmente aplica un proceso de "abliteration" que elimina la dirección de rechazo en la capa 24 (fuerza 0,65, capas 6–39).

El modelo está diseñado específicamente para despliegue en una sola GPU de consumo con el motor FLE 2.0 ("Marble"), que incluye kernels Basalt para decodificación y pasos de borrador del cabezal MTP en GPUs Blackwell bajo Linux. El autor reporta 285,1 tok/s en una tarjeta de 32 GB, 324 tok/s en 24 GB y 122 tok/s en 16 GB en tareas de agente con FLE 2.0, lo que supone 1,5 veces la velocidad de llama.cpp con la cuantización de unsloth del mismo tamaño.

La relevancia de esta ficha radica en que combina tres tendencias actuales: cuantizaciones extremadamente agresivas con selección de tipos de tensor por divergencia KL, modelos MoE con decodificación especulativa mediante cabezal MTP, y modelos "abliterated" sin dirección de rechazo. Es importante señalar que se trata de una cuantización con pérdida de un modelo ya modificado, no del Qwen4 original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención lineal, cabezal MTP y proyector de visión |
| Parametros totales | 35.896.231.808 (aproximadamente 35,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | g23-hc16 (32 GB), iq4xs-r6-hc16 (24 GB), cuantización donante D (16 GB); tabla PLE en BF16; proyector de visión en BF16 |
| Idiomas soportados | no disponible (el autor menciona conversaciones en alemán en los datos de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con tabla PLE separada en BF16 y proyector de visión mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base es Swift-Qwen4-35B-A3B de ukisai, un Qwen4-35B-A3B post-entrenado que difiere del Qwen4 original únicamente en los pesos de atención y que "piensa" aproximadamente la mitad de tiempo: según el autor, en sus tareas de agente reduce los tokens de pensamiento un 50 % y el tiempo por respuesta un 29 % frente a Tess v1. La arquitectura es MoE con atención lineal, cabezal MTP (multi-token prediction) para decodificación especulativa y un proyector de visión (mmproj) que habilita la entrada image-text-to-text. La tabla PLE (n-gram) se mantiene en BF16 y se carga mediante mmap desde disco.

El entrenamiento adicional de Tess v2 consistió en un LoRA sobre atención, atención lineal y experto compartido, entrenado con trayectorias de agentes y herramientas que un juez puntuó con 4 o 5 sobre 5, conversaciones en alemán y respuestas de DeepSeek-V4.1-Flash (MIT). Los pesos del LoRA se fusionaron en el modelo. Posteriormente, el autor fusionó el modelo entrenado con Tess v1 al 50 % para recuperar el razonamiento sin bloque de pensamiento (el modelo entrenado solo razonaba dentro del bloque think y perdía capacidad con el pensamiento desactivado). Finalmente se aplicó abliteration con una dirección de rechazo medida sobre el propio modelo fusionado (capa 24, fuerza 0,65, capas 6–39), lo que redujo el rechazo de peticiones dañinas en inglés del 54 % al 3 %.

Las cuantizaciones se eligieron por tamaño mediante mediciones de divergencia KL, con redondeo aprendido para las variantes de 32 y 24 GB. La receta de 16 GB "quality" usa el archivo de 24 GB con los expertos enrutados en memoria del sistema y una caché en la tarjeta, logrando una divergencia KL de 0,0363 frente a 0,0961 de la receta por defecto de 16 GB, a costa de una lectura de prompt mucho más lenta (433 frente a 2.083 tok/s).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), aunque el modelo base está optimizado para pensar aproximadamente la mitad que el Qwen4 original.
- Capacidad de visión mediante el proyector mmproj en BF16 (pipeline image-text-to-text).
- Soporte de agentes y razonamiento multi-paso, entrenado explícitamente con trayectorias de agentes y herramientas puntuadas por un juez.
- Tool calling y function calling, implícito en el entrenamiento con trayectorias de herramientas.
- Decodificación especulativa mediante cabezal MTP con kernels Basalt en GPUs Blackwell bajo Linux.
- Capacidades multilingües: no disponible (se mencionan conversaciones en alemán en los datos de entrenamiento, pero no hay lista de idiomas soportados).
- Modelo "abliterated": no rechaza peticiones que el original rechazaba por motivos de seguridad.
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos, aunque la longitud de contexto no está documentada y habría que verificarla antes de producción.
- Generación de código en producción: al estar entrenado con trayectorias de agentes y herramientas, puede integrarse en pipelines de CI/CD para tareas de edición de código y ejecución de comandos, con la ventaja de que el modo de pensamiento reducido acelera la respuesta.
- Agentes autónomos en una sola GPU de consumo: con 285 tok/s en una tarjeta de 32 GB o 122 tok/s en 16 GB, es adecuado para bucles de agente de varios pasos en estaciones de trabajo locales sin infraestructura de servidor.
- Análisis de documentos con imágenes: el proyector de visión permite procesar capturas de pantalla, diagramas o documentos escaneados junto con texto, aunque la visión se ejecuta en CPU en las recetas de 24 y 16 GB.
- Asistente de programación local con privacidad: al caber en una RTX 4090 o RTX 3090 (24 GB) o incluso en 16 GB, permite despliegue totalmente local sin enviar datos a la nube.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated con métricas documentadas de reducción de rechazo (54 % a 3 %), sirve como caso de estudio para evaluar el efecto de eliminar la dirección de rechazo en modelos MoE.
- Generación de contenido sin restricciones editoriales: para aplicaciones donde el filtrado del modelo original resulta demasiado conservador, con la advertencia de que la responsabilidad recae en el operador.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son de velocidad de decodificación con FLE 2.0 en tareas de agente:

| Configuración | Velocidad de decodificación | Notas |
|---|---|---|
| Tarjeta de 32 GB | 285,1 tok/s | Todo en la tarjeta, kernels Basalt (Linux, Blackwell) |
| Tarjeta de 24 GB | 324 tok/s | Todo en la tarjeta, visión en CPU |
| Tarjeta de 16 GB | 122 tok/s | Todo en la tarjeta, visión en CPU |
| 16 GB receta quality | Lectura de prompt 433 tok/s (frente a 2.083 tok/s de la receta por defecto) | Expertos en RAM del sistema, requiere 48 GB o más |

El autor afirma que es 1,5 veces más rápido que llama.cpp con la cuantización de unsloth del mismo tamaño. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,95 GiB para la variante de 32 GB, 19,06 GiB para la de 24 GB y 14,47 GiB para la de 16 GB (más la tabla PLE de 38,1 GiB en BF16 que se lee por mmap desde NVMe y el proyector de visión de 0,8 GiB).
- GPU recomendadas: RTX 5090 o RTX PRO 4500 Blackwell para la variante de 32 GB; RTX 4090 o RTX 3090 para la de 24 GB; cualquier GPU de 16 GB para la variante por defecto.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs de 16 GB. Los kernels Basalt requieren NVIDIA Blackwell (sm_120) bajo Linux; en otras GPUs y en Windows FLE calcula sin ellos.
- Opciones de despliegue: FLE 2.0 (motor propio con FLE Link 2.0 para descarga y arranque automático), llama.cpp (con `--recipe` y `--recipe-models`), y presumiblemente cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: 285,1 tok/s en 32 GB, 324 tok/s en 24 GB, 122 tok/s en 16 GB en decodificación de tareas de agente; lectura de prompt de 2.083 tok/s en la receta de 16 GB por defecto y 433 tok/s en la receta quality.
- RAM del sistema: 32 GB para la receta de 32 GB, 24 GB para las de 24 y 16 GB, y 48 GB o más para la receta quality de 16 GB.
- Almacenamiento: NVMe rápido para la tabla n-gram (PLE) y para la receta quality.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess v2 Abliterated (este) | 35,9 mil millones (MoE) | no disponible | 285 tok/s en 32 GB, 122 tok/s en 16 GB | Apache-2.0 | GGUF en Hugging Face |
| Tess v2 SpedUp | 35,9 mil millones (MoE) | no disponible | no disponible | Apache-2.0 | GGUF en Hugging Face (mismo autor) |
| Tess v1 | 35,9 mil millones (MoE) | no disponible | Referencia: Tess v2 reduce tiempo por respuesta un 29 % | Apache-2.0 | GGUF en Hugging Face (mismo autor) |
| Swift-Qwen4-35B-A3B | 35,9 mil millones (MoE) | no disponible | Modelo base, sin cuantización FLE | Apache-2.0 | Hugging Face (ukisai) |
| Qwen4-35B-A3B | 35,9 mil millones (MoE) | no disponible | Modelo original | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantización con pérdida de un modelo ya modificado: no es Qwen4 ni Swift en BF16. La dirección de rechazo se eliminó de los pesos, el modelo se entrenó adicionalmente y luego se cuantizó.
- El modelo no rechaza peticiones que el original rechazaba por motivos de seguridad; el operador es responsable de su uso.
- La divergencia KL de la receta de 16 GB por defecto es 0,0961, más del doble que la de la receta quality (0,0363), lo que implica mayor degradación de calidad.
- La longitud de contexto no está documentada; no se puede asumir un valor concreto sin verificarlo.
- Los idiomas soportados no están listados; solo se menciona alemán en los datos de entrenamiento.
- Los kernels Basalt solo funcionan en NVIDIA Blackwell (sm_120) bajo Linux; en otras GPUs y en Windows el rendimiento será menor.
- La tabla PLE en BF16 (38,1 GiB) debe residir en NVMe rápido; un almacenamiento lento degradará la carga.
- La receta quality de 16 GB requiere 48 GB o más de RAM del sistema y tiene una lectura de prompt mucho más lenta (433 tok/s).
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinación.
- Sesgos conocidos: no disponibles; el proceso de abliteration puede introducir sesgos adicionales al eliminar la dirección de rechazo.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Tess v2 SpedUp: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp
- Tess v1: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- FLE 2.0 (releases): https://github.com/sirfyyn/FastLocalExperts/releases/tag/v2.0.0
- FLE Link: https://flelink.run
