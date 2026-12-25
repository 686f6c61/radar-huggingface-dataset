# ZomiLanguage/zri-source-pos-research-baseline

## Resumen

ZRI Source POS Label Research Baseline (v0.1.0) es un clasificador exploratorio de etiquetas POS (part of speech) proporcionadas por la fuente de un diccionario zomi, desarrollado por Zomi Research Institute. No es un modelo de lenguaje ni un etiquetador POS contextual: se trata de un clasificador de naive Bayes multinomial sobre n-gramas de caracteres (2 a 4 gramos, 4.000 características) entrenado para predecir la categoría léxica que el diccionario de origen asigna a una palabra zomi aislada.

El modelo se construye a partir de un CSV mínimo autorizado del Zomi Dictionary de Disciple Sian (Sianpu), con partición determinista por hash del campo zomi normalizado: 19.072 grupos de entrenamiento, 2.376 de validación y 2.423 de test retenido. Alcanza un 70,70 % de acuerdo con la etiqueta de origen en test (macro-F1 del 43,96 %, frente a una línea base mayoritaria del 58,52 %), lo que refleja un rendimiento débil en clases minoritarias.

Su relevancia es acotada y de carácter investigador: sirve como línea base reproducible y trazable para estudiar la anotación léxica del zomi y como punto de partida para futuros etiquetadores contextuales. El artefacto se distribuye como un contador JSON (no como pickle ejecutable) bajo licencia CC BY 4.0, con la implementación de inferencia en un conjunto de herramientas MIT separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial sobre n-gramas de caracteres (2-4 gramos) |
| Parametros totales | No aplica (modelo estadístico de contadores; 4.000 características) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (clasificación de palabra aislada, sin contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Zomi (código `ctd` en la model card) |
| Licencia | CC BY 4.0 (artefacto de investigación); software de inferencia MIT |
| Formato de pesos | JSON (`model.json`, representación de contadores) |

## Arquitectura y entrenamiento

El modelo es un clasificador de naive Bayes multinomial que opera sobre bolsas de n-gramas de caracteres de longitud 2 a 4, con un vocabulario de 4.000 características y suavizado aditivo. La entrada es una única palabra zomi normalizada; la salida es una etiqueta POS candidata heredada del diccionario de origen. No emplea redes neuronales, atención ni representaciones contextuales.

El entrenamiento utiliza exclusivamente el CSV mínimo autorizado del Zomi Dictionary (SHA-256 `633247dcee4a0b086ccdfcd91d14c8a36798fb24fbdb2db23616e05dcafb178e`), con partición determinista por hash del campo zomi normalizado para evitar solapamiento exacto entre conjuntos: 19.072 grupos de entrenamiento, 2.376 de validación y 2.423 de test retenido, tras excluir 66 grupos normalizados conflictivos. No se documenta uso de RLHF, DPO ni ajuste fino adicional. La agrupación evita duplicados exactos normalizados, pero no near-duplicates ni solapamiento independiente de la fuente.

## Capacidades

- Clasificación léxica de una palabra zomi aislada en una etiqueta POS candidata procedente del diccionario de origen.
- Predicción determinista a partir de un fichero JSON de contadores, sin dependencias de GPU ni de frameworks de deep learning.
- Integración mediante la función `predict` del paquete `zsg_tools` (repositorio `zomi-standard-grammar-tools`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No realiza etiquetado POS contextual ni corrección gramatical.
- No ofrece confianza calibrada ni evaluación lingüística independiente.

## Casos de uso

- Línea base reproducible para investigación léxica del zomi: permite comparar futuros etiquetadores contextuales contra un punto de referencia documentado (70,70 % de acuerdo con la etiqueta de origen en test) usando la misma partición por hash.
- Auditoría de la anotación del diccionario de origen: al clasificar palabras aisladas y comparar con la etiqueta del diccionario, se pueden identificar discrepancias sistemáticas en categorías concretas, especialmente en clases minoritarias donde el macro-F1 cae al 43,96 %.
- Filtrado previo en pipelines de construcción de corpus: descartar o marcar entradas con baja probabilidad de pertenecer a una categoría esperada antes de un etiquetado manual, reduciendo el volumen de revisión humana.
- Prototipado de herramientas léxicas para zomi: servir como componente inicial en utilidades de consulta de vocabulario que necesiten una categoría aproximada de una palabra, siempre con aviso de que no es una instrucción gramatical autoritativa.
- Docencia y demostración de metodología: ejemplo compacto y auditable de un clasificador de texto con partición agrupada por hash, útil para enseñar evaluación honesta y limitaciones de métricas macro en clases desbalanceadas.
- Verificación de licencias y trazabilidad de derivados: el artefacto JSON y la cadena de autorización documentada (CC BY 4.0 del diccionario, MIT del software) permiten construir derivados con atribución clara en proyectos de investigación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud en test (acuerdo con etiqueta de origen) | 70,70 % |
| Macro-F1 en test | 43,96 % |
| Línea base mayoritaria en test | 58,52 % |
| Exactitud en validación | 72,94 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores miden acuerdo con la etiqueta proporcionada por la fuente, no precisión lingüística independiente.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un fichero JSON de contadores que se carga en memoria principal.
- GPU recomendadas: ninguna; la inferencia es puramente CPU.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Despliegue: carga directa de `model.json` con `json.load` y la función `predict` del paquete `zsg_tools` (Python). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de pesos neuronales.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del clasificador (4.000 características, naive Bayes), la inferencia por palabra es de coste muy bajo, pero no se documentan cifras medidas.
- No se ofrece servicio de inferencia de pago.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ZRI Source POS Label Research Baseline | Naive Bayes sobre n-gramas de caracteres | No aplica (4.000 características) | No aplica (palabra aislada) | 70,70 % exactitud test; macro-F1 43,96 % | CC BY 4.0 (artefacto), MIT (software) | Hugging Face + GitHub |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de etiquetado POS para zomi en la documentación proporcionada.

## Limitaciones y advertencias

- No es un etiquetador POS contextual, ni un corrector gramatical, ni un LLM, ni un modelo de traducción; la model card lo advierte explícitamente.
- La salida es una etiqueta candidata, no una instrucción gramatical autoritativa.
- El macro-F1 del 43,96 % indica debilidad marcada en clases minoritarias, pese a una exactitud global del 70,70 %.
- La fuente es un único diccionario y las etiquetas reflejan mayoritariamente categorías léxicas del inglés, lo que introduce sesgo de origen.
- La partición por hash evita duplicados exactos normalizados, pero no near-duplicates ni solapamiento independiente de la fuente.
- No existe evaluación lingüística independiente con anotación humana de referencia ni confianza calibrada.
- No hay aprobación para uso en producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de asignaciones erróneas en palabras fuera de distribución o con morfología no representada en el vocabulario de n-gramas.
- Restricciones de licencia: CC BY 4.0 exige atribución a Disciple Sian (Sianpu), Zomi Dictionary y Zomi Research Institute, además de citar el dataset, la versión del modelo y las limitaciones de la evaluación. El software de inferencia es MIT.
- El artefacto es un JSON de contadores, no un pickle ejecutable; no debe sustituirse por formatos no auditados.

## Enlaces

- Hugging Face: https://huggingface.co/ZomiLanguage/zri-source-pos-research-baseline
- Diccionario de origen: https://zomidictionary.com
- Dataset de investigación: https://github.com/disciplesian/zomi-dictionary-research-dataset
- Herramientas de inferencia: https://github.com/disciplesian/zomi-standard-grammar-tools
