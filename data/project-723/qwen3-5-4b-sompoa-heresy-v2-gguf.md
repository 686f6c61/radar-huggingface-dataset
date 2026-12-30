# Project-723/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF

## Resumen

Qwen3.5-4B-SOMPOA-heresy-v2-GGUF es una colección de cuantizaciones GGUF estáticas del modelo MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2, una variante "abliterated" (también etiquetada como *heretic*, *uncensored* y *decensored*) derivada de Qwen3.5-4B. El repositorio lo publica el usuario Project-723, mientras que la model card indica que la cuantización la realiza mradermacher. El modelo base cuenta con 4.205.751.296 parámetros (~4,2 B) y está orientado a uso conversacional en inglés.

La relevancia de esta ficha es práctica: ofrece versiones GGUF listas para ejecutar en llama.cpp, Ollama o LM Studio, desde Q2_K (1,9 GB) hasta f16 (8,5 GB), además de complementos multimodales mmproj. Las etiquetas indican que se ha aplicado un proceso de "abliteration" para reducir los mecanismos de rechazo del modelo original, lo cual tiene implicaciones claras para producción (seguridad, sesgos y cumplimiento).

La información disponible es limitada: no se publican datos de arquitectura interna, longitud de contexto, composición del dataset de entrenamiento ni resultados de benchmarks en la documentación accesible. Esta ficha refleja únicamente lo que consta en los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (deriva de Qwen3.5-4B; detalles internos no publicados en la información disponible) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; complementos mmproj Q8_0 y f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (license_link apunta a Qwen/Qwen3.5-4B) |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base se distribuye en formato transformers/Hugging Face |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo: no se especifica si es un transformer denso, híbrido o MoE, ni el número de capas, heads o dimensión de embedding. Lo único confirmado es que el modelo base es MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2, que a su vez deriva de Qwen3.5-4B, y que las cuantizaciones GGUF se han generado con `quantize_version: 2` y `output_tensor_quantised: 1` (según los comentarios de la model card).

El sufijo *heresy* y las etiquetas *abliterated*, *heretic*, *uncensored* y *decensored* indican que el modelo base ha sido modificado mediante una técnica de abliteration (eliminación o atenuación de direcciones de activación asociadas al rechazo de contenido). No consta información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Tampoco hay detalles sobre innovaciones técnicas como decodificación especulativa o atención lineal. La model card menciona complementos `mmproj`, lo que sugiere capacidades multimodales en el modelo base, pero no se detallan.

## Capacidades

- Generación de texto conversacional en inglés (pipeline no disponible, tags: `conversational`).
- Etiquetado como "uncensored"/"decensored"/"abliterated": orientado a reducir rechazos en generación de contenido.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Posible soporte multimodal a través de los archivos `mmproj-Q8_0` y `mmproj-f16`, aunque no se detalla qué modalidades cubre.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Razonamiento multi-paso y modo "thinking": no disponible (la model card no menciona etiquetas think).
- Capacidades multilingües: limitadas a inglés según el campo `language`.

## Casos de uso

