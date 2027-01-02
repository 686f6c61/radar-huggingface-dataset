# zeekay/zen-agent-4b

## Resumen

Zen Agent 4b (`zeekay/zen-agent-4b`) es un fork de investigación personal, publicado por Zach Kelling (zeekay), de `zenlm/zen-agent-4b`, un modelo de pesos abiertos de 4.022.468.096 parámetros (≈4B) orientado a generación de texto con capacidades de tool calling y flujos de trabajo agénticos. El proyecto Zen LM está co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, una organización 501(c)(3).

El modelo se distribuye bajo licencia Apache-2.0, con librería `transformers`, pipeline `text-generation` y etiquetas que lo vinculan a la familia Qwen3 (`qwen3`), lo que sugiere una arquitectura derivada de dicha familia; no obstante, la model card no detalla la arquitectura interna, la longitud de contexto ni los datos de entrenamiento. Se publica en safetensors y GGUF (con cuantización imatrix), lo que facilita su despliegue tanto en servidores como en hardware de consumo.

Es relevante porque representa una variante de investigación, con trazabilidad explícita al modelo canónico `zenlm/zen-agent-4b` (relación `finetune`), orientada al uso agéntico y function calling en inglés, con un tamaño compacto apto para inferencia local. A fecha de consulta el repositorio registra 0 descargas y 0 likes, y un tamaño de 22,5 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3` en el Hub; arquitectura interna no detallada en la model card) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF con `imatrix` (etiqueta del Hub); cuantizaciones safetensors no detalladas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Las etiquetas del repositorio incluyen `qwen3`, lo que apunta a que deriva de la familia Qwen3, pero no se documenta el número de capas, dimensiones de atención, mecanismo de atención ni si emplea técnicas como attention linear o decodificación especulativa. Tampoco se especifica si es un transformer denso o una variante híbrida.

Respecto al entrenamiento, el modelo se declara como un **finetune** de `zenlm/zen-agent-4b` (`base_model_relation: finetune`), y se comercializa/etiqueta como «Zach Kelling (zeekay) Research Edition», un fork de investigación personal. No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO u otros métodos de alineamiento, ni sobre innovaciones técnicas específicas. La model card se limita a indicar el pipeline (`text-generation`), la librería (`transformers`) y ejemplos de carga con `AutoModelForCausalLM` y `AutoTokenizer`.

## Capacidades

- Generación de texto en inglés (`pipeline_tag: text-generation`).
- Tool calling y function calling, según las etiquetas `function-calling` y `tool-use`.
- Soporte para flujos de trabajo agénticos (`agent`), orientado a razonamiento multi-paso.
- Conversación multi-turno (`conversational`).
- Integración con endpoints compatibles (`endpoints_compatible`) y Text Generation Inference (`text-generation-inference`).
- Despliegue vía `transformers` con carga automática (`torch_dtype="auto"`, `device_map="auto"`).
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni un modo de razonamiento explícito (thinking mode).

## Casos de uso

- **Agentes de función calling en producción**: el modelo está etiquetado como `agent`, `function-calling` y `tool-use`, por lo que encaja en asistentes que invocan APIs externas mediante herramientas estructuradas en inglés.
- **Atención al cliente automatizada**: con etiqueta `conversational`, puede gestionar diálogos multi-turno; no obstante, la falta de contexto documentado obliga a validar la ventana real antes de emplearlo en conversaciones largas.
- **Orquestación de agentes multi-paso**: el tag `agent` sugiere su uso como planificador de pasos en pipelines donde el modelo decide qué herramienta invocar y en qué orden.
- **Inferencia local en hardware de consumo**: al estar disponible en GGUF con `imatrix`, puede ejecutarse con llama.cpp/Ollama en GPUs de gama media o CPU, útil para prototipado y entornos sin acceso a la nube.
- **Servidores de inferencia compatibles**: la etiqueta `endpoints_compatible` y `text-generation-inference` facilitan su despliegue en TGI o endpoints compatibles con la API de Hugging Face, por ejemplo en pipelines de backend.
- **Integración en aplicaciones basadas en `transformers`**: el snippet incluido en la model card permite cargarlo con `AutoModelForCausalLM.from_pretrained`, adecuado para prototipos en Python y evaluación interna de la variante de investigación frente al modelo canónico.
- **Evaluación comparativa de variantes**: al ser un fork de investigación de `zenlm/zen-agent-4b`, sirve para comparar experimentalmente el efecto de este finetune frente al modelo base en tareas de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: con 4.022.468.096 parámetros, en FP16 el modelo requiere del orden de 8 GB de VRAM solo para pesos, más overhead de caché KV y activaciones. En cuantizaciones GGUF (p. ej. Q4) el footprint puede reducirse a ~2,5-3 GB, pero la model card no proporciona cifras concretas de cuantización ni de memoria.
- **GPU recomendadas**: no documentadas por el autor. Para FP16 serían necesarias GPUs con ≥8-10 GB (RTX 3080/4080, RTX 4090, A100, H100). En GGUF cuantizado cabría en GPUs de consumo de 6-8 GB, si bien no hay datos publicados para confirmarlo.
- **Compatibilidad con GPU de consumo**: plausible en RTX 4090 y GPUs de gama media si se usa GGUF cuantizado; no confirmado por el autor.
- **Opciones de despliegue**: `transformers` (snippet oficial), Text Generation Inference (etiqueta `text-generation-inference`), llama.cpp/Ollama vía GGUF (etiqueta `gguf` e `imatrix`), y endpoints compatibles (`endpoints_compatible`).
- **Latencia y throughput**: no disponibles. El repo ocupa 22,5 GB, lo que sugiere pesos safetensors en varios formatos/precisiones, pero no se ofrecen mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zeekay/zen-agent-4b` (este) | 4,02B | No disponible | Tool calling / agentes | Apache-2.0 | HF Hub (safetensors + GGUF) |
| `zenlm/zen-agent-4b` (base canónico) | No disponible | No disponible | Tool calling / agentes | Apache-2.0 (según model card) | HF Hub |
| Otros modelos Qwen3 ~4B | No disponible | No disponible | Generación de texto | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada, por lo que la comparativa se limita a la relación de linaje (finetune del modelo canónico) y al etiquetado de la familia Qwen3.

