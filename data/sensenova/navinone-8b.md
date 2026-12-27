# sensenova/NavInOne-8B

## Resumen
NavInOne-8B es un modelo multimodal de 8B parámetros orientado a navegación secuencial multiobjetivo, desarrollado por SenseNova (OpenSenseNova). Se inicializa a partir de SenseNova-SI-1.4-InternVL3-8B y se entrena para descomponer instrucciones en subobjetivos ordenados, predecir acciones, identificar regiones, determinar si dos vistas pertenecen a la misma región y comprobar la visibilidad del objetivo. Su pipeline en Hugging Face es image-text-to-text, con arquitectura InternVL3 (transformer multimodal con encodeo visual) y pesos en safetensors de 7.944.373.760 parámetros totales. Es relevante ahora porque aborda la navegación secuencial multiobjetivo en entornos 3D (LHPR-VLN y MultiON 2.0) mediante aprendizaje conjunto de capacidades, manteniendo un grafo de memoria espacial entre subobjetivos. Publicado el 17 de diciembre de 2026 bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en InternVL3 (VLM image-text-to-text) |
| Parámetros totales | 7.944.373.760 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos safetensors; el pipeline de evaluación usa vLLM) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
NavInOne-8B se inicializa desde SenseNova-SI-1.4-InternVL3-8B, un modelo de la familia InternVL3 con codificador visual y lenguaje en un transformer multimodal, y se ajusta durante una época sobre aproximadamente 13,03 millones de ejemplos, repartidos por igual entre LHPR-VLN y MultiON. El entrenamiento es conjunto (joint capability learning): el modelo aprende a descomponer instrucciones en subobjetivos ordenados, predecir acciones, identificar regiones, determinar si dos vistas pertenecen a la misma región y comprobar la visibilidad del objetivo. Durante la navegación, el agente mantiene un grafo de memoria espacial entre subobjetivos y revisa las observaciones recientes para confirmar la presencia del objetivo antes de detenerse. No se indica uso de RLHF o DPO.

## Capacidades
- Generación y comprensión de texto e imágenes en formato conversacional (image-text-to-text).
- Descomposición de instrucciones secuenciales en subobjetivos ordenados.
- Predicción de acciones para navegación en entornos 3D.
- Identificación de regiones y comprobación de si dos vistas pertenecen a la misma región.
- Verificación de visibilidad de objetivos antes de detener la navegación.
- Mantenimiento de un grafo de memoria espacial multi-subobjetivo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: parcial (agente de navegación con memoria espacial).
- Capacidades multilingües: no disponibles.
- Capacidades especiales: modelado para tareas de navegación sequencial multiobjetivo.

## Casos de uso
- Navegación robótica en interiores con metas secuenciales: el modelo descompone instrucciones compuestas en subobjetivos y predice acciones, usando memoria espacial entre subobjetivos para recorrer viviendas o almacenes.
- Evaluación benchmark de VLN y MultiON: reproduce métricas SR, ISR, CSR, CGT, Success, Progress, SPL y PPL sobre LHPR-VLN-114 y MultiON 2.0 con datos públicos.
- Búsqueda de objetos en entornos HM3D: integrado con Habitat-Sim para localizar objetos naturales o cilíndricos en episodios multiobjetivo.
- Investigación en aprendizaje conjunto de capacidades: base para estudiar cómo el entrenamiento multi-tarea mejora navegación secuencial.
- Integración en pipelines de agentes embodied: servido con vLLM y consultado por un agente de control que recibe observaciones visuales y devuelve acciones.
- Experimentación académica reproducible: datasets y scripts de evaluación públicos en Hugging Face, GitHub y Zenodo/arXiv para comparar contra NavInOne.

## Benchmarks y rendimiento
Todos los resultados son porcentajes. Métricas de LHPR-VLN-114 (114 episodios de test):

| Método | SR | ISR | CSR | CGT |
| :--- | ---: | ---: | ---: | ---: |
| NavInOne | 11.40 | 31.63 | 25.77 | 27.20 |

Métricas de MultiON 2.0 (1.050 episodios de validación por ajuste):

| Ajuste | Success | Progress | SPL | PPL |
| :--- | ---: | ---: | ---: | ---: |
| 3ON-CYL | 41.33 | 54.03 | 12.00 | 17.39 |
| 3ON-NAT | 39.24 | 53.68 | 11.54 | 17.49 |
| 5ON-CYL | 25.90 | 44.32 | 6.91 | 12.46 |
| 5ON-NAT | 22.76 | 42.76 | 6.09 | 12.08 |

3ON y 5ON se refieren a secuencias de 3 y 5 objetivos; AT indica cilindros y NAT objetos naturales. No se han publicado resultados de benchmarks en la información disponible para comparativos (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada (modelo de ~7,94B parámetros; el tamaño del repositorio es de 15,9 GB en safetensors).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU consumer: no disponible; la evaluación oficial usa vLLM.
- Opciones de despliegue: vLLM (servidor de evaluación) y transformers (librería declarada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos comparativos de modelos equivalentes en la información proporcionada. El modelo base SenseNova-SI-1.4-InternVL3-8B y los conectores de la familia InternVL3 pueden considerarse alternativas de partida, pero no hay métricas conjuntas publicadas en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- |
| NavInOne-8B | 7.94B | No disponible | Apache 2.0 | Hugging Face, ModelScope |
| SenseNova-SI-1.4-InternVL3-8B | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no disponible; en tareas de navegación el modelo decide acciones y regiones, no texto libre, pero puede predecir acciones incorrectas.
- Limitaciones de contexto o idioma: contexto máximo e idiomas soportados no disponibles.
- Restricciones de licencia: Apache 2.0; no se indican restricciones adicionales para uso comercial.
- Caveats para producción: requisitos de Habitat-Sim, CUDA y EGL; la evaluación con HM3D requiere token de Matterport y API; los resultados publicados corresponden a entornos de benchmark 3D, no a uso general de VQA; usar `custom_code` y `internvl_chat` en transformers.
- Rendimiento modesto en LHPR-VLN-114 (SR de 11,40), lo que limita su uso directo en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sensenova/NavInOne-8B
- Tamaño del repo: 15.9 GB
- Modelo en ModelScope: https://modelscope.cn/models/SenseNova/NavInOne-8B
- Dataset: https://huggingface.co/datasets/sensenova/NavInOne-Spatial
- Modelo base: https://huggingface.co/sensenova/SenseNova-SI-1.4-InternVL3-8B
- Paper: https://arxiv.org/abs/2612.37792
- Página del proyecto: https://opensensenova.github.io/NavInOne/
- Código: https://github.com/OpenSenseNova/NavInOne
- Guía de entorno: https://github.com/OpenSenseNova/NavInOne/blob/main/docs/environment.md
- Habitat Matterport 3D: https://matterport.com/habitat-matterport-3d-research-dataset
