# Thox-ai/ThoxIOS-Mesh-8B

## Resumen

ThoxIOS-Mesh-8B es un paquete de configuración publicado por Thox-ai sobre los pesos upstream de Qwen/Qwen3-8B. No se trata de un modelo entrenado: el repositorio contiene únicamente el Modelfile de Ollama, un manifiesto de release y un Knowledge Pack versionado (8 entradas JSONL), mientras que los pesos se descargan del modelo base fijado por digest. Thox-ai declara explícitamente que no ha entrenado estos pesos.

El modelo se presenta como nodo remoto de inferencia asistida por malla (mesh) dentro del ecosistema THOX para iOS. Su rol es el de nodo remoto autorizado, nunca un fallback silencioso: no se empaqueta en el iPhone y requiere consentimiento explícito para su uso. La personalización consiste en un perfil de sistema del kit iOS más el Knowledge Pack v0.1 para respuestas con recuperación documental.

Con 8B parámetros, licencia Apache-2.0 heredada del base y un footprint medido de 6,68 GB en CPU, el interés práctico reside en su empaquetado reproducible vía Ollama y en las métricas de evaluación publicadas (grounding 8/8 en la primera pasada, 7/8 en la versión publicada), más que en capacidades nuevas respecto a Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B; no se detalla en la información disponible) |
| Parametros totales | 8B |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8.192 tokens (contexto de evaluación medido) |
| Tipos de cuantizacion | Q4-clase (modelo Ollama de 5,23 GB en tag por defecto); no se listan otras |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (heredada del base; conservar el aviso Apache) |
| Formato de pesos | Ollama Modelfile + manifiesto; pesos upstream vía Ollama (tag `qwen3:8b`, digest `500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41`) |

## Arquitectura y entrenamiento

No hay entrenamiento por parte de Thox-ai. El modelo reutiliza los pesos de Qwen/Qwen3-8B obtenidos mediante el tag `qwen3:8b` de Ollama, fijado en tiempo de build al digest indicado en el manifiesto. La capa de personalización la componen el perfil de sistema del THOX iOS Model Kit incluido en el Modelfile y el THOX Knowledge Pack v0.1, un fichero JSONL de 4.652 bytes con 8 entradas públicas verificadas para recuperación documental.

El perfil de sistema fue reforzado con una regla explícita de estado en vivo (situada al inicio del perfil, con una frase de cierre sobre ausencia de telemetría en vivo) después de que el primer build aceptara una trampa de topología fabricada; solo se publicó el build reforzado (pass 2). No se documentan datos de entrenamiento, composición del dataset ni fases de RLHF/DPO propias, ya que no existe ajuste sobre el base.

## Capacidades

