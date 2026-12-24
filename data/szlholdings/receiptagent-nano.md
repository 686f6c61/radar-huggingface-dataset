# SZLHOLDINGS/ReceiptAgent-Nano

## Resumen

ReceiptAgent-Nano es un artefacto publicado por SZLHOLDINGS en el Hub de Hugging Face que, segun la propia model card auditada el 21 de diciembre de 2026, no contiene pesos de modelo ni codigo ejecutable: el repositorio se compone de 15 ficheros y 653.032 bytes de documentacion, licencia, avisos, activos y recibos. El nombre hace referencia a un trabajo que podria residir en otro lugar, pero el artefacto cargado en el Hub no es un modelo utilizable.

La model card describe, a nivel de referencia, un perceptron multicapa sintetico de cuatro clases (24-16-8-4) pensado para proponer decision de politica ALLOW, WARN, BLOCKED o ESCALATE a partir de caracteristicas de recibos, con una implementacion de carga y forward-pass que vive fuera del repositorio, en el paquete `szl_khipu`. Se clasifica explicitamente como fixture de pruebas y referencia de software, no como modelo de produccion.

Su relevancia es mas bien metodologica: ejemplifica un caso de auditoria de repositorios donde la ficha del Hub no debe confundirse con un modelo desplegable. Para desarrolladores e investigadores que evaluen modelos rapidamente, la conclusion practica es que no hay nada que cargar, ejecutar ni comparar en terminos de rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo desplegable; la card menciona un MLP sintetico de 24-16-8-4 |
| Parametros totales | No disponible (el archivo `receipt_agent.npz` de 6.014 bytes reportado en la card anterior corresponde a matrices float64 de 16x24, 8x16 y 4x8, es decir, 576 parametros de peso mas sesgos en la implementacion de referencia) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos reportados son float64 en formato NumPy |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No hay pesos en el repositorio; la card menciona un archivo `receipt_agent.npz` no presente en la lista auditada de 15 ficheros |

## Arquitectura y entrenamiento

El repositorio no contiene pesos ni codigo kernel. La model card auditada afirma que el listado de ficheros consta de model card, licencia, avisos, activos y recibos, y que nada de lo publicado puede cargarse como modelo ni ejecutarse como codigo. No existe `config.json` ni loader empaquetado en el Hub; la implementacion de carga y forward-pass se atribuye al paquete canonico `szl_khipu`, fuera del repositorio.

La documentacion de referencia describe un MLP sintetico de cuatro clases con dimensiones 24-16-8-4 y mapas de clase 0=ALLOW, 1=WARN, 2=BLOCKED y 3=ESCALATE, con la advertencia de que la decision determinista `rule_check` sigue siendo la autoridad y que el cabezal aprendido es solo consultivo. El unico dato de entrenamiento reportado es la semilla `20260721` en `TRAINING_RECEIPT.json` y una tasa de acuerdo sintetico frente a `rule_check` de 0,905, etiquetada como REPORTED y no reproducida de forma independiente. La card indica que el recibo compartido no vincula una revision exacta de entrenamiento y fuente, el mapeo de clases, el numero de muestras de holdout ni el digest del split con este archivo.

## Capacidades

- El repositorio no ofrece capacidades ejecutables: no hay modelo cargable ni endpoint desplegado.
- La card de referencia menciona la propuesta de cuatro clases ALLOW, WARN, BLOCKED y ESCALATE a partir de caracteristicas de recibos, pero como salida consultiva y no autoritativa.
- No hay soporte documentado de generacion de texto abierta, razonamiento general, codigo, matematicas ni vision.
- No hay soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues.
- No hay modo de pensamiento, audio ni otras capacidades especiales documentadas.

## Casos de uso

