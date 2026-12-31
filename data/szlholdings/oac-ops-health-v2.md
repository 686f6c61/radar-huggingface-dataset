# SZLHOLDINGS/oac-ops-health-v2

## Resumen

`SZLHOLDINGS/oac-ops-health-v2` no es un modelo de lenguaje ni un checkpoint de transformer: es un paquete de artefactos de investigación que contiene un kernel determinista escrito en Python con la biblioteca estándar (fichero `ops_health.py`) y una tabla JSON de coeficientes de regresión logística ajustada sobre contadores de transporte generados sintéticamente (`model.json`). Acepta ocho campos operativos acotados y propone una de tres etiquetas —`ALERT`, `NO_ALERT` o `ABSTAIN`— para llamar la atención de un operador. Lo publica la organización SZLHOLDINGS (org `szl-holdings` en GitHub) y su origen declarado es el repositorio `szl-forge`, en la ruta `ops-health/v2`.

La card advierte, tras una auditoría de la propia organización fechada el 21 de diciembre de 2026, que **no hay pesos en el repositorio**: los siete ficheros suman 80 734 bytes y ninguno es un ensemble de parámetros entrenados. Esto explica que la ficha se haya publicado bajo la etiqueta de pipeline `text-generation` en Hugging Face pese a que no existe inferencia generativa posible: no hay tokenizador, no hay vocabulario, no hay contexto autoatentivo.