- Investigación en seguridad de IA: evaluar cómo la abliteration afecta a la tasa de rechazo y a la tendencia a generar contenido sensible, comparando el modelo con Qwen3.5-4B original.
- Generación creativa sin filtros editoriales: escritura de ficción o guiones donde el autor necesita control editorial total y el modelo no impone rechazos automáticos.
- Experimentos de red-teaming: ejecutar el modelo en local con llama.cpp para probar prompts adversarios y medir alineación.
- Prototipado de chatbots locales en inglés: gracias a las cuantizaciones Q4_K_M (2,8 GB) y Q5_K_M (3,2 GB), es viable en portátiles con GPU de 4-8 GB de VRAM.
- Redacción de contenido técnico especializado con vocabulario libre: cuando se requiere generar texto sobre temas delicados (seguridad ofensiva, química, derecho penal) sin bloqueos.
- Evaluación de cuantizaciones: comparar la degradación de calidad entre Q2_K y Q8_0 en tareas concretas usando el propio repositorio como banco de pruebas.
- Integración en pipelines de generación creativa offline: el formato GGUF permite incrustar el modelo en aplicaciones de escritorio sin dependencias en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): ~1,9 GB (Q2_K), ~2,8 GB (Q4_K_M), ~3,6 GB (Q6_K), ~4,6 GB (Q8_0), ~8,5 GB (f16). Añadir ~0,5-0,8 GB si se usa el complemento multimodal mmproj y el overhead de la ventana de contexto (no disponible).
- GPU recomendadas: cualquier GPU consumer moderna. Un RTX 3060 (12 GB) o RTX 4060 Ti (16 GB) ejecutan f16 con holgura; una RTX 4060 (8 GB) ejecuta Q8_0 y Q6_K; una GTX 1660 (6 GB) ejecuta Q4_K_M con contexto moderado.
- Cabe en GPU consumer: sí, en todas las cuantizaciones hasta Q8_0; f16 requiere al menos 10-12 GB efectivos con contexto.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, llama-cpp-python. Para el modelo base sin cuantizar: transformers.
- Latencia y throughput estimados: no disponible (depende de la GPU y de la cuantización; no hay datos publicados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-SOMPOA-heresy-v2-GGUF (este) | ~4,2 B | no disponible | Apache 2.0 | GGUF en HF | Variante abliterated, en inglés |
| MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2 (base) | ~4,2 B | no disponible | Apache 2.0 | HF (pesos completos) | Modelo del que derivan las cuantizaciones |
| mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF | ~4,2 B | no disponible | Apache 2.0 | GGUF imatrix en HF | Cuantizaciones ponderadas, alternativa de mayor calidad |
| Qwen/Qwen3.5-4B (original) | ~4 B | no disponible | Apache 2.0 | HF | Modelo alineado sin abliteration, referencia de comportamiento |

La comparativa se limita a estos cuatro por falta de datos de rendimiento publicados en la información disponible. No se pueden comparar benchmarks ni latencias de forma cuantitativa.

## Limitaciones y advertencias

- La abliteration elimina o atenúa los mecanismos de rechazo, lo que puede incrementar la generación de contenido dañino, sesgado o ilegal. No es un modelo recomendado para aplicaciones de cara al público sin filtros adicionales.
- Alto riesgo de alucinación: los modelos sin alineación fuerte tienden a afirmar contenido inventado con mayor seguridad. No hay benchmarks publicados que permitan cuantificarlo.
- Sesgos conocidos: hereda los del modelo Qwen3.5-4B original; no se han documentado evaluaciones de sesgo en la información disponible.
- Idioma: solo inglés declarado en el campo `language`. El rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Licencia Apache 2.0, compatible con uso comercial. No obstante, el modelo base del que deriva (Qwen3.5-4B) tiene su propia licencia; se recomienda revisar `license_link` antes de desplegar en producción.
- Algunos cuantizados de baja calidad (Q2_K, Q3_K_S, Q3_K_M) puede degradar notablemente la coherencia, especialmente en un modelo de 4 B parámetros. La model card advierte explícitamente sobre Q3_K_M ("lower quality").
- Tamaño del repositorio (39,7 GB) elevado para el tamaño del modelo; esto se debe a la multiplicidad de cuantizaciones incluidas. Descargar solo la cuantización deseada.
- No hay información publicada sobre longitud de contexto máxima fiable con cuantizaciones; asumir limitaciones estándar de la familia Qwen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Project-723/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Modelo base: https://huggingface.co/MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2
- Cuantizaciones imatrix (referencia de la model card): https://huggingface.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF
- Repositorio GGUF de referencia (desde el que se enlaza): https://huggingface.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Licencia del modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Página de resumen y descargas de mradermacher: https://hf.tst.eu/model#Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Solicitudes de cuantización (FAQ): https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
