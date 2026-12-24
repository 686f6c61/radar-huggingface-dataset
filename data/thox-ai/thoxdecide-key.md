# Thox-ai/ThoxDecide-Key

## Resumen

ThoxDecide-Key es el paquete de pesos para el nivel host (ThoxKey) del modelo de decisiones y enrutamiento ThoxDecide-3B, publicado por Thox-ai. Está construido sobre LiquidAI/d1-3B (3,12 B parámetros, él mismo derivado de LFM2.5-VL-3B) mediante un LoRA de rango 32 aplicado a toda la forma de los parámetros y fusionado a bf16. El modelo resuelve un problema concreto: responder preguntas tipadas y nominales sobre un estado (texto o JSON) en un único paso hacia adelante, devolviendo una probabilidad por opción junto con confianza y entropía, sin generar ningún token en las rutas de decisión.

La relevancia del paquete reside en que los mismos pesos sirven tanto para decidir como para conversar: el modelo que enruta es el modelo que habla, y la confianza y la entropía gobiernan la automatización. Las respuestas de baja confianza se escalan a la malla (Mesh) en lugar de arriesgar una respuesta. Se sirve a través del contrato congelado ThoxMind (`POST /v1/thoxmind`, spec v1.1) desde un host con CPU x86_64, sin presupuesto de modelo en el dispositivo.

El estado declarado por el autor es el de línea base documentada y no promocionada: supera a la base sin entrenar en el conjunto reservado (0,797 frente a 0,695) y aprueba los umbrales de elección, puntuación a menos de uno, tokens generados, escalado y chat, pero incumple los de noul, puntuación exacta, calibración, brecha de entropía, mínimo suficiente y batería dorada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible explícitamente; derivada de LFM2.5-VL-3B vía LiquidAI/d1-3B (modelo multimodal de texto e imagen) |
| Parametros totales | 3,12 B (tarjeta del autor); 2.697.198.592 según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración medida en la prueba de servicio) |
| Tipos de cuantizacion | Q8_0 (decisiones y chat) y BF16 (proyector de visión, mmproj) |
| Idiomas soportados | Inglés (en) |
| Licencia | lfm-open-license-1.0 (etiqueta `other`), enlazada a LiquidAI/d1-3B/LICENSE |
| Formato de pesos | GGUF (dos encodings Q8_0 de 2,87 GB cada uno y un mmproj BF16 de 0,86 GB); repo de 13,2 GB |

## Arquitectura y entrenamiento

El paquete parte de LiquidAI/d1-3B, modelo post-entrenado por Liquid AI a partir de LFM2.5-VL-3B, con un torre de visión congelado que se distribuye como proyector multimodales BF16 (mmproj) para estados de imagen. Thox-ai aplicó un LoRA de rango 32 sobre la forma completa de los parámetros (denominado `d1-3b-lora-r32-v3`, Attempt 3, versión de registro desde la reconciliación CAO del 2 de noviembre de 2026) y lo fusionó a bf16. El entrenamiento utilizó datos propios de decisión, enrutamiento y chat; no se especifica el número de tokens ni la composición del conjunto de datos, tampoco si hubo RLHF o DPO. Thox-ai no entrenó el modelo base.

La innovación técnica relevante es el doble rol de los pesos: las mismas cargas sirven el path de decisión (con la marca d1, sirviendo `/v1/systemone`) y el de chat (sin marca). En las rutas de decisión el modelo no genera tokens: produce directamente una distribución de probabilidad sobre opciones nombradas, con confianza y entropía asociadas, lo que permite construir lógica de escalado determinista. El paquete no introdujo cambios en los pesos respecto al repositorio bandera; solo repaqueta selección de ficheros, configuración de residencia y prueba de servicio.

## Capacidades

- Decisión tipada en un solo paso hacia adelante: respuesta sí/no (tipo `noul`), selección entre opciones nombradas (`choice`) y puntuación (`score`), devolviendo probabilidad por opción, confianza y entropía.
- Cero tokens generados en las rutas de decisión, lo que elimina la deriva típica de la generación libre en tareas de enrutamiento.
- Chat conversacional ordinario servido por los mismos pesos (encoding de chat sin marca).
- Enrutamiento y escalado basado en confianza y entropía: las respuestas de baja confianza se derivan a la malla en lugar de adivinar.
- Estados multimodales: el proyector de visión BF16 permite introducir imágenes como estado de decisión.
- Contrato de servicio ThoxMind (`POST /v1/thoxmind`, spec v1.1) con soporte de endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de peticiones en una jerarquía de modelos: el modelo evalúa el estado de la petición y elige entre opciones nombradas (por ejemplo, modelo local frente a modelo en la malla) en un solo paso, con confianza y entropía que permiten aplicar umbrales de escalado sin generar texto.
- Control de flujos automatizados en el host: decisiones sí/no tipadas (`noul`) sobre estados JSON permiten aprobar, rechazar o derivar acciones sin tokens generados, lo que reduce latencia y coste frente a un LLM conversacional.
- Priorización y triaje de incidencias: el tipo `score` asigna una puntuación a cada incidencia sobre el estado textual, y el umbral de confianza envía a revisión humana los casos dudosos.
- Asistente conversacional en el host: el encoding de chat sirve conversaciones multi-turno con 4096 tokens de contexto sobre el mismo despliegue que atiende las decisiones, evitando mantener dos modelos distintos.
- Clasificación de estados con imagen: gracias al proyector de visión BF16, el modelo puede decidir sobre capturas, diagramas o formularios escaneados introducidos como estado multimodal.
- Validación previa en pipelines de automatización: la calibración imperfecta y la brecha de entropía documentadas permiten usar el modelo como filtro de primera línea con derivación sistemática a la malla cuando la confianza no alcanza el umbral.

