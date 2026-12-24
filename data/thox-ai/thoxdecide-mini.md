# Thox-ai/ThoxDecide-Mini

## Resumen

ThoxDecide-Mini es un ajuste fino por LoRA (rango 32, fusionado a bf16) del modelo base LiquidAI/d1-3B, desarrollado por Thox-ai. Su propósito es empaquetar en un único archivo de pesos tanto un modelo de decisión y enrutamiento como un modelo conversacional, destinado a ejecutarse de forma residente en ThoxMini, un dispositivo con 4 GB de memoria de trabajo. El modelo responde preguntas tipadas sobre un estado (texto o JSON) en un solo pase de inferencia: sí/no, selección entre opciones con nombre o una puntuación, devolviendo una probabilidad por opción junto con confianza y entropía, sin generar tokens en las rutas de decisión.

El modelo se distribuye en formato GGUF cuantizado y tiene 2.697.198.592 parámetros según los metadatos del Hub (la model card indica 3,12B). El pipeline declarado es image-text-to-text, ya que incluye un proyector de visión (mmproj) heredado del modelo base, aunque en el dispositivo ThoxMini no se carga por defecto. La relevancia actual radica en su enfoque de "un solo juego de pesos que conversa y decide", con escalado automático a la malla (Mesh) cuando la confianza es baja, lo que permite automatización con incertidumbre calibrada en hardware de memoria muy limitada.

La model card lo describe como una línea base documentada y no promocionada, que supera al base sin entrenar en el conjunto de validación (0,797 frente a 0,695) pero no alcanza varios umbrales preregistrados del programa (noul, score-exact, calibración, entropy-gap, smallest-sufficient y golden-battery).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/d1-3B, post-entrenado desde LFM2.5-VL-3B) con ajuste LoRA rango 32 fusionado a bf16 |
| Parámetros totales | 2.697.198.592 (metadatos Hub); 3,12B según model card |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuración de residencia medida (no se declara máximo en la información disponible) |
| Tipos de cuantización | GGUF Q4_K_M (decisiones y chat), Q8_0 (chat, codificación previa), proyector de visión BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | lfm-open-license-1.0 (license: other) |
| Formato de pesos | GGUF (safetensors/bf16 en el proceso de fusión, no publicado como archivo principal) |

## Arquitectura y entrenamiento

Thox-ai entrenó los pesos mediante LoRA de rango 32 sobre LiquidAI/d1-3B (base post-entrenado por Liquid AI a partir de LFM2.5-VL-3B), fusionado a bf16, usando datos de decisión, enrutamiento y chat creados por Thox. Posteriormente convirtió las codificaciones a GGUF y, para esta build, produjo una cuantización Q4_K_M de chat mediante `llama-quantize --allow-requantize` a partir de la codificación Chat-Q8_0 de la cuantización 3 del mismo conjunto de pesos fusionados. No se retrenaron ni alteraron pesos más allá de la cuantización.

La innovación principal es operativa y de contrato: el mismo conjunto de pesos sirve preguntas tipadas (noul, choice, score) con salida de probabilidad por opción, confianza y entropía, con cero tokens generados en las rutas de decisión, y además atiende chat ordinario en el dispositivo. La confianza y la entropía gobiernan la automatización, y las respuestas de baja confianza escalan a la Mesh en lugar de adivinar. El modelo se sirve detrás del contrato frozen ThoxMind, `POST /v1/thoxmind` (spec v1.1). No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Decisión tipada sobre estado (texto o JSON) en un solo pase: sí/no (noul), elección entre opciones nombradas (choice) y valoración (score), con probabilidad por opción, confianza y entropía.
- Enrutamiento con escalado automático: las respuestas de baja confianza se derivan a la Mesh en lugar de forzar una respuesta.
- Chat conversacional con los mismos pesos (instancia de chat bajo demanda).
- Cero tokens generados en las rutas de decisión, lo que reduce coste y latencia en automatización.
- Soporte de entrada de imagen mediante proyector de visión (mmproj BF16, no cargado por defecto en ThoxMini).
- Capacidades multilingües: limitado a inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Pensamiento multi-paso / agentes: no disponible en la información proporcionada (el modelo está orientado a decisión de un paso).

## Casos de uso

- Enrutamiento de peticiones en el dispositivo: el modelo clasifica la intención de una petición sobre un estado JSON y devuelve la opción seleccionada con probabilidad y entropía, permitiendo decidir si se automatiza o se escala a la Mesh.
- Sistemas de aprobación automática con umbral de confianza: en flujos de autorización (por ejemplo, validar una transacción a partir de un estado estructurado), el modelo emite una puntuación por opción y la entropía sirve para rechazar automáticamente los casos dudosos.
- Clasificación sí/no de alto rendimiento: tareas de moderación o filtrado donde la respuesta binaria (noul) se obtiene sin generación de tokens, con latencia y coste mínimos.
- Asistente local en hardware de 4 GB: la instancia de chat se carga bajo demanda y responde conversaciones en inglés, compartiendo pesos con el modelo de decisiones.
- Enrutamiento de consultas en arquitecturas de malla: con el contrato `POST /v1/thoxmind`, el modelo actúa como primer salto de decisión dentro de un sistema multi-agente que delega los casos de baja confianza.
- Evaluación de opciones con ranking de puntuaciones: cuando hay varias alternativas nombradas, las probabilidades por opción y la entropía permiten ordenar y detectar empates.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados del programa de evaluación (held-out, instancia de decisión):