## Limitaciones y advertencias

- **Arquitectura y contexto no documentados**: no se detalla la arquitectura interna, la longitud de contexto soportada ni datos de entrenamiento, lo que dificulta la evaluación técnica rigurosa.
- **Idioma único**: solo se declara inglés (`en`); no hay soporte multilingüe documentado, lo que limita su uso en castellano sin validación adicional.
- **Riesgo de alucinación**: no se documentan evaluaciones de fiabilidad, benchmarks ni comportamiento en casos límite.
- **Sesgos**: no se informa de análisis de sesgo ni de medidas de mitigación.
- **Licencia Apache-2.0**: permite uso comercial, modificación y redistribución con atribución y conservación de avisos (`LICENSE` y `NOTICE` en el repositorio). Conviene revisar el `NOTICE` por requisitos adicionales del proyecto Zen LM.
- **Madurez del artefacto**: es un fork de investigación personal con 0 descargas y 0 likes en el Hub y fechas de creación y actualización del mismo día (2027-01-01), lo que indica escasa validación pública.
- **Tamaño del repositorio (22,5 GB)**: superior a lo habitual para un modelo de 4B en una única precisión, lo que implica múltiples formatos; hay que verificar qué ficheros se descargan para no consumir espacio innecesariamente.
- **Origen de los tags**: la etiqueta `qwen3` y la referencia a `imatrix` provienen de metadatos del Hub, no de una descripción técnica detallada en la model card; conviene verificarlas antes de asumir compatibilidad con pipelines de Qwen3.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zeekay/zen-agent-4b
- Modelo base canónico: https://huggingface.co/zenlm/zen-agent-4b
- Colección Zen Agent: https://huggingface.co/collections/zenlm/zen-agent-tool-use-at-4b
- Sitio Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil de Zach Kelling: https://zeekay.io y https://blog.zeekay.io
- LinkedIn de Zach Kelling (CTO fundador): https://www.linkedin.com/in/zeekay/
- LinkedIn de Antje Worring (CEO): https://www.linkedin.com/in/antje-worring/
