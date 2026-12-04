# neulab/muse-glimmer-30b-tbs-diag-e1b-fix1

## Resumen

Muse Glimmer 30B TBS Diag E1b Fix1 es un checkpoint de ajuste fino supervisado (SFT) de tipo diagnóstico creado por el laboratorio neulab a partir del modelo base `meta-models/Muse-Glimmer-30B`. No se trata de un modelo destinado a producción ni a evaluación pública: su propósito declarado es interno, concretamente comprobar si un modelo es capaz de reejecutar soluciones que ya ha visto durante el entrenamiento y si la supervisión del inicio de turno sin razonamiento elimina su capacidad de razonar. El autor advierte explícitamente de que el checkpoint está contaminado por el benchmark TBS v0.1.0 (TBS70), ya que se entrenó con los enunciados y las soluciones completas de esas tareas, incluida la cadena canaria del benchmark.

El modelo conserva la arquitectura y el tamaño del base: 29.776.626.688 parámetros en precisión bf16, con pesos en safetensors y un repositorio de 59,6 GB. La ficha resulta relevante para desarrolladores e investigadores como ejemplo de práctica de evaluación responsable, porque documenta con detalle el proceso de conversión, las decisiones de enmascarado de tokens y las limitaciones de la conversión de acciones del profesor a llamadas de herramienta OpenHands.

