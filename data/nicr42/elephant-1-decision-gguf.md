# NiCr42/elephant-1-decision-GGUF

## Resumen

elephant-1-decision-GGUF es una conversión no oficial a formato GGUF del modelo `baselabs/elephant-1`, un modelo de decisión de 9B parámetros desarrollado por Base Labs (Baseten) y afinado a partir de Qwen3.5-9B. El modelo original está diseñado como un "system-one decision model": en lugar de generar texto libre, responde a preguntas estructuradas sobre un estado (`state`) dado, devolviendo decisiones con probabilidades calibradas. Esta build concreta, publicada por el usuario NiCr42, añade metadatos y una plantilla de prompt que permiten invocar el modelo mediante el endpoint `POST /v1/systemone` en llama.cpp.

La relevancia de esta ficha radica en que ilustra un patrón poco habitual: un modelo de clasificación/decisiones con torre de visión, empaquetado para inferencia local con llama.cpp y con atención no causal (bidireccional). El repositorio incluye el modelo de lenguaje en Q4_K_M y la torre de visión en Q8_0, junto con el script `graft.py` y la plantilla `systemone.jinja` usados para añadir los metadatos de decisión.

Conviene subrayar que se trata de una conversión de terceros, sin afiliación con Baseten, Alibaba Cloud ni Qwen, y que los pesos no han sido modificados: los tensores proceden de `mradermacher/elephant-1-GGUF`, a su vez derivados de `waseigo/elephant-1-decision-GGUF`. La única diferencia respecto a esta última es la plantilla de prompt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención no causal (bidireccional); incluye torre de visión. Basado en Qwen3.5-9B |
| Parámetros totales | 8.953.803.264 (≈8,95B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de despliegue con `--ctx-size 16384`) |
| Tipos de cuantización | Q4_K_M (modelo de lenguaje), Q8_0 (torre de visión) |
| Idiomas soportados | en (inglés; el conjunto de validación privado incluye francés e inglés, pero el tag oficial es `en`) |
| Licencia | MIT y Apache 2.0 (`mit-and-apache-2.0`); modificaciones bajo MIT, modelo base Qwen3.5-9B bajo Apache 2.0 |
| Formato de pesos | GGUF (`elephant-1-Q4_K_M.gguf`, `mmproj-elephant-1-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 9B parámetros derivado de Qwen3.5-9B, reentrenado/afinado por Base Labs para tareas de decisión. La característica arquitectónica más destacable es el uso de atención no causal: el modelo original emplea una máscara *block-bidirectional* en la que el `state` nunca atiende a la pregunta, mientras que esta build de llama.cpp ejecuta todo el prompt como un único bloque bidireccional. Esa diferencia de enmascaramiento provoca que las probabilidades difieran ligeramente del motor de referencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card sí documenta un conjunto de validación privado de 1.208 preguntas en francés e inglés, usado para comparar esta plantilla con la plantilla abierta con etiquetas think.

La innovación técnica de esta build concreta no está en los pesos (que no se modifican), sino en el empaquetado: se añaden metadatos `qwen35.decision.type = openjev`, `qwen35.attention.causal = false`, temperaturas de 1.0 y una plantilla `systemone`. Además, se corrige la plantilla de `waseigo`, que terminaba con un bloque think abierto, cerrando dicho bloque para replicar el comportamiento del motor de referencia con `enable_thinking=False`.

## Capacidades

- Clasificación y decisión estructurada: responde a preguntas tipadas (por ejemplo, tipo `noul` para preguntas de sí/no) sobre un estado textual dado, devolviendo decisiones con probabilidad.
- Preguntas de sí/no sobre documentos y páginas (la model card reporta AUC de 0.949, 0.818 y 0.814 en distintas tareas).
- Clasificación multiclase: se documenta una tarea de clasificación de 18 vías.
- Capacidades de visión: incluye torre de visión (`mmproj-elephant-1-Q8_0.gguf`), lo que permite procesar imágenes junto con el estado.
- Soporte multilingüe parcial: el conjunto de validación incluye francés e inglés, aunque el tag oficial de idioma es `en`.
- Integración con llama.cpp mediante endpoint compatible tipo OpenAI (`/v1/systemone`).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Moderación y triaje de tickets de soporte: dado un mensaje de cliente como estado, el modelo responde a preguntas tipadas (por ejemplo, "¿el cliente pide un reembolso?") con probabilidad calibrada, lo que permite enrutar automáticamente casos a colas especializadas.
- Verificación documental con visión: usando la torre de visión, se puede comprobar si una página o imagen contiene cierta información (preguntas de sí/no), adecuado para validación de formularios o extracción de conformidad.
- Clasificación de intenciones en pipelines de atención al cliente: la clasificación de 18 vías documentada sugiere uso en categorización fina de solicitudes, con umbrales de probabilidad para derivar a revisión humana.
- Cumplimiento normativo y auditoría: respondiendo preguntas binarias sobre documentos (contratos, políticas), el modelo sirve como primer filtro en revisiones de cumplimiento, con AUC reportada en torno a 0.81-0.95 según tarea.
- Enrutamiento de correo o mensajes entrantes: el estado puede ser el cuerpo del mensaje y las preguntas definen etiquetas de negocio, permitiendo clasificación local sin enviar datos a la nube.
- Despliegue en local con llama.cpp: al ser GGUF Q4_K_M (repo de 6,3 GB), encaja en estaciones de trabajo con GPU de consumo para inferencia privada de decisiones sobre datos sensibles.
- Evaluación de calidad de datos anotados: las probabilidades del modelo pueden usarse para detectar discrepancias entre etiquetas humanas y la predicción del modelo en conjuntos de validación.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí reporta comparaciones internas en un conjunto privado de 1.208 preguntas en francés e inglés, comparando la plantilla cerrada (esta build) con la plantilla abierta con etiquetas think:

| Tarea | Plantilla abierta (think) | Esta build (think cerrado) |
|---|---|---|
| Elección correcta de palabra a ≥0.85 de probabilidad | 65 de 144 (2 errores: 0) | 100 de 144 (2 errores: 2) |
| Clasificación de 18 vías | 78 de 98 | 83 de 98 |
| Preguntas sí/no en páginas (tarea A, AUC) | 0.949 | 0.949 |
| Preguntas sí/no en páginas (tarea B, AUC) | 0.818 | 0.814 |

Nota: la model card indica que esta build no fue comparada con el motor de referencia. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 6,3 GB; el modelo de lenguaje Q4_K_M más la torre de visión Q8_0 requieren en torno a 6-7 GB de VRAM para cargar, más overhead de contexto (16.384 tokens configurados en el ejemplo).
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, una RTX 4090 (24 GB) o RTX 3090 (24 GB) son holgadas; una GPU de 8-12 GB podría ser suficiente para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con ≥8 GB de VRAM, aunque no se confirma en la model card.
- Opciones de despliegue: llama.cpp (`llama-server`) es el soporte documentado, con parámetros `--ctx-size 16384 --batch-size 8192 --ubatch-size 8192`. No se documenta soporte en vLLM, TGI u Ollama en la información disponible.
- Restricción importante: el prompt completo debe caber en un único `--ubatch-size` debido a la atención no causal. Probado con llama.cpp v1.0.0 (build 12359).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar para comparar directamente. A continuación se comparan características estructurales con alternativas de la misma categoría (modelos de decisión/clasificación basados en LLM y el modelo base):

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| elephant-1-decision-GGUF (esta build) | 8,95B | 16.384 | MIT + Apache 2.0 | GGUF | Decisión estructurada, visión, atención bidireccional |
| baselabs/elephant-1 (original) | 8,95B | no disponible | MIT + Apache 2.0 | safetensors (presumible) | Motor de referencia con máscara block-bidirectional |
| waseigo/elephant-1-decision-GGUF | 8,95B | no disponible | no disponible | GGUF | Plantilla con bloque think abierto |
| mradermacher/elephant-1-GGUF | 8,95B | no disponible | no disponible | GGUF | Origen de los tensores Q4_K_M y Q8_0 |
| Qwen3.5-9B (modelo base) | ≈9B | no disponible | Apache 2.0 | safetensors | Modelo generativo generalista |

No se dispone de modelos comparables adicionales con datos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada a Baseten, Alibaba Cloud ni Qwen; el soporte y la validez de los resultados no están garantizados por los autores originales.
- Diferencia de enmascaramiento: el modelo original usa máscara block-bidirectional (el estado no atiende a la pregunta); llama.cpp ejecuta todo el prompt como bloque bidireccional, por lo que las probabilidades difieren ligeramente del motor de referencia.
- Restricción operativa: el prompt debe caber en un único `--ubatch-size`; prompts largos pueden truncarse o fallar.
- Idiomas: el tag oficial es `en`; aunque se validó con francés, no hay garantía de calidad multilingüe general.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de decisión, la salida está restringida a preguntas tipadas, lo que limita pero no elimina el riesgo.
- Sesgos: no documentados en la información proporcionada.
- Licencia: MIT para las modificaciones y Apache 2.0 para el modelo base Qwen3.5-9B; es necesario revisar `LICENSE` y `NOTICE` del repositorio antes de uso comercial.
- Sin benchmarks estándar publicados: la evaluación se limita a un conjunto privado de 1.208 preguntas, no reproducible.
- Sin comparación con el motor de referencia: la propia model card indica que esta build no se comparó con dicho motor, por lo que la fidelidad de las probabilidades no está verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NiCr42/elephant-1-decision-GGUF
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Conversión de referencia con plantilla de decisión: https://huggingface.co/waseigo/elephant-1-decision-GGUF
- Origen de los tensores GGUF: https://huggingface.co/mradermacher/elephant-1-GGUF
- Licencia del repositorio: https://huggingface.co/NiCr42/elephant-1-decision-GGUF/blob/main/LICENSE
- Aviso legal del repositorio: https://huggingface.co/NiCr42/elephant-1-decision-GGUF/blob/main/NOTICE
