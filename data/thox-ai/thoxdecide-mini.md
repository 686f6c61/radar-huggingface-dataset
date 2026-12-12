# Thox-ai/ThoxDecide-Mini

## Resumen

ThoxDecide-Mini es un modelo derivado de LiquidAI/d1-3B, desarrollado por Thox-ai, que empaqueta un modelo de decisión y enrutamiento (routing) junto con capacidades conversacionales en un único conjunto de pesos. El objetivo es ejecutarse de forma residente en ThoxMini, un dispositivo con 4 GB de memoria de trabajo, sirviendo el contrato ThoxMind (`POST /v1/thoxmind`, especificación v1.1). El modelo responde preguntas tipadas sobre un estado (texto o JSON) en un único forward pass: sí/no (noul), elección entre opciones nombradas (choice) o una puntuación (score), devolviendo probabilidad por opción junto con confianza y entropía, sin generar tokens en las rutas de decisión.

El modelo se distribuye como un baseline documentado y no promocionado, marcado como privado y de uso interno exclusivo. Según la model card, supera a la base sin entrenar en la evaluación held-out (0,797 frente a 0,695) y cumple los umbrales de choice, score-within-one, tokens generados, escalado y chat, pero no alcanza los de noul, score-exact, calibración, entropy-gap, smallest-sufficient ni golden-battery preinscritos para el programa.

La arquitectura subyacente procede de LiquidAI/d1-3B, un modelo post-entrenado por Liquid AI a partir de LFM2.5-VL-3B, con capacidades de imagen-texto. Thox-ai entrenó un LoRA de forma completa sobre esa base, lo fusionó a bf16 y generó las codificaciones GGUF. El resultado son dos ficheros GGUF Q4_K_M (decisión y chat) que comparten pesos, más un proyector de visión BF16 que no se carga por defecto en el dispositivo Mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto) derivado de LiquidAI/d1-3B; LoRA de forma completa fusionado a bf16 |
| Parametros totales | 2.697.198.592 (2,70 B); la model card declara 3,12 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuracion residente medida |
| Tipos de cuantizacion | Q4_K_M (decision y chat), Q8_0 (encoding intermedio de chat), BF16 (proyector de vision) |
| Idiomas soportados | en |
| Licencia | lfm-open-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (safetensors en el repo base; este repo distribuye GGUF) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-3B, que Liquid AI post-entrenó a partir de LFM2.5-VL-3B, e incorpora una torre de visión congelada cuya proyección se distribuye como `mmproj-ThoxDecide-3B-BF16.gguf`. Thox-ai aplicó un LoRA de forma completa (r32) sobre la base, lo fusionó a bf16 y convirtió los pesos a GGUF. El entrenamiento se realizó sobre datos de decisión, enrutamiento y chat autorados por Thox. No se retrenaron ni alteraron pesos más allá de la cuantización en la producción de las codificaciones Q4_K_M.

La innovación principal es el diseño de "un solo fichero de pesos que conversa y decide": las rutas de decisión (noul, choice, score) se resuelven en un único forward pass con cero tokens generados, devolviendo distribuciones de probabilidad con confianza y entropía. La confianza y la entropía gobiernan la automatización, y las respuestas de baja confianza escalan al Mesh en lugar de adivinar. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición detallada del dataset.

## Capacidades

