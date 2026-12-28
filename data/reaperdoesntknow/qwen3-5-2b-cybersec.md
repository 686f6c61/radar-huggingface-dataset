# reaperdoesntknow/Qwen3.5-2B-CyberSec

## Resumen

Qwen3.5-2B-CyberSec es un ajuste fino (fine-tuning) del checkpoint Qwen3.5 2B publicado por el usuario reaperdoesntknow, orientado a instrucciones y preguntas del dominio de ciberseguridad en ingles. El modelo se distribuye en formato Transformers/Safetensors y esta vinculado en metadatos al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, aunque la model card no documenta el proceso de entrenamiento (hiperparametros, numero de tokens, composicion exacta del dataset ni criterios de seleccion de checkpoint).

Se trata de un modelo pequeno de aproximadamente 2.274 millones de pesos, con arquitectura Qwen3.5 de generacion condicional que incorpora componentes de texto y vision (etiquetado como image-text-to-text en el Hub), lo que permite su ejecucion en hardware de consumo. Su relevancia actual reside en que ofrece un punto de partida ligero y con licencia Apache-2.0 para experimentacion local en seguridad, aunque el propio autor advierte de que no hay benchmarks ni evaluaciones de seguridad publicadas que respalden una mejora frente al modelo base.

La model card lo posiciona explicitamente como un artefacto de investigacion y prototipado, no como una autoridad validada en ciberseguridad. Esto conviene tenerlo presente: la asociacion a un dataset de seguridad y la exportacion correcta de pesos no demuestran por si solas un mejor rendimiento en la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 de generacion condicional (componentes de texto y vision) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio principal; existe un repositorio GGUF separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de la familia Qwen3.5 en su variante de 2B, identificada en la configuracion como de generacion condicional con modulos de texto y vision. El checkpoint se construye sobre la version publicada por Unsloth (unsloth/Qwen3.5-2B), lo que sugiere un flujo de ajuste fino compatible con las utilidades de dicha organizacion, aunque la model card no detalla la tecnica empleada (LoRA, QLoRA u otra).

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni innovaciones tecnicas concretas. El unico dato de datos es la referencia al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset en los metadatos. La model card tampoco documenta el preprocesamiento del dataset, controles de contaminacion, hiperparametros ni criterios de seleccion del checkpoint.

## Capacidades

- Generacion de texto y conversaciones multi-turno en ingles.
- Responder a instrucciones y preguntas tecnicas del dominio de ciberseguridad (por ejemplo, explicar conceptos como el principio de minimo privilegio).
- Capacidades multimodales heredadas del checkpoint base (componentes de vision), aunque no se detalla su alcance.
- Soporte de chat mediante `apply_chat_template`.
- No se documenta soporte de tool calling, uso de agentes, modo de razonamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Investigacion academica sobre respuestas de modelos pequenos a prompts de ciberseguridad: permite comparar cualitativamente el comportamiento frente al checkpoint base Qwen3.5 2B.
- Prototipado local de asistentes de estudio: sirve para generar explicaciones introductorias de conceptos de seguridad (minimo privilegio, autenticacion, cifrado) en un entorno controlado y sin conexion.
- Experimentos de conversion y cuantizacion: el repositorio GGUF complementario facilita probar el modelo en runtimes locales y medir el impacto en calidad.
- Generacion de material didactico preliminar: borradores de preguntas y respuestas sobre fundamentos de seguridad que luego un experto revisa y corrige.
- Evaluacion de regresiones de capacidad general: usar el modelo para comprobar si el ajuste fino degrada tareas no relacionadas con seguridad frente al base.
- Banco de pruebas de pipelines multimodales: dado el componente de vision heredado, puede integrarse en experimentos de entrada imagen-texto en laboratorio.
- Comparacion de checkpoints comunitarios: util como referencia en estudios sobre el ecosistema de modelos ajustados publicados en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe informe de benchmark versionado, comparacion con el modelo base, resultados en test reservado ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 4,5 GB para 2.274 millones de parametros, mas la memoria del procesador multimodal.
- En cuantizacion de 8 bits: aproximadamente 2,5 GB; en 4 bits, del orden de 1,3 a 1,5 GB.
- Cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090 y similares; tambien en GPUs con 6-8 GB si se usa cuantizacion agresiva.
- Para despliegue en servidor se pueden usar GPUs como A10, L4, A100 o H100, aunque para un modelo de este tamano son sobredimensionadas.
- Opciones de despliegue: Transformers con `AutoModelForMultimodalLM` y `AutoProcessor`, el repositorio GGUF via llama.cpp o similares, y teoricamente vLLM/TGI si la arquitectura Qwen3.5 esta soportada por esas versiones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec (este) | ~2,27B | no disponible | Ciberseguridad (ajuste fino) | Apache-2.0 | Hugging Face + GGUF |
| unsloth/Qwen3.5-2B | no disponible en la informacion | no disponible | Base general | no disponible | Hugging Face |
| Trendyol Cybersecurity dataset (no es modelo) | n/a | n/a | Dataset de instrucciones | no disponible | Hugging Face |

Los unicos modelos/artefactos comparables documentados en la informacion disponible son el propio checkpoint base (unsloth/Qwen3.5-2B) y el dataset asociado. No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Puede generar orientacion tecnica incorrecta o insegura; el autor lo advierte explicitamente.
- Riesgo de alucinacion: al no haber evaluaciones publicadas, no se conoce su tasa de error en preguntas de seguridad.
- El dataset de entrenamiento podria contener errores, practicas obsoletas o material sensible de doble uso.
- No se documenta preprocesamiento, controles de contaminacion ni evaluacion de seguridad, por lo que no sirve como autoridad en ciberseguridad.
- No se ha demostrado que mejore al modelo base en tareas de seguridad.
- No se deben ejecutar comandos generados sin revision y aislamiento.
- No usar como unica base para respuesta a incidentes, divulgacion de vulnerabilidades, control de accesos ni decisiones de seguridad con consecuencias.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad de validar las salidas recae en quien despliega el modelo.
- Idiomas: solo se declara ingles.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Variante GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de instrucciones de ciberseguridad: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
