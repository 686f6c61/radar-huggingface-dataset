# speediedan/looped-lens-20261212-gatedb2

## Resumen

`looped-lens-20261212-gatedb2` es un artefacto de investigación publicado por el usuario speediedan en Hugging Face, no un modelo de lenguaje completo. Se trata de una "lente de logits corregida y con compuerta" (gated corrected logit lens) diseñada para el reto de interpretabilidad Looped Lens, identificado como P2-Q76 dentro del repositorio interpretune/looped-lens-dynamics (issue #206). El artefacto implementa una corrección rank-64 por visita de coda sobre representaciones normalizadas, mezclada mediante una compuerta softmax de régimen y decodificada con la cabeza del propio modelo base.

El componente sigue el esquema v2 de prismane16 (acreditado en el issue #176) y consta de seis expertos con corrección nula en la inicialización. Se entrenó sobre 88.552 filas de texto del conjunto #137 más 2.308 filas b2 admitidas, con un objetivo de NLL sobre el conjunto de nombres gold. El repositorio ocupa 0,1 GB y no incluye pesos de un modelo generativo completo, sino el artefacto de la lente.

Su relevancia es acotada: interesa a investigadores en interpretabilidad mecanística que analizan dinámicas de modelos con capas recurrentes o "looped", y no a desarrolladores que buscan un modelo para producción. No hay información pública sobre arquitectura del modelo subyacente, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de logits corregida con compuerta (gated corrected logit lens); seis expertos con corrección rank-64 por visita de coda |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0,1 GB; no se detalla el formato) |

## Arquitectura y entrenamiento

El artefacto implementa una corrección por visita de coda sobre las representaciones del modelo base. Para cada visita, aplica correcciones de rango 64 sobre el vector concatenado `[rmsn(h); rmsn(finished blocks)]`, mezcladas mediante una compuerta softmax de régimen calculada a partir de `rmsn(h)`. El resultado se suma a la normalización final de `h` y se decodifica con la cabeza del propio modelo. La configuración usa seis expertos y la corrección es cero en la inicialización.

El entrenamiento empleó 88.552 filas del conjunto #137 más 2.308 filas b2 admitidas (split=train, gate_in), procedentes de `speediedan/looped-lens-training-rows` en el commit `b07175568a25be00622821df21a22ee3510ae3bd`. Tras el filtrado de control exacto quedaron 86.092 filas de entrenamiento y 4.524 de hold-out, con 90.860 capturadas en total. Los estados se capturaron según el método #125, con semilla 139, durante 4 épocas y solo en las visitas 42-47. El objetivo fue la NLL del conjunto de nombres gold, ponderada por el peso `w` de cada fila; para las filas b2, cuyos gold son frases, el conjunto de nombres es la unión sobre `gold_terms` de los conjuntos estándar estrictos. La NLL gold en hold-out en la época 4 fue 4,7491. La época 4 se fijó antes de leer el ajuste.

Los datos de texto provienen de 31 familias: generadores propios (CC0 1.0, 38.206 filas), TwoHopFact (9.388), relaciones LRE (8.648), Calc-MathQA sobre MathQA (4.063), GSM8K (3.831), listas de errores ortográficos de Wikipedia (4.074), NorthEuraLex (3.588), Wikidata labels (622), Concepticon (3.303), MuSiQue (2.224), MQuAKE (1.892), Hopping Too Late (1.465), TriviaQA (2.121), Natural Questions open (2.027) y ProPara (1.574). No se usó ninguna pregunta del reto para entrenar.

## Capacidades

- No es un modelo generativo: es una lente de interpretabilidad que decodifica estados internos de un modelo base.
- Perfila por visita de coda las representaciones del modelo subyacente en las visitas 42-47.
- Produce correcciones rank-64 mezcladas por una compuerta softmax de régimen con seis expertos.
- Se empaquetó para perfilado por visita en NDIF (issue #206, P2-Q76).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües propias.

## Casos de uso

- Investigación en interpretabilidad mecanística: analizar cómo evolucionan las representaciones internas de un modelo con capas recurrentes a lo largo de las visitas 42-47, usando la lente para decodificar estados intermedios.
- Perfilado por visita en NDIF: ejecutar el artefacto en la infraestructura NDIF para obtener métricas por visita del modelo base, tal como se empaquetó para el issue #206.
- Reproducción de experimentos del reto Looped Lens: validar el objetivo gold NLL (4,7491 en hold-out) y comparar configuraciones de compuerta y número de expertos.
- Estudio de compuertas de régimen: evaluar cómo la compuerta softmax calculada sobre `rmsn(h)` distribuye el peso entre los seis expertos en distintas visitas.
- Análisis de conjuntos de nombres gold: inspeccionar cómo se comporta la NLL sobre los conjuntos de nombres estrictos en filas de frases (b2) y en filas de texto estándar.
- Base para ablaciones: partir de esta configuración (rank-64, seis expertos, corrección nula en inicialización) para comparar variantes de corrección por visita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la NLL gold en hold-out en la época 4: 4,7491.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto ocupa 0,1 GB en disco, pero requiere el modelo base subyacente para decodificar, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: perfilado en NDIF según la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (lentes de interpretabilidad con compuerta para el reto Looped Lens).

## Limitaciones y advertencias

- No es un modelo de lenguaje utilizable en producción: es un artefacto de investigación para interpretabilidad.
- La licencia no está declarada, por lo que el uso comercial queda sin definir.
- Los idiomas soportados no están declarados.
- El artefacto depende de un modelo base no especificado en la model card; sin él no puede ejecutarse.
- La corrección es nula en la inicialización y se entrenó solo en las visitas 42-47, por lo que no cubre otras visitas.
- Los datos de entrenamiento incluyen filas de trivia de dominio abierto cuya etiqueta es la primera palabra de respuesta del propio modelo, lo que introduce posible sesgo de circularidad.
- No se usó ninguna pregunta del reto para entrenar, pero el conjunto de datos mezcla fuentes con licencias diversas (CC0, MIT, Apache 2.0, CC BY 4.0, CC BY-SA 3.0 y 4.0) que conviene revisar antes de reutilizar los datos.
- Riesgo de alucinación: no aplica como modelo generativo, pero la lente puede producir decodificaciones engañosas de estados internos si el modelo base no está calibrado para la tarea.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261212-gatedb2
- Repositorio de filas de entrenamiento: https://huggingface.co/speediedan/looped-lens-training-rows (commit b07175568a25be00622821df21a22ee3510ae3bd)
- Issue del reto: interpretune/looped-lens-dynamics#206 (P2-Q76)
- Crédito del esquema v2: issue #176 de interpretune/looped-lens-dynamics
- TwoHopFact: arXiv:2402.16837
- GSM8K: arXiv:2110.14168
- Hopping Too Late: arXiv:2406.12775
