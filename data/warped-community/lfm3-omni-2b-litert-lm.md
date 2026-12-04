# warped-community/LFM3-Omni-2B-litert-lm

## Resumen

LFM3-Omni-2B-litert-lm es una conversión al formato LiteRT-LM del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario warped-community como espejo del repositorio litert-community/LFM3-Omni-2B-LiteRT. El modelo original lo desarrolla Liquid AI, empresa conocida por sus arquitecturas de tipo "liquid neural network", y esta versión empaqueta los pesos en un único fichero `LFM3-Omni-2B_int8.litertlm` de 3,2 GB pensado para inferencia en dispositivo (on-device) mediante el runtime LiteRT-LM de Google.

El interés de esta ficha es acotado pero relevante: demuestra el flujo de despliegue de un modelo multimodal de 2.000 millones de parámetros en Android mediante LiteRT-LM, con cuantización int8 empaquetada. No aporta pesos nuevos ni fine-tuning propio; es un artefacto de distribución derivado del modelo base de Liquid AI.

La información pública disponible es mínima: la model card original es un stub de tres líneas y no se han publicado benchmarks, idiomas ni detalles de entrenamiento en el repositorio. Cualquier dato técnico que no figure en el modelo base debe tratarse como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-Omni-2B; familia Liquid AI, arquitectura no detallada en la información proporcionada) |
| Parámetros totales | 2B (según nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (fichero `LFM3-Omni-2B_int8.litertlm`) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | LiteRT-LM (`.litertlm`), derivado de los pesos del modelo base |
| Modalidades | multimodal (texto y al menos otra modalidad; la model card no detalla cuáles) |
| Tamaño del repositorio | 3,2 GB |
| Librería / runtime | litert-lm |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada. El nombre del modelo base (LFM3-Omni-2B) indica la tercera generación de la familia Liquid Foundation Models de Liquid AI, con capacidades multimodales ("Omni"), pero la model card de este repositorio no documenta la arquitectura interna (transformer, híbrida, SSM u otra), la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO.

Respecto al proceso de conversión, la model card indica únicamente que se trata de un espejo de `litert-community/LFM3-Omni-2B-LiteRT` con el fichero `LFM3-Omni-2B_int8.litertlm`. No se documenta la herramienta de conversión, el esquema de cuantización por capas ni posibles pérdidas de calidad respecto a los pesos originales.

## Capacidades

- Generación de texto y procesamiento multimodal: el tag `multimodal` y el sufijo "Omni" del modelo base indican soporte de más de una modalidad de entrada, aunque la model card no especifica cuáles (visión, audio u otras).
- Inferencia en dispositivo: el formato LiteRT-LM está diseñado para ejecución local en Android y otros entornos embebidos mediante el runtime de Google.
- Capacidades específicas del modelo base (razonamiento, código, matemáticas, tool calling, agentes, modo thinking): no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Aplicaciones Android con IA local: el fichero `.litertlm` se carga con LiteRT-LM para ejecutar el modelo sin conexión en el dispositivo, útil en apps que requieren privacidad de datos o funcionamiento offline.
- Asistentes multimodales embebidos: gracias al carácter "Omni" del modelo base, podría integrarse en apps de captura y descripción de contenido, siempre que se verifiquen las modalidades realmente soportadas en los pesos convertidos.
- Prototipado de pipelines on-device: sirve como referencia para evaluar el rendimiento de un modelo de 2B cuantizado a int8 en hardware móvil antes de comprometerse con un despliegue mayor.
- Distribución para la comunidad Warped Android: el repositorio actúa como espejo para desarrolladores que necesitan el artefacto LiteRT-LM en un entorno controlado o replicable.
- Evaluación comparativa de runtimes: permite contrastar LiteRT-LM frente a otras rutas de despliegue (llama.cpp, MLC) con un mismo modelo base de 2B.
- Pruebas de regresión de cuantización: al ser una conversión int8 de un modelo publicado, es útil para medir la degradación de calidad frente a los pesos originales en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto pesa 3,2 GB en disco; la inferencia int8 requiere del orden de 3-4 GB de memoria disponible, aunque la cifra exacta depende del runtime y del contexto.
- GPU recomendadas: no disponible. El formato LiteRT-LM está orientado a aceleradores móviles (GPU integradas, NPU y CPU de dispositivos Android) más que a GPU de servidor.
- GPU de consumo: no se documenta compatibilidad con RTX 4090, A100, H100 ni similares; el destino principal es hardware móvil.
- Opciones de despliegue: LiteRT-LM (runtime nativo del formato). No se indica soporte de vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-litert-lm | 2B | no disponible | LiteRT-LM int8 | LFM Open License v1.0 | Hugging Face (warped-community) |
| LiquidAI/LFM3-Omni-2B | 2B | no disponible | safetensors (presumible) | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| litert-community/LFM3-Omni-2B-LiteRT | 2B | no disponible | LiteRT-LM int8 | LFM Open License v1.0 | Hugging Face (litert-community) |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card es un stub: no documenta arquitectura, contexto, idiomas ni benchmarks, lo que impide validar el comportamiento del modelo sin pruebas propias.
- Es un espejo de terceros (warped-community) y no una publicación oficial de Liquid AI; conviene verificar la integridad del artefacto frente al repositorio litert-community original.
- La cuantización int8 puede degradar la calidad respecto a los pesos originales; no se han publicado métricas de esa degradación.
- Licencia LFM Open License v1.0: es una licencia propia con condiciones específicas para uso comercial; debe revisarse el texto completo antes de desplegar en producción.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- El formato LiteRT-LM limita el despliegue a runtimes compatibles; no es directamente utilizable en stacks de servidor habituales.
- Fecha de creación del repositorio (2026-11-29) y escaso número de descargas (7): baja validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/warped-community/LFM3-Omni-2B-litert-lm
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio LiteRT original: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT
- Licencia LFM Open License v1.0: no disponible en la información proporcionada (referenciada como `lfm1.0` en la model card)
