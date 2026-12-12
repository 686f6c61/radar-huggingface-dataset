# Thox-ai/ThoxDecide-Key

## Resumen

ThoxDecide-Key es un paquete de despliegue del modelo ThoxDecide-3B, desarrollado por Thox-ai, que empaqueta los pesos de decisión y enrutamiento de THOX para el nivel de host ThoxKey. Se construye sobre LiquidAI/d1-3B, un modelo post-entrenado por Liquid AI a partir de LFM2.5-VL-3B, y está orientado a un uso interno y privado: la model card lo describe explícitamente como una línea base documentada, no promocionada y de acceso privado.

El modelo resuelve un problema concreto: unificar en un único archivo de pesos las capacidades de chat y de decisión. Responde preguntas tipadas sobre un estado (texto o JSON) en un solo paso hacia delante, devolviendo una probabilidad por opción junto con confianza y entropía, sin generar tokens en las rutas de decisión. Esto permite que el mismo modelo que enruta sea el que conversa, y que las respuestas de baja confianza se escalen a la malla en lugar de adivinar.

La relevancia de esta ficha es limitada por su estado: no es un lanzamiento público, tiene cero descargas y cero likes en Hugging Face, y su evaluación incumple varios de los umbrales preregistrados del programa. Con 2.697.198.592 parámetros reales (etiquetados como 3,12B en la model card), licencia LFM Open License 1.0 y soporte únicamente de inglés, es un artefacto de interés para quien estudie enrutamiento con modelos pequeños y decodificación sin generación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base LFM2.5-VL-3B, post-entrenado como d1-3B); adaptación LoRA de forma de parámetro completo fusionada a bf16 |
| Parámetros totales | 2.697.198.592 (etiquetado como 3,12B en la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración de servicio medida) |
| Tipos de cuantización | Q8_0 (GGUF); proyector de visión en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License 1.0 (license: other) |
| Formato de pesos | GGUF; safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-3B, un modelo post-entrenado por Liquid AI a partir de LFM2.5-VL-3B, con torre de visión congelada que se conserva en el paquete. THOX aplicó un LoRA de forma de parámetro completo sobre esa base, fusionado a bf16, entrenado con datos propios de decisión, enrutamiento y chat. Posteriormente convirtió los pesos a codificaciones GGUF. THOX no entrenó el modelo base: las cifras de capacidad del proveedor corresponden a Liquid AI, no a THOX.

La innovación técnica principal es la decodificación sin generación en las rutas de decisión: el modelo responde preguntas tipadas (sí/no, elección entre opciones nombradas, puntuación) en un solo paso hacia delante, devolviendo una probabilidad por opción con confianza y entropía, y cero tokens generados. El paquete se sirve mediante el contrato ThoxMind `POST /v1/thoxmind` (spec v1.1) y se ejecuta en el host adjunto (workstation o clase de host MeshStack). La versión de registro es la Attempt 3 (`d1-3b-lora-r32-v3`), fijada en la reconciliación CAO del 2026-11-02. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Chat conversacional multi-turno con los mismos pesos que realizan el enrutamiento.
- Decisión tipada sobre un estado (texto o JSON): sí/no (noul), elección entre opciones nombradas (choice) y puntuación (score).
- Salida de probabilidad por opción, con confianza y entropía asociadas.
- Decodificación sin generación de tokens en las rutas de decisión.
- Escalado automático a la malla cuando la confianza es baja, en lugar de responder a ciegas.
- Procesamiento de estados de imagen mediante el proyector de visión (pipeline image-text-to-text).
- Enrutamiento de decisiones (capacidad thoxrouter, con un conjunto dorado de 36 casos).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de decisiones en el host ThoxKey: el modelo evalúa un estado y devuelve una opción con probabilidad y confianza en un solo paso, sin coste de generación, lo que lo hace adecuado para decisiones de baja latencia en el host.
- Automatización con umbral de confianza: las respuestas de baja confianza se escalan a la malla en lugar de resolverse localmente, lo que permite construir pipelines con control explícito de riesgo.
- Clasificación tipada sobre JSON: puntuación y elección entre opciones nombradas sobre estados estructurados, útil para triaje y selección de rutas en sistemas de agentes.
- Chat de asistencia en el mismo proceso: al compartir pesos con el modelo de decisión, se evita mantener dos modelos residentes, con un consumo conjunto medido de 6.611,6 MB en CPU.
- Procesamiento de estados con imagen: el proyector de visión permite incorporar entradas visuales al estado sobre el que se decide.
- Evaluación interna de calibración: el par confianza/entropía sirve para monitorizar la fiabilidad del enrutamiento en producción y ajustar umbrales de escalado.
- Despliegue en hosts sin GPU: las mediciones se realizaron en un host x86_64 de CPU con llama.cpp, lo que permite servir el modelo sin acelerador dedicado.

