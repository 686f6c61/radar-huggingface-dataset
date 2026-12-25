# sdivyanshu90/agentreceipt-schema-validator-v1

## Resumen

AgentReceipt Schema Validator v1 es un validador determinista escrito en Python, publicado por el usuario sdivyanshu90, que comprueba la conformidad de recibos AgentReceipt v1 frente a un JSON Schema 2020-12 y verifica su consistencia interna. No es un modelo neuronal: se distribuye como artefacto bajo la librería `agentreceipt` con pipeline `other` y su función es validar estructura, identificadores, llamadas duplicadas, validez declarada, aserciones de estado, comprobaciones de handoff y coherencia con una traza proporcionada.

El problema que resuelve es el filtrado rápido y barato de recibos malformados antes de pasar a revisiones semánticas más costosas. Es adecuado para benchmarks sintéticos, comprobaciones en CI y triaje de recibos corruptos, pero un resultado positivo no demuestra que una herramienta se haya ejecutado ni que el agente haya alcanzado su objetivo.

Su relevancia actual es limitada pero concreta: cubre la capa de verificación determinista en evaluaciones de agentes y uso de herramientas, un nicho donde la mayoría de propuestas se apoyan en evaluadores basados en LLM. El proyecto es muy reciente (creado el 25 de diciembre de 2026) y no registra descargas ni likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Validador determinista en Python (no neuronal); comprobación de JSON Schema 2020-12 más reglas de consistencia |
| Parámetros totales | no disponible (no aplica: no es un modelo de pesos) |
| Parámetros activos | no aplica |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | MIT para código y artefactos; el dataset asociado es CC-BY-4.0 |
| Formato de pesos | no aplica; se distribuyen `agentreceipt_validator.py`, `receipt.schema.json`, `inference.py`, `example.json`, `metrics.json` y `predictions.jsonl` |

## Arquitectura y entrenamiento

No existe entrenamiento. El componente central es `agentreceipt_validator.py`, que expone la función `validate_receipt(receipt, trace)` y devuelve un diccionario con los campos `valid` y `error_codes`. Las comprobaciones cubren conformidad con el esquema `receipt.schema.json` (JSON Schema 2020-12), consistencia de identificadores, detección de llamadas duplicadas, validez declarada, aserciones de estado, comprobaciones de handoff y acuerdo con una traza suministrada. La taxonomía de errores está codificada en `model.json` y comprende 10 códigos en la versión v1.

La evaluación se realizó contra las etiquetas originales del dataset `sdivyanshu90/agentreceipt-seed-v1`. El split de test contiene 40 ejemplos procedentes de dos grupos de plantillas excluidos de los grupos de entrenamiento y validación. No hay fases de preentrenamiento, ajuste supervisado, RLHF ni DPO implicadas.

## Capacidades

- Validación de conformidad de recibos AgentReceipt v1 frente a JSON Schema 2020-12.
- Comprobación de consistencia de identificadores entre campos del recibo.
- Detección de llamadas a herramientas duplicadas.
- Verificación de la validez declarada en el propio recibo.
- Comprobación de aserciones de estado.
- Comprobaciones de handoff entre agentes o pasos.
- Contraste del recibo con una traza externa suministrada por el usuario.
- Emisión de códigos de error pertenecientes a una taxonomía fija de 10 códigos.
- Comparación estructural de argumentos de herramientas (no interpreta la semántica de las llamadas).
- Uso mediante API de Python (`validate_receipt`) o línea de comandos (`python inference.py example.json`).

## Casos de uso

- Integración en pipelines de CI: el validador se ejecuta como paso previo para rechazar recibos de agentes malformados antes de ejecutar suites de evaluación semántica más caras, gracias a su naturaleza determinista y a su dependencia exclusiva de Python.
- Triaje de recibos en producción: ante un lote de recibos generados por agentes, se ejecuta el validador para clasificar los que incumplen el esquema o presentan inconsistencias de identificadores y dirigir solo el resto a revisión humana o a un evaluador basado en LLM.
- Evaluación de sistemas de uso de herramientas: en benchmarks sintéticos de agentes, se usa como referencia de bajo coste para medir si los recibos generados respetan el contrato de formato y las reglas de consistencia declaradas.
- Auditoría de handoffs multiagente: las comprobaciones de handoff permiten detectar recibos en los que la transferencia entre agentes no respeta los campos esperados o referencia identificadores inexistentes.
- Detección de llamadas duplicadas: en flujos donde un agente puede reintentar herramientas, el validador señala recibos con invocaciones repetidas que podrían indicar bucles o reintentos no controlados.
- Validación contra trazas registradas: cuando se dispone de la traza de ejecución, el validador contrasta el recibo con ella para comprobar que los identificadores y las llamadas declaradas coinciden con lo observado.
- Filtrado previo en datasets de investigación: al construir conjuntos de recibos para estudiar el comportamiento de agentes, se descartan los ejemplos que no cumplen el esquema, evitando contaminar el corpus con artefactos inválidos.

