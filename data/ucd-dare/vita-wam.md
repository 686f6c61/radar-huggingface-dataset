# ucd-dare/VITA-WAM

## Resumen

VITA-WAM es un modelo de política robótica (vision-language-action, VLA) desarrollado por el grupo ucd-dare, diseñado para predecir secuencias de acciones de robot a partir de dos vistas RGB, una instrucción en lenguaje natural y datos de propiocepción. El modelo genera chunks de 32 acciones consecutivas, lo que reduce la frecuencia de replanificación y facilita el control a nivel de trayectoria en tareas de manipulación. Se publica bajo licencia Apache 2.0 y está entrenado y evaluado sobre los benchmarks LIBERO y LIBERO-Plus.

El repositorio contiene los checkpoints del paso 20.000 para dos perfiles de política denotados `k1` y `k2` (siendo `k2` una variante de dos pasos), cada uno con sus pesos y estadísticas de normalización asociadas. El modelo se apoya en los activos fundacionales de Wan, lo que sugiere una arquitectura construida sobre un backbone de difusión o de generación de vídeo adaptado al dominio de la robótica, aunque la model card no detalla la arquitectura interna.

La relevancia actual radica en la creciente demanda de políticas robóticas generalistas que combinen percepción visual, instrucciones en lenguaje y control motor en un único modelo. VITA-WAM se posiciona como un artefacto reproducible para investigación en manipulación, con pesos abiertos y un pipeline de evaluación documentado sobre simuladores estándar. El tamaño del repositorio (24,2 GB) es coherente con un modelo de varios miles de millones de parámetros o con múltiples checkpoints empaquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política vision-language-action sobre activos fundacionales Wan) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: dos vistas RGB, instrucción de lenguaje, propiocepción) |
| Tipos de cuantizacion | no disponible (checkpoints en formato `.pt` de PyTorch) |
| Idiomas soportados | no disponible (instrucciones de lenguaje natural, idioma no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) |
| Salida | chunk de 32 acciones de robot |
| Perfiles publicados | `k1` (política por defecto) y `k2` (política de dos pasos) |
| Checkpoint | paso 20.000 |
| Benchmarks de entrenamiento/evaluación | LIBERO y LIBERO-Plus |
| Framework | PyTorch |

## Arquitectura y entrenamiento

La model card no describe explícitamente la arquitectura interna del modelo. Los indicios disponibles apuntan a una política vision-language-action que consume dos vistas RGB, una instrucción textual y propiocepción, y emite un chunk de 32 acciones. La referencia a los "activos fundacionales Wan" en el pipeline de evaluación sugiere que VITA-WAM reutiliza un backbone preentrenado de la familia Wan (modelos de generación de vídeo), adaptado mediante ajuste fino al control robótico. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El modelo se publica en dos perfiles: `k1`, presentado como política por defecto, y `k2`, una política de dos pasos que el autor indica seleccionar "a lo largo de todo el flujo" cuando se opta por esa variante. Cada perfil incluye sus propios pesos y estadísticas de normalización, lo que implica que la normalización de observaciones y acciones es específica de cada política. El checkpoint publicado corresponde al paso 20.000 de entrenamiento, tanto para LIBERO como para LIBERO-Plus. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de acciones robóticas en chunks de 32 pasos a partir de observaciones visuales y propioceptivas.
- Fusión multimodal: dos vistas RGB simultáneas más instrucción en lenguaje natural.
- Condicionamiento por lenguaje para especificar tareas de manipulación.
- Control de trayectoria a nivel de chunk, que reduce la frecuencia de replanificación.
- Evaluación integrada en simuladores LIBERO y LIBERO-Plus mediante el evaluador `libero-plus`.
- Dos variantes de política (`k1` de un paso y `k2` de dos pasos) para distintos compromisos latencia/calidad.
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso generales: no disponible (el modelo es una política de control, no un agente conversacional).
- Capacidades multilingües: no disponible.
- Modo thinking, visión general, audio: no disponible.

