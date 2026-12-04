# yueqis/muse-glimmer-30b-tbs-sft-v3f

## Resumen

muse-glimmer-30b-tbs-sft-v3f es un checkpoint de ajuste fino supervisado (SFT) de ajuste completo sobre el modelo base meta-models/Muse-Glimmer-30B, publicado por el usuario yueqis en Hugging Face. El modelo conserva la arquitectura, el tokenizador y la plantilla de chat del modelo base, y se distribuye en formato safetensors en precisión bf16 con 29.776.626.688 parámetros totales (aproximadamente 29,8 mil millones).

El ajuste se realizó sobre el conjunto de datos denominado sft-set-v3-filtered (brazo F), compuesto por 1.144 ejemplos con supervisión completa, incluido el canal de razonamiento, durante una época y 286 actualizaciones con una tasa de aprendizaje constante de 1e-6. La particularidad del recipe es el filtrado por ponderación: los turnos del asistente que contienen llamadas terminales con timeout superior a 600, ediciones de ficheros .py mediante parches en cadena (lectura, str.replace y escritura, o sed -i) o dos o más heredocs en un mismo comando se ponderan a cero, manteniendo los tokens pero reduciendo la supervisión efectiva a 9,25 millones de tokens (un 30,4% menos que el brazo A).

El modelo es relevante como artefacto de investigación para estudiar el efecto del filtrado selectivo de datos de agente en el ajuste fino de modelos de 30B, y no como un modelo listo para producción: el autor no declara resultados de benchmarks y la licencia es "other", lo que obliga a revisar los términos del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la del modelo base Muse-Glimmer-30B; no se detalla en la model card) |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El checkpoint es un ajuste fino de parámetros completos (full-parameter SFT) del modelo meta-models/Muse-Glimmer-30B, sobre la revisión base a4e59da52a7bc87ae7251dd5545c0dd437c44b68. No se introduce ninguna modificación arquitectónica: los nombres de tensores, las formas y el dtype (bf16) son idénticos a los del modelo base, y la configuración, el tokenizador y la plantilla de chat se copian directamente del base. La conversión se realizó desde el formato Megatron torch-DCP con paralelismo de tensores TP4 a safetensors de Hugging Face mediante el mismo conversor empleado en la exportación v2.

El entrenamiento usó el conjunto sft-set-v3-filtered (brazo F), con 1.144 ejemplos, supervisión completa incluyendo el canal de razonamiento, una época, 286 actualizaciones, tasa de aprendizaje constante de 1e-6 y recorte de gradiente de 1.0. La innovación del recipe es la ponderación selectiva: se anulan los turnos del asistente que contienen llamadas terminales con timeout superior a 600 segundos, ediciones de ficheros .py mediante parches en cadena o sed -i, o dos o más heredocs en un mismo comando. Esto deja 9,25 millones de tokens supervisados, un 30,4% menos que el brazo A. El entrenamiento se ejecutó en AMD 8xMI350X (job 583732, run F-full). El repositorio incluye un export-manifest.json con el sha256 por fichero y el cambio relativo de pesos por tensor respecto al base.

## Capacidades

