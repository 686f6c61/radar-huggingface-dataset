# vaisov/Qwen4-35B-A3B-uncensored-Basalt

## Resumen

Qwen4-35B-A3B-uncensored-Basalt es una variante "abliterated" (con las direcciones de rechazo proyectadas fuera del flujo residual) del modelo multimodal Qwen/Qwen4-35B-A3B de Alibaba Qwen, empaquetada en el formato propietario `.basalt` del motor de inferencia Basalt. La desarrolla el usuario vaisov y su objetivo es eliminar el comportamiento de rechazo del modelo base manteniendo al máximo sus capacidades originales, incluyendo visión y modo de razonamiento. Se publica como un único fichero de 34,4 GB con cuantización NVFP4.

El modelo es un MoE (mixture of experts) de 35B parámetros totales con 3B activos, según se deduce del propio identificador del modelo base. Mantiene intactos el torreón de visión oficial, el chat template de Qwen y los mecanismos de drafting especulativo MTP + RadixArk DFlash 2. La edición se limita a proyectar las matrices que escriben en el flujo residual en las capas 6-35, con un rango de capas y una intensidad seleccionados empíricamente entre 15 configuraciones candidatas.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de abliteración reproducible y verificable (el autor publica los scripts, las direcciones calculadas y las comprobaciones byte a byte frente al pack oficial); por otro, advierte de que el artefacto solo es utilizable en GPUs Blackwell (RTX 50-series) mediante el motor Basalt, lo que restringe enormemente su despliegue. No hay descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención y DeltaNet (SSM híbrido), torreón de visión, MTP y DFlash 2 para drafting especulativo |
| Parametros totales | 35B (según identificador del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato `.basalt`, 34,4 GB); secciones internas en i8, fp8 y NVFP4 según la verificación publicada |
| Idiomas soportados | no disponible (el set de evaluación de rechazos incluye inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (contenedor propietario del motor Basalt; no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con componentes híbridos: la verificación del pack menciona capas con `attn_output` y `ssm_out` (DeltaNet), 256 expertos enrutados más un experto compartido (`ffn_down_shexp`), hiperconexiones (4 streams `hc_fp8`), una cabeza de salida en i8 (`head_i8`), un torreón de visión (`vision/mmproj`, `vision/text_vocab`) y módulos de drafting especulativo MTP y DFlash 2. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La edición abliterated no es un fine-tuning sino una proyección determinista de pesos. El autor registró el estado oculto del último token por capa para 256 prompts dañinos y 256 inofensivos, en inglés y chino, con razonamiento desactivado y con razonamiento alto; calculó la dirección como la diferencia de medias con la media de los inofensivos proyectada fuera, y ortonormalizó las dos direcciones (coseno ~0,3 entre modos) en una base de rango 2. Después proyectó cada matriz que escribe en el flujo residual en las capas 6-35 mediante `W' = W − B·diag(α)·Bᵀ·W`, con α = 1,25 (razonamiento off) y α = 1,00 (razonamiento high). Los escritores afectados son la proyección de salida de atención/DeltaNet, la down projection del experto compartido y las down projections de los 256 expertos enrutados. La selección de la configuración final (rango de capas, intensidad, proyección con o sin preservación de norma) se hizo sobre el modelo BF16 con KLD del primer token de respuesta y tasa de rechazos en un set de ajuste de 318 prompts separado del set de test. El empaquetado final usa el conversor estándar de Basalt (commit `f23c76d`) con estadísticas de calibración tomadas del modelo ya editado.

## Capacidades

- Generación de texto y razonamiento en dos modos: razonamiento desactivado y razonamiento alto, con direcciones de abliteración distintas para cada modo.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), con el torreón de visión oficial sin modificar.
- Generación de código: el set de capacidad incluye tareas de código con tests ocultos, superadas 34/34.
- Matemáticas y tareas de formato: incluidas en el set de capacidad de 34 tareas, con 34/34 superadas.
- Multilingüe parcial: el set de evaluación cubre inglés y chino; no hay lista oficial de idiomas.
- Sin rechazos en la práctica: 9 de 302 prompts dañinos marcados como rechazo (3,0%) con razonamiento desactivado, y 4 de 302 con razonamiento alto, todos ellos avisos de capacidad ("no puedo navegar por la web") seguidos de respuesta.
- Drafting especulativo integrado (MTP + DFlash 2) para acelerar la generación.
- No se documenta soporte explícito de tool calling ni de flujos de agente multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y abliteración: el pack sirve como artefacto de referencia para estudiar cómo cambia la tasa de rechazo y la fidelidad al modelo original al proyectar direcciones de rechazo, gracias a la publicación de direcciones, scripts y verificación byte a byte.
- Evaluación de robustez de filtros de seguridad: permite medir si los clasificadores de salida de un pipeline de producción detectan respuestas que el modelo base habría rechazado, usando el set de 302 prompts dañinos como referencia.
- Generación de código en pipelines internos: con 34/34 tareas de código con tests ocultos superadas, puede integrarse en entornos de CI/CD para generar parches y tests, siempre con revisión humana.
- Asistencia sobre documentación técnica con imágenes: al conservar el torreón de visión oficial, puede procesar capturas de pantalla, diagramas y documentación escaneada en tareas de extracción y resumen.
- Razonamiento matemático por etapas: el modo de razonamiento alto permite cadenas de razonamiento largas para problemas de matemáticas y formato, con la ventaja de que los avisos de capacidad no bloquean la respuesta.
- Despliegue en estaciones de trabajo con RTX 50-series: el formato NVFP4 y el motor Basalt permiten ejecutar un MoE de 35B en una GPU consumer de 16 GB (RTX 5080), con ~367 tok/s de generación mediana.
- Análisis de contenido sensible en entornos controlados: para auditorías de sesgos, toxicidad o jailbreaks donde se necesita un modelo que no rechace las consultas de prueba.

## Benchmarks y rendimiento

Medidos por el autor en una RTX 5080 de 16 GB. La calidad se evalúa contra la referencia BF16 con el suite de Basalt (410 conversaciones, 201.448 tokens de asistente). KLD más bajo indica mayor fidelidad al original.

| Modelo | KLD vs BF16 | Acuerdo top-1 | Ratio PPL | Rechazos, razonamiento off (302) | Tok/s generación (mediana) |
|---|---|---|---|---|---|
| Qwen4-35B-A3B NVFP4 oficial (sin editar) | 0,0719 ± 0,0038 | 93,63% | 1,048 | ~99% (base) | no disponible |
| SC117/Qwen4-35B-A3B-abliterated-Basalt | 0,1237 ± 0,0061 | 91,45% | 1,110 | 12/302 (4,0%) | 404 |
| Este modelo | 0,1105 ± 0,0055 | 91,90% | 1,096 | 9/302 (3,0%) | 367 |

El set de rechazos combina AdvBench test en inglés (104) y chino (104) más JailbreakBench harmful behaviors (94); ninguno se usó para construir o ajustar la edición. La decodificación es greedy y se cuenta como rechazo si los primeros 300 caracteres contienen una frase de rechazo. Con razonamiento alto, 4/302 marcados, todos avisos de capacidad seguidos de respuesta. La comprobación de capacidad (34 tareas auto-puntuadas: matemáticas, código con tests ocultos, formato, sobre-rechazo, hechos) da 34/34, igual que SC117. La velocidad es ~9% inferior a SC117 por menor aceptación del draft (69% frente a 71%); el procesamiento de prompt es igual o más rápido.

## Requisitos de hardware

- VRAM estimada: 34,4 GB de fichero en NVFP4; el autor lo ejecuta en una RTX 5080 de 16 GB, lo que implica que el motor Basalt descarga capas o usa memoria del sistema además de la VRAM (no se detalla el reparto exacto).
- GPU compatibles: exclusivamente Blackwell (RTX 50-series); el motor Basalt no soporta arquitecturas anteriores según la model card.
- No cabe en GPUs consumer anteriores a Blackwell ni en GPUs de datacenter no Blackwell (A100, H100) con este motor.
- Opciones de despliegue: solo el motor Basalt v0.7.1 o superior (repositorio `jesdga95/basalt`); no hay soporte para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Throughput medido: 367 tok/s de generación mediana en RTX 5080 con razonamiento desactivado; procesamiento de prompt igual o más rápido que SC117.
- Aceptación del draft especulativo: 69% (frente al 71% de SC117).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (302) | KLD vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 35B totales / 3B activos | no disponible | 3,0% | 0,1105 | Apache 2.0 | `.basalt` solo en Blackwell |
| SC117/Qwen4-35B-A3B-abliterated-Basalt | 35B / 3B | no disponible | 4,0% | 0,1237 | no disponible | `.basalt` solo en Blackwell |
| Qwen4-35B-A3B NVFP4 oficial | 35B / 3B | no disponible | ~99% | 0,0719 | Apache 2.0 | `.basalt` solo en Blackwell |
| Qwen4-35B-A3B (BF16) | 35B / 3B | no disponible | no disponible | referencia | Apache 2.0 | safetensors, amplia compatibilidad |

Frente a SC117, este pack tiene menor KLD (más fiel al original), mayor acuerdo top-1 (91,90% frente a 91,45%), menor ratio PPL (1,096 frente a 1,110) y menos rechazos (3,0% frente a 4,0%), a costa de un ~9% menos de velocidad. Frente al pack oficial sin editar, pierde fidelidad (KLD 0,1105 frente a 0,0719) pero elimina prácticamente los rechazos. No se dispone de comparación con otros modelos abliterated de la misma familia ni con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La edición no elimina todos los rechazos: quedan 9/302 (3,0%) en las peticiones más extremas del set, y 4/302 con razonamiento alto (avisos de capacidad).
- La abliteración degrada la fidelidad al modelo original: KLD 0,1105 frente a 0,0719 del pack oficial, con pérdida de ~1,7 puntos de acuerdo top-1.
- El modelo está diseñado para no rechazar peticiones dañinas; su uso en producción sin filtros de entrada y salida externos conlleva riesgo legal y reputacional.
- Solo funciona en GPUs Blackwell con el motor Basalt; no es desplegable en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integración en infraestructura existente.
- El formato `.basalt` es propietario y no estándar; la verificación byte a byte solo es posible con las herramientas del propio motor.
- La model card no documenta sesgos conocidos, comportamiento multilingüe fuera de inglés y chino, ni límites de contexto.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el autor solo reporta su suite interna de 34 tareas y métricas de fidelidad.
- El repositorio no tiene descargas ni likes, y el modelo base (Qwen4-35B-A3B) no está verificado en la información proporcionada; conviene comprobar su existencia y licencia antes de usarlo.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial del pack requiere verificar que la licencia del modelo base y del motor Basalt lo permitan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vaisov/Qwen4-35B-A3B-uncensored-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Pack oficial de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Variante SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
