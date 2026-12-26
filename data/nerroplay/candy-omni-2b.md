# nerroplay/Candy-Omni-2B

## Resumen

Candy Omni 2B es un checkpoint experimental publicado por el usuario nerroplay en Hugging Face, resultado de un ajuste fino completo (full fine-tune, sin LoRA) de LiquidAI/LFM3-Omni-2B, un modelo multimodal de la familia LFM3 con arquitectura `lfm3_omni` y 2.166.928.384 parámetros entrenables. El ajuste se realizó en tres etapas con un total de 5.664 pasos acumulados de actualización sobre la revisión `481be81f08f3a8f6bec402b3f413a8f07fa9f660` del modelo base.

El modelo resuelve, en principio, tareas conversacionales multimodales (texto y audio) con soporte declarado para inglés, hindi y maratí, e incluye el tokenizador de audio y la configuración multimodal nativa. Su relevancia es limitada y experimental: el propio autor lo describe como un "research candidate", con fallos detectados en comprobaciones de razonamiento multilingüe y sin validación de inteligibilidad en las formas de onda de voz generadas.

El repositorio ocupa 8,1 GB y se distribuye en safetensors (checkpoint nativo) y dos variantes GGUF de lenguaje, que requieren el proyector multimodal Q8_0 correspondiente. Es almacenamiento de modelo, no una API de inferencia desplegada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm3_omni` (arquitectura multimodal propietaria de la familia LFM3; detalles internos no disponibles) |
| Parametros totales | 2.166.928.384 parametros entrenables en el fine-tune; recuento de parametros del modelo sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (dos variantes de lenguaje; se cita explicitamente Q4 y Q8_0 para el proyector multimodal) |
| Idiomas soportados | ingles (en), hindi (hi), marati (mr) |
| Licencia | lfm-open-v1.0 (etiquetada como "other" en metadatos) |
| Formato de pesos | safetensors (checkpoint nativo) y GGUF |

Otros datos del repositorio: 906 descargas, 0 likes, creado el 2026-12-23, actualizado el 2026-12-23, pipeline no disponible. Etiquetas: safetensors, gguf, lfm3_omni, multimodal, full-finetune, custom_code, conversational, endpoints_compatible.

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-Omni-2B, un modelo multimodal de 2B con arquitectura `lfm3_omni` que incluye tokenizador de audio y configuración multimodal nativa en el checkpoint. Candy Omni 2B no introduce cambios arquitectónicos documentados: es un ajuste fino completo de todos los pesos (no LoRA), con 2.166.928.384 parámetros entrenables, distribuido en tres etapas y 5.664 pasos acumulados de actualización.

La etapa 3 incorporó datos de voz procedentes de `snorbyte/indic-text-audio-sample` (licencia CC BY 4.0, con atribución a sus contribuidores). No se documenta el volumen total de tokens, la composición completa del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. Los datos de entrenamiento no se redistribuyen en el repositorio.

## Capacidades

- Generación de texto conversacional en inglés, hindi y maratí.
- Procesamiento multimodal con audio: el checkpoint nativo incluye tokenizador de audio y configuración multimodal.
- Generación de voz: el autor confirma que se generaron formas de onda de audio, aunque sin validación de inteligibilidad.
- Plantilla de chat embebida en el GGUF, compatible con llama.cpp.
- Modo de generación de texto explicitado (generation mode "text") y razonamiento desactivable ("reasoning off") para peticiones solo de texto.
- Soporte de cuantización GGUF con proyector multimodal Q8_0 emparejado.
- No se documenta tool calling, function calling, razonamiento agéntico, visión ni matemáticas avanzadas.

## Casos de uso

- Prototipos de chat de texto multilingüe en inglés, hindi y maratí: el modelo puede gestionar turnos conversacionales usando la plantilla de chat embebida y el modo "text" con razonamiento desactivado, adecuado solo para experimentación.
- Investigación sobre ajuste fino completo en modelos multimodales: el checkpoint sirve como referencia reproducible de un full fine-tune en tres etapas con 5.664 pasos y sin LoRA, útil para estudiar efectos de datos de audio en modelos de 2B.
- Experimentos de síntesis de voz en lenguas índicas: la etapa de entrenamiento con `indic-text-audio-sample` permite probar generación de audio en hindi y maratí, siempre evaluando manualmente la inteligibilidad.
- Evaluación de cuantización GGUF con proyector multimodal: las variantes Q4 y Q8_0 del repositorio permiten comparar calidad de texto bajo cuantización con llama.cpp b11960 o superior.
- Investigación en fallos de razonamiento multilingüe: los fallos documentados en comprobaciones de razonamiento multilingüe y las imperfecciones de gramática en hindi y maratí lo convierten en un caso de estudio útil para análisis de errores.
- Integración en pipelines de prueba con llama.cpp: el modelo se puede cargar en entornos de desarrollo para validar plantillas de chat, prefill de asistente y manejo de tokens de modo audio sin invocar BOS manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única referencia a rendimiento es que la variante Q4 publicada pasó un saludo básico con la plantilla completa, incluyendo BOS y prefill de razonamiento del asistente; el autor indica que la integridad del archivo Q8 está verificada, pero que no es un benchmark de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el repositorio ocupa 8,1 GB, pero el material recuerda que el alcance del recuento de parámetros sin verificar no permite inferir tamaño de pesos ni VRAM.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no establecido; el autor declara que la RAM móvil, la velocidad y la calidad en el mundo real no están establecidas.
- Opciones de despliegue: llama.cpp b11960 o superior (compatible con las variantes GGUF y la plantilla de chat embebida); el repositorio no es una API de inferencia desplegada. vLLM, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponible; el autor recomienda hacer benchmarks en el dispositivo por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Candy Omni 2B | 2.166.928.384 entrenables (sin verificar) | no disponible | en, hi, mr | lfm-open-v1.0 | Hugging Face (checkpoint experimental) |
| LiquidAI/LFM3-Omni-2B (modelo base) | no disponible | no disponible | no disponible | lfm-open-v1.0 | Hugging Face, revision 481be81f... |
| Alternativas de 2B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un "research candidate" declarado por el autor: algunos controles de razonamiento multilingüe fallaron.
- La inteligibilidad de las formas de onda de voz generadas no está validada.
- La gramática en hindi y maratí sigue siendo imperfecta.
- Al omitir manualmente el BOS o el prefill requerido del asistente pueden activarse tokens de modo audio, lo que rompe las peticiones solo de texto.
- La RAM móvil, la velocidad, la ejecución de herramientas y la calidad real no están establecidas.
- El recuento de parámetros está sin verificar; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.
- Las variantes GGUF de lenguaje requieren el proyector multimodal Q8_0 emparejado; usar un proyector incorrecto invalida la inferencia.
- La licencia lfm-open-v1.0 (etiquetada como "other") impone sus propios términos; el material remite a LICENSE y NOTICE.txt y no detalla restricciones de uso comercial.
- Los datos de entrenamiento no se redistribuyen y la etapa 3 usa datos bajo CC BY 4.0 con obligación de atribución.
- El repositorio es almacenamiento de modelos, no un servicio de inferencia; para producción se recomienda capa de aplicación con RAG/agentes y benchmarks de dispositivo independientes.

## Enlaces

- Hugging Face: https://huggingface.co/nerroplay/Candy-Omni-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Dataset de audio de la etapa 3: https://huggingface.co/datasets/snorbyte/indic-text-audio-sample
- Licencia LFM Open v1.0 y NOTICE.txt: incluidos en el repositorio (README, LICENSE y NOTICE.txt)
- Carpeta GGUF y reportes: `gguf/` y `reports/` dentro del repositorio