| Métrica | Base sin entrenar | ThoxDecide-Mini (Attempt 3) | Resultado frente al umbral |
|---|---|---|---|
| Global (held-out) | 0,695 | 0,797 | Supera la línea base |
| noul | no disponible | no disponible | No alcanza el umbral |
| score-exact | no disponible | no disponible | No alcanza el umbral |
| score-within-one | no disponible | no disponible | Alcanza el umbral |
| calibración | no disponible | no disponible | No alcanza el umbral |
| entropy-gap | no disponible | no disponible | No alcanza el umbral |
| smallest-sufficient | no disponible | no disponible | No alcanza el umbral |
| golden-battery | no disponible | no disponible | No alcanza el umbral |
| tokens-generados | no disponible | no disponible | Alcanza el umbral |
| escalado (escalation) | no disponible | no disponible | Alcanza el umbral |
| chat | no disponible | no disponible | Alcanza el umbral |

No se han publicado valores numéricos concretos para las métricas individuales más allá del resultado global en la información disponible. Las cifras del modelo base corresponden a Liquid AI, no a declaraciones de THOX.

Medición de memoria residente (llama.cpp `llama-server`, commit `785322d`, host x86_64, RSS en plateau tras seis rondas en caliente, 2026-11-02):

| Estado | Configuración | RSS residente |
|---|---|---|
| Residente (por defecto) | Decisión, Q4_K_M, ctx 4096 | 2.886,1 MB |
| Bajo demanda (swap) | Chat, Q4_K_M, ctx 4096 | 2.877,7 MB |
| Rechazado | Decisión + chat simultáneos | 5.763,8 MB |
| Presupuesto de ThoxMini | Memoria de trabajo | 4.096 MB |
| Margen (estado residente) | | 1.209,9 MB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: cada instancia Q4_K_M oscupa 1,67 GB de pesos; en llama.cpp, cada instancia añade una asignación anónima fija de ~1,28 GB (una mapeo de ~1,14 GB más heap, verificado en `/proc` smaps, invariable a contexto, slots y batch). El RSS residente medido por instancia es de ~2,88 GB con contexto de 4096.
- Memoria conjunta: decisiones y chat simultáneos requieren ~5,76 GB, por encima del presupuesto de 4.096 MB de ThoxMini, por lo que la configuración residente ejecuta decisiones y carga chat bajo demanda.
- GPU recomendadas: no disponible; la medición publicada se realizó en un host x86_64 con CPU. El presupuesto de ~2,9 GB residentes cabe en GPU de consumo con 4 GB o más de VRAM (por ejemplo RTX 3050 6 GB, RTX 4060 8 GB), aunque no se facilitan cifras de VRAM dedicada en la documentación.
- Cabe en GPU de consumo: sí, por tamaño (instancia Q4_K_M de 1,67 GB más runtime ~1,28 GB), aunque no se aportan medidas en GPU.
- Opciones de despliegue: llama.cpp `llama-server` (medido con el commit `785322d`); no se documentan vLLM, TGI, Ollama ni otras integraciones en la información disponible.
- Latencia y throughput: no disponible.
- Características del empaquetado: ficheros `ThoxDecide-3B-Q4_K_M.gguf` (1.674.456.032 bytes, decisión), `ThoxDecide-3B-Chat-Q4_K_M.gguf` (1.674.454.432 bytes, chat) y `mmproj-ThoxDecide-3B-BF16.gguf` (855.762.944 bytes, proyector de visión no cargado por defecto en Mini).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxDecide-Mini | ~2,7B (metadatos Hub); 3,12B (model card) | 4096 en la configuración residente | Ajuste LoRA de d1-3B para decisión + chat, GGUF | lfm-open-license-1.0 | Público en el Hub |
| LiquidAI/d1-3B (base) | no disponible | no disponible | Base multimodal post-entrenado de LFM2.5-VL-3B | lfm-open-license-1.0 (según licencia enlazada) | Público en el Hub |
| LFM2.5-VL-3B | no disponible | no disponible | Base vision-lenguaje de Liquid AI | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a la filiación y al rendimiento global reportado (0,797 ThoxDecide-Mini frente a 0,695 del base sin entrenar en held-out).

## Limitaciones y advertencias

- La model card la declara como línea base documentada y no promocionada: no supera los umbrales preregistrados de noul, score-exact, calibración, entropy-gap, smallest-sufficient y golden-battery.
- Riesgo de alucinación: no evaluado ni reportado en la documentación; la ruta de decisión mitiga el problema emitiendo probabilidades y escalando con baja confianza, pero los umbrales de calibración no se alcanzaron.
- Idioma: únicamente inglés; los datos de entrenamiento son de THOX y el ajuste se hizo sobre un base post-entrenado de Liquid AI.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Restricciones de licencia: contempla la LFM Open License 1.0 (license: other), enlazada al fichero de licencia de LiquidAI/d1-3B; deben revisarse las condiciones antes de uso comercial.
- La nota de visibilidad del repositorio aclara que la model card mencionaba un estado privado/internal-only en el momento de su redacción; el repositorio es público, pero los límites de uso, licencia y resultados de evaluación siguen aplicando.
- Memoria: en llama.cpp cada instancia añade ~1,28 GB de asignación anónima fija sobre los pesos, por lo que la co-residencia de decisión y chat supera el presupuesto de 4.096 MB de ThoxMini.
- El proyector de visión se distribuye pero no se carga por defecto en Mini, por lo que las capacidades de imagen no están activas en la configuración residente.
- Nota técnica: no se dispone de cifras de latencia, throughput ni de rendimiento en GPU.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-Mini
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia: https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