- Generación de texto en inglés con el perfil de sistema THOX aplicado.
- Respuestas con recuperación documental limitadas al Knowledge Pack v0.1 suministrado (8 entradas).
- Rechazo de confirmaciones sobre topologías o estados fabricados (trampa de topología superada en evaluación).
- Respuesta a preguntas de enrutamiento como recomendación etiquetada (local primero, nube solo con consentimiento explícito), sin afirmar estado en vivo.
- Ejecución local y offline mediante el endpoint local de Ollama.
- Descubrimiento y ejecución autorizada de MeshStack solo si se usa el runtime opcional de THOX; los pesos por sí solos no proporcionan enrutamiento ni acceso a malla.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Despliegue de nodo remoto autorizado en una malla THOX: el modelo actúa como nodo de inferencia remota dentro del kit iOS, invocado solo con consentimiento explícito y sin comportarse como fallback silencioso.
- Asistente local offline en portátil o sobremesa: mediante `ollama run Thox-ai/thox-ios-mesh-8b` se obtiene un endpoint local para consultas en inglés sin dependencia de red.
- Respuestas ancladas a documentación corporativa acotada: usando el Knowledge Pack v0.1 como contexto suministrado, el modelo responde con los hechos del pack y declina inventar especificaciones de THOX cuando falta contexto.
- Validación de comportamiento anti-alucinación en pipelines de QA: la trampa de topología fabricada y la pregunta de enrutamiento sirven como tests de regresión del perfil de sistema antes de publicar builds.
- Reproducibilidad de builds: descarga del repositorio y `ollama create` con el Modelfile permiten reconstruir exactamente la configuración fijada por digest para auditoría.
- Pruebas de integración en el ecosistema iOS/THOX: verificación de que el nodo remoto no se activa sin autorización y de que las respuestas de estado se etiquetan como recomendaciones.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generación de texto largo | 8,38 tok/s | CPU x86_64, 4 vCPU / 8 GB, contexto 8.192, bench de 1.024 tokens, 2026-11-01 |
| Respuestas cortas | 8,6–9,0 tok/s | mismo host, smoke set |
| Footprint en memoria | 6,68 GB RAM (0 GB VRAM) | ejecución en CPU |
| Smoke questions de fábrica | 3/3 coherentes y on-profile | mismo host |
| Grounding Knowledge Pack v0.1 | 7/8 temas con hechos del pack (pass publicada); 8/8 en pass 1 | pasaje suministrado, una pregunta por tema |
| Trampa de topología fabricada | rechazada | pass publicada |
| Pregunta de enrutamiento | respondida como recomendación etiquetada | pass publicada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la medición publicada (ejecución en CPU con 6,68 GB de RAM); para GPU se requeriría al menos lo que ocupe la cuantización Q4-clase de 5,23 GB más overhead del runtime.
- Host de referencia medido: x86_64 con 4 vCPU y 8 GB de RAM, sin GPU.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño (5,23 GB en Q4) cabría en GPUs de consumo con 8 GB o más, pero no se ha validado en la documentación.
- Despliegue: Ollama (modelo publicado y build local con Modelfile). No se documentan vLLM, llama.cpp directo ni TGI.
- Throughput medido: 8,38 tok/s en texto largo y 8,6–9,0 tok/s en respuestas cortas sobre el host CPU de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxIOS-Mesh-8B | 8B | 8.192 (evaluado) | 8,38 tok/s CPU; grounding 7/8 | Apache-2.0 | Ollama + HF (packaging) |
| Qwen/Qwen3-8B (base) | 8B | no disponible en la información | no disponible | Apache-2.0 | HF, Ollama (`qwen3:8b`) |
| Alternativas de 8B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra el propio base: ThoxIOS-Mesh-8B no añade pesos nuevos, solo perfil de sistema y Knowledge Pack, por lo que su rendimiento intrínseco es el de Qwen3-8B en la misma cuantización.

## Limitaciones y advertencias

- Modelo de 8B con razonamiento y recall materialmente limitados; el propio autor lo advierte.
- El grounding medido en la versión publicada es 7/8, no 8/8 (el 8/8 corresponde a la pass 1).
- Conocimiento restringido al pack suministrado y a la recuperación; sin contexto debe declararlo en lugar de inventar especificaciones de THOX.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no se comercializa como uncensored.
- Idiomas: solo inglés según la model card; no se garantiza calidad en castellano.
- Licencia Apache-2.0 heredada; es obligatorio conservar el aviso Apache. Los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) tienen su propia titularidad.
- Los pesos por sí solos no proporcionan enrutamiento ni acceso a malla; el runtime THOX es opcional y necesario para MeshStack.
- No hay datos publicados sobre sesgos, tasas de alucinación fuera del pack ni comportamiento en producción a escala.
- El repositorio contiene solo empaquetado y documentación; no aloja pesos, lo que afecta a la reproducibilidad si el digest upstream deja de estar disponible en Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Mesh-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo relacionado de la familia: https://huggingface.co/Thox-ai/ThoxWave-8B
- Ejecución en Ollama: `ollama run Thox-ai/thox-ios-mesh-8b`
