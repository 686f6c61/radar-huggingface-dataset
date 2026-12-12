# Thox-ai/ThoxWork-Office-4B

## Resumen

ThoxWork-Office-4B es un paquete de configuración publicado en Hugging Face por Thox-ai sobre los pesos del modelo base Qwen3-4B de Alibaba. No se trata de un modelo entrenado por THOX: el repositorio contiene únicamente el empaquetado (Modelfile de Ollama, manifiesto de release y un Knowledge Pack en JSONL), mientras que los pesos reales se descargan del modelo base fijado (`qwen3:4b`) en Ollama. La propuesta es un perfil de sistema orientado a asistencia documental y de conocimiento corporativo, con despliegue local-first.

El modelo hereda la arquitectura transformer de Qwen3-4B, con aproximadamente 4.000 millones de parámetros y licencia Apache-2.0. La personalización se limita a un perfil de sistema en el Modelfile y a un Knowledge Pack v0.1 de ocho entradas públicas verificadas, usado para respuestas con recuperación. THOX declara explícitamente que no ha entrenado los pesos y que el comportamiento de rechazo es el del modelo base.

Su relevancia actual es acotada pero concreta: demuestra un patrón de empaquetado reproducible sobre Ollama para entornos empresariales con requisitos de aislamiento, con métricas medidas en CPU (15,32 tok/s en generación larga, huella de 3,89 GB de RAM y grounding 7/8 sobre el pack). Es útil como referencia de despliegue local, no como un modelo con capacidades nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (configuración evaluada); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantizacion | Q4-class (tag por defecto de Ollama, 2,50 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (heredada del base; conservar el aviso Apache) |
| Formato de pesos | Modelfile de Ollama; pesos del base descargados por Ollama (no se distribuyen safetensors ni GGUF en el repo) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por THOX. La arquitectura subyacente es la de Qwen3-4B, un transformer denso de 4.000 millones de parámetros. El paquete fija el tag `qwen3:4b` de Ollama con el digest `359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`, de modo que la build es reproducible y verificable mediante el manifiesto incluido.

La personalización consiste en dos elementos: un perfil de sistema definido en el Modelfile (orientado a asistencia de oficina y conocimiento corporativo) y el THOX Knowledge Pack v0.1, un fichero JSONL de 4.652 bytes con ocho entradas públicas verificadas que se inyectan como contexto para respuestas con recuperación. No hay datos sobre volumen de tokens de entrenamiento, composición del dataset, RLHF ni DPO, porque no existe fase de entrenamiento propia. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés para tareas de oficina y documentación.
- Respuestas con recuperación (RAG) limitadas al Knowledge Pack v0.1 suministrado.
- Respuesta etiquetada ante preguntas de enrutamiento: recomienda local primero y nube solo con consentimiento explícito, sin afirmar estado en vivo.
- Rechazo de trampas de topología fabricada: el modelo declina confirmar especificaciones inventadas.
- Ejecución local y offline mediante Ollama, sin dependencia de servicios externos.
- Integración opcional con el runtime THOX para descubrimiento MeshStack y ejecución autorizada (las capacidades de malla no provienen de los pesos).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito con etiquetas think en la información disponible.

## Casos de uso

- Asistencia documental interna: el modelo responde consultas sobre documentación corporativa usando el Knowledge Pack como contexto inyectado, adecuado porque limita las respuestas a hechos suministrados y evita inventar especificaciones.
- Despliegue en equipos sin GPU: con 3,89 GB de RAM y ejecución en CPU a 15,32 tok/s, es viable en portátiles y estaciones de 8 GB para tareas de redacción y consulta.
- Entornos con aislamiento de red: al funcionar offline vía Ollama, encaja en dominios de seguridad aislados donde las peticiones entre sedes requieren concesiones de política explícitas y transporte autenticado.
- Generación de borradores de correo y resúmenes de oficina: el perfil de sistema orienta el tono y el formato hacia el contexto laboral, con throughput suficiente para respuestas cortas (15,2–16,3 tok/s en el conjunto de pruebas).
- Validación de pipelines de empaquetado: sirve como referencia reproducible para equipos que quieran publicar configuraciones versionadas sobre modelos base con manifiesto y digests verificables.
- Pruebas de robustez ante alucinación: el caso de la trampa de topología fabricada lo hace útil como banco de pruebas para evaluar comportamiento de rechazo en asistentes corporativos.
- Prototipado de asistentes con RAG acotado: permite validar el flujo de recuperación sobre un pack pequeño (8 entradas) antes de escalar a corpus mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas son las de la evaluación propia del autor, medidas el 2026-11-01 en un host x86_64 solo CPU (4 vCPU / 8 GB) con contexto de 8.192 tokens:

| Metrica | Resultado |
|---|---|
| Generación de formato largo | 15,32 tok/s (bench de 1.024 tokens) |
| Respuestas cortas | 15,2–16,3 tok/s |
| Huella de memoria en carga | 3,89 GB de RAM (0 GB de VRAM, ejecución CPU) |
| Preguntas de humo de fábrica | 3/3 respondidas de forma coherente y según perfil |
| Grounding del Knowledge Pack v0.1 | 7/8 temas respondidos con los hechos del pack |
| Trampa de topología fabricada | El modelo declinó confirmarla |
| Pregunta de enrutamiento | Respondida como recomendación etiquetada, no como estado en vivo |

## Requisitos de hardware

- VRAM estimada: 0 GB en la configuración medida (ejecución en CPU); para GPU, el tag por defecto Q4-class de 2,50 GB requiere aproximadamente 3–4 GB de VRAM, cifra no confirmada en la documentación.
- RAM: 3,89 GB en carga según la medición del autor; se recomienda un mínimo de 8 GB en el sistema.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM podría alojar la cuantización Q4, pero no hay datos de rendimiento en GPU.
- Cabe en GPU consumer: previsiblemente sí en tarjetas con 4 GB o más de VRAM (RTX 3050, RTX 4060, etc.), sin confirmación oficial.
- Opciones de despliegue: Ollama es la vía soportada (`ollama run Thox-ai/thoxwork-office-4b` o build local con `ollama create`). vLLM, llama.cpp directo y TGI no están documentados para este paquete.
- Latencia y throughput: 15,32 tok/s en generación larga y 15,2–16,3 tok/s en respuestas cortas, medidos en CPU con 4 vCPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxWork-Office-4B | 4B | 8.192 (evaluado) | Apache-2.0 | Modelfile Ollama | Empaquetado sobre Qwen3-4B, sin entrenamiento propio |
| Qwen/Qwen3-4B | 4B | Contexto nativo no disponible en esta ficha | Apache-2.0 | Safetensors, GGUF vía terceros | Modelo base upstream; capacidades completas del original |
| Alternativas de 4B con perfil de oficina | No disponible | No disponible | No disponible | No disponible | No se han identificado paquetes comparables en la información proporcionada |

La comparación directa más relevante es con el propio Qwen3-4B: ThoxWork-Office-4B no añade capacidades de modelo, sino un perfil de sistema y un pack de conocimiento acotado. Cualquier evaluación de calidad debe hacerse contra el base.

## Limitaciones y advertencias

- Modelo de 4B con razonamiento y recuerdo materialmente limitados; el propio autor lo advierte y pide tratar las respuestas en consecuencia.
- El grounding medido es 7/8 sobre un pack de solo ocho entradas; no es evidencia de robustez en corpus mayores.
- Sin contexto suministrado, el modelo debe declarar que no dispone de la información en lugar de inventar especificaciones de THOX; el cumplimiento de esta regla no está garantizado más allá de las pruebas realizadas.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no se comercializa como modelo sin censura.
- Conocimiento limitado al pack suministrado y a la recuperación; no hay conocimiento corporativo propio más allá de esas ocho entradas.
- Idiomas: solo inglés declarado; no hay soporte multilingüe documentado.
- Acciones externas requieren autorización del runtime; los pesos por sí solos no proporcionan enrutamiento en vivo ni acceso a la malla.
- Licencia Apache-2.0 heredada del base: es necesario conservar el aviso Apache. Los elementos propios de THOX (perfil de sistema, knowledge pack y empaquetado) quedan bajo su titularidad.
- El repositorio no contiene pesos: quien lo descargue debe obtener el base desde Ollama, con la dependencia de ese canal que ello implica.
- Los grupos corporativos se tratan como dominios de seguridad aislados; las peticiones entre sedes exigen concesiones de política explícitas y transporte autenticado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxWork-Office-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Ejecución en Ollama: `ollama run Thox-ai/thoxwork-office-4b`
- Repositorio relacionado de la familia THOX (imagen de cabecera): https://huggingface.co/Thox-ai/ThoxWave-8B
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
