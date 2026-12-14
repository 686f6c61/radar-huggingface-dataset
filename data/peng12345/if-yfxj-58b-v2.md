# peng12345/IF-YFXJ-58B-v2

## Resumen

IF-YFXJ-58B-v2 es un modelo de decisión ("decision-model") empaquetado como un servicio de ensemble que combina dos modelos miembro: IF-YFXJ-27B-v4 (27B parámetros) e IF-YFXJ-32B-v2 (32B parámetros). Lo desarrolla el usuario peng12345 y se publica en Hugging Face con fecha de diciembre de 2026. No es un modelo generativo de texto al uso: recibe un estado y un conjunto de preguntas tipadas (por ejemplo, preguntas de tipo "choice" con criterios y opciones), obtiene respuestas de ambos miembros y calcula una probabilidad combinada de 0,50 × p(27B-v4) + 0,50 × p(32B-v2) para cada opción, seleccionando la de mayor probabilidad y rompiendo empates exactos por el orden de las opciones.

El modelo resuelve tareas de enrutamiento y decisión estructurada sobre un estado de entrada, lo que resulta relevante para sistemas de clasificación y triaje automatizados donde se necesita una salida discreta y auditable en lugar de texto libre. La arquitectura subyacente de los miembros no se detalla en la información disponible, aunque el pipeline de inferencia emplea vLLM y el despliegue requiere dos GPU de 80 GB. El repositorio ocupa 117,3 GB en safetensors y la licencia es "other", con condiciones distintas para cada componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos modelos de decisión (27B-v4 y 32B-v2); arquitectura interna de cada miembro no disponible |
| Parametros totales | 58B (27B + 32B, según nombre y componentes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (27B-v4: CC BY-NC 4.0; 32B-v2: Apache-2.0; gateway y blend: Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

IF-YFXJ-58B-v2 no es un transformer monolítico, sino un gateway de ensemble que orquesta dos modelos miembro independientes. Cada miembro recibe el mismo estado y las mismas preguntas tipadas; el gateway alinea las respuestas por ID de pregunta y por ID de opción proporcionado por el llamante, y calcula para cada opción la media ponderada 0,50 × p(27B-v4) + 0,50 × p(32B-v2). Selecciona la opción con mayor probabilidad combinada y usa el orden de opciones para desempatar exactamente. El campo "noul" se combina directamente y las expectativas de puntuación se calculan a partir de la distribución ponderada de niveles. Cada petición exige una respuesta válida de ambos modelos.

Los miembros se ejecutan en entornos virtuales separados con vLLM como motor de inferencia (variables como VLLM_PORT y WEIGHT_LOAD_STRATEGY=eager aparecen en los scripts de arranque). No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El modelo base declarado son peng12345/IF-YFXJ-27B-v4 y peng12345/IF-YFXJ-32B-v2, lo que indica que el 58B-v2 es un ensamblaje de esos dos checkpoints más que un entrenamiento nuevo. La procedencia de componentes y los pesos del blend se documentan en components.json.

## Capacidades

- Decisión estructurada sobre preguntas tipadas (por ejemplo, preguntas de tipo "choice" con instrucciones y criterios).
- Enrutamiento y clasificación de tickets o casos hacia categorías predefinidas.
- Cálculo de expectativas de puntuación a partir de distribuciones ponderadas de niveles.
- Combinación de probabilidades de dos modelos mediante media ponderada fija (50/50).
- Desempate determinista por orden de opciones.
- Servicio HTTP con endpoint /v1/systemone y endpoint de salud /health.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Enrutamiento de tickets de soporte: el gateway recibe el texto del ticket como estado y una pregunta de tipo "choice" con criterios (billing, returns, support); devuelve la categoría con mayor probabilidad combinada de ambos miembros, lo que reduce el riesgo de que un solo modelo se equivoque en casos ambiguos.
- Triaje de incidencias en producción: se envía el estado de la incidencia y preguntas tipadas sobre severidad o equipo responsable; el blend 50/50 aporta una decisión más estable que un único miembro.
- Clasificación de solicitudes con criterios múltiples: al permitir varias preguntas en una misma petición, se pueden obtener decisiones independientes (prioridad, categoría, acción) en una sola llamada HTTP.
- Sistemas de decisión auditables: la salida incluye probabilidades por opción y el orden de desempate, lo que facilita registrar y revisar por qué se tomó cada decisión en un pipeline regulado.
- Evaluación con Decision Index Text 0.3: el modelo está pensado para ejecutarse contra el kit oficial de evaluación (pipeline decision_index con engine http), útil para comparar su rendimiento en suites de decisión congeladas.
- Despliegue en infraestructura con dos GPU de 80 GB: adecuado para equipos que ya disponen de nodos multi-GPU y quieren un servicio de decisión local sin depender de APIs externas.
- Integración en gateways propios: el endpoint /v1/systemone y el formato JSON de estado y preguntas permiten conectarlo a orquestadores existentes que necesiten una capa de decisión determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de artefactos de resultados de Decision Index Text 0.3 en el dataset peng12345/IF-YFXJ-58B-v2-decision-index-results, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: dos GPU de 80 GB (una por miembro, según las instrucciones de arranque con GPU_ID=0 y GPU_ID=1).
- Los checkpoints ocupan aproximadamente 118 GB en disco (el repo declara 117,3 GB).
- GPU recomendadas: NVIDIA con driver compatible con CUDA 13 y 80 GB por unidad (por ejemplo, A100 80GB o H100 80GB).
- No cabe en GPU de consumo: el requisito de dos GPU de 80 GB excluye RTX 4090 y similares.
- Sistema operativo y entorno: Linux x86-64, Python 3.12, dos entornos virtuales separados para los miembros.
- Opciones de despliegue: vLLM para cada miembro, más un gateway HTTP propio (serve.sh) que expone /health y /v1/systemone.
- Latencia y throughput: no disponibles; el runner HTTP de evaluación permite hasta 1.800 segundos por petición, lo que sugiere latencias potencialmente altas en cargas de evaluación.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (ensemble de decisión de 58B con dos miembros de 27B y 32B).

## Limitaciones y advertencias

- Licencia "other" con condiciones mixtas: el miembro 27B-v4 es CC BY-NC 4.0 (no comercial), lo que restringe el uso comercial del ensemble completo aunque el 32B-v2 sea Apache-2.0 y el gateway también.
- Requiere respuesta válida de ambos modelos en cada petición; si un miembro falla, la petición no se puede completar.
- Los pesos del blend están fijados a 0,50/0,50 y no se documenta posibilidad de ajustarlos.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide evaluar su comportamiento multilingüe o con estados largos.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de decisión sobre opciones cerradas, el riesgo se traslada a la selección incorrecta de opción.
- Sesgos conocidos: no disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validación comunitaria.
- La fecha de creación (diciembre de 2026) y la ausencia de benchmarks publicados aconsejan tratar el modelo como experimental hasta disponer de resultados reproducibles.
- El despliegue exige dos GPU de 80 GB, lo que limita su uso a infraestructura de gama alta.

## Enlaces

- Hugging Face: https://huggingface.co/peng12345/IF-YFXJ-58B-v2
- Dataset de resultados Decision Index: https://huggingface.co/datasets/peng12345/IF-YFXJ-58B-v2-decision-index-results
- Kit oficial de evaluación (commit fijado): https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d#quickstart-local
