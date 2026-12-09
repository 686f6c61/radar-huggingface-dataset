# political-model-friday/Hoecke-History-Legacy

## Resumen

Hoecke-History-Legacy es una ficha de modelo ficticia, publicada como sátira por el usuario political-model-friday en Hugging Face. No existe ningún artefacto de pesos, tokenizador ni configuración de inferencia: la model card se declara explícitamente como "not-a-real-model" y "satire". El objeto de la parodia es la figura política alemana Björn Höcke y su formación en Turingia, y la ficha imita el formato de una model card técnica para construir un texto crítico sobre negacionismo histórico, retórica extremista y tolerancia institucional.

Por tanto, esta ficha no describe un sistema de IA evaluable. Los campos técnicos habituales (arquitectura, parámetros, contexto, cuantizaciones) aparecen en el original como juegos de palabras o referencias a hechos documentados judicialmente, no como especificaciones reales. Cualquier uso del identificador `political-model-friday/Hoecke-History-Legacy` como si fuese un modelo descargable es un error de interpretación.

La relevancia de la entrada es, por tanto, documental y crítica: muestra cómo el formato de model card puede reutilizarse para satirizar discursos que, en el original, se presentan con apariencia técnica y neutral. Creada el 9 de diciembre de 2026, no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el original indica "parámetros no revelados"; no hay artefacto real) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el original parodia con "ventana muy larga, pero termina antes de 1945") |
| Tipos de cuantización | no disponible (el original bromea con que no hay cuantizaciones) |
| Idiomas soportados | alemán (según el campo `language: de`) |
| Licencia | `koalitionsvertrag-1.0` (licencia ficticia, incompatible según el propio autor con la Ley Fundamental de 1949) |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No hay arquitectura real. La model card parodia una arquitectura transformer con codificación posicional rotatoria, indicando que el codificador está "girado 180 grados" en política de memoria histórica, en referencia a la declaración de Dresde de 2017. El "preentrenamiento" descrito es un estudios de magisterio en historia, y los "datos de entrenamiento" son discursos, un libro y referencias a la clasificación del Landesverband de Turingia por el servicio de inteligencia interior como "extremista de derechas confirmado" desde 2021.

No se documenta ningún proceso de RLHF, DPO ni ajuste fino real. El apartado de adaptadores LoRA es igualmente satírico: un adaptador `lora-grundgesetz` falla con `IncompatibleWeightsError`, y el adaptador `lora-bundespartei` aparece cargado pero con "distanciamiento anunciado y nunca entregado". No existe innovación técnica alguna que evaluar; el valor del texto es retórico y crítico.

## Capacidades

- No hay capacidades reales de generación de texto, razonamiento, código o matemáticas.
- El "tool calling" descrito es una parodia: `history.recall` con rango "selectivo", `slogan.generate` sin comprobación de licencia, `interview.abort` que devuelve "consecuencias masivas" e `landesverband.label` con valor "extremista de derechas confirmado".
- No hay soporte de agentes, razonamiento multi-paso ni modo de pensamiento.
- No hay capacidades multimodales (visión, audio).
- El multilingüismo se limita al alemán declarado.
- La única "capacidad" documentada es la de generar una consigna prohibida de las SA, con dos multas del Tribunal Regional de Halle en 2024, incluida una variante de "prompt injection" en la que el público completa la frase.

## Casos de uso

- Estudio crítico de formatos de model card: sirve como ejemplo de cómo la estructura técnica puede emplearse para satirizar discursos políticos, útil en docencia sobre ética de la IA y comunicación técnica.
- Análisis de discurso extremista: investigadores pueden usar la ficha como caso documentado de retórica negacionista y de su tratamiento judicial en Alemania.
- Formación en derecho constitucional comparado: los "bugs" referenciados (sentencias de Halle 2024, Meiningen 2019, declaración de Dresde 2017) son hitos reales que pueden emplearse como material de estudio.
- Docencia sobre licencias abiertas: la licencia ficticia `koalitionsvertrag-1.0` ilustra los límites entre apertura técnica y compatibilidad normativa.
- Concienciación sobre seguridad en despliegues: el episodio de "prompt injection sobre el público" es un ejemplo extremo de por qué la moderación de contenido no puede depender solo del modelo.
- Investigación sobre memoria histórica y políticas de conmemoración: la ficha cita explícitamente la polémica sobre el monumento del Holocausto en Berlín y la "vuelta de 180 grados" en política de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los "resultados" del original son satíricos y no numéricos:

| Benchmark | Resultado (original) |
|---|---|
| History-QA (hasta 1933) | "bien" (sin cifra) |
| History-QA (1933-1945) | evaluaciones pendientes judicialmente |
| Verfassungs-Compatibility-Eval | no superado, en varias ocasiones |
| Wahlergebnis Thüringen 2024 | fuerza más votada (dato real, no benchmark de modelo) |

## Requisitos de hardware

- VRAM estimada: no disponible; no hay pesos que cargar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el original sugiere `ollama run hoecke:history-legacy`, pero se trata de una broma; no existe imagen ni manifiesto publicado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el artefacto no es un modelo. Cualquier comparación con LLM reales (Llama, Mistral, Qwen, etc.) sería engañosa y contraria al propósito declarado de la ficha.

## Limitaciones y advertencias

- No es un modelo real: no hay pesos, tokenizador, configuración ni código de inferencia.
- Contenido sensible: la ficha original incluye referencias a una consigna prohibida de las SA, al negacionismo del Holocausto y a la clasificación de un partido como extremista; debe tratarse como material crítico, no como contenido neutro.
- Riesgo de malinterpretación: el formato de model card puede inducir a error a lectores que no lean el aviso de sátira; conviene citarlo siempre con esa advertencia.
- Licencia: la licencia `koalitionsvertrag-1.0` es ficticia y, según el propio autor, incompatible con la Ley Fundamental alemana de 1949; no es una licencia de uso de software.
- Idiomas: solo alemán declarado; no hay evaluación multilingüe.
- Alucinación: irrelevante, al no existir generación real; el riesgo está en la interpretación del texto por parte del lector.
- Uso comercial: no aplicable; no hay artefacto que desplegar.
- Contexto temporal: creada en diciembre de 2026, referencia hechos hasta 2024; cualquier uso debe contextualizarse históricamente.

## Enlaces

- Hugging Face: https://huggingface.co/political-model-friday/Hoecke-History-Legacy
- Wikipedia, Politics (referencia genérica de la búsqueda web): https://en.wikipedia.org/wiki/Politics
