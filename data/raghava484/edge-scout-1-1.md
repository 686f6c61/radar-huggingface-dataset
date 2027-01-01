# Raghava484/edge-scout-1.1

## Resumen

Edge Scout 1.1 es un ajuste fino (fine-tune) de tipo instruct publicado por el usuario Raghava484 en Hugging Face, derivado del modelo meta-llama/Llama-4-Scout-17B-16E-Instruct de Meta. Se distribuye en formato safetensors con código personalizado (`custom_code`) y una licencia CC BY-NC-ND 4.0, lo que restringe su uso a fines no comerciales y prohíbe obras derivadas. El repositorio está marcado como restringido (gated) y ocupa 22,3 GB.

Los metadatos del Hub indican 11.129.164.800 parámetros en los pesos completos, coherente con un modelo Mixture-of-Experts (MoE) del que solo se activa una fracción por token (la arquitectura base, Llama 4 Scout, es de 17B totales con 16 expertos y alrededor de 1B activos). El acceso es muy incipiente: 2 descargas y 13 likes en el momento de la consulta, con creación el 25 de diciembre de 2026.

Su relevancia es limitada y local: no hay información pública sobre el proceso de ajuste, los datos de entrenamiento ni evaluaciones de rendimiento. Los valores de parámetros totales de la ficha reflejan los metadatos del Hub, no necesariamente los parámetros activos reales del modelo MoE base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), derivada de Llama 4 Scout-17B-16E-Instruct |
| Parametros totales | 11.129.164.800 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-ND 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste del checkpoint instructivo base `meta-llama/Llama-4-Scout-17B-16E-Instruct`, por lo que hereda la arquitectura MoE de Llama 4 Scout (16 expertos enrutables). No se proporciona en la información disponible detalle sobre el número de capas, dimensiones ocultas, mecanismo de atención, ni sobre si el fine-tune ha modificado el enrutamiento o la configuración de expertos.

Tampoco hay datos públicos sobre el volumen de tokens utilizados en el ajuste, la composición del dataset, ni el uso de técnicas de alineación como RLHF o DPO. Se desconoce si el entrenamiento utilizó infraestructura propia, un framework concreto o un método de destilación. La ausencia de estos datos impide verificar la calidad o el propósito exacto del ajuste.

## Capacidades

- Generación de texto conversacional, como indica el pipeline `text-generation` y el tag `conversational`.
- Herencia potencial de las capacidades del modelo base Llama 4 Scout-17B-16E-Instruct (razonamiento, código, matemáticas), aunque no confirmadas para este ajuste.
- Compatibilidad con `custom_code`: requiere cargar código adicional del repositorio para ejecutar el modelo.
- No se han documentado capacidades específicas de tool calling, function calling, agentes o multimodalidad en este checkpoint.
- No se conoce si soporta modo thinking ni etiquetas think, visión o audio.

## Casos de uso

- Experimentación académica con MoE: útil como punto de partida para investigadores que quieran estudiar el comportamiento de un MoE ajustado, dado que el modelo base Llama 4 Scout es conocido y las modificaciones del fine-tune pueden analizarse.
- Prototipado de chatbots no comerciales: puede emplearse en proyectos personales o de investigación que requieran generación de texto conversacional, siempre que se respete la licencia CC BY-NC-ND.
- Reproducción de investigaciones abiertas sobre Llama 4: permite comparar el comportamiento del checkpoint ajustado frente al instructivo original.
- Generación de texto en entornos de baja demanda: con 2 descargas, el modelo no está orientado a producción, pero puede convertirse en base para pruebas internas de laboratorio.
- Integración en pipelines con `custom_code`: para entornos que gestionen la carga de código personalizado (por ejemplo, frameworks con `trust_remote_code`), es posible ejecutar el modelo para tareas de generación condicionada.
- Evaluación comparativa de ajustes comunitarios: sirve como ejemplo de fine-tune de bajo perfil para estudiar cómo se publican y documentan modelos en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos safetensors de 22,3 GB, en precisión de 16 bits se requiere aproximadamente 22-24 GB de VRAM para cargar el modelo completo; si se cuantiza a 8 bits, la huella estimada rondaría 11-13 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: no disponible; para el tamaño del checkpoint serían necesarias GPUs de 24 GB o superiores (RTX 3090/4090, A100 40GB/80GB, H100) según el modo de ejecución y el soporte MoE.
- Cabida en GPU de consumo: podría caber en una RTX 4090 (24 GB) en 16 bits si no hay overhead adicional, aunque no hay confirmación; en 8 bits cabría en GPUs de 12-16 GB.
- Opciones de despliegue: no confirmadas. Por el formato safetensors y el `custom_code`, se requeriría `transformers` con `trust_remote_code=True`, o bien vLLM/TGI si estos frameworks soportan la arquitectura MoE subyacente (no verificado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raghava484/edge-scout-1.1 | 11,13B (metadatos Hub) | no disponible | no disponible | CC BY-NC-ND 4.0 | Hugging Face (gated) |
| meta-llama/Llama-4-Scout-17B-16E-Instruct | 17B totales, ~1B activos | no disponible en esta ficha | benchmarks oficiales disponibles (no detallados aquí) | Llama 4 license | Hugging Face (gated) |
| Alternativas de 11-17B instruct | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa no permite elaborar scoring absoluto: no hay resultados de benchmarks para el modelo ajustado ni detalles públicos del base en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-ND 4.0: prohíbe uso comercial, obras derivadas y requiere atribución; esto limita su uso en producción.
- Repositorio gated: requiere aceptar condiciones en Hugging Face antes de descargar.
- `custom_code`: la carga implica ejecutar código del repositorio, lo cual supone un riesgo de seguridad si no se audita el código.
- Idiomas no documentados: no se sabe qué lenguas cubre el ajuste ni si mantiene la cobertura multilingüe del base.
- Riesgo de alucinación y sesgos: no se han publicado análisis; al ser un fine-tune comunitario con muy pocas descargas, la calidad y fiabilidad no están validadas.
- Sin datos de entrenamiento: imposible evaluar la reproducibilidad o las condiciones de generación del ajuste.
- Posible divergencia respecto al modelo base: se desconoce si las capacidades del Llama 4 Scout original se preservan plenamente.

## Enlaces

- Hugging Face: https://huggingface.co/Raghava484/edge-scout-1.1
- Modelo base: https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct
- Paper y blogs adicionales: no disponible.