Su relevancia es, por tanto, documental y metodológica más que práctica: es un ejemplo de artefacto con protocolo preregistrado, evaluación sellada abierta una sola vez y métrica de referencia (balanced accuracy) sobre datos **sintéticos**, con un aviso explícito de que los resultados no se transfieren a transportes, dispositivos, emplazamientos ni poblaciones reales. Cualquier uso en producción de salud o de operaciones reales está fuera del alcance declarado por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica determinista implementada con la biblioteca estandar de Python (sin red neuronal, sin transformer, sin MoE) |
| Parametros totales | No disponible como recuento de pesos neurales; tabla de coeficientes en `model.json` (SHA-256 `b830a5edca271d667ab09b378dd5d3ab505d71a7e3451de8d9ca2bacfeed977c`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: el modelo recibe 8 campos operativos acotados en una unica evaluacion; no existe ventana de contexto |
| Tipos de cuantizacion | No disponible; no hay pesos que cuantizar |
| Idiomas soportados | No disponibles en la informacion proporcionada (la card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No hay pesos; artefactos en `.py` y `.json` (`ops_health.py`, `model.json`, `artifact_receipt.json`, `example_input.json`) |
| Tamano del repositorio | 7 ficheros, 80 734 bytes en total, ninguno de ellos pesos |
| Libreria declarada | `transformers` (declarada en el Hub, no aplicable al contenido real) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer: es un clasificador determinista de tres salidas construido como regresión logística sobre ocho campos operativos acotados, empaquetado como kernel de Python de biblioteca estándar más una tabla de coeficientes en JSON. El código y la tabla son copias byte a byte de `ops-health/v2/ops-health/` en el merge protegido `56a00821858825f529c40c7322c2f1584608d6e5` de `szl-holdings/szl-forge`; el repositorio incluye un recibo (`artifact_receipt.json`) con digestos SHA-256 de cada fichero y una referencia a un commit de origen en un repositorio local no publicado (`92872f88193242b3fc0c1f604321d889d6988358`).

Los datos de entrenamiento son **contadores de transporte generados sintéticamente**; la card indica que no se debe introducir información de pacientes, resultados de laboratorio, muestras, órdenes ni identificadores de dispositivos. El procedimiento de evaluación está preregistrado antes de que existiera código o dato alguno de la v2, con enmiendas documentadas, y consta de una única apertura sellada del conjunto de test. El protocolo exige tres condiciones de victoria frente a la v1 publicada y frente a dos líneas base triviales: límite inferior del intervalo de v2 estrictamente por encima del límite superior de cada contendiente, en test nominal y en un conjunto agrupado de cuatro regímenes de deriva (4 × 12 500 filas), además de un Brier score y un ECE no peores que los de la v1.

## Capacidades

- Clasificación binaria convertida en decisión de tres vías (`ALERT`, `NO_ALERT`, `ABSTAIN`) sobre ocho campos operativos acotados.
- Cálculo determinista y reproducible: misma entrada, misma salida, sin muestreo estocástico.
- Ejecución sin dependencias externas: solo biblioteca estándar de Python.
- Verificación de integridad por digestos SHA-256 incluidos en el recibo del artefacto.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling, function calling ni agentes multiturno.
- No dispone de capacidades multilingües declaradas: no procesa lenguaje natural, sino campos numéricos o categóricos acotados.
- Restricción explícita de autoridad: todos los indicadores de autoridad son falsos; no puede acusar recibo de mensajes de transporte, controlar dispositivos, interpretar resultados, liberar resultados ni tomar decisiones asistenciales.

## Casos de uso

- Monitorización de salud operativa en entornos de laboratorio sintético: el kernel evalúa los ocho campos de contadores de transporte y emite `ALERT` o `NO_ALERT` para priorizar la revisión humana, con la ventaja de ser reproducible y auditable byte a byte.
- Señalización con abstención explícita: en los casos en que la evidencia es insuficiente devuelve `ABSTAIN`, lo que permite construir un flujo donde la decisión se escala a un operador en lugar de forzar una clasificación falsa.
- Referencia de línea base en experimentos de observabilidad: sirve como contendiente trivial documentado (junto a las líneas base de mayoría y de regla `consecutive_failures > 0`) contra el que medir sistemas más complejos.
- Auditoría de integridad de artefactos: el patrón de recibo con digestos SHA-256 y referencia a commit protegido es reutilizable como plantilla para verificar que un paquete publicado coincide con su fuente congelada.
- Validación de metodología de evaluación: su protocolo preregistrado con conjunto sellado y bootstrapping emparejado (2 000 réplicas, semilla 20260927) sirve como caso de estudio sobre cómo evitar la fuga de información en la evaluación de clasificadores.
- Docencia y revisión de riesgos: es un ejemplo claro de artefacto cuya card delimita autoridad, dominio y alcance, útil para enseñar a distinguir un clasificador acotado de un servicio clínico o de un modelo generativo.
- No es adecuado para ningún uso clínico, diagnóstico, control de dispositivos ni tratamiento de datos personales o de laboratorio.

## Benchmarks y rendimiento

Las cifras siguientes son **medidas en el proyecto de origen sobre datos sintéticos generados** y reportadas en `FINAL_RESULTS.md` y `final_evaluation.json` del repositorio `szl-forge`. La métrica primaria es la balanced accuracy (BA) de la decisión binaria, con umbral seleccionado 0,20 para la v2 y 0,16 para la v1; intervalos del 95 % por bootstrap emparejado con 2 000 réplicas (semilla 20260927), sobre 50 000 filas selladas de test nominal y 4 × 12 500 filas de régimen de deriva agrupado.

| Contendiente | BA test nominal [IC 95 %] | BA deriva agrupada [IC 95 %] |
|---|---|---|
| v2 | 0,7644 [0,7592, 0,7695] | 0,7581 [0,7542, 0,7618] |
| v1 publicada (revisión `dd7d1098`) | 0,7540 [0,7494, 0,7588] | 0,7053 [0,7019, 0,7087] |
| Mayoría (siempre `NO_ALERT`) | 0,5000 [0,5000, 0,5000] | 0,5000 [0,5000, 0,5000] |
| Regla (`consecutive_failures > 0`) | 0,5317 [0,5262, 0,5370] | 0,5439 [0,5392, 0,5483] |

Una de las tres condiciones de victoria se cumplió por un margen de 0,000319 en balanced accuracy. Los resultados son un WIN **solo** en el benchmark sintético preregistrado y no establecen rendimiento en transportes, dispositivos, emplazamientos, poblaciones o flujos de trabajo reales. No se publican Brier score ni ECE numéricos en la información disponible.

## Requisitos de hardware

- VRAM: 0 GB. El paquete no contiene pesos y no requiere GPU ni aceleración.
- CPU: cualquier máquina con Python 3 y biblioteca estándar; el repositorio completo ocupa 80 734 bytes.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier equipo de consumo, incluidos portátiles sin GPU y contenedores mínimos.
- Opciones de despliegue: ejecución directa de `ops_health.py` con `model.json` como entrada de datos. No aplican vLLM, TGI, llama.cpp ni Ollama, porque no existe archivo GGUF ni checkpoint de transformer.
- Latencia y throughput: no se reportan mediciones en la información disponible; por la naturaleza determinista de una regresión logística sobre ocho campos, la ejecución es del orden de microsegundos por evaluación, aunque este dato es una estimación de modelado y no una medida publicada.
- Siete pruebas de la capa de origen no están disponibles en un checkout público independiente, lo que afecta a la reproducibilidad completa de la evaluación.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SZLHOLDINGS/oac-ops-health-v2 | Regresion logistica determinista en Python + tabla JSON | No disponible (coeficientes en JSON) | No aplica (8 campos) | BA 0,7644 nominal / 0,7581 deriva, solo en datos sinteticos | Apache 2.0 | Hub de HF; 0 descargas, 0 likes |
| SZLHOLDINGS/oac-ops-health v1 (revision `dd7d1098`) | Igual familia, version previa | No disponible | No aplica | BA 0,7540 nominal / 0,7053 deriva, solo en datos sinteticos | Apache 2.0 | Hub de HF |
| Linea base mayoritaria (`NO_ALERT`) | Regla trivial | 0 | No aplica | BA 0,5000 | No aplica | Implementacion trivial |
| Linea base de regla (`consecutive_failures > 0`) | Regla trivial | 0 | No aplica | BA 0,5317 nominal / 0,5439 deriva | No aplica | Implementacion trivial |

No hay modelos comparables de la misma categoría (clasificadores tabulares publicados como paquete determinista en el Hub) identificados en la información disponible.

## Limitaciones y advertencias

- El repositorio **no contiene pesos**: la auditoría de la organización del 21 de diciembre de 2026 confirma que ninguno de los siete ficheros es un conjunto de parámetros entrenados. Cualquier expectativa de descargar un modelo desde este ID es errónea.
- Los resultados se reportan únicamente sobre datos generados sintéticamente; no demuestran comportamiento en transportes, dispositivos, emplazamientos, poblaciones ni flujos reales.
- Riesgo de uso clínico inapropiado: el autor prohíbe explícitamente introducir información de pacientes, resultados de laboratorio, muestras, órdenes o identificadores de dispositivos. Es un artefacto de investigación de propuesta, no una versión sanitaria ni un servicio en vivo.
- Autoridad nula: todas las banderas de autoridad son falsas; no puede acusar recibo de mensajes de transporte, controlar dispositivos, interpretar ni liberar resultados, ni tomar decisiones asistenciales.
- Reproducibilidad incompleta: siete pruebas de la capa de origen no están disponibles en un checkout público independiente, y el recibo de origen no está firmado; coincidir con los digestos acredita integridad de bytes frente a ese registro, no autenticidad del origen ni exactitud ni autorización.
- La declaración de pipeline `text-generation` y la librería `transformers` del Hub no se corresponden con el contenido real del paquete.
- No se declaran idiomas soportados ni sesgos conocidos; al no existir procesamiento de lenguaje natural, las consideraciones habituales de sesgo lingüístico no aplican, pero tampoco hay evaluación de sesgos sobre los ocho campos de entrada.
- Licencia Apache 2.0: permite uso comercial y modificación con las obligaciones habituales de atribución y aviso; no obstante, la licencia no concede autorización para usos sanitarios o de control de dispositivos que el propio autor excluye.
- El margen de victoria de una de las condiciones preregistradas fue de 0,000319 en balanced accuracy, lo que indica una ventaja muy ajustada frente a la versión anterior.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/oac-ops-health-v2
- Organización en el Hub: https://huggingface.co/SZLHOLDINGS
- Fuente canónica: https://github.com/szl-holdings/szl-forge/tree/main/ops-health/v2
- Ficheros congelados en el merge `56a00821`: https://github.com/szl-holdings/szl-forge/tree/56a00821858825f529c40c7322c2f1584608d6e5/ops-health/v2/ops-health
- Resultados finales: https://github.com/szl-holdings/szl-forge/blob/56a00821858825f529c40c7322c2f1584608d6e5/ops-health/v2/results/FINAL_RESULTS.md
- Evaluación final (JSON): https://github.com/szl-holdings/szl-forge/blob/56a00821858825f529c40c7322c2f1584608d6e5/ops-health/v2/results/final_evaluation.json
- Espacio de demostración: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Logs de auditoría de la organización (referencia): SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/`
- Identificador arXiv citado en las etiquetas: arxiv:2308.07832 (sin título ni relación verificable en la información disponible)
