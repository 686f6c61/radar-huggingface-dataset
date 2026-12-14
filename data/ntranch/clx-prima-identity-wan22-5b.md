# NTRanch/clx-prima-identity-wan22-5b

## Resumen

clx-prima-identity-wan22-5b es un conjunto de checkpoints LoRA (adaptadores de bajo rango) entrenados sobre el modelo base Wan-AI/Wan2.2-TI2V-5B, un modelo de generacion de video texto-imagen-a-video de 5.000 millones de parametros desarrollado por Alibaba Wan. El repositorio lo publica el usuario NTRanch como copia de archivo de un entrenamiento LoRA realizado el 3 de diciembre de 2026 con la herramienta ai-toolkit, y contiene los estados intermedios del entrenamiento (pasos 500, 1000, 1500, 2000 y el guardado final) junto con el estado del optimizador.

No se trata de un modelo independiente, sino de un artefacto de ajuste fino orientado a preservar la identidad de un sujeto concreto (el nombre "identity" del repositorio sugiere un entrenamiento de consistencia de identidad, habitual en la generacion de video con personajes recurrentes). El repositorio ocupa 1,5 GB y no incluye pesos completos del modelo base, por lo que su uso requiere descargar Wan2.2-TI2V-5B por separado.

La relevancia es limitada fuera del contexto del autor: cero descargas, cero likes y ausencia de model card descriptiva con hiperparametros, dataset o resultados. Su interes practico radica en servir como ejemplo de flujo de entrenamiento LoRA sobre Wan2.2 en ai-toolkit y como posible referencia para quien quiera reproducir ajustes de identidad sobre ese modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan2.2-TI2V-5B (modelo base de difusion texto-imagen-a-video) |
| Parametros totales | no disponible (el adaptador LoRA no declara rango ni numero de parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base; no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (checkpoints de ai-toolkit; el repositorio contiene estados de entrenamiento y estado del optimizador) |

## Arquitectura y entrenamiento

El artefacto consiste en adaptadores LoRA entrenados sobre Wan2.2-TI2V-5B, un modelo de difusion para generacion de video a partir de texto e imagen con 5.000 millones de parametros. La model card no detalla el rango del LoRA, los modulos objetivo (attention, MLP), la tasa de aprendizaje ni el numero de pasos totales, aunque si menciona checkpoints en los pasos 500, 1000, 1500 y 2000 mas el guardado final, lo que indica un entrenamiento de al menos 2.000 pasos.

El entrenamiento se realizo con ai-toolkit el 3 de diciembre de 2026 en lo que el autor denomina "cleanroom LoRA training run". No se especifica el dataset (numero de imagenes o videos, resolucion, composicion), ni si hubo aumento de datos o regularizacion. El repositorio incluye el estado del optimizador, lo que permite reanudar el entrenamiento, pero no se documentan metricas de calidad ni comparaciones con el modelo base.

## Capacidades

- Generacion de video condicionada por texto e imagen, heredada del modelo base Wan2.2-TI2V-5B.
- Preservacion de identidad de un sujeto concreto (proposito inferido del nombre del repositorio), tipicamente para generar clips consistentes de un personaje.
- Ajuste fino adicional sobre el modelo base: los adaptadores pueden combinarse con el checkpoint original de Wan2.2.
- Reanudacion del entrenamiento gracias a la inclusion del estado del optimizador.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue especifico del adaptador.

## Casos de uso

- Generacion de video con personaje recurrente: usar los adaptadores para producir clips donde el sujeto mantenga rasgos faciales y vestuario consistentes entre tomas, aprovechando el ajuste de identidad sobre Wan2.2.
- Prototipado de pipelines de video generativo: servir como punto de partida para evaluar como responde Wan2.2-TI2V-5B a un LoRA de identidad antes de invertir en un entrenamiento propio con dataset mayor.
- Reproduccion de experimentos de ai-toolkit: el estado del optimizador permite reanudar o extender el entrenamiento, util para estudiar la evolucion de la calidad en los pasos 500-2000.
- Investigacion sobre LoRA en modelos de difusion de video: comparar los checkpoints intermedios para analizar como converge el ajuste de identidad a lo largo del entrenamiento.
- Archivado y auditoria de entrenamientos: el repositorio actua como copia de seguridad de los outputs, util para trazabilidad de experimentos internos.
- Base para fine-tuning adicional: los adaptadores pueden servir como inicializacion para un segundo ajuste sobre otro sujeto o estilo, reduciendo pasos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende enteramente de Wan2.2-TI2V-5B. Un modelo de difusion de video de 5.000 millones de parametros en precision fp16 requiere del orden de 10-12 GB solo para pesos, mas memoria para activaciones y latentes de video, que suele elevar el total muy por encima de eso.
- GPU recomendadas: no declaradas por el autor. Para el modelo base, GPUs de datacenter como A100 (40/80 GB) o H100 son el escenario habitual; en consumer, RTX 4090 (24 GB) puede ser insuficiente segun resolucion y duracion del clip.
- Cabe en consumer GPU: no confirmado; requiere probar con el modelo base y cuantizacion, no documentada aqui.
- Opciones de despliegue: no especificadas. El ecosistema de Wan2.2 suele integrarse en ComfyUI y diffusers; ai-toolkit se usaria para reentrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| clx-prima-identity-wan22-5b (este) | LoRA sobre 5B | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Wan-AI/Wan2.2-TI2V-5B (base) | 5B | no disponible en esta ficha | apache-2.0 | Hugging Face, modelo publico de referencia |
| LoRA de identidad alternativos sobre Wan2.2 | variable | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparables entre estos artefactos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta dataset, hiperparametros, rango del LoRA ni metricas, lo que impide evaluar su calidad de forma objetiva.
- El repositorio no incluye los pesos del modelo base; es imprescindible descargar Wan2.2-TI2V-5B por separado y respetar su licencia.
- El nombre sugiere un ajuste de identidad sobre un sujeto concreto; su uso con personas reales puede plantear problemas de consentimiento, suplantacion y derechos de imagen.
- Riesgo de sobreajuste al sujeto de entrenamiento y de degradacion de la capacidad generativa general del modelo base.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- No se declaran idiomas soportados; el comportamiento multilingue dependera del modelo base.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base y de las herramientas usadas (ai-toolkit) antes de un uso comercial.
- El estado del optimizador incluido puede contener informacion del proceso de entrenamiento; revisar antes de redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NTRanch/clx-prima-identity-wan22-5b
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Herramienta de entrenamiento ai-toolkit: no disponible en la informacion proporcionada.
