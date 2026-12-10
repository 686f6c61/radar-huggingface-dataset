# obadx/muaalem-fastconformer-base-v1

## Resumen

muaalem-fastconformer-base-v1 es un modelo de reconocimiento automático de habla (ASR) especializado en la recitación del Corán, desarrollado por el usuario obadx. Se trata de un ajuste fino de una arquitectura FastConformer con atención cache-aware, diseñada específicamente para inferencia en streaming, es decir, para transcribir audio de forma incremental a medida que se recibe. El modelo tiene 110.179.670 parámetros y se distribuye en formato safetensors junto con una exportación a LiteRT (int8) para ejecución en el navegador.

El modelo resuelve un problema muy concreto: la verificación y transcripción de la recitación coránica con evaluación de las reglas de tajwid. La evaluación reportada incluye métricas de error fonético (PER) para distintas reglas de recitación como ghonna, qalqla, tafkheem/taqeeq, istitala o shidda/rakhawa, lo que lo sitúa como una herramienta de nicho para aplicaciones educativas y de corrección de recitación.

Su relevancia actual radica en la combinación de streaming, cuantización int8 y despliegue on-device mediante LiteRT, lo que permite ejecutar la transcripción íntegramente en el navegador sin enviar audio a un servidor. La licencia es qml-1.0 (Quran Machine Learning License), una licencia personalizada del autor que conviene revisar antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware (transformer convolucional aumentado, streaming) |
| Parámetros totales | 110.179.670 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (exportación LiteRT); pesos safetensors en precisión original |
| Idiomas soportados | árabe (recitación coránica); no se detalla lista adicional |
| Licencia | qml-1.0 (licencia personalizada, ver LICENSE) |
| Formato de pesos | safetensors, TFLite/LiteRT, TensorBoard |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer con atención cache-aware, una variante de Conformer optimizada para inferencia en streaming: mantiene una caché de estados de atención y convolución que permite procesar audio por fragmentos sin recalcular el contexto completo. Esta elección es coherente con el caso de uso, donde la transcripción debe producirse en tiempo real durante la recitación.

El ajuste fino se realizó durante 15 épocas con AdamW (betas 0.9/0.999, epsilon 1e-08), learning rate 1e-4, scheduler coseno, batch de entrenamiento 4 y batch de evaluación 32, con semilla 10. La model card no detalla el número de tokens de audio, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; indica únicamente "More information needed" en las secciones de descripción, usos previstos y datos de entrenamiento. La innovación destacable es la exportación a LiteRT int8 para ejecución en navegador, junto con la integración de la librería quran-transcript 0.7.2 en la demo.

## Capacidades

- Reconocimiento automático de habla en streaming para recitación coránica en árabe.
- Evaluación de reglas de tajwid: ghonna, hams o jahr, istitala, itbaq, qalqla, safeer, shidda o rakhawa, tafashie, tafkheem o taqeeq y tikraar.
- Detección de silencios (métrica Silence PER).
- Transcripción fonética a nivel de fonemas (Per Phonemes reportado).
- Ejecución on-device mediante LiteRT int8, sin envío de audio a servidores.
- Compatibilidad con la librería transformers y con endpoints de Hugging Face.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Corrección de recitación en tiempo real: el modelo procesa audio en streaming y evalúa reglas de tajwid, permitiendo feedback inmediato al estudiante mientras recita.
- Aplicaciones educativas offline en el navegador: gracias a la exportación LiteRT int8, la transcripción y evaluación pueden ejecutarse íntegramente en el cliente sin subir audio, lo que preserva la privacidad.
- Evaluación automática de exámenes de recitación: las métricas PER por regla permiten puntuar automáticamente la precisión de un recitador en cada aspecto del tajwid.
- Herramientas de memorización del Corán: la transcripción alineada con el texto permite detectar omisiones o errores en la recitación memorizada.
- Investigación en fonética árabe: el modelo proporciona transcripción a nivel de fonemas y métricas por regla, útil para estudios lingüísticos.
- Aplicaciones móviles de bajo consumo: la cuantización int8 y el tamaño de 110M parámetros facilitan el despliegue en dispositivos con recursos limitados.
- Transcripción de archivos de audio de recitación para su indexación y búsqueda posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (model-index vacío; datos de la model card):

| Métrica | Valor |
|---|---|
| Average PER | 0.8430 |
| Loss | 0.3115 |
| Per Ghonna | 0.8932 |
| Per Hams Or Jahr | 0.9602 |
| Per Istitala | 0.8115 |
| Per Itbaq | 1.0 |
| Per Phonemes | 0.0693 |
| Per Qalqla | 0.9862 |
| Per Safeer | 0.9972 |
| Per Shidda Or Rakhawa | 0.9966 |
| Per Tafashie | 0.6659 |
| Per Tafkheem Or Taqeeq | 0.9323 |
| Per Tikraar | 0.9607 |
| Silence Per | 0.0004 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 110M parámetros, la inferencia en fp32 requiere aproximadamente 0,45 GB de pesos, y en int8 alrededor de 0,11 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: sí, dado el reducido número de parámetros.
- Opciones de despliegue: transformers, LiteRT/TFLite (int8, navegador), y potencialmente llama.cpp u Ollama no aplican por ser un modelo de audio; vLLM y TGI no están documentados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de ASR coránico con streaming y evaluación de tajwid.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), lo que limita la reproducibilidad del entrenamiento.
- El modelo está especializado exclusivamente en recitación coránica en árabe; no se documenta su rendimiento en árabe general ni en otros idiomas.
- Las métricas de PER por regla presentan valores muy dispares (Itbaq 1.0 frente a Phonemes 0.0693), lo que sugiere un rendimiento desigual según la regla evaluada.
- Riesgo de alucinación en la transcripción no cuantificado; no se reportan pruebas fuera del dominio coránico.
- La licencia qml-1.0 es personalizada y restringe potencialmente el uso comercial; es imprescindible revisar el archivo LICENSE antes de desplegar en producción.
- No se documentan sesgos conocidos ni el proceso de selección del dataset de entrenamiento.
- El uso en streaming exige gestionar correctamente el estado de caché de la arquitectura cache-aware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obadx/muaalem-fastconformer-base-v1
- Demo LiteRT en Hugging Face Spaces: https://huggingface.co/spaces/obadx/muaalem-fastconformer-base-v1-demo
- Aplicación directa del Space: https://obadx-muaalem-fastconformer-base-v1-demo.static.hf.space
- Demo en GitHub Pages: https://obadx.github.io/quran-muaalem/