- Auditoria de artefactos del Hub: inspeccionar repositorios etiquetados como modelos para detectar que el contenido no coincide con la pipeline declarada de text-generation. Este repositorio sirve como ejemplo de referencia para scripts de verificacion.
- Validacion de esquemas de salida de politica: usar la documentacion y las formas de array reportadas (24-16-8-4) para escribir pruebas unitarias del contrato de entrada y salida si se implementa una carga propia.
- Pruebas de integracion de cargadores NumPy: comprobar que un loader rechaza ausencia de `config.json`, de ficheros `.safetensors` o `.gguf` y de codigo ejecutable, usando este repositorio como caso negativo.
- Formacion en procesos de auditoria: la model card incluye un informe de auditoria con fecha y recuentos, util como plantilla para documentar hallazgos de cumplimiento en repositorios propios.
- Referencia para discusion sobre honestidad de datos: la tabla de etiquetas (SYNTHETIC, UNAVAILABLE, REPORTED) puede usarse como ejemplo de clasificacion de afirmaciones tecnicas en informes internos.
- No hay casos de uso productivo: la propia card descarta su uso como modelo de produccion y lo califica de fixture de software hasta que se verifique de forma independiente su contrato de inferencia completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es un acuerdo sintetico de 0,905 frente a `rule_check` en un fixture de 24 caracteristicas, que la card etiqueta como REPORTED y no auditado.

| Metrica | Valor | Naturaleza |
|---|---|---|
| Acuerdo frente a `rule_check` | 0,905 | Reportado en recibo sintetico; semilla 20260721 |
| MMLU, HumanEval, GSM8K y similares | No disponible | Sin datos |
| Energia en julios | No disponible | Solo valido si un medidor firmado indica MEASURED |

## Requisitos de hardware

- VRAM estimada: no aplica en la practica, porque el repositorio no contiene pesos cargables ni codigo de inferencia.
- En la hipotesis de que existiera el archivo `receipt_agent.npz` de 6.014 bytes con 576 parametros en float64, la ejecucion seria trivial en CPU, sin necesidad de GPU.
- GPU recomendadas: no disponible; no se requiere GPU para el artefacto publicado.
- Consumer GPU: no disponible; el artefacto publicado no es ejecutable.
- Opciones de despliegue: no disponible; la card indica que no se establece endpoint alojado, revision servida ni garantia de despliegue, y que la ruta `POST /api/infer` mencionada en la demo relacionada es solo contexto ilustrativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReceiptAgent-Nano (SZLHOLDINGS) | Fixture sintetico, sin pesos en el Hub | 576 en la referencia 24-16-8-4 (no desplegable) | No disponible | Apache-2.0 | Repositorio de 15 ficheros, sin carga ni codigo |
| Clasificadores clasicos de decisiones (por ejemplo, reglas deterministas) | Sistema experto | No aplica | No aplica | Variable | Ampliamente disponible |
| MLP de pequena dimension entrenados con scikit-learn o Keras | Clasificador tabular | Habitualmente cientos a miles | No aplica | Variable | Disponible en varios repositorios |

No se dispone de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo ejecutable; no puede cargarse ni ejecutarse como modelo.
- La card auditada califica el artefacto como SOFTWARE, REFERENCE y TEST FIXTURE, y advierte que no es un modelo de produccion.
- El recibo compartido no vincula revision exacta de entrenamiento, fuente, mapeo de clases, numero de muestras de holdout ni digest del split con este archivo.
- La metrica de acuerdo 0,905 es un resultado sintetico reportado, no una precision de produccion auditada de forma independiente.
- La prediccion del cabezal aprendido es consultiva; la autoridad de admision recae en `rule_check` determinista.
- La card anterior nombraba un conjunto de etiquetas distinto, que no debe sustituirse por el definido en la implementacion revisada (0=ALLOW, 1=WARN, 2=BLOCKED, 3=ESCALATE).
- No se establece endpoint alojado, revision servida ni garantia de despliegue; la ruta `POST /api/infer` es contexto ilustrativo.
- No hay datos de sesgos, alucinacion, cobertura idiomatica ni rendimiento real.
- La dim de caracteristicas del fixture (24) es distinta de la del MLP de cuatro caracteristicas de Atelier y del agente de 1,5B; no son intercambiables.
- La licencia Apache-2.0 permite uso comercial del contenido publicado, pero el contenido publicado es documental y no un modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/ReceiptAgent-Nano
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Space Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Fuente canonica: https://github.com/szl-holdings/szl-khipu
- Evidencia revisada del repositorio: https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/hf/ReceiptAgent-Nano/README.md
- Implementacion revisada del agente de recibos: https://github.com/szl-holdings/szl-khipu/blob/e53e3d24b22e356eb986c373aee27b3b3e7947ec/szl_khipu/train/receipt_agent.py
- Informe de auditoria de organizacion (referenciado en la card): SZLHOLDINGS/wave-logs, ruta mesh/2026-12-21/org-model-audit/
- ORCID del autor: https://orcid.org/0009-0001-0110-4173