## Casos de uso

- Manipulación robótica en simulación con LIBERO: el modelo se evalúa directamente sobre las tareas de LIBERO mediante `scripts/evaluate.py`, lo que permite reproducir resultados y comparar variantes `k1`/`k2` en entornos estandarizados.
- Investigación en políticas VLA: sirve como línea base reproducible con pesos abiertos para estudiar el efecto del tamaño del chunk (32 acciones) en la estabilidad del control.
- Evaluación en LIBERO-Plus: el perfil `k1` y `k2` soportan el evaluador `libero-plus` en el simulador correspondiente, útil para medir generalización ante variaciones del benchmark original.
- Prototipado de tareas de pick-and-place: con dos vistas RGB e instrucciones de lenguaje, se puede condicionar el modelo para tareas de recogida y colocación en entornos simulados antes de transferir a hardware.
- Estudio de compromiso latencia/calidad: la comparación entre `k1` (un paso) y `k2` (dos pasos) permite analizar el coste computacional frente a la precisión de las trayectorias generadas.
- Ajuste fino sobre dominios propios: al estar bajo Apache 2.0 y en formato PyTorch, los pesos pueden reentrenarse sobre datasets de manipulación específicos, siempre que se repliquen las estadísticas de normalización.
- Despliegue en pipelines de evaluación automatizada: la integración con `huggingface-cli` y el script de evaluación facilita la incorporación del modelo en baterías de pruebas de CI para políticas robóticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluación sobre LIBERO y LIBERO-Plus, pero no incluye tablas de tasas de éxito ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (24,2 GB) incluye varios checkpoints y estadísticas de normalización, por lo que la huella de un único perfil es inferior a esa cifra, pero no se especifica.
- GPU recomendadas: no disponible en la documentación.
- Compatibilidad con GPU de consumo: no confirmada. Dado el uso de activos fundacionales Wan y pesos en `.pt`, es probable que requiera GPUs con memoria sustancial, pero no hay datos oficiales.
- Opciones de despliegue: el flujo documentado usa PyTorch y el script `scripts/evaluate.py` del checkout de inferencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a políticas de control).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VITA-WAM | no disponible | 2 vistas RGB + lenguaje + propiocepción | chunk de 32 acciones | Apache 2.0 | Pesos abiertos en HF |
| OpenVLA | ~7B | 1 vista RGB + instrucción | acción única | Apache 2.0 (variantes) | Pesos abiertos |
| π0 (pi-zero) | no disponible públicamente en detalle | imágenes + lenguaje | chunk de acciones | no disponible | parcial |
| RT-2 | no disponible | imágenes + lenguaje | acción tokenizada | propietaria | no pública |

La comparación con OpenVLA, π0 y RT-2 es orientativa por categoría (políticas VLA para manipulación); no se dispone de datos de rendimiento de VITA-WAM que permitan una comparación numérica directa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al entrenarse sobre LIBERO, puede heredar sesgos de ese benchmark (escenas, objetos y distribuciones simuladas).
- Riesgo de alucinación de acciones: como política generativa, puede producir trayectorias plausibles pero incorrectas fuera de la distribución de entrenamiento.
- Solo se publica el checkpoint del paso 20.000; no hay información sobre estabilidad del entrenamiento ni curvas de convergencia.
- El idioma de las instrucciones de lenguaje no se especifica, lo que limita el uso multilingüe sin validación previa.
- La evaluación está ligada a los simuladores LIBERO y LIBERO-Plus; el rendimiento en hardware real no está documentado.
- Requiere completar la configuración de activos fundacionales Wan y del simulador en el checkout de inferencia antes de evaluar, lo que añade dependencias no triviales.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de los activos fundacionales Wan debería verificarse por separado para producción.
- No se detallan requisitos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ucd-dare/VITA-WAM
- Paper: https://arxiv.org/abs/2611.31195
- Sitio del proyecto: https://ucd-dare.github.io/VITA-WAM/
