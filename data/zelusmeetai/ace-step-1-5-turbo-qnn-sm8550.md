# zelusmeetai/ACE-Step-1.5-Turbo-QNN-SM8550

## Resumen
ACE-Step-1.5-Turbo-QNN-SM8550 es un paquete de binarios de contexto QNN HTP del decodificador VAE de ACE-Step 1.5 Turbo, compilados específicamente para el SoC Qualcomm Snapdragon SM8550 (QAIRT 2.52, precisión FP16). Lo publica el usuario zelusmeetai en Hugging Face y su propósito es habilitar la generación de música en dispositivo (on-device) dentro de la aplicación Túi AI.

El modelo subyacente es ACE-Step 1.5 Turbo, desarrollado por el equipo ACE-Step, un modelo de generación musical. En este repositorio no se redistribuyen los pesos originales en formato estándar, sino artefactos QNN compilados a partir de pesos GGUF obtenidos de un repositorio intermedio (Serveurperso/ACE-Step-1.5-GGUF). No hubo reentrenamiento ni ajuste fino: es una conversión de formato para inferencia acelerada en la NPU Hexagon de los Snapdragon de gama alta.

El repositorio es muy pequeño (0,4 GB), no tiene descargas ni likes y no incluye información sobre arquitectura del modelo original, tamaño de parámetros ni contexto. Su relevancia radica en ser un ejemplo de despliegue de modelos generativos de audio en hardware móvil mediante el stack QNN de Qualcomm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador VAE de ACE-Step 1.5 Turbo compilado como binarios QNN HTP (arquitectura del modelo base no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (según QAIRT 2.52); pesos de origen en GGUF |
| Idiomas soportados | no disponible (modelo de generación musical) |
| Licencia | MIT |
| Formato de pesos | QNN context binaries (HTP) para Snapdragon SM8550; pesos GGUF de origen |

## Arquitectura y entrenamiento
El repositorio contiene exclusivamente los binarios de contexto QNN del decodificador VAE de ACE-Step 1.5 Turbo, compilados con QAIRT 2.52 en precisión FP16 para el Hexagon Tensor Processor del Snapdragon SM8550. No se trata de un modelo entrenado desde cero por el autor del repositorio, sino de una conversión de los pesos GGUF publicados en Serveurperso/ACE-Step-1.5-GGUF.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del modelo base ACE-Step 1.5 Turbo. La model card indica explícitamente que no hubo reentrenamiento durante la conversión.

## Capacidades
- Generación musical en dispositivo: el decodificador VAE reconstruye audio a partir de representaciones latentes producidas por el modelo generativo ACE-Step 1.5 Turbo.
- Aceleración por NPU: los binarios QNN HTP están compilados para ejecutarse en el Hexagon HTP del Snapdragon SM8550.
- Integración en aplicaciones móviles: diseñado para su uso dentro de la app Túi AI.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio de entrada: no disponible; la salida es audio musical.

## Casos de uso
- Generación musical en aplicaciones móviles: integrar el decodificador VAE en una app Android para sintetizar pistas musicales localmente en dispositivos con Snapdragon SM8550, sin depender de la nube.
- Inferencia offline de audio: permitir la creación de música en modo avión o sin conexión, usando la NPU del teléfono para reducir el consumo energético frente a la CPU/GPU.
- Prototipado de apps de creación musical: servir como componente de decodificación en pipelines de generación musical dentro de apps experimentales como Túi AI.
- Reducción de costes de servidor: al ejecutar la decodificación VAE en el dispositivo, se elimina la necesidad de infraestructura de GPU para esa etapa del pipeline.
- Investigación en despliegue QNN: usar el repositorio como referencia para estudiar cómo compilar pesos GGUF de modelos de audio a binarios QNN HTP con QAIRT 2.52.
- Evaluación de latencia en dispositivo: medir el rendimiento del decodificador VAE en el HTP del SM8550 para decidir si conviene mantener el despliegue local o híbrido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/espacio: el repositorio ocupa 0,4 GB; los binarios QNN se cargan en memoria del dispositivo. No se indica la memoria total necesaria en ejecución.
- GPU/NPU recomendada: Qualcomm Snapdragon SM8550 (Snapdragon 8 Gen 2) con Hexagon HTP; es el único SoC para el que están compilados los binarios.
- Cabe en consumer GPU: no aplica; está pensado para NPU móvil, no para GPU de escritorio.
- Opciones de despliegue: Qualcomm AI Engine Direct / QNN (QAIRT 2.52) en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACE-Step-1.5-Turbo-QNN-SM8550 | Binarios QNN HTP del decodificador VAE | no disponible | MIT | Hugging Face (zelusmeetai) |
| ACE-Step-1.5-GGUF (Serveurperso) | Pesos GGUF del modelo base | no disponible | no disponible | Hugging Face |
| ACE-Step 1.5 Turbo (equipo ACE-Step) | Modelo generativo musical original | no disponible | MIT (según la model card del repositorio) | no disponible en la información proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Específico de hardware: los binarios solo funcionan en Snapdragon SM8550 con QAIRT 2.52; no son portables a otros SoC ni a GPU de escritorio sin recompilación.
- Solo decodificador VAE: el repositorio no contiene el modelo generativo completo, solo la etapa de decodificación de audio.
- Sin información de rendimiento: no hay benchmarks, latencias ni métricas de calidad publicadas.
- Repositorio sin validación comunitaria: 0 descargas y 0 likes; no hay evidencia de uso en producción.
- Riesgo de alucinación y sesgos: no aplica de forma directa a un decodificador VAE, pero no se dispone de información sobre sesgos del modelo base.
- Licencia MIT: permite uso comercial, pero debe verificarse que la licencia del modelo base ACE-Step 1.5 Turbo sea compatible; la model card afirma que es MIT.
- Sin documentación de cuantización alternativa: solo se menciona FP16; no hay versiones INT8/INT4 para reducir memoria.

## Enlaces
- Hugging Face: https://huggingface.co/zelusmeetai/ACE-Step-1.5-Turbo-QNN-SM8550
- Pesos GGUF de origen: https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
