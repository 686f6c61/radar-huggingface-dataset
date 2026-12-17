# Synaptics/LiquidAI-LFM2.5-230M-w8a8-torq

## Resumen
Synaptics/LiquidAI-LFM2.5-230M-w8a8-torq es una compilación preempaquetada en formato Torq VMFB del modelo LFM2.5-230M de Liquid AI, cuantizado en w8a8 (pesos y activaciones de 8 bits) y orientado a la NPU de borde Synaptics SL2619. No es un modelo entrenado desde cero por Synaptics, sino una redistribución cuantizada y compilada del modelo base LiquidAI/LFM2.5-230M, con la licencia y los avisos de atribución originales preservados.

El modelo subyacente es un LM híbrido conv/attention de 230 millones de parámetros, pensado para inferencia en dispositivos con recursos muy limitados. Esta build concreta resuelve el problema de desplegar generación de texto conversacional directamente en hardware de borde (NPU SL2619) sin necesidad de compilar el grafo desde el framework original.

Su relevancia radica en que demuestra el flujo de cuantización w8a8 y compilación a VMFB para NPUs de borde, un patrón cada vez más habitual para asistentes locales, IoT y dispositivos sin GPU dedicada. El repositorio ocupa 1,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida conv/attention (según model card del modelo base) |
| Parametros totales | 230M (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w8a8 (pesos y activaciones de 8 bits), formato Torq VMFB |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia "other") |
| Formato de pesos | Torq VMFB (compilado para NPU Synaptics SL2619) |

## Arquitectura y entrenamiento
El modelo base LFM2.5-230M emplea una arquitectura híbrida que combina capas convolucionales y de atención, según indica la model card del repositorio. Esta build concreta no añade entrenamiento: es una cuantización w8a8 del modelo original compilada a un artefacto Torq VMFB específico para la NPU Synaptics SL2619.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la propia compilación para NPU de borde y la cuantización de 8 bits.

## Capacidades
- Generación de texto y conversación (pipeline text-generation, etiqueta conversational).
- Inferencia optimizada para NPU de borde Synaptics SL2619 mediante Torq VMFB.
- Modelo cuantizado w8a8 para reducir huella de memoria y cómputo en dispositivos de borde.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible.

## Casos de uso
- Asistentes conversacionales locales en dispositivos de borde: el modelo puede ejecutarse en la NPU SL2619 para mantener diálogos básicos sin conexión a la nube, aprovechando su tamaño de 230M y la cuantización w8a8.
- Automatización de IoT y electrodomésticos conectados: generación de respuestas y comandos en lenguaje natural en hardware con presupuesto energético reducido.
- Interfaces de voz embebidas: integración como motor de texto en pipelines de ASR + LM en dispositivos con NPU dedicada.
- Clasificación y resumen de texto en el dispositivo: procesamiento de notas o mensajes cortos localmente para preservar la privacidad.
- Prototipado de aplicaciones de borde con Synaptics SL2619: validación de flujos de despliegue Torq VMFB antes de pasar a producción.
- Generación de texto auxiliar en aplicaciones de accesibilidad o wearables: respuestas cortas y sugerencias contextuales con latencia baja al ejecutarse en NPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPU Synaptics SL2619 (compilación Torq VMFB específica).
- VRAM/RAM estimada: no disponible; el repositorio ocupa 1,2 GB y la cuantización w8a8 reduce el peso respecto al modelo en precisión completa.
- GPU recomendadas: no aplica para esta build, que está compilada para NPU de borde.
- Compatibilidad con GPU de consumo: no disponible para este artefacto VMFB.
- Opciones de despliegue: runtime Torq de Synaptics para SL2619; para otros entornos sería necesario usar el modelo base LiquidAI/LFM2.5-230M.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synaptics/LiquidAI-LFM2.5-230M-w8a8-torq | 230M | no disponible | Torq VMFB (w8a8) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM2.5-230M | 230M | no disponible | no disponible | LFM Open License v1.0 | Hugging Face (modelo base) |
| Otros modelos de borde ~230M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base LiquidAI/LFM2.5-230M, del que esta build es una cuantización w8a8 compilada para NPU SL2619. No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias
- El artefacto está compilado específicamente para la NPU Synaptics SL2619; no es portable a GPU o CPU sin usar el modelo base.
- La cuantización w8a8 puede degradar la calidad respecto al modelo en precisión completa; no se han publicado métricas de esa degradación.
- Riesgo de alucinación inherente a un LM de 230M parámetros; no se han publicado evaluaciones.
- Idiomas soportados no disponibles; no se garantiza un buen rendimiento en castellano.
- Licencia LFM Open License v1.0: es necesario revisar sus términos antes de uso comercial; se incluyen LICENSE y NOTICE en el repositorio.
- Longitud de contexto no disponible, lo que limita la planificación de casos de uso con contexto largo.
- Repositorio con muy poca tracción (7 descargas, 0 likes) y sin benchmarks publicados; conviene validar en el hardware objetivo antes de producción.

## Enlaces
- Hugging Face: https://huggingface.co/Synaptics/LiquidAI-LFM2.5-230M-w8a8-torq
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Licencia: https://huggingface.co/Synaptics/LiquidAI-LFM2.5-230M-w8a8-torq/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/Synaptics/LiquidAI-LFM2.5-230M-w8a8-torq/blob/main/NOTICE
- Synaptics: https://www.synaptics.com/
