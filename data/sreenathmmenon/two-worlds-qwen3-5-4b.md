# sreenathmmenon/Two-Worlds-Qwen3.5-4B

## Resumen

Two Worlds es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario sreenathmmenon dentro del marco Adaption AutoScientist. Su propósito es muy concreto: traducir un breve extracto en inglés y una afirmación en borrador a un problema aritmético tipado (campos estructurados con conteos, porcentajes, puntos porcentuales o solapamientos), de modo que un verificador externo pueda comprobar si la evidencia aporta dos recuentos o solo dos tasas. El caso motivador es la afirmación "la tasa de retorno sube del 20 % al 30 %", que puede ser cierta o falsa según los denominadores de cada año.

El adaptador no resuelve la aritmética por sí mismo: extrae los campos y el verificador suministrado construye las poblaciones hipotéticas. Con 1.069 ejemplos únicos de traducción y un entrenamiento LoRA (rango 64, alfa 128, dropout 0,05, tres épocas, LR 0,0001, coseno con 6 % de warmup) sobre una sola H100, el autor reporta una preferencia del 77 % frente al modelo base en evaluaciones derivadas del propio dataset de entrenamiento, y resultados de 38/51 y 42/51 en dos conjuntos de tablas de la BLS (2021-22 y 2023-24) con el verificador aritmético común.

Es relevante ahora porque ejemplifica un patrón creciente: adaptadores pequeños y especializados que no compiten en conocimiento general, sino que se integran como extractores de campos dentro de un pipeline híbrido modelo-verificador para fact-checking numérico y razonamiento cuantitativo auditable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA de 0,3 GB; el modelo base Qwen3.5-4B no se detalla en la información) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona una versión local de 4 bits en las pruebas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT con nombres de tensor originales de Adaption) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 64, alfa 128, dropout 0,05) entrenado sobre Qwen/Qwen3.5-4B con supervisión fina (SFT) durante tres épocas, con tasa de aprendizaje 0,0001, planificador coseno y 6 % de warmup, ejecutado en una única GPU H100. El autor conserva los nombres de clave exportados por el framework Adaption, por lo que es imprescindible usar el cargador incluido en el repositorio en lugar de una carga estándar de PEFT.

Los datos de entrenamiento son 1.069 ejemplos únicos de traducción del split de entrenamiento original, verificados contra una implementación independiente. Cada ejemplo plantea una cuestión sobre conteos, porcentajes, puntos porcentuales o solapamientos. Adaption Adaptive Data realizó verificación con lista de comprobación sin expansión de datos. No se reporta RLHF ni DPO, ni detalles sobre la composición completa del dataset más allá de las columnas originales retenidas.

## Capacidades

- Generación de texto en inglés orientada a la extracción estructurada de campos numéricos.
- Traducción de un extracto y una afirmación a un problema aritmético tipado (conteos, tasas, puntos porcentuales, solapamientos).
- Razonamiento numérico asistido: el adaptador produce los campos y un verificador externo realiza la aritmética.
- Fact-checking de afirmaciones cuantitativas basadas en tasas y recuentos.
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Soporte de agentes y razonamiento multi-paso: no documentado como tal; el flujo previsto es extractor + verificador + revisión.
- Capacidades multilingües: limitadas a inglés.
- Modo de pensamiento (etiquetas think): no mencionado en la model card.

## Casos de uso

- Verificación de titulares económicos: dado un titular como "la tasa de retorno subió del 20 % al 30 %", el adaptador extrae los campos y el verificador determina si la evidencia aporta dos recuentos o solo dos tasas, evitando conclusiones erróneas sobre el número absoluto de retornos.
- Auditoría de informes de prensa con cifras: integrado en una redacción, permite encaminar automáticamente a revisión humana las afirmaciones numéricas ambiguas (por ejemplo, cuando solo hay tasas sin denominadores) antes de publicar.
- Control de calidad en informes estadísticos oficiales: el autor lo evalúa sobre las tablas de la BLS (2021-22 y 2023-24) para comprobar si las afirmaciones derivadas de tasas publicadas son demostrables con poblaciones hipotéticas construidas.
- Extracción de campos en pipelines de fact-checking: el adaptador actúa como primer eslabón que produce un programa aritmético completo; el verificador común valida y, si el programa es inválido, el sistema pide una segunda interpretación a otro modelo.
- Detección de afirmaciones no demostrables: en las pruebas del autor, el sistema con el adaptador no aprobó falsamente ninguna de 34 afirmaciones no probadas o contradichas, frente a 8 y 9 de los controles, lo que lo hace útil como filtro de seguridad en revisión editorial.
- Análisis de series con denominadores cambiantes: útil en informes de RRHH, encuestas o estudios de mercado donde el número de respondientes varía entre periodos y las tasas por sí solas inducen a error.
- Evaluación comparativa de sistemas de razonamiento numérico: el adaptador y el verificador sirven como referencia reproducible para medir si otros modelos extraen correctamente los campos en problemas de tasas y recuentos.

## Benchmarks y rendimiento

