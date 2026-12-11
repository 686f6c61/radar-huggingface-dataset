# SZLHOLDINGS/ReceiptAgent-Nano

## Resumen

ReceiptAgent-Nano es un artefacto de referencia publicado por SZLHOLDINGS en Hugging Face bajo el identificador `SZLHOLDINGS/ReceiptAgent-Nano`. No es un modelo de lenguaje en el sentido convencional, sino un archivo de pesos NumPy (`receipt_agent.npz`, 6.014 bytes) que contiene un perceptrón multicapa de cuatro clases. Su función declarada es proponer una de cuatro etiquetas de política (ALLOW, WARN, BLOCKED o ESCALATE) a partir de 24 características sintéticas de recibos, como cabecera auxiliar de un sistema de admisión gobernado.

El propio autor lo etiqueta explícitamente como "SOFTWARE / REFERENCE / TEST FIXTURE" y advierte de que no es un modelo de producción. La decisión de admisión real recae en un comprobador determinista (`rule_check`), y las predicciones de esta red son únicamente consultivas. El repositorio no incluye `config.json`, ni loader empaquetado, ni endpoint servido: la implementación de carga y forward pass vive en el paquete externo `szl_khipu`.

La relevancia de esta ficha es, por tanto, documental y de gobernanza: ilustra un patrón de publicación de artefactos sintéticos con declaraciones de honestidad explícitas (etiquetas SYNTHETIC, UNAVAILABLE, etc.) y con trazabilidad mediante digests SHA-256 y revisiones inmutables. Resulta útil como banco de pruebas para esquemas de salida de políticas, no como componente de inferencia de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP denso 24-16-8-4 (tres capas ocultas, activación no documentada) |
| Parametros totales | 6.014 bytes de pesos en `float64`; recuento de parametros no disponible de forma explícita (W1 16x24, b1 16, W2 8x16, b2 8, W3 4x8, b3 4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de 24 características fijas) |
| Tipos de cuantizacion | no disponible (pesos `float64` en archivo NumPy) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | NumPy `.npz` (`receipt_agent.npz`); no se distribuye GGUF ni safetensors |

## Arquitectura y entrenamiento

La arquitectura es un perceptrón multicapa totalmente conectado con dimensiones 24-16-8-4. La entrada son 24 características sintéticas de recibos; la salida son cuatro logits correspondientes a las clases `0=ALLOW`, `1=WARN`, `2=BLOCKED` y `3=ESCALATE`, según la implementación revisada en `szl_khipu/train/receipt_agent.py`. Los pesos se almacenan como arrays `float64` en un único archivo `.npz` de 6.014 bytes, con los tensores `W1`, `b1`, `W2`, `b2`, `W3` y `b3`. No se documenta la función de activación, la función de pérdida ni el optimizador empleado.

El entrenamiento se realizó sobre datos sintéticos con semilla `20260721`, según el `TRAINING_RECEIPT.json` compartido. El autor reporta un acuerdo del 0,905 frente al comprobador determinista `rule_check`, pero lo etiqueta como resultado sintético reportado, no como precisión de producción auditada independientemente. El recibo de entrenamiento no vincula una revisión exacta de código fuente, un mapeo de clases, un recuento de muestras de validación ni un digest de partición al archivo publicado. No se documenta uso de RLHF, DPO ni ninguna técnica de alineación.

## Capacidades

- Clasificación de cuatro clases (ALLOW, WARN, BLOCKED, ESCALATE) a partir de un vector fijo de 24 características numéricas.
- Salida consultiva para esquemas de política: no sustituye al comprobador determinista `rule_check`, que mantiene la autoridad de admisión.
- Uso como fixture de pruebas para validar contratos de inferencia, loaders y mapeos de etiquetas.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso; la clase ESCALATE es una etiqueta de salida, no un bucle de reintento en tiempo de ejecución.
- No tiene capacidades multilingües: no procesa lenguaje natural.

## Casos de uso