## Benchmarks y rendimiento

Los resultados publicados proceden de una evaluación sintética sobre el split de test de 40 ejemplos de `sdivyanshu90/agentreceipt-seed-v1`. El propio autor advierte de que no constituyen afirmaciones de precisión en producción.

| Métrica | Resultado en test |
|---|---|
| Exactitud exacta de validez y códigos de error | 1.000 |
| Exactitud binaria válido/inválido | 1.000 |
| Recuerdo por código de error | 1.000 en los 10 códigos evaluados |

No se han publicado comparativas frente a otros validadores ni resultados sobre trazas reales.

## Requisitos de hardware

- No requiere GPU: es un validador determinista en Python sin inferencia neuronal.
- VRAM estimada: 0 GB; el consumo depende únicamente de la memoria del proceso Python y del tamaño de los recibos y trazas procesados.
- GPU recomendadas: no aplica.
- Cabe en cualquier máquina con Python, incluidos portátiles y contenedores de CI de recursos mínimos.
- Opciones de despliegue: ejecución directa con `python -m pip install -r requirements.txt` y `python inference.py example.json`, o importación como módulo (`from agentreceipt_validator import validate_receipt`). No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de pesos.
- Latencia y throughput: no disponibles; al ser comprobaciones de esquema y reglas sobre JSON, el coste escala con el tamaño de los recibos y trazas, no con un presupuesto de cómputo de modelo.

## Comparativa con modelos similares

No se han identificado alternativas comparables en la información proporcionada. Como referencia de categoría, los evaluadores basados en LLM para recibos de agentes difieren en que son no deterministas, requieren GPU y no garantizan reproducibilidad, mientras que este validador es determinista y de coste despreciable, a cambio de no realizar revisión semántica.

| Criterio | AgentReceipt Schema Validator v1 | Evaluadores basados en LLM (categoría) |
|---|---|---|
| Naturaleza | Validador determinista en Python | Modelo neuronal generativo |
| Parámetros | no aplica | no disponible |
| Contexto | no aplica | no disponible |
| Rendimiento publicado | 1.000 en 40 ejemplos sintéticos | no disponible |
| Licencia | MIT (dataset CC-BY-4.0) | variable |
| Requisitos de hardware | CPU únicamente | GPU recomendada |

## Limitaciones y advertencias

- Un resultado válido no prueba que una herramienta se haya ejecutado, que haya ocurrido un cambio de estado ni que el agente haya cumplido su objetivo.
- El validador no realiza revisión semántica; solo comprueba el esquema implementado y las reglas de consistencia definidas.
- Los argumentos de las herramientas se comparan de forma estructural; no se comprende la semántica de las llamadas.
- Solo reconoce la taxonomía de errores v1 definida en `model.json`; recibos con errores fuera de esa taxonomía pueden pasar como válidos.
- El rendimiento del 1.000 se obtuvo sobre 40 ejemplos sintéticos de dos grupos de plantillas excluidos de entrenamiento y validación; el dataset y el validador comparten una taxonomía pública, por lo que la transferencia a trazas reales de producción no está demostrada.
- No se han usado credenciales reales, trazas privadas ni ejecuciones de herramientas en vivo durante la evaluación.
- La licencia MIT cubre código y artefactos del modelo; el dataset complementario `agentreceipt-seed-v1` se distribuye bajo CC-BY-4.0 y exige atribución.
- No hay información sobre sesgos, cobertura multilingüe ni comportamiento fuera del dominio de recibos AgentReceipt v1.

## Enlaces

- Hugging Face: https://huggingface.co/sdivyanshu90/agentreceipt-schema-validator-v1
- Dataset asociado: https://huggingface.co/datasets/sdivyanshu90/agentreceipt-seed-v1
