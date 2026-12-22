# reaperdoesntknow/LFM2.5-2.6B-CyberSec

## Resumen

LFM2.5-2.6B-CyberSec es un ajuste fino (fine-tuning) del modelo base LiquidAI/LFM2.5-2.6B, publicado por el usuario reaperdoesntknow. Se trata de un checkpoint de 2.600 millones de parámetros orientado a generación de texto en inglés y especializado en instrucciones de ciberseguridad, entrenado sobre el dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset. La arquitectura subyacente es LFM2, la familia de modelos de LiquidAI, y el repositorio distribuye tanto pesos en formato Transformers/Safetensors como exportaciones GGUF (F16, Q8_0 y Q4_K_M).

El modelo se presenta explícitamente como una release de investigación: el autor declara que no publica resultados de benchmarks, comparativas con el modelo base ni evaluaciones de seguridad. Su relevancia radica en ser un ejemplo de ajuste fino ligero (realizado con Unsloth, según los tags) de un modelo pequeño para un dominio técnico concreto, lo que permite ejecución local en hardware modesto y sirve como banco de pruebas para pipelines de evaluación y despliegue con llama.cpp u Ollama.

El repositorio ocupa 11,8 GB e incluye configuración de cuantización bitsandbytes de 4 bits, plantilla de chat y ficheros de tokenizador. El modelo está etiquetado únicamente para inglés y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 2.600 millones (según el nombre del checkpoint; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF F16, Q8_0, Q4_K_M; bloque bitsandbytes 4-bit en la configuración de Transformers |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de LiquidAI/LFM2.5-2.6B, un checkpoint de la familia LFM2 de LiquidAI. La model card no documenta los detalles internos de la arquitectura (tipo de atención, capas, mecanismos de decodificación), por lo que no se dispone de información sobre si emplea transformer estándar, arquitectura híbrida u otras innovaciones de la familia LFM2.

El entrenamiento se realizó sobre el dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, según los metadatos del repositorio, y los tags indican el uso de Unsloth para el ajuste. No se documentan el número de tokens de entrenamiento, la composición del dataset, hiperparámetros completos, criterios de selección de checkpoint ni si hubo fases de RLHF o DPO. La model card reconoce explícitamente que no se han publicado controles de contaminación ni detalles de preprocesamiento.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat incluida.
- Respuesta a instrucciones del dominio de ciberseguridad (el autor no establece que la capacidad mejore respecto al modelo base).
- Ajuste fino orientado a instrucciones, con formato de conversación multi-turno mediante `apply_chat_template`.
- Ejecución local mediante llama.cpp (con `--jinja`) y Ollama.
- Exportaciones cuantizadas para reducir requisitos de memoria (Q4_K_M, Q8_0, F16).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre respuestas de modelos pequeños a prompts de ciberseguridad: el modelo permite estudiar cualitativamente cómo un checkpoint de 2,6B ajustado con instrucciones técnicas responde a preguntas de defensa, conceptos de red o análisis de configuración, comparándolo con el modelo base sin ajustar.
- Evaluación comparativa de formatos y cuantizaciones: al incluir F16, Q8_0 y Q4_K_M en el mismo repositorio, sirve para medir la degradación de calidad entre cuantizaciones en un mismo harness de evaluación.
- Desarrollo de harness de evaluación e infraestructura de inferencia: el autor lo propone como banco de pruebas para pipelines de evaluación reproducibles y runtimes de inferencia local.
- Pruebas locales de despliegue con Ollama o llama.cpp: con Q4_K_M el modelo puede ejecutarse en equipos de consumo para experimentación con prompts de seguridad, sin depender de servicios en la nube.
- Generación de material formativo introductorio sobre conceptos de ciberseguridad (defensa en profundidad, higiene de red, etc.) en entornos controlados, siempre con revisión humana del contenido.
- Comparación con el checkpoint original LiquidAI/LFM2.5-2.6B para estudiar el efecto del ajuste fino en un dominio vertical concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el repositorio no publica resultados de benchmark, comparativas con baseline ni evaluaciones de seguridad, y enumera la evidencia que faltaría para respaldar una afirmación de mejora en ciberseguridad (split de test reservado, baseline sin cambios, benchmarks nombrados, harness reproducible, evaluación de seguridad y resultados separados por cuantización).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa basada en el tamaño declarado de 2,6B parámetros (no confirmado por el autor): en F16 rondaría los 5-6 GB de pesos; en Q8_0 unos 3 GB; en Q4_K_M aproximadamente 1,5-2 GB, más overhead de contexto y runtime.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo en Q4_K_M debería caber en GPUs de consumo con 4-8 GB de VRAM; en F16 requeriría GPUs con 8 GB o más.
- Cabe en GPU de consumo: previsiblemente sí en cuantizaciones Q4_K_M y Q8_0, aunque el autor no lo confirma.
- Opciones de despliegue: Transformers con bitsandbytes (4-bit), llama.cpp (`llama-cli -hf ... --jinja`) y Ollama (`ollama run hf.co/...`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-CyberSec | 2,6B (según nombre) | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| LiquidAI/LFM2.5-2.6B (base) | 2,6B (según nombre) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otras alternativas de ~2-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base LiquidAI/LFM2.5-2.6B, del que este checkpoint deriva; no se dispone de datos de rendimiento de ninguno de los dos en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede producir instrucciones incorrectas, desactualizadas, inseguras o dañinas; el material de ciberseguridad es intrínsecamente de doble uso.
- No hay evidencia publicada de que el ajuste fino mejore la capacidad en ciberseguridad respecto al modelo base; el tag del dataset no lo establece por sí solo.
- No se documentan preprocesamiento, controles de contaminación, hiperparámetros completos de entrenamiento ni criterios de selección de checkpoint.
- Las versiones cuantizadas (GGUF) pueden comportarse de forma distinta al checkpoint en Transformers.
- No se han publicado evaluaciones de sesgos, alucinación, seguridad ni uso indebido.
- El modelo solo está etiquetado para inglés; no hay soporte multilingüe documentado.
- No ejecutar comandos generados sin revisión y aislamiento; no usar el modelo como única base para respuesta a incidentes, divulgación de vulnerabilidades, control de acceso u otras decisiones consecuentes.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad supone un riesgo relevante para despliegues en producción.
- El recuento de parámetros del nombre del checkpoint no está verificado por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-2.6B-CyberSec
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Dataset de ajuste: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Colección CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