- Generación de texto y razonamiento: el ajuste supervisa explícitamente el canal de razonamiento del modelo base, por lo que conserva la capacidad de producir trazas de razonamiento antes de la respuesta.
- Uso de herramientas y agentes: el dataset de entrenamiento está orientado a turnos de asistente con llamadas terminales y edición de ficheros, lo que sugiere entrenamiento en flujos de agente con ejecución de comandos y parcheo de código.
- Edición de código: los ejemplos incluyen operaciones de lectura, sustitución de cadenas y escritura sobre ficheros .py, así como uso de sed -i y heredocs.
- Conversación multi-turno: la plantilla de chat se hereda del modelo base, pero no se documentan detalles de formato ni límites.
- Capacidades multilingües: no disponibles.
- Modo thinking: la model card menciona la supervisión del canal de razonamiento (etiquetas think), pero no se especifica el formato exacto ni su activación.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigación sobre filtrado de datos de agente: comparar este brazo F con el brazo A del mismo autor para medir el impacto de eliminar comandos con timeouts largos, parches en cadena y heredocs múltiples en el comportamiento final del modelo.
- Reproducción de recetas de SFT a escala 30B: el repositorio documenta número de ejemplos, actualizaciones, tasa de aprendizaje, hardware y recorte de gradiente, lo que permite replicar el experimento en clústeres AMD MI350X.
- Auditoría de cambios de pesos: el export-manifest.json con sha256 por fichero y cambio relativo por tensor facilita verificar la integridad de la conversión Megatron a safetensors y cuantificar qué capas se movieron más durante el ajuste.
- Generación de parches de código en pipelines internos: el entrenamiento incluye ediciones de ficheros .py, por lo que el modelo puede emplearse en tareas de modificación de código dentro de entornos controlados, siempre con revisión humana.
- Automatización de tareas de shell con heredocs: los ejemplos de entrenamiento cubren comandos con heredocs, útil para generar scripts de despliegue o migración en herramientas internas.
- Estudio de alineación del canal de razonamiento: al supervisar explícitamente las trazas de razonamiento, sirve para analizar cómo el filtrado de datos afecta a la coherencia entre razonamiento y respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se reclaman resultados de benchmark para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 60 GB solo para pesos (29,8B parámetros a 2 bytes), más overhead de activaciones y caché KV; el repositorio ocupa 59,6 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 30 GB para pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: aproximadamente 15-16 GB para pesos, más overhead; no se distribuyen cuantizaciones oficiales, habría que generarlas.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB, MI300X/MI350X; no cabe en una RTX 4090 de 24 GB en bf16.
- GPU de consumo: posible en RTX 4090 o RTX 3090 solo con cuantización de 4 bits y ventanas de contexto moderadas, asumiendo que el modelo base sea compatible con llama.cpp u Ollama (no confirmado).
- Opciones de despliegue: vLLM o TGI para bf16 en GPU de datacenter; llama.cpp u Ollama si se generan pesos GGUF; no se documentan integraciones oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| muse-glimmer-30b-tbs-sft-v3f | ~29,8B | No disponible | other | Hugging Face (16 descargas) | Checkpoint SFT de investigación, sin benchmarks |
| meta-models/Muse-Glimmer-30B (base) | ~29,8B (presumiblemente) | No disponible | No disponible | Hugging Face | Modelo base del que deriva este checkpoint |
| Alternativas de ~30B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con modelos de la misma categoría más allá del propio modelo base.

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar los términos del modelo base meta-models/Muse-Glimmer-30B antes de cualquier uso comercial; la model card no aclara restricciones.
- Sin benchmarks: el autor no reclama resultados de evaluación, por lo que no hay evidencia publicada de calidad o regresiones frente al base.
- Dataset pequeño y filtrado: solo 1.144 ejemplos y 9,25 millones de tokens supervisados, con ponderación a cero de ciertos turnos; el riesgo de sobreajuste a un estilo concreto de agente es alto.
- Riesgo de alucinación: no evaluado; al ser un SFT sobre un base de 30B, mantiene los riesgos habituales del modelo original.
- Idiomas y contexto: no documentados; no se puede garantizar cobertura multilingüe ni un tamaño de ventana concreto.
- Formato de razonamiento: la supervisión del canal de razonamiento (etiquetas think) puede requerir un formato de prompt específico que no se detalla.
- Uso en producción: no recomendado sin evaluación propia; el checkpoint está pensado como artefacto de investigación reproducible.
- Compatibilidad de cuantización: no se distribuyen pesos GGUF ni GPTQ/AWQ; cualquier cuantización corre por cuenta del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yueqis/muse-glimmer-30b-tbs-sft-v3f
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Revisión base referenciada en la model card: a4e59da52a7bc87ae7251dd5545c0dd437c44b68
- Fichero de manifiesto de exportación: export-manifest.json (incluido en el repositorio del modelo)
