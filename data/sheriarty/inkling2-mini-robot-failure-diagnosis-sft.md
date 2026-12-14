# sheriarty/inkling2-mini-robot-failure-diagnosis-sft

## Resumen

Inkling2-mini-robot-failure-diagnosis-sft es un ajuste fino supervisado (SFT) del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario sheriarty. El modelo está especializado en el diagnóstico de fallos en robots y se distribuye como la base congelada sobre la que se construyeron cinco rondas posteriores de aprendizaje por refuerzo (RL). Fue desarrollado para la competición White Circle Halo y entrenado con la herramienta Halo.

Se trata de la segunda época de un proceso de SFT en el que el adaptador quedó fusionado con el modelo base. El resultado es un checkpoint de aproximadamente 20,2 GB en formato safetensors cuantizado a 8 bits mediante modelopt, con licencia Apache 2.0. El modelo base Inkling-2-Mini pertenece a Thinking Machines.

La relevancia de esta ficha es acotada: se trata de un artefacto muy específico, con cero descargas y cero likes en el momento de la consulta, orientado a un dominio vertical (diagnóstico de fallos de robots) y ligado a un benchmark concreto (ViFailback-Bench). No debe confundirse con un modelo de propósito general, sino con un componente de un pipeline de investigación en robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Inkling-2-Mini) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (modelopt); el repositorio se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8-bit, modelopt) |

## Arquitectura y entrenamiento

La arquitectura concreta del modelo base Inkling-2-Mini no se detalla en la información disponible, por lo que no es posible confirmar si se trata de un transformer denso, un MoE o una arquitectura híbrida. Lo que sí se documenta es el proceso de ajuste: se aplicó un SFT durante dos épocas sobre el modelo base, con el adaptador posteriormente fusionado en los pesos. El resultado se cuantizó a 8 bits con modelopt, lo que explica el tamaño del repositorio (20,2 GB) y la etiqueta 8-bit.

El entrenamiento utilizó el split de entrenamiento de ViFailback junto con datos de Guardian. La evaluación se realizó sobre 500 episodios provenientes de un split de benchmark separado, ViFailback-Bench, lo que indica una separación limpia entre datos de entrenamiento y de evaluación. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO en este checkpoint; el autor indica que este es la base congelada de cinco rondas de RL posteriores, que no forman parte de este repositorio.

## Capacidades

- Diagnóstico de fallos en robots: es la capacidad central para la que fue entrenado el modelo, orientada a identificar y describir fallos a partir de episodios de interacción robótica.
- Razonamiento sobre episodios: el modelo trabaja sobre el formato de datos de ViFailback, lo que sugiere capacidad de procesar secuencias de observaciones y estados de un episodio.
- Generación de texto descriptivo: produce explicaciones de diagnóstico en lenguaje natural.
- Capacidades heredadas del modelo base Inkling-2-Mini: no documentadas en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el diseño como base de rondas de RL sugiere que se buscaba un comportamiento agéntico, pero no se confirma.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Diagnóstico automático de fallos en flotas de robots: el modelo puede analizar episodios de operación y generar una descripción del fallo, lo que permite priorizar mantenimiento correctivo en lugar de revisiones manuales episodio a episodio.
- Post-mortem de incidentes en robótica industrial: dado un episodio fallido registrado, el modelo genera una hipótesis de causa raíz que el equipo de ingeniería puede revisar, reduciendo el tiempo de análisis.
- Base para experimentos de RL: al ser el checkpoint congelado previo a cinco rondas de RL, sirve como punto de partida reproducible para investigadores que quieran replicar o extender el pipeline de Halo.
- Evaluación comparativa en ViFailback-Bench: útil como referencia SFT frente a los checkpoints posteriores de RL, para medir la ganancia de cada ronda de refuerzo sobre los 500 episodios del benchmark.
- Etiquetado asistido de datos de fallos: el modelo puede proponer etiquetas de diagnóstico sobre nuevos episodios, que luego se validan manualmente, acelerando la construcción de datasets en dominios robóticos similares.
- Investigación en SFT de dominio vertical: sirve como ejemplo de ajuste supervisado con fusión de adaptador y cuantización 8-bit sobre un modelo base, útil para estudiar el impacto de estas decisiones en tareas de diagnóstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que la evaluación se realiza sobre 500 episodios de ViFailback-Bench, pero no incluye métricas numéricas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (20,2 GB) corresponde a pesos en 8 bits, pero el recuento de parámetros no está verificado y no debe inferirse de ese dato.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no es posible confirmarlo sin conocer el número de parámetros.
- Opciones de despliegue: el formato safetensors en 8 bits es compatible con stacks de inferencia habituales (vLLM, TGI, transformers con cuantización), pero no se documenta compatibilidad explícita con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de diagnóstico de fallos robóticos con los que establecer una comparación fiable de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está entrenado para diagnóstico de fallos de robots y no debe esperarse un comportamiento de propósito general.
- Datos de entrenamiento acotados: usa el split de ViFailback y datos de Guardian; el rendimiento fuera de esa distribución es incierto.
- Riesgo de alucinación: como todo modelo generativo ajustado con SFT, puede producir diagnósticos plausibles pero incorrectos, especialmente ante fallos no representados en el entrenamiento.
- Sesgos: no documentados en la información disponible.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base (Inkling-2-Mini) puede tener condiciones propias que conviene verificar antes de un despliegue en producción.
- Madurez: cero descargas y cero likes en el momento de la consulta; es un artefacto de investigación sin validación comunitaria.
- Naturaleza del checkpoint: es la base congelada previa a las rondas de RL, no la versión final optimizada del pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sheriarty/inkling2-mini-robot-failure-diagnosis-sft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