- Decisión binaria tipada (noul): responde sí/no sobre un estado en texto o JSON.
- Elección entre opciones nombradas (choice): selecciona una opción de un conjunto definido y devuelve probabilidad por opción.
- Puntuación (score): asigna una valoración numérica con confianza y entropía.
- Decisión sin generación de tokens: las rutas de decisión no emiten tokens, lo que reduce latencia y coste.
- Chat conversacional: los mismos pesos sirven conversación ordinaria en el dispositivo.
- Escalado por confianza: las respuestas de baja confianza se derivan al Mesh en lugar de responder.
- Capacidad multimodal de imagen-texto heredada de la base, con proyector de visión distribuido pero no cargado por defecto en Mini.
- Enrutamiento (routing) sobre estados de texto o JSON.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de decisiones en el dispositivo: el modelo decide entre opciones nombradas sobre un estado JSON en un único forward pass, sin generar tokens, lo que lo hace adecuado para bucles de decisión de baja latencia en ThoxMini.
- Clasificación binaria con umbral de confianza: para preguntas de sí/no, la probabilidad y la entropía devueltas permiten automatizar solo los casos claros y escalar el resto al Mesh.
- Puntuación automática de estados: asignación de una valoración numérica con confianza, útil para priorización o triaje dentro de un pipeline interno.
- Chat residente en dispositivo: la instancia de chat se carga bajo demanda para sesiones conversacionales, reutilizando los mismos pesos que la instancia de decisión.
- Control de calidad con escalado: las respuestas de baja confianza se derivan a un host o Mesh, lo que permite construir flujos con garantías de calidad sin intervención manual.
- Gestión de memoria en dispositivos de 4 GB: la configuración residente (decisión) más el chat bajo demanda encaja en el presupuesto de 4096 MB con 1209,9 MB de margen medido, lo que permite desplegar el par decisión-chat en hardware limitado.
- Procesamiento de estados multimodales en host: cuando se requiere visión, el proyector BF16 puede adjuntarse en un asiento de host o Mesh, no en el dispositivo Mini por defecto.

## Benchmarks y rendimiento

La model card reporta una evaluación held-out del producto, no benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | Resultado |
|---|---|
| Evaluacion held-out global (vs base sin entrenar) | 0,797 vs 0,695 |
| Barras superadas | choice, score-within-one, tokens generados, escalado, chat |
| Barras no alcanzadas | noul, score-exact, calibracion, entropy-gap, smallest-sufficient, golden-battery |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RSS residente medido: 2886,1 MB para la instancia de decisión Q4_K_M con contexto 4096; 2877,7 MB para la instancia de chat Q4_K_M con contexto 4096.
- Par co-residente rechazado: 5763,8 MB, por encima del presupuesto de 4096 MB de ThoxMini.
- Margen en estado residente: 1209,9 MB sobre el presupuesto de 4096 MB.
- Asignación de runtime fija: cada instancia de esta familia arrastra unos 1,28 GB de asignación anónima de runtime sobre las páginas de pesos tocadas, invariante al tamaño de contexto, número de slots y batch.
- Medición realizada con llama.cpp `llama-server` (commit `785322d`) sobre host x86_64 de CPU, RSS leído de `/proc` tras seis rondas en caliente.
- Cabe en hardware de consumo con 4 GB de memoria de trabajo en configuración de una instancia residente; no cabe con ambas instancias co-residentes.
- Despliegue: llama.cpp (`llama-server`); no se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles; solo se reporta el footprint de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ThoxDecide-Mini | 2,70 B (declara 3,12 B) | 4096 | lfm-open-license-1.0 | Decision + chat en un solo fichero, GGUF, uso interno |
| LiquidAI/d1-3B | no disponible | no disponible | lfm-open-license-1.0 | Base sin entrenar; 0,695 held-out frente a 0,797 del derivado |
| LFM2.5-VL-3B | no disponible | no disponible | no disponible | Base de la que parte d1-3B; cifras de capacidad del proveedor |

No se dispone de datos de benchmarks comparables con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Estado del modelo: baseline documentado, no promocionado, privado y de uso interno exclusivo; no se ha realizado ni se implica una publicación pública.
- No alcanza varias barras preinscritas del programa: noul, score-exact, calibración, entropy-gap, smallest-sufficient y golden-battery.
- Idiomas: solo inglés (en); no se documenta soporte multilingüe.
- Contexto limitado a 4096 tokens en la configuración residente medida.
- La visión no está activa por defecto en Mini; los estados con imagen escalan a un asiento de host o Mesh.
- La licencia lfm-open-license-1.0 impone restricciones que deben revisarse antes de cualquier uso comercial; el repositorio la etiqueta como "other".
- Discrepancia entre los parámetros declarados en la model card (3,12 B) y los parámetros reales en safetensors (2,70 B).
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de decisión con escalado por confianza, el riesgo principal es la calibración imperfecta, que la propia evaluación señala como no superada.
- El modelo base no fue entrenado por Thox-ai; las cifras de capacidad del proveedor corresponden a Liquid AI.
- El despliegue medido depende de una build concreta de llama.cpp y de un host x86_64 de CPU; el silicio del dispositivo cambia la velocidad, no la contabilidad de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-Mini
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia: https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
