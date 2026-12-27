# Redzin/Crisalida-0.5B-Q8_0

## Resumen

Crisálida-0.5B-Q8_0 es un modelo conversacional de 493.142.016 parámetros derivado de `Polygl0t/Tucano3-0.5B-Instruct` mediante un ajuste fino con LoRA sobre 20 ejemplos sintéticos, orientado a una personalidad "fofa, carinhosa, amiga e acolhedora". Lo publica el usuario Redzin en el Hub de Hugging Face y se distribuye en formato GGUF cuantizado en Q8_0, compatible con llama.cpp y preparado para despliegue offline en dispositivos Android.

El modelo no es un desarrollo desde cero: es un adaptador LoRA entrenado en CPU con unos 5 millones de parámetros entrenables, fusionado al checkpoint BF16 del modelo base y posteriormente convertido a GGUF. Su relevancia práctica es limitada pero concreta: sirve como ejemplo de personalización lingüística en portugués con recursos mínimos y como base de una aplicación móvil experimental de chat sin conexión.

El repositorio ocupa 0,5 GB, no registra descargas ni likes en el momento de la consulta y está etiquetado como compatible con endpoints. No se han publicado benchmarks ni datos de contexto y entrenamiento más allá de lo indicado en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base; detalles concretos no disponibles) |
| Parámetros totales | 493.142.016 (aproximadamente 0,5B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (GGUF); el autor indica que el checkpoint previo estaba en BF16 |
| Idiomas soportados | portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `Polygl0t/Tucano3-0.5B-Instruct`, del que no se detallan en la información disponible el tipo de atención, la posición de codificación ni la longitud de contexto. Se trata, por los metadatos del Hub, de un transformer de aproximadamente 493 millones de parámetros con variante instruct.

El proceso de adaptación consistió en un fine-tuning con LoRA ejecutado en CPU sobre 20 ejemplos conversacionales durante 3 épocas, con aproximadamente 5 millones de parámetros entrenables. Posteriormente el adaptador se fusionó al checkpoint BF16, se convirtió a GGUF y se cuantizó a Q8_0. No se documentan etapas de RLHF, DPO ni datos adicionales de preentrenamiento. La model card indica explícitamente que la personalidad es una primera versión basada en ejemplos sintéticos.

## Capacidades

- Generación de texto conversacional en portugués con un registro de personalidad definido (afectuosa y acogedora).
- Conversación de tipo instruct heredada de `Polygl0t/Tucano3-0.5B-Instruct`.
- Ejecución local con llama.cpp, incluido despliegue offline en Android según el proyecto enlazado.
- Compatibilidad con endpoints según los tags del Hub.
- Soporte de tool calling, function calling, agentes, visión, audio o modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Chat conversacional en portugués para aplicaciones móviles sin conexión: el modelo cabe en un dispositivo Android con 0,5 GB de pesos en Q8_0 y se ejecuta mediante llama.cpp, por lo que funciona sin red ni backend.
- Prototipado de personalidades conversacionales: al haberse construido con 20 ejemplos y LoRA, sirve como plantilla metodológica para demostrar que un ajuste mínimo en CPU modifica el tono de un modelo base de 0,5B.
- Asistente de acompañamiento lúdico en portugués: para demos de ficción, personajes de juego o apps de bienestar con respuestas afectuosas y sin requisitos de precisión factual.
- Evaluación educativa de cuantización y despliegue: el repositorio permite reproducir el flujo LoRA en CPU, fusión en BF16, conversión a GGUF y cuantización Q8_0 con un caso real.
- Generación de respuestas breves con baja latencia en entornos con recursos muy limitados (Raspberry Pi, teléfonos de gama media), al estar el modelo por debajo de 0,5B de parámetros.
- Integración en pipelines experimentales de chat con endpoints: el tag `endpoints_compatible` permite servir el modelo mediante infraestructura gestionada del Hub para pruebas de interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: aproximadamente 0,5-0,7 GB incluyendo la ventana de contexto y el overhead del runtime de llama.cpp.
- GPU recomendadas: no se especifica en la información disponible. Por tamaño, cualquier GPU consumer con 2 GB o más de VRAM (GTX 1050 Ti, RTX 3050 móvil, integradas con memoria compartida) es suficiente.
- Cabe en GPU consumer: sí, ampliamente, al tratarse de un modelo de menos de 0,5B de parámetros cuantizado a 8 bits.
- Despliegue: llama.cpp (incluido el binario para Android del proyecto `crisalida-off`), Ollama y otros runtimes compatibles con GGUF; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Crisálida-0.5B-Q8_0 | 493.142.016 | no disponible | Apache 2.0 | GGUF Q8_0 en Hugging Face |
| Polygl0t/Tucano3-0.5B-Instruct | aproximadamente 0,5B (base) | no disponible | Apache 2.0 | checkpoints originales en Hugging Face |
| Alternativas de 0,5B (p. ej. Qwen3-0.6B, LFM2-700M) | no disponible en la información proporcionada | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenamiento con 20 ejemplos sintéticos y 3 épocas: la personalidad es superficial y puede degradarse fuera del registro de conversación previsto.
- Riesgo de alucinación alto, esperable en un modelo de 0,5B sin datos de preentrenamiento y ajuste documentados.
- Idiomas soportados limitados a portugués; no hay evidencia de buen rendimiento en castellano.
- Longitud de contexto no documentada: no conviene usarlo en tareas que dependan de ventanas largas.
- La model card advierte de que el modelo no tiene consciencia, sentimientos humanos ni memoria permanente; no debe presentarse ante usuarios como tal.
- Sin benchmarks, ni descargas, ni likes registrados en el momento de la consulta: es un artefacto experimental recién publicado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Redzin/Crisalida-0.5B-Q8_0
- Modelo base: https://huggingface.co/Polygl0t/Tucano3-0.5B-Instruct
- Proyecto de despliegue offline en Android: https://github.com/Testando0/crisalida-off
