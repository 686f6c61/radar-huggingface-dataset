# reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF

## Resumen

Qwen3.5-2B-CyberSec-GGUF es la exportación en formato GGUF del checkpoint ajustado por instrucciones reaperdoesntknow/Qwen3.5-2B-CyberSec, un modelo de 2B parámetros (~1.942 millones de pesos totales según metadatos del Hub) especializado en ciberseguridad mediante ajuste fino sobre el Trendyol Cybersecurity Instruction Tuning Dataset. El autor, reaperdoesntknow, publica esta variante cuantizada para inferencia local con runtimes compatibles con llama.cpp (llama.cpp, Ollama y derivados).

El modelo parte de la familia Qwen3.5-2B (registrada como upstream en unsloth/Qwen3.5-2B) y se distribuye bajo licencia Apache-2.0. Su relevancia práctica radica en que ofrece una alternativa ligera (1,31 GB en Q4_K_M) para ejecutar un asistente conversacional de temática de seguridad en CPU o GPU de consumo, sin depender de APIs externas. El repositorio acumula 25.506 descargas y contiene builds BF16 (3,90 GB), Q8_0 (2,08 GB) y Q4_K_M (1,31 GB), además de un proyector multimodal BF16 sin validación documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 1.942.653.248 (~1,94B) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

La información disponible indica que el checkpoint deriva de la familia Qwen3.5-2B y que ha sido ajustado por instrucciones (instruction tuning) sobre el Trendyol Cybersecurity Instruction Tuning Dataset. La model card menciona que la configuración del modelo fuente incluye componentes de visión, y el repositorio incluye un fichero proyector BF16 (`Qwen3.5-2B.BF16-mmproj.gguf`), aunque el autor advierte explícitamente de que no existe una prueba de humo multimodal documentada.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se documenta el proceso de cuantización empleado más allá de los formatos listados.

## Capacidades

- Generación de texto conversacional en el dominio de ciberseguridad (instrucciones, explicaciones, procedimientos).
- Ajuste por instrucciones orientado a preguntas y respuestas técnicas de seguridad.
- Ejecución local con llama.cpp y Ollama mediante los ficheros GGUF publicados.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Posible soporte multimodal por la presencia del proyector BF16, no verificado ni documentado.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido ni capacidades multilingües específicas.

## Casos de uso

- Evaluación cualitativa local del checkpoint: comparar las salidas de BF16, Q8_0 y Q4_K_M en un mismo conjunto de preguntas de seguridad para medir la degradación por cuantización.
- Asistente de consulta en entornos aislados: desplegar el GGUF en una máquina sin conexión para responder dudas sobre conceptos de seguridad (CVE, hardening, análisis de logs) sin enviar datos a APIs externas.
- Formación y laboratorios: usar el modelo en aulas o entornos de prácticas para generar explicaciones de vulnerabilidades y ejercicios guiados, siempre con revisión humana.
- Prototipado de chatbots temáticos: integrar el modelo mediante Ollama (`ollama run hf.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF:Q4_K_M`) para validar flujos conversacionales antes de pasar a modelos mayores.
- Generación de borradores de documentación de seguridad: redactar checklists, resúmenes de políticas o notas de remediación que luego revisa un analista.
- Experimentación en CPU o GPU de consumo: ejecutar el modelo en portátiles o estaciones sin GPU dedicada gracias al tamaño reducido de Q4_K_M (1,31 GB).
- Comparación de linajes: evaluar cómo el ajuste fino sobre el dataset de Trendyol modifica el comportamiento del Qwen3.5-2B base en tareas de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que esta release GGUF no incluye informes de benchmark, regresión ni evaluación de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,5-2 GB con Q4_K_M (1,31 GB de pesos), ~2,5 GB con Q8_0 (2,08 GB) y ~4,5-5 GB con BF16 (3,90 GB), añadiendo overhead de contexto KV.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para Q4_K_M (GTX 1650, RTX 3050, RTX 4060); ≥6 GB para Q8_0; ≥8 GB para BF16 (RTX 3060, RTX 4070). En servidor, A100/H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: sí, en todas las gamas medias y altas con Q4_K_M; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF:Q4_K_M --jinja`), Ollama (`ollama run hf.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF:Q4_K_M`), y otros runtimes compatibles con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec-GGUF | ~1,94B | No disponible | Apache-2.0 | GGUF | Ajuste en ciberseguridad, cuantizado |
| Qwen3.5-2B (base) | ~2B | No disponible | Apache-2.0 | safetensors/GGUF | Modelo base sin ajuste específico |
| Qwen3.5-2B-CyberSec | ~1,94B | No disponible | Apache-2.0 | safetensors | Checkpoint fuente sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes ni de otros modelos de ciberseguridad de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La cuantización puede alterar la calidad y el comportamiento respecto al checkpoint fuente; no hay informe de regresión publicado.
- No existe benchmark, evaluación de seguridad ni prueba multimodal documentada en esta release.
- Las instrucciones de seguridad generadas pueden ser incorrectas, inseguras o de doble uso; no ejecutar comandos generados sin revisión y aislamiento.
- No debe usarse como control de seguridad autoritativo ni como tomador de decisiones.
- El soporte multimodal es incierto: hay proyector BF16 pero sin verificación documentada de formato de prompt, versión de runtime ni ruta de imagen.
- Idiomas soportados no documentados; el dataset de ajuste (Trendyol) sugiere posible sesgo hacia turco e inglés, pero no está confirmado.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre idoneidad en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Checkpoint fuente: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Modelo base upstream: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de ajuste: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Colección del autor: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