El checkpoint se entrenó con 87 trayectorias convertidas, 3 épocas (66 actualizaciones) y 7.191.822 tokens supervisados, con un learning rate constante de 1e-6 y ajuste fino de todos los parámetros sobre 8 GPU AMD MI350X. No se publican resultados de benchmarks y el autor prohíbe expresamente reportar sus métricas en TBS o TBS70 como rendimiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del base Muse-Glimmer-30B; detalles no disponibles) |
| Parametros totales | 29.776.626.688 (29,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | other (licencia personalizada; condiciones no detalladas) |
| Formato de pesos | safetensors (bf16, conversión desde Megatron torch-DCP con TP4) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-models/Muse-Glimmer-30B` (revisión base `a4e59da52a7bc87ae7251dd5545c0dd437c44b68`) y mantiene intactos los nombres de tensores, las formas, el dtype bf16, la configuración, el tokenizer y la plantilla de chat del modelo original. La conversión se realizó con el mismo conversor empleado en la exportación v2, desde el formato Megatron torch-DCP con paralelismo de tensor 4 hacia safetensors de Hugging Face. El repositorio incluye un `export-manifest.json` con el sha256 de cada fichero y el cambio relativo de pesos por tensor respecto al base.

El entrenamiento consistió en un SFT de todos los parámetros sobre 87 trayectorias del profesor, con learning rate constante de 1e-6, batch de 4, semilla 42 y recorte de gradiente de 1.0, durante 3 épocas (66 actualizaciones, 7.191.822 tokens supervisados) en 8 GPU AMD MI350X. La innovación metodológica del brazo E1bf (fix1) es doble: por un lado, se asigna peso cero al token de elección de destinatario al inicio de cada turno del asistente (11.079 tokens enmascarados); por otro, se corrige la conversión de las trayectorias para que las 1.868 órdenes de terminal multi-sentencia, que el terminal de OpenHands 1.54 rechaza, se unan en una sola sentencia (lanzamientos en segundo plano con `&` y espacio; el resto con un grupo `{ ... }`), manteniendo las observaciones sin cambios. La conversión de acciones en modo código del profesor a llamadas de herramienta OpenHands es con pérdida: los comandos en segundo plano se transforman en ficheros de log más `tail`, y las vistas de imagen y llamadas web se descartan.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Muse-Glimmer-30B, si bien el ajuste diagnóstico puede alterar el comportamiento del modo de razonamiento.
- Ejecución de soluciones de tareas TBS70 vistas en entrenamiento, que es precisamente la capacidad que el checkpoint pretende medir.
- Seguimiento de instrucciones en formato de trayectorias de agente con llamadas a herramientas OpenHands (ejecución de comandos de terminal, lectura de ficheros).
- Soporte de tool calling en el formato de OpenHands 1.54, limitado a comandos de terminal de una sola sentencia por llamada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento: el checkpoint se diseñó para estudiar si la supervisión del inicio de turno sin razonamiento elimina la capacidad de razonar; no se documenta un modo thinking separado.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación sobre contaminación de benchmarks: el checkpoint sirve para estudiar hasta qué punto un modelo ajustado con las soluciones de un benchmark puede reejecutarlas, y para diseñar protocolos que detecten este fenómeno en evaluaciones futuras.
- Análisis de enmascarado de tokens de control: permite medir el efecto de poner a cero el token de elección de destinatario al inicio de turno sobre la capacidad de razonamiento del modelo, comparando con los brazos E1a y E1b.
- Depuración de conversores de trayectorias: las diferencias entre E1b y E1bf (unión de comandos multi-sentencia) ofrecen un caso concreto para validar herramientas de conversión de acciones en modo código a llamadas de herramienta.
- Estudio de pérdida de información en pipelines de agentes: la conversión descarta vistas de imagen y llamadas web y transforma comandos en segundo plano en logs, lo que permite cuantificar el impacto de estas pérdidas en el comportamiento del modelo.
- Auditoría de reproducibilidad: el `export-manifest.json` con sha256 por fichero y cambios relativos de pesos facilita verificar la integridad del checkpoint y compararlo con el base en entornos de investigación.
- Formación de evaluadores: el aviso explícito del autor sobre no reportar métricas de TBS como rendimiento constituye un material didáctico sobre buenas prácticas de evaluación y publicación de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no se reclama ningún resultado de benchmark y que las métricas sobre TBS o TBS70 no deben interpretarse como rendimiento del modelo ni compararse con las de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 59,6 GB solo para los pesos (29,78 mil millones de parámetros a 2 bytes), más memoria para activaciones y caché KV; se requiere al menos una GPU de 80 GB para inferencia básica.
- GPU recomendadas: A100 80 GB, H100 80 GB o AMD MI300X/MI350X; el entrenamiento se realizó en 8 GPU AMD MI350X.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) ni de 48 GB en bf16; sería necesaria cuantización a 4 bits (no publicada) para acercarse al rango de 16-20 GB, con pérdida de calidad no evaluada.
- Opciones de despliegue: vLLM o TGI para servir en bf16 en hardware de 80 GB o superior; llama.cpp u Ollama requerirían una conversión a GGUF que no se proporciona en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neulab/muse-glimmer-30b-tbs-diag-e1b-fix1 | 29,78 mil millones | no disponible | no publicados (prohibido reportar TBS) | other | Hugging Face, 0 descargas |
| meta-models/Muse-Glimmer-30B (base) | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face |
| Otros brazos diagnósticos de neulab (E1a, E1b, E1bf) | presumiblemente 29,78 mil millones | no disponible | no publicados | other | no confirmado en la información |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint contaminado por benchmark: el entrenamiento incluye los enunciados y soluciones completas de TBS v0.1.0 (TBS70) y la cadena canaria del benchmark; sus resultados en TBS o TBS70 no miden capacidad de generalización.
- Prohibición expresa de reportar métricas: el autor indica que no debe publicarse su puntuación en TBS/TBS70, ni en leaderboards, ni compararse con otros modelos.
- Datos de entrenamiento no publicados: no es posible reproducir el ajuste ni auditar la composición exacta del dataset.
- Conversión con pérdida: los comandos en segundo plano se convierten en logs más `tail`, y las vistas de imagen y llamadas web se descartan, lo que puede introducir sesgos en el comportamiento aprendido.
- Licencia "other" sin condiciones detalladas: no se especifican restricciones de uso comercial; debe consultarse la licencia del modelo base antes de cualquier uso.
- Idiomas y contexto no documentados: no hay información sobre cobertura lingüística ni longitud de ventana, lo que impide garantizar su comportamiento en producción.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un checkpoint de diagnóstico, no se recomienda su uso en aplicaciones reales.
- Sesgos conocidos: no documentados; el ajuste sobre un conjunto reducido de 87 trayectorias puede amplificar sesgos específicos de esas tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neulab/muse-glimmer-30b-tbs-diag-e1b-fix1
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio de OpenHands (formato de llamadas de herramienta): https://github.com/All-Hands-AI/OpenHands
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales específicos de este checkpoint.
