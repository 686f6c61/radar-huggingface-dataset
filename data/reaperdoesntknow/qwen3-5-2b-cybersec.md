# reaperdoesntknow/Qwen3.5-2B-CyberSec

## Resumen

Qwen3.5-2B-CyberSec es un ajuste fino (fine-tuning) del checkpoint `unsloth/Qwen3.5-2B`, publicado por el usuario `reaperdoesntknow` en Hugging Face. Segun los metadatos del repositorio, se ha entrenado sobre el dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset y esta orientado a instrucciones en el dominio de ciberseguridad, en ingles. El modelo se distribuye en formato Transformers/Safetensors con licencia Apache-2.0 y pesa 4,6 GB en el repositorio.

El checkpoint conserva la arquitectura Qwen3.5 de generacion condicional con componentes de texto y vision (pipeline `image-text-to-text`), con 2.274.069.824 parametros segun los metadatos del Hub. Su relevancia practica radica en ser un modelo pequeno (2B) ajustado para tareas de seguridad, lo que facilita su ejecucion en GPU de consumo y su uso en prototipado local.

El propio autor advierte en la model card que no se han publicado resultados de benchmarks ni evaluaciones de seguridad, por lo que el modelo debe considerarse experimental y no una autoridad validada en ciberseguridad. Existe tambien una variante GGUF publicada en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 conditional-generation (transformer multimodal texto+vision) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo principal; existe variante GGUF en repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La model card indica que la configuracion corresponde a una arquitectura Qwen3.5 de generacion condicional con componentes de texto y vision, cargable mediante `AutoModelForMultimodalLM` y `AutoProcessor` en versiones recientes de Transformers. El modelo base inmediato es `unsloth/Qwen3.5-2B`, y el ajuste se asocia al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, los hiperparametros de ajuste, los criterios de seleccion de checkpoint ni controles de contaminacion. Tampoco se detalla si se emplearon tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat aplicada mediante `apply_chat_template`.
- Respuesta a instrucciones tecnicas en el dominio de ciberseguridad (segun el dataset de ajuste declarado).
- Soporte multimodal texto-imagen a nivel de arquitectura (pipeline `image-text-to-text`), aunque no se documenta el alcance real de las capacidades de vision tras el ajuste.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documenta soporte de tool calling, function calling, agentes o modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigacion sobre respuestas de modelos pequenos a prompts de ciberseguridad: permite estudiar cualitativamente como un modelo de 2B ajustado responde a instrucciones tecnicas del dominio, comparandolo con el checkpoint base sin ajustar.
- Prototipado local de asistentes de formacion en seguridad: el modelo puede usarse para generar explicaciones introductorias sobre conceptos como privilegio minimo, control de acceso o higiene de configuracion, siempre con revision humana.
- Comparacion con el modelo base Qwen3.5 2B: util para medir el efecto del ajuste en el estilo y la terminologia de las respuestas, aunque sin benchmarks publicados la comparacion debe ser cualitativa.
- Experimentos de conversion y cuantizacion: al disponer de variante GGUF y pesos safetensors, sirve como caso de prueba para pipelines de cuantizacion y despliegue en hardware modesto.
- Generacion de borradores de documentacion de seguridad: puede redactar checklists o resumenes de buenas practicas que un analista revisa y corrige antes de publicar.
- Evaluacion de riesgos y alucinacion en dominio sensible: el modelo es un candidato para estudiar la tasa de respuestas tecnicas incorrectas o inseguras en un modelo pequeno ajustado con datos de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el repositorio no incluye informe de benchmarks versionado, comparacion con baseline, resultados en test reservado ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2.274 millones de parametros, en fp16 el peso ronda los 4,5 GB, y en cuantizacion de 4 bits aproximadamente 1,2-1,5 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPU de datacenter como A100 o H100 sin problemas de memoria.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: Transformers (segun el ejemplo de la model card), llama.cpp/Ollama mediante la variante GGUF publicada en `reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF`, y servidores compatibles con endpoints del Hub. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec | 2.274.069.824 | no disponible | no disponible | Apache-2.0 | Hugging Face (repo principal y GGUF) |
| unsloth/Qwen3.5-2B (base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros modelos de ciberseguridad de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el checkpoint base `unsloth/Qwen3.5-2B`, del que este modelo es un ajuste fino. No se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte que el modelo puede generar guia tecnica incorrecta o insegura.
- Los datos de entrenamiento pueden contener errores, practicas obsoletas o material sensible de doble uso.
- No se documentan el preprocesado del dataset, los controles de contaminacion, los hiperparametros de entrenamiento ni los criterios de seleccion de checkpoint.
- No se han publicado evaluaciones de alucinacion, salidas daninas ni uso indebido.
- No ejecutar comandos generados por el modelo sin revision y aislamiento.
- No usar el modelo como unica base para respuesta a incidentes, divulgacion de vulnerabilidades, control de acceso u otras decisiones de seguridad con consecuencias.
- Idioma limitado al ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad desaconseja su uso en produccion sin validacion propia.
- El modelo conserva componentes multimodales de la arquitectura base, pero no se documenta su comportamiento tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Variante GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de ajuste: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
