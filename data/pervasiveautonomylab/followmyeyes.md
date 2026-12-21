# PervasiveAutonomyLab/FollowMyEyes

## Resumen

FollowMyEyes es un modelo publicado por PervasiveAutonomyLab en Hugging Face, etiquetado como `scanpath-prediction`, `eye-tracking`, `backdoor-attack` y `ai-security`, con referencia al articulo arXiv:2604.08766. Por las etiquetas y el nombre del repositorio, el modelo esta orientado a la prediccion de trayectorias oculares (scanpaths) y a la investigacion de ataques de puerta trasera (backdoor) en modelos de seguimiento de la mirada. No es un modelo de lenguaje generativo, sino un modelo de vision/seguridad con proposito de investigacion.

El repositorio tiene un tamano de 33,1 GB en formato PyTorch, lo que sugiere pesos de gran tamano o multiples checkpoints incluidos. La ficha disponible no detalla arquitectura, numero de parametros ni contexto, por lo que varios campos se marcan como no disponibles. El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos.

Su relevancia actual radica en la seguridad de sistemas de eye-tracking y en el estudio de vulnerabilidades de tipo backdoor en modelos de prediccion de scanpaths, un area con implicaciones en interfaces humano-computador, conduccion asistida y evaluacion de atencion visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: pytorch, scanpath-prediction) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | pesos PyTorch (repositorio de 33,1 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura en la informacion proporcionada. Las etiquetas del repositorio indican que se trata de un modelo de prediccion de scanpaths (trayectorias de fijacion ocular) implementado en PyTorch, y que esta vinculado a un estudio sobre ataques de puerta trasera (`backdoor-attack`) y seguridad de IA (`ai-security`), con articulo asociado arXiv:2604.08766.

Tampoco se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste como RLHF o DPO, ni innovaciones tecnicas concretas. El tamano del repositorio (33,1 GB) sugiere la inclusion de pesos de gran volumen o de varios artefactos, pero no permite inferir el numero de parametros.

## Capacidades

- Prediccion de scanpaths: generacion o estimacion de trayectorias de fijacion ocular a partir de estimulos visuales, segun las etiquetas del repositorio.
- Investigacion de seguridad: soporte para el estudio de ataques de puerta trasera en modelos de eye-tracking.
- Procesamiento en PyTorch: integrable en pipelines de investigacion basados en PyTorch.
- Generacion de texto: no disponible (no es un modelo de lenguaje).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): la etiqueta `scanpath-prediction` implica entrada visual, pero no se detallan modalidades adicionales.

## Casos de uso

- Investigacion en seguridad de modelos de eye-tracking: el modelo permite reproducir y evaluar ataques de puerta trasera sobre sistemas de prediccion de scanpaths, comparando el comportamiento con y sin disparadores maliciosos.
- Evaluacion de robustez en interfaces humano-computador: se puede emplear para medir como un ataque backdoor altera la prediccion de la mirada y, con ello, la interaccion en interfaces basadas en atencion visual.
- Analisis de atencion visual en entornos controlados: uso del modelo para predecir trayectorias de fijacion en estimulos de investigacion y comparar con datos reales de eye-tracker.
- Conduccion asistida y monitorizacion de conductor (investigacion): estudio de como modelos de scanpath pueden verse comprometidos en escenarios de atencion visual, con implicaciones para sistemas de deteccion de fatiga o distraccion.
- Benchmarking de defensas frente a backdoors: el modelo sirve como base para probar tecnicas de deteccion, saneamiento o mitigacion de puertas traseras en modelos de vision.
- Docencia y reproduccion de articulos cientificos: permite a grupos de investigacion reproducir los experimentos del articulo arXiv:2604.08766 con los pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 33,1 GB, por lo que el almacenamiento necesario es de al menos ese tamano; la VRAM dependera de la arquitectura y del tipo de carga.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan opciones especificas (vLLM, llama.cpp, Ollama, TGI); al ser un modelo PyTorch, el despliegue previsible es mediante scripts de PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de prediccion de scanpaths ni de backdoor en eye-tracking.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Informacion tecnica incompleta: no se detallan arquitectura, parametros, contexto ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en produccion.
- Uso orientado a investigacion: las etiquetas `backdoor-attack` y `ai-security` indican un proposito de estudio de vulnerabilidades; no se recomienda su uso directo en sistemas de produccion sin evaluacion previa.
- Riesgo de comportamiento malicioso inducido: al tratarse de un modelo vinculado a ataques de puerta trasera, podria contener disparadores que alteren sus predicciones en condiciones especificas.
- Licencia MIT: permite uso comercial y modificacion, pero debe verificarse el cumplimiento de las condiciones de acceso del repositorio gated.
- Idiomas y sesgos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero no se dispone de informacion sobre la fiabilidad de las predicciones de scanpath.

## Enlaces

- Hugging Face: https://huggingface.co/PervasiveAutonomyLab/FollowMyEyes
- Articulo arXiv: https://arxiv.org/abs/2604.08766
