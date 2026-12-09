# Veirded/SLLM-0.8-Small

## Resumen

SLLM 0.8 Small es un modelo de lenguaje de escala experimental desarrollado por Veirded, con 4.992.768 parámetros (aproximadamente 5 millones). Se trata del miembro de mayor tamaño de la familia SLLM 0.8, que también incluye SLLM 0.8 Mini con unos 2,5 millones de parámetros. El modelo está diseñado como banco de pruebas para investigar cuánto conocimiento puede adquirir una red neuronal muy pequeña en dominios acotados: aritmética, conocimiento general, conversación, identidad, nociones básicas de medicina, ciencia y honestidad.

La arquitectura es un transformer denso de 4 capas con anchura oculta de 288, 6 cabezas de atención de 48 dimensiones cada una y una anchura de feed-forward de 1.056. El vocabulario es de 4.096 tokens y la longitud de contexto es de solo 166 tokens, lo que lo sitúa en la categoría de modelos de juguete para inferencia local en CPU.

Su relevancia es fundamentalmente docente y de investigación: permite reproducir el ciclo completo de entrenamiento, evaluación y despliegue en hardware de consumo, y sirve como referencia para estudiar el comportamiento de modelos sub-10M en tareas controladas. No está pensado para uso en producción ni para aplicaciones del mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (4 capas, 6 cabezas de atencion, hidden 288, FFN 1056) |
| Parametros totales | 4.992.768 (~5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 166 tokens |
| Tipos de cuantizacion | no disponible (evaluado en FP32; repo sin pesos GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4 capas con anchura oculta de 288, 6 cabezas de atención (48 dimensiones por cabeza) y una anchura de feed-forward de 1.056. El vocabulario es de 4.096 tokens y el contexto máximo es de 166 tokens. La evaluación se realizó en FP32. No se documenta el uso de técnicas como decodificación especulativa, atención lineal, MoE o SSM.

El entrenamiento se realizó sobre un dataset local de 360.847 ejemplos y 12.470.822 tokens tokenizados para este modelo. La composición declarada incluye aritmética, preguntas y respuestas generales, honestidad, conversaciones, identidad, nociones básicas de medicina y ciencia. No se especifica en la información disponible si se aplicaron fases de RLHF, DPO o ajuste por instrucciones, ni la composición exacta por dominio del corpus.

## Capacidades

- Generación de texto en inglés a partir de prompts cortos.
- Aritmética básica y respuestas a preguntas generales dentro de dominios acotados.
- Conversación de un solo turno: cada mensaje es independiente y no se conserva memoria entre turnos.
- Respuestas de identidad y "honestidad" (declarar desconocimiento) según la evaluación SLLM-Bench-002.
- Nociones elementales de medicina y ciencia.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- Multilingüe: no; solo inglés.
- Inferencia offline en CPU mediante el script `chat.py` incluido en el repo.

## Casos de uso

- Docencia sobre entrenamiento de LLM: permite reproducir el pipeline completo (tokenización, entrenamiento, evaluación, despliegue) en un portátil, dado su tamaño de 5M parámetros y su licencia MIT.
- Investigación sobre currículos de datos: sirve para estudiar cómo la composición del dataset (aritmética, ciencia, honestidad) afecta al rendimiento por dominio en modelos muy pequeños.
- Pruebas de evaluación controlada: el benchmark SLLM-Bench-002 (100 preguntas, 8 materias, corrección manual) es un banco reproducible para comparar variantes del modelo o del dataset.
- Inferencia local en CPU sin GPU: el modelo corre offline en equipos modestos, útil para demos educativas o entornos sin acelerador.
- Estudio de alucinación y coherencia en modelos sub-10M: sus fallos (repetición, incoherencia) son un caso de estudio para técnicas de detección y mitigación.
- Base para ablaciones de arquitectura: con 4 capas y 288 de anchura, es un punto de partida barato para experimentar con variaciones de atención, normalización o tokenizador.
- No se recomienda para atención al cliente, generación de código, agentes ni ningún uso en producción.

## Benchmarks y rendimiento

Resultados publicados en SLLM-Bench-002 (100 preguntas, 8 materias, corrección manual, decodificación greedy, hasta 96 tokens nuevos, contexto nuevo por pregunta):

| Materia | Puntuacion |
|---|---:|
| Matematicas | 50% |
| Conocimiento general | 50% |
| Honestidad | 62,5% |
| Conversacion e identidad | 46,9% |
| Nociones basicas de medicina | 20% |
| Ciencia | 50% |
| Fisica | 33,3% |
| Razonamiento de sentido comun | 4,2% |
| **Global** | **40,5%** |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (5M parámetros × 4 bytes ≈ 20 MB de pesos, más activaciones y overhead del runtime). Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Funciona en RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3050, etc.) e incluso en Raspberry Pi.
- Opciones de despliegue: el repo proporciona `chat.py` con PyTorch y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El contexto de 166 tokens limita el uso de frameworks de serving orientados a producción.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, la latencia en CPU debería ser de milisegundos por token, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SLLM 0.8 Small | ~5M | 166 | MIT | Hugging Face | Benchmark propio, 40,5% global |
| SLLM 0.8 Mini | ~2,5M | no disponible | MIT | Hugging Face | Miembro menor de la misma familia |
| TinyStories / modelos sub-10M | ~1-10M | variable | variable | Hugging Face | Modelos de juguete para investigación; sin comparación directa publicada |

No se dispone de comparaciones con modelos de la misma categoría en benchmarks estándar en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento y aritmética muy limitados: 40,5% global en SLLM-Bench-002 y 4,2% en razonamiento de sentido común.
- Riesgo alto de respuestas incorrectas, repetitivas o incoherentes, según reconoce la propia model card.
- Contexto de solo 166 tokens: no admite conversaciones multi-turno ni documentos largos.
- Solo inglés; sin capacidades multilingües.
- Sin tool calling, sin agentes, sin browsing ni recuperación externa.
- Sin memoria entre mensajes: el historial depende de la aplicación de inferencia.
- Licencia MIT: permite uso comercial, pero el modelo no es apto para producción por sus limitaciones de calidad.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre un dataset local no descrito en detalle, pueden aparecer sesgos no caracterizados.
- Fecha de creación en Hugging Face (2026-12-06) y estado "experimental": tratar como artefacto de investigación, no como modelo estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Veirded/SLLM-0.8-Small
- Modelo hermano SLLM 0.8 Mini: https://huggingface.co/Veirded/SLLM-0.8-Mini
- Perfil del autor: https://huggingface.co/Veirded
- Python 3.13 (requisito de ejecución): https://www.python.org/downloads/