- Validación de esquemas de salida de políticas: el artefacto sirve para comprobar que un pipeline downstream interpreta correctamente las cuatro etiquetas (ALLOW, WARN, BLOCKED, ESCALATE) antes de integrar un modelo real.
- Pruebas de integración de loaders NumPy: permite verificar que `numpy.load(..., allow_pickle=False)` recupera arrays numéricos finitos con las formas esperadas (`W1` 16x24, `W2` 8x16, `W3` 4x8).
- Verificación de contratos de artefactos: útil para testear herramientas internas que comparan digests SHA-256, revisan recibos de entrenamiento o comprueban revisiones inmutables de Hugging Face.
- Docencia y demostración de gobernanza de IA: ejemplifica cómo declarar etiquetas de honestidad (SYNTHETIC, UNAVAILABLE) y separar la autoridad determinista de la predicción aprendida.
- Regresión de mapeo de etiquetas: sirve para detectar sustituciones accidentales del conjunto de clases, un problema que el propio autor señala en la model card.
- Pruebas de humo en CI: al ser un archivo de 6 KB, se puede incluir en suites de integración continua para validar rutas de carga y serialización sin coste de GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Naturaleza |
|---|---|---|
| Acuerdo frente a `rule_check` | 0,905 | Reportado por el autor sobre datos sintéticos; no auditado de forma independiente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato numérico es el acuerdo sintético del 0,905, que el autor etiqueta explícitamente como REPORTED y no como precisión de producción.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; los pesos ocupan 6.014 bytes en `float64` y el cómputo es un forward pass trivial de un MLP 24-16-8-4.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. No requiere GPU dedicada.
- Cabe en cualquier GPU consumer y en entornos sin GPU (Raspberry Pi, contenedores ligeros).
- Opciones de despliegue: no hay loader empaquetado en el Hub. La carga debe implementarse a mano con `numpy.load(..., allow_pickle=False)` o mediante el paquete `szl_khipu`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma medida; por la naturaleza del artefacto, el coste computacional es despreciable (microsegundos por inferencia en CPU).

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la información proporcionada. El artefacto no es equiparable a modelos de lenguaje de la misma categoría; los únicos elementos relacionados mencionados por el autor son el "Atelier four-feature MLP" y el "1.5B agent", de los que no se aportan especificaciones ni enlaces directos más allá de la referencia al paquete `szl_khipu`.

## Limitaciones y advertencias

- El autor declara explícitamente que el artefacto es un "TEST FIXTURE" y no un modelo de producción.
- Las predicciones son consultivas; la autoridad de admisión recae en el comprobador determinista `rule_check`.
- El acuerdo del 0,905 es un resultado sintético reportado, no una precisión de producción auditada de forma independiente.
- El recibo de entrenamiento no vincula revisión de código, mapeo de clases, recuento de muestras ni digest de partición al archivo publicado.
- El repositorio no incluye `config.json` ni loader empaquetado; la implementación de inferencia vive en un paquete externo.
- Riesgo de sustitución de etiquetas: el autor advierte de que un resumen anterior del paquete nombraba un conjunto de clases distinto, que no debe sustituirse.
- El digest SHA-256 reportado (`8aca4d24...`) no fue recalculado en la revisión de la model card; un digest sin firmar no autentica autoría ni medición.
- No procesa texto ni lenguaje natural, por lo que no aplican sesgos lingüísticos, pero tampoco capacidades multilingües.
- Licencia Apache-2.0 permite uso comercial del artefacto, pero su naturaleza de fixture desaconseja cualquier uso en producción.
- La afirmación de unicidad de Λ se etiqueta como conjetura abierta, no como teorema.
- La etiqueta "GGUF como objeto firmado" se declara FALSA en la propia model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/ReceiptAgent-Nano
- Snapshot inmutable revisado de la model card: https://huggingface.co/SZLHOLDINGS/ReceiptAgent-Nano/blob/463df555fee339b776b938846238327100f573ab/README.md
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/ReceiptAgent-Nano/blob/4
- Fuente canónica del paquete: https://github.com/szl-holdings/szl-khipu
- Implementación revisada del agente: https://github.com/szl-holdings/szl-khipu/blob/e53e3d24b22e356eb986c373aee27b3b3e7947ec/szl_khipu/train/receipt_agent.py
- README de origen en el repositorio: https://github.com/szl-holdings/szl-khipu/blob/e53e3d24b22e356eb986c373aee27b3b3e7947ec/hf/ReceiptAgent-Nano/README.md
- Evidencia revisada: https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/hf/ReceiptAgent-Nano/README.md
- Demo Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Perfil del autor: https://huggingface.co/SZLHOLDINGS
- ORCID del autor: https://orcid.org/0009-0001-0110-4173