## Benchmarks y rendimiento

Evaluación medida el 2 de noviembre de 2026 a través de la superficie de producto (llama.cpp `/v1/systemone`), en un host de CPU, con el GGUF Q8_0 verificado frente al SHA-256 de LFS del repositorio bandera. El comparador es la base sin entrenar (`AtomicChat/d1-3B-GGUF` Q8_0) sobre los mismos conjuntos. Conjunto reservado: 433 decisiones (178 noul, 155 choice, 100 score), un conjunto ambiguo de 24 estados y el conjunto dorado thoxrouter de 36 casos, todos disjuntos del entrenamiento. Los umbrales se pre-registraron antes de cualquier resultado y no se movieron.

| Metrica | Base d1-3B | Este paquete |
|---|---|---|
| Exactitud global en conjunto reservado | 0,695 | 0,797 |
| Umbrales de elección, puntuación a menos de uno, tokens generados, escalado y chat | No disponible | Aprobados (sin cifras por métrica en la información proporcionada) |
| Umbrales de noul, puntuación exacta, calibración, brecha de entropía, mínimo suficiente y batería dorada | No disponible | Incumplidos (sin cifras por métrica en la información proporcionada) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Huella residente medida con llama.cpp `llama-server` (commit `785322d`) en un host de CPU x86_64, con ambas instancias residentes a la vez y contexto 4096: instancia de decisión con mmproj adjunto 3.722,4 MB; instancia de chat 2.889,2 MB; total 6.611,6 MB. La serie de RSS fue estable dentro de unos 2 MB desde la primera ronda.
- Característica fija de esta familia en esta compilación de llama.cpp: cada instancia arrastra una asignación anónima de runtime de ~1,28 GB (un mapeo de ~1,14 GB más heap), invariable respecto a tamaño de contexto, número de slots y configuración de batch en las pruebas. Es memoria residente real y está contabilizada en todas las cifras.
- Contabilidad por dispositivo: páginas de pesos tocadas, más la asignación de runtime, más la caché KV al contexto indicado. El proceso servidor de ThoxMind añade una constante pequeña (decenas de MB).
- GPU recomendadas: no disponibles; la prueba de servicio se realizó íntegramente en CPU x86_64. No hay datos de VRAM para GPU ni de compatibilidad con GPU de consumo.
- Opciones de despliegue: llama.cpp (`llama-server`) con encoding de decisión y encoding de chat, más el servidor ThoxMind. No se documenta soporte para vLLM, TGI ni Ollama, aunque las etiquetas del Hub indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxDecide-Key (Thox-ai) | 3,12 B | 4096 | 0,797 en conjunto reservado de 433 decisiones | lfm-open-license-1.0 | GGUF en Hugging Face, endpoints compatibles |
| LiquidAI/d1-3B (base) | 3,12 B | No disponible | 0,695 en el mismo conjunto reservado | lfm-open-license-1.0 | Pesos base en Hugging Face |
| AtomicChat/d1-3B-GGUF | 3,12 B | No disponible | Base sin entrenar usada como comparador (Q8_0) | No disponible en la información | GGUF en Hugging Face |
| LFM2.5-VL-3B (origen de la base) | No disponible | No disponible | No disponible | No disponible en la información | No disponible en la información |

No se dispone de alternativas directas de enrutamiento-decisión del mismo tamaño con datos comparables en la información proporcionada.

## Limitaciones y advertencias

- Estado declarado: línea base documentada y no promocionada. El autor indica que este paquete incumple los umbrales de noul, puntuación exacta, calibración, brecha de entropía, mínimo suficiente y batería dorada; las métricas de calibración y entropía son relevantes si se piensa automatizar con umbrales.
- La model card contiene notas de visibilidad que describen el repositorio como privado y de uso interno; esas referencias reflejan el estado del momento de escribir la tarjeta y no deben interpretarse como restricción vigente de acceso. Los términos de licencia y los resultados de evaluación sí se mantienen.
- Idiomas: solo inglés. No hay soporte documentado de español ni de otros idiomas.
- Ventana de contexto limitada a 4096 tokens en la configuración medida; no se documentan extensiones.
- Riesgo de alucinación: no se documenta una evaluación específica de fidelidad factual en el chat; la mitigación declarada es el escalado por confianza y entropía, que a su vez no supera los umbrales de calibración pre-registrados.
- Licencia `lfm-open-license-1.0`: es necesario revisar el enlace de licencia de LiquidAI/d1-3B antes de uso comercial, ya que el Hub la etiqueta como `other`.
- El modelo base y el proyector de visión son de Liquid AI; las cifras de capacidad del proveedor sobre la base no son afirmaciones de Thox-ai.
- La asignación fija de ~1,28 GB por instancia en llama.cpp es un coste de memoria que no desaparece con contextos pequeños ni con batched reducidos, lo que encarece despliegues con múltiples instancias en el mismo host.
- No se documentan datos de sesgo ni evaluaciones de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-Key
- Modelo base LiquidAI/d1-3B: https://huggingface.co/LiquidAI/d1-3B
- Licencia LFM Open License 1.0: https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
- Comparador base GGUF: https://huggingface.co/AtomicChat/d1-3B-GGUF
- No se han encontrado en la información disponible papers, blogs, repositorios de código ni demos adicionales.
