# NKTgAI/NKTgAI

## Resumen

NKTg AI es un modelo denominado LDeM (Language Decoding Model) publicado por el usuario NKTgAI en Hugging Face. Se presenta como un sistema de análisis lingüístico basado en física, construido sobre la llamada NKTg Law (Variable Inertia Algorithm), que busca medir la "energía semántica" de palabras y frases para extraer las denominadas Core Sentences, es decir, las oraciones originales con mayor densidad de acción y resultados concretos.

A diferencia de los modelos generativos habituales, el autor lo posiciona como una herramienta determinista que extrae oraciones literalmente del texto fuente en lugar de reescribirlo o resumirlo. Propone tres modos operativos (NKTg AI LLM Cloud, NKTg AI LDeM y NKTg AI LLM Local) y cinco formatos de salida (Essence, Condensed, Standard, Expanded y Comprehensive), además de una clasificación estructural del texto en tres componentes: AMP, DAMP y STABLE, que suman el 100 % del análisis semántico.

La relevancia actual del repositorio es muy limitada: el espacio no ha recibido descargas ni "likes" y no existe metadato público de arquitectura, red neuronal, parámetros, contexto ni licencia. La model card describe un marco conceptual propietario, no una arquitectura de red neuronal verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor lo describe como LDeM, Language Decoding Model, basado en la NKTg Law; no se detalla arquitectura neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de red neuronal concreta (transformer, MoE, SSM ni híbrida), ni ofrece datos de entrenamiento como número de tokens, composición del dataset o fases de RLHF/DPO. Lo que sí detalla el autor es un marco metodológico propio: la medición de "energía semántica" de palabras y frases para localizar oraciones con alta densidad de acción, resultados concretos y autenticidad respecto al texto fuente.

Dicho marco clasifica el contenido en tres componentes cuantitativos: AMP (amplificador: acción, resultado, despliegue, ejecución, aserción), DAMP (atenuador: condiciones, contexto, riesgos, excepciones, contraargumentos) y STABLE (estabilizador: parámetros, cifras, datos, hechos, métricas). Las proporciones de estos tres componentes, junto con el porcentaje de compresión y el número de oraciones retenidas, son las métricas que el sistema expone. No hay evidencia en el repositorio de que estas definiciones correspondan a implementaciones de modelos entrenados: el único artefacto publicado es el repositorio en sí, sin datos de checkpoints ni configuraciones.

## Capacidades

- Extracción de Core Sentences: retorno de oraciones literales del texto fuente con alta densidad de acción y resultados concretos.
- Análisis estructural del texto mediante la descomposición en AMP, DAMP y STABLE con porcentajes sumables al 100 %.
- Cinco modos de salida: Essence, Condensed, Standard (basado en la proporción áurea), Expanded y Comprehensive.
- Identificación de relaciones Acción → Resultado en las oraciones extraídas.
- Métricas cuantitativas: tasa de compresión, número de oraciones retenidas y distribución de la estructura semántica.
- Soporte de tres despliegues declarados: LLM Cloud, LDeM (determinista) y LLM Local.
- No se documenta: soporte de tool calling, function calling, agentes, razonamiento multietapa, capacidades multimodales (visión o audio), modo "thinking" ni multilingüismo explícito.

## Casos de uso

- Extracción de conclusiones en informes técnicos: el modo Essence permite recuperar las oraciones con acción y resultado de un documento largo y presentarlas sin reformulación, útil cuando se requiere trazabilidad literal del texto.
- Reducción de ruido en corpus extensos: el modo Condensed elimina repeticiones y permite procesar documentación extensa manteniendo los elementos informativos clave.
- Lectura rápida de actas y transcripciones: el modo Standard, con selección basada en la proporción áurea, ofrece una versión de lectura rápida con la estructura esencial del documento.
- Acompañamiento contextual en análisis de contratos: el modo Expanded asocia las Core Sentences con el contexto circundante, facilitando la localización de condiciones (DAMP) vinculadas a cada acción.
- Panel de métricas estructurales para gestores: los porcentajes AMP/DAMP/STABLE y la tasa de compresión permiten clasificar documentos por sesgo estructural y decidir si requieren lectura completa.
- Evaluación de informes regulatorios o técnicos: en el modo Comprehensive se conserva el documento íntegro, útil cuando la cita literal completa es un requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no publicarse parámetros ni formatos de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El autor menciona tres variantes (LLM Cloud, LDeM y LLM Local), pero no se documentan binarios, formatos ni instrucciones de ejecución.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NKTgAI/NKTgAI | No disponible | No disponible | Decodificación semántica determinista (LDeM) | No disponible | Repositorio Hugging Face sin descargas |
| Modelos de resumen extractivo clásicos (p. ej., TextRank/LexRank) | No aplica (algoritmos) | Longitud del documento | Extracción de oraciones por grafos | Librerías open source ampliamente usadas | Disponibles |
| Modelos generativos de resumen (p. ej., familias tipo BART, T5, LLaMA) | Múltiples escalas | Variable | Resumen abstractivo | Diversas licencias permisivas | Ampliamente disponibles |
| LLM conversacionales de código abierto | Múltiples escalas | Variable | Generación y razonamiento | Variables según la familia | Ampliamente disponibles |

La comparación cuantitativa no es posible porque NKTgAI no publica parámetros, contexto, licencia ni benchmarks.

## Limitaciones y advertencias

- Ausencia de datos verificables: el repositorio no incluye arquitectura, número de parámetros, contexto, licencia, idiomas, formatos de pesos ni benchmarks. Cualquier evaluación técnica real queda bloqueada por esta falta de información.
- La licencia no está declarada, lo que impide conocer las condiciones de uso comercial y de redistribución; en la práctica, debe considerarse uso no autorizado hasta que el autor la especifique.
- La terminología empleada (energía semántica, ley de inercia variable, "código genético lógico") no tiene validación externa en el repositorio ni referencias a publicaciones revisadas por pares.
- No existe evidencia de entrenamiento ni de pesos: el contenido del repositorio es fundamentalmente metodológico, no un modelo descargable operativo.
- El sesgo de extracción hacia AMP (acción y resultado) puede descartar oraciones relevantes que aporten contexto o matices (DAMP) en documentos argumentativos o jurídicos.
- Riesgo de sobreconfianza: las métricas AMP/DAMP/STABLE dependen de un marco propio sin calibración pública contrastada.
- Aplicabilidad multilingüe y compatibilidad con entornos de producción: no documentadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NKTgAI/NKTgAI
- Paper, blog, demo ni repositorio adicional: no disponibles en la información proporcionada.
