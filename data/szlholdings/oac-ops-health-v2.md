# SZLHOLDINGS/oac-ops-health-v2

## Resumen

OAC Ops Health v2 es un artefacto de investigación publicado por SZLHOLDINGS en Hugging Face que **no contiene pesos de un modelo generativo**. Según la propia model card auditada el 21 de diciembre de 2026, el repositorio aloja 7 ficheros (80.734 bytes en total) entre los que se encuentran un kernel determinista escrito en Python de biblioteca estándar (`ops_health.py`), una tabla JSON de coeficientes (`model.json`), un recibo de artefacto y un fichero de ejemplo de entrada. No es un checkpoint de transformer ni un adaptador.

El sistema implementa un clasificador binario de tipo regresión logística entrenado sobre contadores operativos de transporte generados sintéticamente. Acepta ocho campos operativos acotados y propone una de tres salidas para atención del operador: `ALERT`, `NO_ALERT` o `ABSTAIN`. Todos los indicadores de autoridad están a falso: no puede reconocer mensajes de transporte, controlar dispositivos, interpretar resultados, liberar resultados ni tomar decisiones asistenciales.

Es relevante ahora por su marco de evaluación preregistrado y por su transparencia metodológica: el proyecto declara una victoria (WIN) frente a su versión anterior v1 y frente a dos líneas base triviales en un benchmark **sintético**, con una diferencia de solo 0,000319 en balanced accuracy en la condición W1, y advierte explícitamente de que esos resultados no establecen rendimiento sobre transportes, dispositivos, sitios, poblaciones o flujos de trabajo reales. Además, los pesos no están en este espacio de nombres: pertenecen a otro proyecto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística en Python de biblioteca estándar (kernel determinista); no es un transformer ni un adaptador |
| Parametros totales | No disponible (coeficientes en tabla JSON; número de parámetros no declarado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: entrada de 8 campos operativos acotados, sin ventana de contexto textual |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No hay pesos: `ops_health.py` (SHA-256 `b0a64ff3...`), `model.json` (SHA-256 `b830a5ed...`), `artifact_receipt.json` y `example_input.json` |

## Arquitectura y entrenamiento

No hay una arquitectura de red neuronal profunda: el núcleo es un kernel determinista de Python de biblioteca estándar acompañado de una tabla JSON de coeficientes ajustados sobre contadores de transporte generados sintéticamente. La entrada se restringe a ocho campos operativos acotados y la salida es una decisión de tres clases (`ALERT`, `NO_ALERT`, `ABSTAIN`) orientada a atención del operador.

El protocolo de evaluación se preregistró antes de que existiera código o datos de la v2, con enmiendas documentadas y una única apertura del conjunto sellado. Se comparó v2 (umbral seleccionado 0,20) con v1 tal como se publicó (umbral 0,16) y con dos líneas base: mayoría (siempre `NO_ALERT`) y regla (`consecutive_failures > 0`). El conjunto nominal de test tiene 50.000 filas selladas y el suite de cambios de distribución agrupa cuatro regímenes sintéticos de 12.500 filas cada uno. Los intervalos son del 95 % por bootstrap emparejado con 2.000 remuestreos y semilla 20260927.

El recibo de artefacto registra un commit de origen de investigación (`92872f88...`) procedente de un repositorio local no publicado. El código público permite verificar los bytes y el auto-hash del kernel, pero siete tests de la capa de origen no son accesibles desde un checkout público independiente. El recibo no está firmado, no autentica el origen ni establece precisión o autorización. La auditoría de organización (401 repositorios de SZLHOLDINGS, publicada en `SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-21/org-model-audit/`) confirma que aquí no hay pesos.

## Capacidades

- Clasificación operativa en tres salidas (`ALERT`, `NO_ALERT`, `ABSTAIN`) a partir de ocho campos acotados de contadores de transporte.
- Kernel determinista sin dependencias externas (solo biblioteca estándar de Python), reproducible por hash.
- No es un modelo de generación de texto pese a que el pipeline declarado en el Hub sea `text-generation`.
- Sin soporte de tool calling ni de function calling.
- Sin soporte de agentes ni de razonamiento multi-paso.
- Sin capacidades multilingües declaradas.
- Sin capacidades de visión, audio, modo de razonamiento ni decodificación especulativa.
- Todas las banderas de autoridad son falsas: no reconoce mensajes, no controla dispositivos, no interpreta ni libera resultados y no toma decisiones asistenciales.

## Casos de uso

- **Triaje de alertas en telemetría de transporte sintética:** el kernel consume los ocho campos operativos y devuelve `ALERT`, `NO_ALERT` o `ABSTAIN`, de modo que el operador solo revisa los casos marcados. Es adecuado porque el formato de entrada está acotado y la salida `ABSTAIN` permite derivar a revisión humana los casos dudosos.
- **Generación de líneas base reproducibles para investigación operativa:** al ser un kernel determinista con hashes publicados, sirve como referencia reproducible frente a la cual comparar clasificadores más complejos en conjuntos sintéticos.
- **Prototipado de pipelines de observabilidad antes de disponer de datos reales:** permite validar el formato de entrada/salida y el umbral de decisión (0,20 en v2) sobre datos generados antes de conectar fuentes reales de contadores.
- **Estudio metodológico de preregistro y evaluación sellada:** el repositorio documenta preregistro, enmiendas, inventario de procedencia y herramientas de verificación acotada, por lo que puede usarse como ejemplo didáctico de diseño experimental con una única apertura de test.
- **Auditoría de integridad de artefactos:** los SHA-256 de los cuatro ficheros ejecutables/datos permiten verificar que un despliegue interno coincide byte a byte con la copia pública del commit protegido `56a00821...`.
- **Filtro de segunda opinión con abstención explícita:** en un flujo donde ya existe una regla heurística (por ejemplo `consecutive_failures > 0`), el modelo puede actuar como capa adicional que se abstiene cuando la confianza es insuficiente, siempre que se aplique sobre datos sintéticos o anonimizados.
- **Investigación sobre estabilidad frente a cambios de distribución:** el suite de cuatro regímenes sintéticos de 12.500 filas permite estudiar degradación de balanced accuracy cuando cambian las condiciones de generación.

## Benchmarks y rendimiento

Los resultados son MEDIDOS en el proyecto de origen y SINTÉTICOS: se calcularon sobre datos generados, no sobre datos reales. Métrica principal: balanced accuracy (BA) de la decisión binaria, con umbral 0,20 para v2 y 0,16 para v1 tal como se publicó.

| Contendiente | Test nominal BA [IC 95 %] | Suite de cambios BA [IC 95 %] |
|---|---|---|
| v2 | 0,7644 [0,7592; 0,7695] | 0,7581 [0,7542; 0,7618] |
| v1 tal como se publicó (revisión Hub `dd7d1098`) | 0,7540 [0,7494; 0,7588] | 0,7053 [0,7019; 0,7087] |
| Mayoría (siempre `NO_ALERT`) | 0,5000 [0,5000; 0,5000] | 0,5000 [0,5000; 0,5000] |
| Regla (`consecutive_failures > 0`) | 0,5317 [0,5262; 0,5370] | 0,5439 [0,5392; 0,5483] |

Condiciones de victoria preregistradas: W1 y W2 exigen que el límite inferior de v2 supere estrictamente el límite superior de v1, mayoría y regla en test nominal y en el suite agrupado; W3 exige que el Brier score y el ECE de v2 en test nominal no sean peores que los de v1. El veredicto declarado es WIN en el benchmark sintético preregistrado, y solo en él; W1 se decidió por 0,000319 de balanced accuracy. La model card no detalla los valores numéricos de Brier score ni de ECE en la información disponible.

## Requisitos de hardware

- VRAM: no disponible. Al no haber pesos ni red neuronal, no requiere GPU; el cómputo es un kernel determinista de Python de biblioteca estándar sobre una tabla JSON.
- GPU recomendadas: ninguna. Se ejecuta en CPU con Python estándar.
- Cabe en cualquier máquina con intérprete de Python y unos 80 KB de ficheros en disco, incluido hardware de consumo mínimo.
- Opciones de despliegue: ejecución directa con el intérprete de Python desde el código fuente en `szl-forge`; no aplican vLLM, llama.cpp, Ollama ni TGI porque no existen pesos que servir.
- Latencia y throughput: no disponibles en la información proporcionada.
- Verificación: los tests de origen no están disponibles por completo en un checkout público (siete tests de la capa de origen faltan).

## Comparativa con modelos similares

No hay modelos comparables declarados en la información disponible. La comparación pertinente es interna al propio proyecto y figura en la sección de benchmarks: v2 frente a v1 tal como se publicó y frente a dos líneas base triviales.

| Criterio | OAC Ops Health v2 | OAC Ops Health v1 (revisión `dd7d1098`) | Mayoría (`NO_ALERT`) | Regla (`consecutive_failures > 0`) |
|---|---|---|---|---|
| Tipo | Kernel Python + tabla JSON | Kernel Python + tabla JSON | Heurística trivial | Regla sobre contador |
| Umbral de decisión | 0,20 | 0,16 | No aplica | No aplica |
| BA en test nominal sintético | 0,7644 | 0,7540 | 0,5000 | 0,5317 |
| BA en suite de cambios sintético | 0,7581 | 0,7053 | 0,5000 | 0,5439 |
| Contexto | No aplica (8 campos acotados) | No aplica (8 campos acotados) | No aplica | No aplica |
| Licencia | Apache-2.0 | Apache-2.0 | No aplica | No aplica |
| Disponibilidad | Artefacto en Hub sin pesos; fuente en `szl-forge` | Publicado en Hub | No aplica | No aplica |

## Limitaciones y advertencias

- **No contiene pesos.** El repositorio aloja 7 ficheros y 80.734 bytes, ninguno de ellos pesos; un audit de organización confirma que los pesos no están en este espacio de nombres. No intentes cargarlo como checkpoint de transformers.
- **No es un modelo generativo.** Aunque el pipeline declarado en el Hub es `text-generation`, el paquete es un clasificador tabular determinista de tres salidas.
- **Resultados solo sintéticos.** Los números reportados se calcularon sobre datos generados y no establecen rendimiento en transportes, dispositivos, sitios, poblaciones o flujos de trabajo reales.
- **Margen de victoria mínimo.** La condición W1 se decidió por 0,000319 de balanced accuracy, diferencia dentro de la fracción baja de los intervalos de confianza respectivos.
- **Sin autoridad operativa.** Todas las banderas de autoridad son falsas: no reconoce mensajes de transporte, no controla dispositivos, no interpreta resultados, no libera resultados ni toma decisiones asistenciales.
- **Datos sensibles prohibidos.** La model card prohíbe explícitamente enviar información de pacientes, resultados de laboratorio, especímenes, órdenes o identificadores de dispositivos.
- **Recibo sin firmar y procedencia parcial.** El recibo de artefacto no está firmado, no autentica el origen de investigación local y no establece precisión ni autorización; siete tests de la capa de origen no son verificables desde un checkout público.
- **Riesgo de alucinación:** no aplica en el sentido habitual de un LLM, pero el modelo puede emitir `ALERT` ante condiciones fuera de la distribución sintética de entrenamiento; el umbral seleccionado (0,20) es muy bajo y conviene revisar la tasa de falsos positivos en tu dominio.
- **Licencia.** Apache-2.0 permite uso comercial y modificación con atribución y avisos de cambios; el archivo `LICENSE` se copió tal cual desde el OAC v1.
- **Idioma, sesgos y comportamiento en producción:** no disponibles. La model card no documenta composición demográfica ni evaluación de sesgos, y no se ha publicado ningún estudio en datos reales.
- **Caveat de ciclo de vida.** Es un artefacto de investigación en estado de propuesta, no una versión sanitaria ni un servicio en producción.

## Enlaces

- [Ficha en Hugging Face: SZLHOLDINGS/oac-ops-health-v2](https://huggingface.co/SZLHOLDINGS/oac-ops-health-v2)
- [Organización SZLHOLDINGS en Hugging Face](https://huggingface.co/SZLHOLDINGS)
- [Espacio Command Lab](https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab)
- [Código fuente canónico en `szl-forge` (ops-health/v2)](https://github.com/szl-holdings/szl-forge/tree/main/ops-health/v2)
- [Código fuente fijado al merge protegido `56a00821`](https://github.com/szl-holdings/szl-forge/tree/56a00821858825f529c40c7322c2f1584608d6e5/ops-health/v2/ops-health)
- [Resultados finales (FINAL_RESULTS.md)](https://github.com/szl-holdings/szl-forge/blob/56a00821858825f529c40c7322c2f1584608d6e5/ops-health/v2/results/FINAL_RESULTS.md)
- [Evaluación final (final_evaluation.json)](https://github.com/szl-holdings/szl-forge/blob/56a00821858825f529c40c7322c2f1584608d6e5/ops-health/v2/results/final_evaluation.json)
- [Auditoría de organización en `SZLHOLDINGS/wave-logs` (mesh/2026-12-21/org-model-audit/)](https://huggingface.co/SZLHOLDINGS/wave-logs)
- Referencia citada en los tags, no verificada en la información disponible: arXiv 2308.07832
