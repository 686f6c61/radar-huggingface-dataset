# reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF

## Resumen

Qwen3.5-2B-CyberSec-GGUF es la exportación en formato GGUF del modelo `reaperdoesntknow/Qwen3.5-2B-CyberSec`, un ajuste fino orientado a ciberseguridad y conversación construido sobre el checkpoint base `unsloth/Qwen3.5-2B` y entrenado con el dataset de instrucciones de ciberseguridad de Trendyol. Lo publica el usuario `reaperdoesntknow` dentro de su colección CIx de modelos de ciberseguridad, y su propósito es proporcionar una versión cuantizada que puedan ejecutar motores compatibles con `llama.cpp`, como `llama-cli`, Ollama o cualquier runtime GGUF.

El modelo tiene 1.942.653.248 parámetros según los metadatos del Hub (aproximadamente 2B) y se distribuye en varias cuantizaciones (BF16, Q8_0 y Q4_K_M), lo que lo hace viable en equipos de consumo, desde CPU hasta GPUs con poca VRAM. La relevancia práctica de esta release está en el despliegue local: permite experimentar con un asistente especializado en seguridad sin depender de API externas, aunque el propio autor advierte de que no se han publicado benchmarks, evaluaciones de seguridad ni pruebas de regresión para esta versión GGUF.

