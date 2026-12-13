# Snapkitty/sovlm

## Resumen

sovlm (Sovereign Statistical Language Model) es un generador de texto basado en estadística clásica de n-gramas, publicado por el autor Snapkitty (Ahmad Ali Parr) bajo el paraguas de la SnapKitty Collective. No se trata de una red neuronal: el sistema construye índices de n-gramas con suavizado Kneser-Ney, añade recuperación léxica mediante BM25 sobre un índice invertido y combina ambos componentes con un módulo de arbitraje ("Blender") antes de muestrear el siguiente token. Su propuesta explícita es "sin entrenamiento, sin retropropagación y sin GPU", orientada a escenarios donde se quiere control total sobre el corpus y sobre el vocabulario.

El modelo se distribuye como paquete Python (requiere Python 3.11 o superior) con interfaz de línea de comandos y API HTTP, y se construye a partir de un corpus propio que el usuario aporta (pruebas en Lean 4, programas Prolog, documentación en Markdown, etc.). Esto lo aleja de los LLM convencionales: no hay pesos preentrenados, no hay ventana de contexto en el sentido habitual y el "modelo" es el resultado de indexar un corpus concreto con un orden de n-gramas configurable (por defecto 4).

Su relevancia actual es acotada y muy específica: sirve como alternativa determinista y auditable para generación asistida en dominios muy estructurados (demostraciones formales, reglas lógicas, documentación técnica repetitiva) y como componente de un stack más amplio de la SnapKitty Collective que incluye abjad-machine, sovereign-transformer, the-49th-call y bob-orchestrator. La información pública disponible no incluye métricas de calidad, tamaño de parámetros ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estadística: n-gramas con suavizado Kneser-Ney, índice SkipGram, índice de prefijos difusos (LSH), índice invertido con BM25 y módulo de arbitraje (Blender) |
| Parametros totales | no disponible (no es un modelo con pesos neuronales; el "tamaño" depende del corpus indexado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del orden de n-gramas y del contexto recuperado por BM25; sin ventana fija documentada) |
| Tipos de cuantizacion | no disponible (no aplica: no hay pesos que cuantizar) |
| Idiomas soportados | no disponible (determinado por el corpus que aporte el usuario) |
| Licencia | SnapKitty Tri-License (AGPL-3.0 para uso open source; licencia comercial propietaria disponible) |
| Formato de pesos | no disponible (no hay pesos; se construyen índices a partir del corpus) |

## Arquitectura y entrenamiento

sovlm no entrena parámetros. La construcción (`sovlm build`) recorre los ficheros del corpus y genera varios índices: un diccionario de vocabulario controlado por el usuario, un índice de n-gramas para coherencia local, un modelo Kneser-Ney para suavizar contextos no vistos, un índice SkipGram para patrones a distancia, un índice de prefijos difusos basado en hashing sensible a la localidad (LSH) para degradación elegante ante contextos desconocidos, y un índice invertido con puntuación BM25 para recuperación léxica. En generación, el componente Blender arbitra entre la predicción Markoviana y el material recuperado del corpus, y un Sampler con fuente QRNG (generador cuántico de números aleatorios) decide el token final.

No hay datos de entrenamiento en el sentido habitual: el corpus lo define el usuario y el orden de n-gramas es un hiperparámetro de construcción (el ejemplo de la model card usa `--order 4`). Tampoco hay RLHF, DPO ni ajuste por preferencias. La innovación técnica declarada es la combinación de recuperación BM25 con n-gramas y un mecanismo de muestreo con semilla cuántica, además de la integración prevista con otros componentes del stack SnapKitty (abjad-machine para espacio de direcciones SUBLEQ, sovereign-transformer con "plasma gate", the-49th-call verificado en Lean 4 y bob-orchestrator como consejo bizantino). No se documentan detalles sobre el tamaño típico del corpus, el coste de indexación ni la calidad de las continuaciones.

## Capacidades

- Generación de texto por continuación de prefijo a partir de un corpus propio, con control explícito del vocabulario.
- Generación en streaming (`--stream`) para respuestas incrementales.
- Muestreo con QRNG opcional (`--qrng`) para selección de tokens con semilla cuántica.
- Recuperación léxica sobre el corpus mediante índice invertido y BM25.
- Manejo de contextos no vistos mediante suavizado Kneser-Ney y prefijos difusos.
- Servicio HTTP (`sovlm serve --port 8080`) para integración como API.
- API Python (`Generator`, `build_from_paths`) para uso programático.
- Orientación declarada a corpus estructurados: pruebas en Lean 4, programas Prolog y documentación Markdown.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (depende del corpus).
- Modo de razonamiento, visión o audio: no disponible.

