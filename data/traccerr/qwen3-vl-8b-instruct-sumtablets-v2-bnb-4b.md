# TRACCERR/Qwen3-VL-8B-Instruct-Sumtablets-V2-bnb-4b

## Resumen

Qwen3-VL-8B-Instruct-Sumtablets-V2-bnb-4b es un ajuste fino (fine-tune) del modelo multimodal Qwen3-VL-8B-Instruct, desarrollado por el usuario TRACCERR y especializado en el dominio de la asiriología y las lenguas muertas de Mesopotamia. El modelo parte del checkpoint ya cuantizado en 4 bits de Unsloth (`unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit`) y se ha adaptado mediante LoRA/QLoRA (herramienta Unsloth) sobre el conjunto de datos `colesimmons/SumTablets`, orientado a tablillas cuneiformes sumerias y acadias. Su propósito es asistir en tareas de transliteración, interpretación y análisis filológico de textos cuneiformes, un nicho donde los modelos generalistas rinden de forma deficiente.

El modelo conserva la arquitectura transformer multimodal de la familia Qwen3-VL, con aproximadamente 8.190 millones de parámetros totales (dato de safetensors), y añade capacidades específicas para el sumerio (código ISO `sux`) y el inglés. Es relevante porque demuestra la viabilidad de especializar modelos de visión-lenguaje de tamaño medio en dominios humanísticos muy restringidos, donde los datos son escasos y el vocabulario técnico es altamente específico.

La licencia es propietaria (`traccerr-tful-1.1`), el acceso está restringido (gated) en Hugging Face y el repositorio ocupa 55 GB, lo que incluye pesos en formato transformers y GGUF. Se trata de un modelo de investigación más que de producción general, pensado para digital humanities y proyectos de arqueología asistida por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-8B-Instruct), ajuste fino LoRA/QLoRA |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-VL-8B-Instruct, no confirmada) |
| Tipos de cuantizacion | 4 bits (bnb-4bit) en el checkpoint base; se distribuyen pesos GGUF ademas de transformers |
| Idiomas soportados | sux (sumerio), en (ingles) |
| Licencia | traccerr-tful-1.1 (propietaria, acceso restringido/gated) |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-VL-8B-Instruct, un transformer multimodal de la familia Qwen3-VL que procesa texto e imágenes. El ajuste fino se realizó con LoRA/QLoRA mediante Unsloth sobre el checkpoint base ya cuantizado en 4 bits (`unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit`), lo que reduce los requisitos de memoria durante el entrenamiento. El conjunto de datos empleado es `colesimmons/SumTablets`, orientado a tablillas cuneiformes sumerias y acadias; no se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación principal es la especialización de dominio: se aprovecha la capacidad de visión del modelo base para interpretar imágenes de tablillas y su capacidad de texto para producir transliteraciones y análisis filológicos. No se documentan en la información proporcionada técnicas adicionales como decodificación especulativa o atención lineal específicas de este ajuste.

## Capacidades

- Generación de texto especializada en sumerio y transliteración de textos cuneiformes.
- Procesamiento de imágenes de tablillas cuneiformes gracias a la base multimodal Qwen3-VL.
- Análisis filológico y asistencia en interpretación de textos mesopotámicos.
- Comprensión y generación en inglés (idioma de soporte del dataset).
- Conversación multi-turno (etiqueta `conversational`).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Transliteración asistida de tablillas cuneiformes: el modelo recibe la imagen de una tablilla y genera una transliteración en caracteres latinos, aprovechando la base multimodal Qwen3-VL y el ajuste sobre SumTablets.
- Análisis filológico de textos sumerios: investigadores pueden consultar al modelo sobre gramática, léxico o estructuras sintácticas del sumerio, con respuestas en inglés.
- Catalogación de colecciones arqueológicas: integración en pipelines de digitalización de museos para generar metadatos descriptivos a partir de imágenes de tablillas.
- Asistencia a la docencia en lenguas muertas: generación de material didáctico y ejercicios de transliteración para cursos de asiriología.
- Investigación en humanidades digitales: apoyo en la anotación y clasificación de corpus cuneiformes a gran escala.
- Verificación cruzada de transliteraciones: uso del modelo como segundo revisor de transliteraciones producidas manualmente por especialistas.
- Exploración de vocabulario acadio y sumerio: consultas léxicas y comparativas entre ambos idiomas dentro del alcance del dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 4 bits: en torno a 6-8 GB para los pesos cuantizados, más overhead de contexto y de la torre de visión.
- GPU recomendadas: A100 o H100 para despliegue con contexto largo y visión; RTX 4090 (24 GB) para uso individual cómodo.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) y potencialmente en GPUs de 12-16 GB con cuantización GGUF agresiva.
- Opciones de despliegue: transformers, llama.cpp (pesos GGUF disponibles), vLLM y TGI (compatibilidad con endpoints).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Acceso |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-Sumtablets-V2-bnb-4b | 8,19 B | no disponible | Asiriologia (sumerio) | traccerr-tful-1.1 | Gated |
| Qwen3-VL-8B-Instruct (base) | ~8 B | no disponible | General multimodal | Qwen (segun variante) | Abierto |
| Modelos generalistas multimodales de ~8 B | ~8 B | variable | General | variable | Abierto |

La comparativa directa con alternativas especializadas en asiriología no está disponible en la información proporcionada; el modelo base Qwen3-VL-8B-Instruct es la referencia natural por herencia arquitectónica.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia propietaria `traccerr-tful-1.1`: es imprescindible revisar los términos antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- Dominio muy restringido: el ajuste se limita a sumerio e inglés; el rendimiento fuera de ese ámbito puede degradarse respecto al modelo base.
- Riesgo de alucinación filológica: en transliteraciones y análisis de lenguas muertas, el modelo puede generar lecturas plausibles pero incorrectas; requiere validación por especialistas.
- Sesgos del dataset SumTablets: la cobertura puede estar sesgada hacia ciertos períodos, géneros textuales o convenciones de transliteración.
- No se documentan en la información disponible el contexto máximo efectivo, el soporte de tool calling ni el modo thinking tras el ajuste fino.
- El tamaño del repositorio (55 GB) implica costes de almacenamiento y descarga considerables.
- No se han publicado benchmarks que permitan cuantificar la mejora frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/TRACCERR/Qwen3-VL-8B-Instruct-Sumtablets-V2-bnb-4b
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit
- Dataset: https://huggingface.co/datasets/colesimmons/SumTablets
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
