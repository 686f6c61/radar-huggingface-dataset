# vishnu-vizz/nlp4healthcare-assignment-4-vishnuraj

## Resumen

Este repositorio contiene los pesos de un modelo vision-lenguaje de pequeno tamano desarrollado como trabajo de curso (Assignment 4) para la asignatura "NLP for Healthcare". Se trata de un adaptador PEFT que combina un codificador visual congelado (`microsoft/rad-dino`) con un modelo de lenguaje `Qwen/Qwen2.5-0.5B-Instruct`, unidos mediante un conector lineal entrenable. El objetivo es la generacion automatica de informes radiologicos de torax a partir de imagenes de rayos X.

La arquitectura sigue el patron de los modelos vision-lenguaje tipo LLaVA: las caracteristicas visuales extraidas por el codificador se proyectan mediante un conector de dos capas (Linear 768→896, GELU, Linear 896→896) y se inyectan como embeddings de entrada en el modelo de lenguaje, por delante del prompt de texto. El conector se entrena en dos etapas y el modelo de lenguaje se ajusta en la segunda etapa mediante LoRA (r=16, alpha=32).

Es relevante como ejemplo didactico de construccion de un VLM medico con recursos limitados, pero no constituye un modelo listo para produccion: los pesos estan entrenados sobre un dataset derivado de MIMIC-CXR y el autor restringe explicitamente su uso a fines academicos y de investigacion, excluyendo el uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje tipo LLaVA: codificador visual (ViT) congelado + conector MLP + LLM con adaptador LoRA |
| Parametros totales | no disponible (repo de 0.0 GB; el LLM base Qwen2.5-0.5B-Instruct tiene ~0,5 mil millones, mas el codificador rad-dino, no cuantificado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del LLM base, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y checkpoints .pt) |
| Idiomas soportados | no disponibles (el LLM base Qwen2.5 soporta multiples idiomas, pero no se declara en la model card) |
| Licencia | other (uso solo academico y de investigacion; prohibido uso clinico) |
| Formato de pesos | safetensors (adaptador LoRA) y checkpoints PyTorch (.pt para el conector) |

## Arquitectura y entrenamiento

El modelo es un VLM de dos torres. La torre visual es `microsoft/rad-dino`, un ViT especializado en radiologia que permanece congelado y procesa imagenes de 224x224 generando 256 tokens de parche. La torre de lenguaje es `Qwen/Qwen2.5-0.5B-Instruct`. El puente entre ambas es un conector MLP de dos capas con activacion GELU que proyecta de 768 a 896 dimensiones y luego a 896, alineando el espacio visual con el espacio de embeddings del LLM.

El entrenamiento se estructura en dos etapas. En la etapa 1 se entrena unicamente el conector (`connector_stage1.pt`). En la etapa 2 se entrena el conector (`connector_stage2.pt`) junto con un adaptador LoRA de rango 16 y alpha 32 sobre el modelo de lenguaje (`lora_stage2/`). El dataset de entrenamiento es un conjunto derivado de MIMIC-CXR preparado para el curso. No se especifican en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de informes radiologicos de torax a partir de imagenes de rayos X (tarea principal).
- Comprension de imagenes medicas mediante el codificador rad-dino especializado en radiologia.
- Generacion de texto descriptivo en el dominio clinico-radiologico.
- Instruccion conversacional heredada del LLM base Qwen2.5-0.5B-Instruct.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no declaradas en la model card.
- No se declaran modos especiales (thinking, audio, etc.).

## Casos de uso

- Investigacion academica en generacion de informes radiologicos: el modelo sirve como banco de pruebas para estudiar el alineamiento vision-lenguaje en dominios medicos con recursos computacionales limitados.
- Docencia y practicas de NLP clinico: permite a estudiantes reproducir el pipeline completo (codificador congelado, conector entrenable, LoRA) sobre un dataset derivado de MIMIC-CXR.
- Experimentos de ablacion sobre conectores: al disponer de `connector_stage1.pt` y `connector_stage2.pt`, se puede comparar el efecto del entrenamiento en dos etapas.
- Prototipado rapido de asistentes de descripcion de imagenes medicas en entornos de investigacion, sin pretension de uso clinico.
- Estudio de eficiencia de adaptadores LoRA en modelos pequenos (0,5B) para tareas multimodales.
- Base para fine-tuning posterior en subconjuntos especificos de patologias toracicas dentro de un marco de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del LLM base (~0,5B parametros) y el codificador ViT, la inferencia en precision completa deberia caber en GPUs de consumo, aunque no se confirma en la model card.
- GPU recomendadas: no especificadas por el autor.
- Cabe en GPU de consumo: probablemente si, dado el reducido tamano del LLM, pero no confirmado.
- Opciones de despliegue: no documentadas; al ser un adaptador PEFT con conector .pt, requeriria un script de carga personalizado (no es un modelo listo para vLLM, llama.cpp u Ollama de forma directa).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vishnu-vizz/nlp4healthcare-assignment-4-vishnuraj | LLM ~0,5B + ViT | no disponible | Informes de torax | other (solo investigacion) | Hugging Face |
| LLaVA-Med | ~7B | no disponible | VLM medico general | research | Hugging Face |
| Med-Flamingo | ~9B | no disponible | VLM medico few-shot | research | Hugging Face |
| Qwen2.5-VL | 3B–72B | no disponible | VLM general | Apache 2.0 (segun variante) | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido: la licencia "other" limita el modelo a fines academicos y de investigacion; prohibido el uso clinico.
- Entrenado sobre un dataset derivado de MIMIC-CXR, con posibles sesgos de la poblacion y del centro de origen de los datos.
- Riesgo elevado de alucinacion en descripciones radiologicas, inaceptable en contexto clinico.
- Modelo de muy pequeno tamano (LLM de 0,5B), lo que limita la calidad y coherencia de los informes generados.
- No se declaran idiomas soportados ni cobertura multilingue.
- Longitud de contexto no especificada.
- Requiere cargar manualmente el conector y el adaptador LoRA; no es un modelo plug-and-play.
- Sin benchmarks publicados que permitan evaluar su calidad objetiva.
- No apto para produccion ni para toma de decisiones medicas.

## Enlaces

- Hugging Face: https://huggingface.co/vishnu-vizz/nlp4healthcare-assignment-4-vishnuraj
- Modelo base visual: https://huggingface.co/microsoft/rad-dino
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
