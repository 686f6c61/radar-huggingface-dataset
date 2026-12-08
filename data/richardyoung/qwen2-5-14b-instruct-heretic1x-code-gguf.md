# richardyoung/Qwen2.5-14B-Instruct-heretic1x-code-GGUF

## Resumen

Qwen2.5-14B-Instruct-heretic1x-code-GGUF es una cuantización en formato GGUF del modelo richardyoung/Qwen2.5-14B-Instruct-heretic1x-code, un derivado de Qwen2.5-14B-Instruct de Alibaba sometido a un proceso de "abliteration" (eliminación de rechazos o *heretic*) y posteriormente ajustado para código. El autor de la ficha y de la cuantización es el usuario richardyoung, que publica el resultado bajo licencia Apache 2.0 y con acceso restringido (gated) en Hugging Face.

El modelo conserva la arquitectura transformer densa de Qwen2.5-14B, con 14.770.033.664 parámetros totales según los pesos en safetensors del modelo base, y está pensado para inferencia local mediante llama.cpp y Ollama, gracias a los ficheros GGUF con cuantización tipo imatrix. Su orientación es la investigación sobre modelos sin censura ("uncensored", "abliterated") y el uso conversacional en inglés.

Es relevante ahora porque combina tres tendencias del ecosistema abierto: la demanda de modelos de 14B ejecutables en hardware de consumo, el interés académico por técnicas de abliteration para estudiar el comportamiento de rechazo, y la distribución en GGUF que facilita su despliegue sin infraestructura dedicada. No obstante, la información pública disponible es muy limitada: no hay model card detallada, benchmarks ni documentación sobre el proceso de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer densa (derivada de Qwen2.5-14B) |
| Parámetros totales | 14.770.033.664 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el Qwen2.5-14B original soporta 32.768 tokens nativos, ampliable; no confirmado en este derivado) |
| Tipos de cuantización | GGUF con imatrix (variantes concretas no detalladas en la información disponible) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama); el modelo base en safetensors |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Tamaño del repositorio | 43,3 GB |
| Descargas | 370 |
| Fecha de creación | 2026-11-11 |
| Última actualización | 2026-12-07 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-14B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE), con 14.770 millones de parámetros. Sobre esa base, el autor aplicó un proceso de abliteration (etiquetado como "heretic1x") que modifica direcciones internas de activación para reducir la tendencia del modelo a rechazar peticiones, seguido de un ajuste orientado a código ("code").

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles del procedimiento de abliteration (capas intervenidas, método de cálculo de la dirección de rechazo, magnitud de la proyección). Tampoco se documenta el proceso de cuantización imatrix más allá de su presencia en los tags. Cualquier afirmación adicional sobre el entrenamiento sería especulativa.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-14B-Instruct.
- Generación y razonamiento sobre código, por el ajuste específico "code" del modelo base.
- Razonamiento general y matemáticas a nivel de un modelo de 14B (sin datos verificados en esta ficha).
- Reducción de rechazos: el proceso heretic/abliterated busca que el modelo responda a peticiones que el original rechazaría, con fines de investigación.
- Soporte de tool calling y function calling: probable por herencia de Qwen2.5-Instruct, pero no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Multilingüe: limitado a inglés según el campo de idiomas del repositorio.
- Sin visión ni audio: el modelo base es solo texto.
- Ejecutable en llama.cpp y Ollama gracias al formato GGUF.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo la abliteration afecta a las respuestas ante peticiones sensibles, comparando con el Qwen2.5-14B-Instruct original en experimentos controlados.
- Asistencia de código en local: con 14B parámetros y cuantización GGUF, puede desplegarse en una estación de trabajo para autocompletado, explicación y refactorización de código sin enviar datos a la nube.
- Prototipado de agentes conversacionales: su naturaleza instruct y su tamaño permiten construir demos de chatbots multi-turno en inglés con llama.cpp u Ollama en hardware de gama alta de consumo.
- Evaluación de cuantizaciones: los ficheros imatrix sirven para medir la degradación de calidad frente al modelo en safetensors en tareas de código y razonamiento.
- Generación de documentación técnica: el ajuste a código y el contexto amplio del Qwen2.5 original facilitan resumir repositorios y generar README o comentarios.
- Entorno de pruebas sin restricciones de contenido: útil en investigación de seguridad ofensiva y defensiva para analizar respuestas del modelo ante entradas adversarias, siempre dentro de un marco ético y legal.
- Fine-tuning posterior: al estar bajo Apache 2.0, puede servir como base para ajustes específicos de dominio en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para 14,77B parámetros, una cuantización Q4_K_M ronda los 9-10 GB; Q5_K_M en torno a 11-12 GB; Q8_0 aproximadamente 16 GB; FP16 completa unos 30 GB. Estas cifras son estimaciones por tamaño de parámetros, no medidas publicadas para este repositorio.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o Q5 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q4/Q5; A100 40/80 GB o H100 para FP16 y lotes grandes.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más usando cuantizaciones Q4; en 8 GB solo con cuantizaciones muy agresivas y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama (ambos referenciados en los tags), y potencialmente vLLM o TGI si se convierte a safetensors, aunque no está confirmado para este derivado.
- Latencia y throughput: no disponibles; dependerán de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-heretic1x-code-GGUF (este) | 14,77B | no disponible | Apache 2.0 | Gated, GGUF | Abliterated + code, solo inglés |
| Qwen2.5-14B-Instruct | 14,77B | 32.768 tokens | Apache 2.0 | Público, safetensors/GGUF | Modelo original alineado, multilingüe |
| Qwen2.5-Coder-14B-Instruct | 14,77B | 32.768 tokens | Apache 2.0 | Público | Especializado en código, alineado |
| Mistral-Nemo-Instruct-2407 | 12B | 128.000 tokens | Apache 2.0 | Público | Alternativa europea con contexto muy largo |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Sin model card detallada: no hay documentación sobre el proceso de abliteration, datos de entrenamiento ni evaluación, lo que dificulta validar su comportamiento.
- Riesgo de contenido dañino: al eliminar rechazos, el modelo puede producir respuestas inapropiadas, ofensivas o peligrosas; no es apto para producción orientada al usuario final sin filtros adicionales.
- Alucinación: como todo LLM de 14B, puede inventar hechos, APIs o referencias; requiere verificación en tareas de código y documentación.
- Idioma: solo se declara inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Contexto: no se confirma la longitud de contexto efectiva en este derivado; las cuantizaciones GGUF pueden requerir ajustes de RoPE para contextos largos.
- Licencia: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario; conviene revisar las condiciones de acceso del repositorio gated.
- Fecha de creación futura (2026): la información del repositorio debe tratarse con cautela y verificarse en la fuente original.
- Sin benchmarks: no hay evidencia pública de su rendimiento frente al Qwen2.5-14B-Instruct original.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-14B-Instruct-heretic1x-code-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen2.5-14B-Instruct-heretic1x-code
- Referencia arXiv indicada en los tags: arxiv:2612.06691 (no verificada en la información disponible)
- Qwen2.5-14B-Instruct (origen): https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
