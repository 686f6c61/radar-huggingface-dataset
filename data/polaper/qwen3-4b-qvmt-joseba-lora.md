# polaper/qwen3-4b-qvmt-joseba-lora

## Resumen

El modelo `polaper/qwen3-4b-qvmt-joseba-lora` es un adaptador LoRA de comportamiento entrenado sobre la base `Qwen/Qwen3-4B`, desarrollado por el usuario polaper dentro del proyecto QVMT (un entorno interactivo 3D multi-agente). No es un modelo de propósito general, sino una especialización destinada a encarnar al personaje "Joseba": un perfil pragmático, seco e irónico que interactúa con otros agentes en un mundo virtual. El adaptador se publica con licencia Apache 2.0 y está etiquetado únicamente para el idioma español.

La arquitectura subyacente es la del transformer denso Qwen3 de 4.000 millones de parámetros, sobre el que se aplica un LoRA con rango 32 y alpha 32, entrenado mediante SFT durante 3 épocas y DPO cruzado durante 1 época. El formato de salida es peculiar: el modelo genera un bloque de pensamiento privado (etiquetas think) seguido de un objeto JSON tipado con los campos `action`, `target`, `emotion` y `speech`, lo que lo convierte en un componente de agente más que en un chatbot convencional.

Su relevancia es acotada pero concreta: demuestra un patrón de entrenamiento de "modelos de comportamiento" para simulación multi-agente, con un pipeline documentado (Whisper, WavLM, Qwen2.5-VL, Qwen3-8B) y un adaptador compañero (Borja) que puede cargarse simultáneamente mediante Multi-LoRA. Con solo 4 descargas y 0 likes en el momento de la consulta, es un artefacto de investigación de nicho, no un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B |
| Parametros totales | No disponible (adaptador LoRA; base Qwen3-4B con 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | El ejemplo de uso emplea 4-bit NF4 con doble cuantizacion (bitsandbytes); otras no disponibles |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-4B, un transformer denso de 4.000 millones de parámetros. El LoRA tiene rango 32 y alpha 32, y se entrena en dos fases: primero SFT durante 3 épocas sobre 469 escenas (398 reales más 71 de grounding), y después DPO cruzado durante 1 época sobre 264 pares. Los datos se extrajeron con un pipeline multimodal que combina Whisper, WavLM, Qwen2.5-VL y Qwen3-8B, con un paso de "grounding anti-IA" destinado a evitar respuestas genéricas de asistente.

La innovación principal no está en la arquitectura, sino en el formato de interacción: el modelo aprende a emitir un pensamiento privado (etiquetas think) y después un JSON tipado con acción, objetivo, emoción y diálogo, restringido a un conjunto cerrado de acciones válidas (`look_at_camera`, `sit`, `stand`, `walk_to`, `pace_nervously`, `gesticulate`, `point_at`, `check_phone`, `read`, `drink`, `eat`, `sigh`, `idle`, `open_fridge`). El diseño Multi-LoRA permite cargar simultáneamente el adaptador de Joseba y el de Borja sobre una única instancia de la base, compartiendo pesos y reduciendo el coste de servir varios personajes.

## Capacidades

- Generación de diálogo en español con un registro coloquial y un perfil de personalidad definido (pragmático, seco, irónico).
- Emisión de pensamiento privado estructurado mediante etiquetas think, separado de la respuesta pública.
- Generación de acciones estructuradas en JSON tipado con campos `action`, `target`, `emotion` y `speech`.
- Selección de acciones dentro de un vocabulario cerrado de 14 verbos de comportamiento en el entorno 3D.
- Interacción multi-agente: recibe el estado del entorno y los diálogos públicos de otros personajes, sin acceso a sus pensamientos privados.
- Carga conjunta con el adaptador compañero Borja mediante Multi-LoRA (PEFT).
- Capacidades generales de Qwen3-4B (razonamiento, código, matemáticas) potencialmente preservadas, aunque no verificadas en la información disponible.
- Soporte de tool calling, agentes y multilingüismo: no disponible de forma específica para este adaptador.

## Casos de uso

- Simulación de personajes en entornos 3D: el adaptador genera acciones y diálogo coherentes con el estado del entorno, integrándose en un motor de juego que interpreta el JSON de salida para mover al agente.
- Investigación en comportamiento multi-agente: permite estudiar dinámicas sociales entre personajes con personalidades distintas cargando varios LoRA sobre la misma base.
- Prototipado de NPC con personalidad fija: útil para validar guiones y respuestas antes de invertir en un modelo mayor o en un entrenamiento completo.
- Evaluación de pipelines de datos sintéticos: el modelo sirve como referencia de cómo un pipeline multimodal (audio, vídeo, texto) puede destilarse en un adaptador pequeño.
- Generación de diálogo con restricciones de formato estricto: el JSON tipado facilita la validación automática y el parseo en producción.
- Docencia y demostraciones de PEFT/Multi-LoRA: ejemplo reproducible de SFT más DPO sobre una base de 4B con cuantización 4-bit en una sola GPU.
- Pruebas de robustez conversacional en español coloquial: el perfil irónico permite evaluar cómo responde el modelo ante provocaciones o preguntas meta ("¿eres una IA?").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la base Qwen3-4B en 4-bit NF4 ocupa aproximadamente 2,5-3 GB de pesos; con el adaptador y el contexto de generación, el ejemplo de la model card cabe holgadamente en 8 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para cuantización 4-bit; A100 o H100 para servir en bf16 con múltiples adaptadores.
- Cabe en GPU de consumo: sí, en 4-bit con bitsandbytes; en bf16 completo requiere en torno a 8-9 GB solo para pesos, más margen para el contexto.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card); vLLM con soporte Multi-LoRA; llama.cpp/Ollama requerirían conversión del adaptador a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-qvmt-joseba-lora | LoRA sobre 4B | No disponible | Adaptador de comportamiento | Apache 2.0 | Hugging Face (4 descargas) |
| qwen3-4b-qvmt-borja-lora | LoRA sobre 4B | No disponible | Adaptador de comportamiento | No disponible en la informacion | Hugging Face (compañero) |
| Qwen/Qwen3-4B | 4B | No disponible en la informacion | Modelo base denso | Apache 2.0 | Hugging Face (ampliamente usado) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especializado en un único personaje y un único formato de salida; su uso fuera del entorno QVMT producirá respuestas poco útiles o mal formadas.
- Entrenado únicamente en español; el multilingüismo no está garantizado.
- Dataset pequeño (469 escenas SFT y 264 pares DPO), lo que aumenta el riesgo de sobreajuste al estilo y de alucinación fuera de distribución.
- El formato JSON tipado exige validación y parseo robusto en producción; el modelo puede emitir acciones fuera del vocabulario cerrado.
- Riesgo de sesgos derivados de los datos sintéticos y del pipeline de destilación (Qwen3-8B, Qwen2.5-VL); no se documentan evaluaciones de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3-4B deben respetarse igualmente.
- Sin benchmarks publicados ni evaluaciones independientes; no recomendable como componente crítico sin validación propia.
- El proyecto tiene muy baja adopción (4 descargas, 0 likes), lo que limita el soporte de la comunidad.
- No se documenta la longitud de contexto efectiva del adaptador ni su comportamiento en conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/polaper/qwen3-4b-qvmt-joseba-lora
- Adaptador compañero (Borja): https://huggingface.co/polaper/qwen3-4b-qvmt-borja-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código, pipeline y ADRs: https://github.com/AlPeFe/qvmt-behavior-pipeline