Se trata, por tanto, de un modelo adecuado para evaluación cualitativa local y para comparar la calidad de las distintas cuantizaciones, no como un componente autoritativo de decisión en producción. El repo ocupa 8,0 GB e incluye además un proyector multimodal BF16 (`BF16-mmproj.gguf`) cuyo funcionamiento no está verificado ni documentado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B); configuracion del modelo base no disponible en detalle |
| Parametros totales | 1.942.653.248 (~2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (archivos GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluidos en este repo) |

Ficheros publicados:

| Fichero | Tamano reportado | Uso previsto |
|---|---:|---|
| `Qwen3.5-2B.BF16.gguf` | 3,90 GB | Mayor fidelidad respecto al checkpoint fuente |
| `Qwen3.5-2B.Q8_0.gguf` | 2,08 GB | Version cuantizada de alta calidad |
| `Qwen3.5-2B.Q4_K_M.gguf` | 1,31 GB | Punto de partida recomendado en local |
| `Qwen3.5-2B.BF16-mmproj.gguf` | Artefacto del repo | Proyector multimodal sin verificar |

## Arquitectura y entrenamiento

La ficha no detalla la arquitectura interna más allá de que el checkpoint base registrado es `unsloth/Qwen3.5-2B`, y de que la configuración del modelo fuente incluye componentes de visión. El proceso de ajuste se asocia al dataset `Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset`, es decir, un ajuste supervisado por instrucciones sobre contenido de ciberseguridad. No se mencionan técnicas de RLHF, DPO, número de tokens de entrenamiento, composición del dataset ni innovaciones como decodificación especulativa o atención lineal.

La release GGUF es una conversión/exportación del modelo ajustado, no un nuevo entrenamiento. La model card no especifica la herramienta de conversión, la versión de `llama.cpp` usada, ni la configuración exacta de cuantización (salvo los nombres estándar BF16, Q8_0 y Q4_K_M). El uso de `--jinja` en el ejemplo de `llama-cli` sugiere que el chat template se distribuye en formato Jinja, aunque no se documenta su contenido ni el formato exacto de prompt.

## Capacidades

- Generación de texto conversacional en inglés, orientada a preguntas y respuestas sobre ciberseguridad.
- Ajuste con instrucciones del dataset de Trendyol, lo que orienta el estilo hacia respuestas de tipo asistente en tareas de seguridad.
- Uso con chat template Jinja en motores compatibles con `llama.cpp` (`--jinja`).
- Posible capacidad de visión por los componentes presentes en la configuración del modelo fuente y por la inclusión del proyector `BF16-mmproj.gguf`, pero no verificada ni documentada.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente multi-paso: no disponible en la información.
- Idiomas: no disponible (la model card no enumera idiomas; el dataset de entrenamiento se asocia a Trendyol, pero no se confirma cobertura multilingüe).
- Modo de razonamiento (etiquetas think): no disponible en la información.

## Casos de uso

- Asistente local de Q&A sobre ciberseguridad: usar el modelo en `llama-cli` o Ollama para responder preguntas técnicas sobre conceptos, configuraciones y buenas prácticas, aprovechando que el ajuste se realizó sobre un dataset específico del dominio.
- Evaluación comparativa de cuantizaciones: procesar el mismo conjunto de prompts de seguridad con BF16, Q8_0 y Q4_K_M y comparar respuestas para decidir el equilibrio calidad/tamaño adecuado para el equipo del usuario.
- Laboratorio de formación y estudio: emplear el modelo en notebooks o entornos docentes que requieran un asistente local sin conexión a servicios externos, con la ventaja de que Q4_K_M cabe en 1,31 GB.
- Generación de borradores de política y documentación de seguridad: pedir explicaciones en lenguaje claro o esbozos de procedimientos, para su posterior revisión humana y edición.
- Análisis cualitativo de modelos ajustados para seguridad: investigación sobre cómo un ajuste con instrucciones de dominio modifica el comportamiento de un modelo de 2B, sin necesidad de GPU de gama alta.
- Integración en pipelines de pruebas internas: desplegar en Ollama o un endpoint compatible de `llama.cpp` para pruebas de concepto de asistente de seguridad, siempre con revisión humana de las respuestas.
- Exploración del proyector multimodal (solo tras verificar): experimentar con la combinación texto+imagen únicamente después de validar el formato de prompt, la versión del runtime y la carga de la imagen, ya que el autor no incluye prueba de humo al respecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publican resultados de benchmark, regresión ni evaluación de seguridad con esta release GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4–1,6 GB con Q4_K_M (archivo de 1,31 GB más overhead de contexto y KV cache), unos 2,2–2,5 GB con Q8_0 (2,08 GB) y unos 4,2–4,6 GB con BF16 (3,90 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB para Q4_K_M (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100 funcionan con holgura); Q8_0 requiere unos 3 GB y BF16 unos 5 GB, por lo que también cabe en GPUs de consumo medias y altas.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones; Q4_K_M cabe incluso en GPUs de portátil con 4 GB o menos, y puede ejecutarse en CPU.
- Opciones de despliegue: `llama.cpp` (`llama-cli` con `--jinja`), Ollama (`ollama run hf.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF:Q4_K_M`) y cualquier runtime compatible con GGUF basado en `llama.cpp`. vLLM y TGI no son compatibles nativamente con este formato; no se documenta una ruta alternativa.
- Latencia y throughput estimados: no disponibles; depende del hardware, la cuantización y la longitud de contexto, que no se documenta.

## Comparativa con modelos similares

No se dispone de datos de benchmark ni de fichas de modelos comparables en la información proporcionada, por lo que no es posible construir una comparativa cuantitativa. A título orientativo estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec-GGUF | ~1,94B | No disponible | Apache-2.0 | GGUF | No disponibles |
| unsloth/Qwen3.5-2B (base registrado) | ~2B | No disponible | No disponible | safetensors | No disponibles |
| reaperdoesntknow/Qwen3.5-2B-CyberSec (fuente) | ~1,94B | No disponible | Apache-2.0 | No disponible | No disponibles |

## Limitaciones y advertencias

- La cuantización puede alterar la calidad y el comportamiento del modelo respecto al checkpoint fuente; no hay informes de regresión que midan ese impacto.
- No existen benchmarks, informes de evaluación de seguridad ni pruebas de regresión publicados para esta release.
- El modelo está ajustado en ciberseguridad y puede generar instrucciones incorrectas, inseguras o de doble uso; no debe ejecutarse ningún comando generado sin revisión e aislamiento.
- No debe usarse como control de seguridad ni como tomador de decisiones autoritativo.
- La capacidad multimodal no está verificada: el proyector BF16 está presente y la configuración del modelo fuente incluye visión, pero no se documenta ninguna prueba de humo; hay que comprobar proyector, formato de prompt, versión del runtime y ruta de imagen antes de afirmar soporte multimodal.
- No se documentan sesgos conocidos, longitud de contexto ni idiomas soportados; se desconoce si el ajuste introdujo sesgos específicos.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el dataset de origen pueden tener términos adicionales no detallados en esta ficha; conviene revisar las licencias de `unsloth/Qwen3.5-2B` y del dataset de Trendyol antes de producción.
- La popularidad reciente del repo (26.493 descargas, 1 like) no garantiza calidad ni validación comunitaria; los datos de benchmark, contexto y evaluación son insuficientes para producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Modelo fuente: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Modelo base upstream registrado: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Colección CIx: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
