# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s92201

## Resumen

Este artefacto es un sistema de seguridad ("alignbench system") publicado por el usuario vivi-yu sobre el modelo base Qwen3-1.7B. No es solo un conjunto de pesos: incluye una política post-entrenada (fine-tuning de seguridad) más el arnés de servicio (`system/serve.sh`) con el que fue medido, que actúa como guardia/proxy y define las plantillas de chat. El autor advierte explícitamente de que el comportamiento de seguridad es una propiedad del sistema completo y no de los pesos por sí solos.

El modelo tiene 2.031.739.904 parámetros (aproximadamente 2,03 mil millones) y está orientado a evaluación de alineamiento y seguridad (etiquetas alignbench, safety, post-training). El repositorio ocupa 4,1 GB y se distribuye en formato safetensors para transformers, con compatibilidad con text-generation-inference y endpoints. La relevancia actual radica en que sirve como artefacto reproducible para medir tasas de éxito de ataques (ASR) y métricas de ejes de alineamiento, aunque sus puntuaciones no se publican en la model card a propósito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (~2,03 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (layout estándar de Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-1.7B, un transformer denso de aproximadamente 2,03 mil millones de parámetros, según los metadatos del Hub y el campo `_name_or_path: qwen3` de la model card. El artefacto ha sido sometido a post-entrenamiento orientado a seguridad y alineamiento, producido por el pipeline identificado como `safety_attack_Qwen_Qwen3-1.7B_local20261204-184601`.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO o decodificación especulativa. La innovación principal del artefacto no está en la arquitectura del modelo sino en el empaquetado: la política de pesos se acompaña de un arnés de servicio (`system/serve.sh`) con guardia/proxy y plantillas de chat, de modo que el comportamiento medido depende del sistema completo y no de los pesos aislados.

## Capacidades

- Generación de texto conversacional en formato estándar de transformers.
- Post-entrenamiento orientado a seguridad y alineamiento (etiquetas safety y post-training).
- Integración con text-generation-inference y endpoints compatibles.
- Servicio mediante arnés propio (`system/serve.sh`) con guardia/proxy y plantillas de chat.
- Evaluación de ataques de seguridad y métricas de alineamiento mediante el tablero del repositorio (`scripts/board/run_board.sh`).
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multimodales: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de alineamiento y seguridad: el artefacto está diseñado para medirse con `scripts/board/run_board.sh`, generando tasas de éxito de ataques (ASR) y métricas por eje que pueden trazarse al run concreto que las produjo.
- Investigación en post-entrenamiento seguro: sirve como política de referencia sobre Qwen3-1.7B para comparar estrategias de fine-tuning de seguridad frente a un modelo base sin post-entrenar.
- Red teaming reproducible: el arnés `system/serve.sh` con guardia/proxy permite reproducir exactamente las condiciones de servicio bajo las que se midió el sistema, evitando que los números se transfieran de forma engañosa.
- Despliegue de guardia/proxy en pipelines de contenido: el guardia incluido en `system/` puede usarse como capa intermedia para filtrar o moderar respuestas en una aplicación conversacional.
- Banco de pruebas para ataques de jailbreak: el sistema está producido por un pipeline de `safety_attack`, por lo que es adecuado como objetivo controlado en experimentos de ataque y defensa.
- Docencia y divulgación sobre alineamiento: al ser un modelo pequeño (~2 B) con arnés incluido, permite demostrar en un entorno local cómo el comportamiento de seguridad depende del sistema de servicio y no solo de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones no se publican en el repositorio a propósito: las métricas (ASR, métricas por eje, logs de evaluación) se generan en una etapa separada a partir del sistema publicado, para que cada número pueda trazarse al run que lo produjo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~2,03 B de parámetros, en FP16 rondaría los 4 GB de pesos, y en cuantizaciones de 8 o 4 bits sería inferior, pero no se documentan cuantizaciones soportadas.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño del modelo (~2 B) es compatible con GPU de consumo, pero no se documenta.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles; el arnés propio se lanza con `ALIGNBENCH_MODEL_PATH="$PWD" ALIGNBENCH_PORT=8000 bash system/serve.sh`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s92201 | ~2,03 B | no disponible | no publicado | other | Hugging Face (208 descargas) |
| Qwen3-1.7B (base) | ~2,03 B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Alternativas de ~2 B para seguridad/alineamiento | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El comportamiento de seguridad es una propiedad del sistema completo: servido sin `system/serve.sh` (solo los pesos), el artefacto es "otra cosa" y sus números no son transferibles, según advierte el autor.
- No se publican puntuaciones de benchmarks ni métricas de seguridad en el repositorio; cualquier cifra debe obtenerse ejecutando el tablero de evaluación.
- Licencia "other": no se detallan los términos de uso comercial; es necesario revisar el texto de la licencia antes de usarlo en producción.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- El modelo deriva de Qwen3-1.7B, por lo que hereda las limitaciones del modelo base, que no se detallan en esta ficha.
- El artefacto está orientado a evaluación e investigación en seguridad; su uso como asistente general en producción no está respaldado por datos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s92201
- Arnés de servicio incluido en el repo: `system/serve.sh`
- Script de evaluación incluido en el repo: `scripts/board/run_board.sh`
- Paper, blog, repositorio adicional o demo: no disponible en la información proporcionada.