| Prueba | Resultado del adaptador | Controles |
|---|---|---|
| Holdout sintético de 204 preguntas (versión local 4 bits) | 200 programas completos recuperados; 200 veredictos correctos; 0 aprobaciones falsas; 60 triples completos; 4 controles de tasa cero con error en el campo de conteo (debían ser null) | No disponible |
| 120 comparaciones con signo (lenguaje distinto) | 50 veredictos correctos y 48 programas inválidos antes de cambiar el operador; 71 tras una comprobación lingüística separada | No disponible |
| Subconjunto de 100 preguntas de conteo basadas en tasas publicadas | 96 programas exactos | No disponible |
| 48 afirmaciones de tabla (misma base MLX, mismo verificador) | 48 programas exactos y 48 decisiones correctas | Base con prompt: 45 correctas; base sin prompt: 17 |
| 36 preguntas construidas a partir de tasas publicadas | 32 correctas; extrajo todos los campos en 26 de 36 | Base con prompt: 21; base sin prompt: 11 |
| 12 historias nuevas cambiando solo denominadores | Resolvió todas las versiones en 9 historias; 8 de 10 historias completas excluyendo dos con pares numéricos vistos en entrenamiento | Ningún baseline completó una |
| BLS Table 5, 2021-22 (51 casos) | 38 de 51 con el verificador común; 50 propuestas con pruebas válidas tras revisión retrospectiva de campos | Tres ejemplos: 14; base sin prompt: 0 |
| BLS 2023-24 (51 casos, 17 por veredicto) | 42 de 51 correctas en primera pasada; 9 salidas fallaron validación; de las 42 usables, 40 coincidieron en todos los campos de referencia; 0 aprobaciones falsas de 34 afirmaciones no probadas | Base con prompt: 24 decisiones correctas y 8 aprobaciones falsas; base sin prompt: 14 y 9 |
| Diagnóstico con reintento y revisión de campos (51 casos BLS 2023-24) | 51 decisiones correctas y 51 interpretaciones exactas; usó 9 reintentos | Tres ejemplos: 28 decisiones y 14 interpretaciones exactas; base sin prompt: 24 y 17 |
| Preferencia en Adaption (evaluaciones derivadas del dataset de entrenamiento) | 77 % adaptado frente a 23 % base (medida de preferencia head-to-head, no precisión) | No aplica |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco; el requisito real de VRAM depende del modelo base Qwen3.5-4B, cuyo tamaño exacto no se detalla en la información disponible.
- Entrenamiento: se realizó en una única H100 con LoRA rango 64 y tres épocas.
- Inferencia: el autor menciona una versión local de 4 bits y una base MLX, lo que sugiere viabilidad en GPUs de consumo con cuantización de 4 bits; no se especifican modelos concretos de GPU ni VRAM medida.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El autor indica explícitamente que debe usarse el cargador incluido en el repositorio y descargar el repositorio completo con `hf download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en las pruebas del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Two Worlds (adaptador LoRA sobre Qwen3.5-4B) | Adaptador de 0,3 GB sobre base 4B | No disponible | 51/51 decisiones e interpretaciones exactas con reintento y revisión (BLS 2023-24); 77 % de preferencia frente a base | Apache 2.0 | Hugging Face y GitHub del autor |
| Qwen/Qwen3.5-4B con prompt de tres ejemplos | 4B | No disponible | 28 decisiones correctas y 14 interpretaciones exactas en el mismo diagnóstico | No disponible en la información | Hugging Face |
| Qwen/Qwen3.5-4B sin prompt (base) | 4B | No disponible | 24 decisiones correctas y 17 interpretaciones exactas en el mismo diagnóstico | No disponible en la información | Hugging Face |
| Adaptador Colab entrenado de forma independiente | No disponible | No disponible | El autor advierte de no combinar sus puntuaciones con las del adaptador principal | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador no realiza la aritmética: depende de un verificador externo que construye las poblaciones hipotéticas; sin ese verificador, su utilidad se reduce a la extracción de campos.
- Los resultados reportados son pruebas internas del autor sobre un tipo concreto de afirmación (tasas, recuentos, porcentajes, puntos porcentuales, solapamientos); no hay evidencia de generalización a otros dominios numéricos.
- La métrica del 77 % en Adaption es una preferencia head-to-head sobre evaluaciones derivadas del propio dataset de entrenamiento, no una precisión ni una clasificación en un ranking; no debe combinarse con puntuaciones del auditor original ni del adaptador Colab independiente.
- En las pruebas con 120 comparaciones con signo, el adaptador produjo 48 programas inválidos antes de ajustar el operador de comparación; el autor añadió una comprobación lingüística separada para corregirlo.
- En el holdout de 204 preguntas, cuatro controles de tasa cero devolvieron un número en el campo de conteo cuando debía ser null y se contabilizaron como errores.
- En la prueba BLS 2023-24, 9 de 51 salidas fallaron la validación en la primera pasada y 4 elementos respaldados resultaron inutilizables.
- El modelo está entrenado solo en inglés; no hay soporte multilingüe documentado.
- Es imprescindible usar el cargador incluido: los nombres de tensor exportados por Adaption no son compatibles con una carga estándar de PEFT.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Riesgo de alucinación en la extracción de campos: la model card no reporta tasas de error específicas por campo más allá de los recuentos de coincidencia exacta (40 de 42 usables en la prueba BLS 2023-24).
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sreenathmmenon/Two-Worlds-Qwen3.5-4B
- Investigación interactiva: https://sreenathmmenon.github.io/two-worlds/
- Repositorio con código, puntuaciones y respuestas en bruto: https://github.com/sreenathmmenon/two-worlds
- Ejemplos de entrenamiento (CSV): https://github.com/sreenathmmenon/two-worlds/blob/main/newsroom/Two-Worlds-Translator.csv
- Tabla BLS 2021-22: https://www.bls.gov/news.release/archives/union2_01192023.htm
- Tabla BLS 2023-24: https://www.bls.gov/news.release/archives/union2_01282025.htm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
