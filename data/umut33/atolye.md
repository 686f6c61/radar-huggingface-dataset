# umut33/atolye

## Resumen

`umut33/atolye` es un ajuste fino (fine-tuning) del modelo Llama 3.1 8B, publicado por el usuario umut33 en Hugging Face. Concretamente, parte de la versión cuantizada en 4 bits de Unsloth (`unsloth/Llama-3.1-8B-unsloth-bnb-4bit`), lo que indica que el entrenamiento se realizó con la librería Unsloth y TRL de Hugging Face para acelerar el proceso.

El modelo se distribuye bajo licencia Apache 2.0, está etiquetado únicamente para inglés (`en`) y se orienta a generación de texto mediante la librería `transformers` y text-generation-inference. La model card es mínima: no documenta el dataset de entrenamiento, el objetivo del ajuste ni hiperparámetros, por lo que se trata de un modelo experimental sin validación publicada.

Su relevancia es limitada: no presenta descargas ni likes en el momento de la consulta, y la ausencia de benchmarks y de documentación sobre el propósito del fine-tuning lo sitúa como un artefacto de investigación personal más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.000 millones (heredados de Llama 3.1 8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 128.000 tokens (capacidad de Llama 3.1 8B; no confirmada en la model card) |
| Tipos de cuantizacion | El modelo base de partida está en 4 bits (bitsandbytes); no se documenta el formato final de los pesos publicados |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de `transformers` (safetensors presumiblemente; no se detalla en la model card) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.1 8B: un transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU y normalización RMSNorm, con una ventana de contexto nativa de hasta 128.000 tokens en el modelo original. No hay innovaciones arquitectónicas propias documentadas.

El ajuste fino se realizó sobre la versión `unsloth/Llama-3.1-8B-unsloth-bnb-4bit`, es decir, sobre un checkpoint cuantizado en 4 bits preparado por Unsloth. La model card confirma el uso de Unsloth y de la librería TRL de Hugging Face, y menciona que el entrenamiento fue "2x más rápido" gracias a Unsloth, pero no especifica número de tokens de entrenamiento, composición del dataset, método de optimización (SFT, DPO, RLHF) ni hiperparámetros. No se puede determinar si se aplicó alguna técnica de alineación adicional.

## Capacidades

- Generación de texto en inglés, heredada de Llama 3.1 8B.
- Razonamiento y respuesta a instrucciones (capacidad esperable del modelo base, no verificada tras el ajuste).
- Generación de código y matemáticas básicas (capacidad del modelo base, no documentada en este checkpoint).
- Soporte multilingüe: limitado al inglés según la etiqueta `language: en`; Llama 3.1 soporta oficialmente ocho idiomas, pero este ajuste no declara conservarlos.
- Tool calling / function calling: no documentado en la model card; Llama 3.1 8B lo soporta de serie, pero no hay confirmación de que el ajuste lo preserve.
- Modo de razonamiento extendido o etiquetas think: no disponible.
- Capacidades de visión o audio: no disponibles (Llama 3.1 8B es solo texto).

## Casos de uso

- Prototipado rápido de asistentes conversacionales en inglés: al estar basado en Llama 3.1 8B con contexto de hasta 128.000 tokens, puede sostener conversaciones multi-turno con historiales largos, siempre que el ajuste no haya degradado esa capacidad.
- Experimentación académica con fine-tuning eficiente: útil como ejemplo reproducible de ajuste con Unsloth y TRL sobre un checkpoint cuantizado en 4 bits, para comparar metodologías de entrenamiento.
- Generación de texto en pipelines de `transformers` o text-generation-inference: el modelo declara compatibilidad con TGI y `endpoints_compatible`, por lo que puede desplegarse en infraestructura estándar de Hugging Face.
- Evaluación de transferencia de capacidades: permite estudiar cómo un ajuste sobre pesos en 4 bits afecta al rendimiento de Llama 3.1 8B en tareas de razonamiento, código o matemáticas.
- Base para nuevos ajustes incrementales: al ser Apache 2.0, puede servir como punto de partida para otros desarrolladores que quieran continuar el entrenamiento con datos propios.
- Pruebas de cuantización y despliegue en hardware consumer: un modelo de 8B en 4 bits cabe en GPUs de 8-12 GB de VRAM, lo que facilita validar flujos de despliegue local con llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5 y 6 GB en cuantización 4 bits (heredada del checkpoint base de Unsloth); en FP16, alrededor de 16 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en producción con TGI o vLLM; RTX 4090 o RTX 3090 para inferencia local en FP16.
- Compatibilidad con GPU consumer: sí, en GPUs con 8 GB o más de VRAM si se mantiene la cuantización 4 bits (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: `transformers`, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (convirtiendo previamente a GGUF), siempre que el formato de pesos publicado sea compatible.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| umut33/atolye | 8B | Hasta 128.000 tokens (heredado, no confirmado) | Apache 2.0 | No disponible | Hugging Face (0 descargas) |
| Llama 3.1 8B Instruct (Meta) | 8B | 128.000 tokens | Llama 3.1 Community License | Benchmarks públicos amplios | Hugging Face, amplia adopción |
| unsloth/Llama-3.1-8B-unsloth-bnb-4bit | 8B | 128.000 tokens | Apache 2.0 | No aplica (checkpoint base) | Hugging Face |
| Mistral 7B Instruct | 7,3B | 32.000 tokens | Apache 2.0 | Benchmarks públicos | Hugging Face, amplia adopción |

La diferencia clave frente a los modelos de referencia es la ausencia de documentación y evaluación: `atolye` no publica qué tarea mejora respecto a su modelo base ni qué datos se usaron, por lo que no es comparable en rendimiento con alternativas consolidadas.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el objetivo del ajuste, lo que impide evaluar sesgos introducidos o el dominio de especialización.
- Riesgo de alucinación: no evaluado; se desconoce si el ajuste afectó a la fidelidad factual del modelo base.
- Idioma: etiquetado solo en inglés; el uso en castellano no está soportado oficialmente y puede degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el checkpoint base de Unsloth y Llama 3.1 no impongan restricciones adicionales (Llama 3.1 usa una licencia comunitaria propia).
- El checkpoint de partida está cuantizado en 4 bits, lo que puede introducir pérdida de precisión frente al modelo original en FP16.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validación externa.
- No se especifica el formato final de los pesos publicados, por lo que la compatibilidad con herramientas de despliegue debe comprobarse antes de usarlo en producción.
- No apto para producción sin una evaluación propia previa en la tarea objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/umut33/atolye
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