## Benchmarks y rendimiento

Medido el 2026-11-02 a través de la superficie de producto (llama.cpp `/v1/systemone`) en un host de CPU. Conjunto retenido: 433 decisiones (noul 178, choice 155, score 100), más un conjunto ambiguo de 24 estados y el conjunto dorado de 36 casos de thoxrouter, disjuntos del entrenamiento. El comparador es la base sin entrenar (AtomicChat/d1-3B-GGUF Q8_0).

| Métrica | Umbral | Base d1-3B | Este build (Attempt 3) |
|---|---|---|---|
| Precisión noul retenido | ≥ 0,90 | 0,826 | 0,837 — incumple |
| Precisión choice retenido | ≥ 0,85 | 0,697 | 0,858 — cumple |
| Score exacto retenido | ≥ 0,70 | 0,460 | 0,630 — incumple |
| Score dentro de uno | ≥ 0,95 | 0,920 | 0,960 — cumple |
| Calibración ECE (noul+choice) | ≤ 0,10 | 0,104 | 0,129 — incumple |
| Entropy-gap | no disponible en el extracto | no disponible | no disponible |
| Menor suficiente | no disponible en el extracto | no disponible | no disponible |
| Golden battery | no disponible en el extracto | no disponible | no disponible |
| Precisión global retenida | no disponible | 0,695 | 0,797 |

La model card indica que el build supera a la base sin entrenar en el global (0,797 frente a 0,695) y cumple los umbrales de choice, score dentro de uno, tokens generados, escalado y chat, pero incumple noul, score exacto, calibración, entropy-gap, menor suficiente y golden battery. El registro completo, incluidos los incumplimientos, figura en la sección de evaluación de la model card.

## Requisitos de hardware

- Huella residente medida con llama.cpp `llama-server` (commit `785322d`) en host x86_64 de CPU: instancia de decisión Q8_0 con contexto 4096 y mmproj adjunto, 3.722,4 MB; instancia de chat Q8_0 con contexto 4096, 2.889,2 MB; ambas residentes simultáneamente, 6.611,6 MB.
- Cada instancia incorpora una asignación anónima fija de aproximadamente 1,28 GB en tiempo de ejecución (una mapeo de ~1,14 GB más heap), invariante al tamaño de contexto, número de slots y ajustes de batch, contabilizada en todas las cifras.
- El proceso servidor ThoxMind añade un coste constante pequeño (decenas de MB), incluido en el margen declarado.
- GPU recomendadas: no disponible en la información proporcionada; las mediciones se realizaron en CPU.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada.
- Opciones de despliegue: llama.cpp (`llama-server`) verificado; otras opciones (vLLM, Ollama, TGI) no disponibles en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada; el silicio del dispositivo cambia la velocidad, no la contabilidad de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxDecide-Key (este) | 2,70B (etiquetado 3,12B) | 4096 | Decisión + chat en un solo paso, GGUF | LFM Open License 1.0 | Privado, interno |
| LiquidAI/d1-3B (base) | ~3B | no disponible | Multimodal base post-entrenado | LFM Open License 1.0 | Público |
| AtomicChat/d1-3B-GGUF | ~3B | no disponible | Cuantización GGUF de la base | LFM Open License 1.0 | Público |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (enrutamiento con decodificación sin generación) en la información proporcionada.

## Limitaciones y advertencias

- Estado del artefacto: línea base documentada, no promocionada, de acceso privado e interno; no se ha realizado ni se implica ningún lanzamiento público.
- Incumple cinco umbrales preregistrados del programa: noul (0,837 frente a ≥ 0,90), score exacto (0,630 frente a ≥ 0,70), calibración ECE (0,129 frente a ≤ 0,10), entropy-gap y menor suficiente, además del golden battery.
- La calibración empeora respecto a la base sin entrenar (ECE 0,129 frente a 0,104), lo que afecta directamente al mecanismo de escalado por confianza.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Contexto de servicio limitado a 4096 tokens en la configuración medida.
- Riesgo de alucinación en las rutas de chat: no se documentan medidas específicas de mitigación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia LFM Open License 1.0: es necesario revisar sus términos para uso comercial; la model card la marca como "other" y remite al enlace de licencia del modelo base.
- El paquete depende del contrato ThoxMind (spec v1.1) y del host ThoxKey; no está pensado para despliegue genérico.
- La asignación fija de ~1,28 GB por instancia en tiempo de ejecución debe tenerse en cuenta al planificar memoria en hosts con recursos ajustados.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-Key
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia del modelo base: https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
- Comparador base cuantizado: https://huggingface.co/AtomicChat/d1-3B-GGUF