## Casos de uso

- Autocompletado de pruebas formales en Lean 4: indexando un repositorio de teoremas y lemas, el modelo puede sugerir continuaciones para prefijos como `theorem main : `, útil en entornos de demostración interactiva donde se prioriza la coherencia con el corpus existente sobre la creatividad.
- Asistencia en programación lógica Prolog: con un corpus de cláusulas y hechos, el sistema propone terminaciones de reglas coherentes con los patrones sintácticos y semánticos presentes en el código indexado.
- Generación de documentación técnica repetitiva: a partir de manuales y ficheros Markdown, puede producir borradores de secciones con estructura y terminología consistentes con la documentación previa.
- Búsqueda aumentada sobre un corpus cerrado: el índice BM25 permite recuperar fragmentos relevantes y el Blender los combina con la predicción local, lo que sirve para responder consultas en dominios con vocabulario acotado.
- Prototipado sin GPU: al no requerir acelerador, puede desplegarse en entornos con CPU únicamente, lo que facilita pruebas en máquinas de desarrollo modestas o en infraestructura restringida.
- Componente de un pipeline soberano de IA: se integra con abjad-machine, sovereign-transformer, the-49th-call y bob-orchestrator para construir flujos donde el control del corpus y la auditabilidad son requisitos.
- Generación con trazabilidad: al no haber pesos opacos, cada token se puede justificar por la frecuencia en el corpus o por la recuperación BM25, lo que resulta útil en entornos con requisitos de explicabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de perplejidad, MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- VRAM: no requiere GPU; la model card indica explícitamente "Zero GPU".
- CPU: cualquier CPU moderna con Python 3.11 o superior; el coste depende del tamaño del corpus y del orden de n-gramas.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica (no usa GPU).
- Despliegue: paquete Python instalable con `pip install -e ".[dev]"` o `uv pip install -e ".[dev]"`; servidor HTTP integrado con `sovlm serve`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos que cargar en esos motores.
- Latencia y throughput: no disponibles. Dependen del tamaño del corpus, del orden de n-gramas y del uso de recuperación BM25.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sovlm | Estadístico (n-gramas + BM25) | no aplica | no disponible | SnapKitty Tri-License (AGPL-3.0 / comercial) | Hugging Face y GitHub |
| KenLM | Estadístico (n-gramas) | no aplica | no aplica | LGPL | Código abierto |
| Modelos transformer pequeños (p. ej. GPT-2) | Neuronal | 124M–1.5B | 1.024 tokens | MIT / otras | Hugging Face |
| Recuperación BM25 pura (p. ej. Lucene) | Recuperación léxica | no aplica | no aplica | Apache 2.0 | Código abierto |

La comparación es aproximada: sovlm no es directamente comparable con LLM neuronales porque no tiene parámetros ni ventana de contexto fija. Frente a KenLM, añade recuperación BM25, índice SkipGram y prefijos difusos; frente a un sistema de recuperación puro, añade generación secuencial. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- No es un LLM: no hay razonamiento semántico profundo ni generalización más allá de los patrones del corpus; la calidad depende enteramente de la cobertura y limpieza de dicho corpus.
- Sin datos públicos de evaluación: no hay benchmarks, por lo que no se puede estimar su calidad frente a alternativas.
- Idiomas no documentados: el soporte lingüístico depende del corpus aportado; no hay garantías multilingües.
- Contexto limitado por el orden de n-gramas y la recuperación: la coherencia a larga distancia no está garantizada.
- Riesgo de reproducción literal del corpus: al basarse en frecuencias y recuperación, puede copiar fragmentos sensibles o con derechos de autor presentes en los datos indexados.
- Licencia: AGPL-3.0 para uso open source, con obligaciones de compartir código y de red; el uso comercial propietario requiere una licencia comercial de SnapKitty Collective LLC.
- Madurez del proyecto: 0 descargas y 0 likes en Hugging Face en el momento de la consulta; el ecosistema (stack SnapKitty) se presenta como experimental.
- Dependencia de Python 3.11+: no funciona en versiones anteriores sin adaptación.
- El muestreo con QRNG depende de disponibilidad de una fuente cuántica; su comportamiento sin ella no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovlm
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovlm
- Licencia: https://huggingface.co/Snapkitty/sovlm/blob/main/LICENSE.tri
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
