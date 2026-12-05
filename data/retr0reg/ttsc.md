# Retr0REG/ttsc

## Resumen

ttsc (Third Time's a Charm) es un conjunto de pesos entrenados por el usuario Retr0REG para el reto "looped lens challenge", una competición centrada en construir lentes de lectura (lenses) que interceptan el estado oculto de un modelo base en una visita concreta de su cómputo recurrente y producen una predicción de los siguientes tokens. El repositorio no contiene un modelo de lenguaje completo, sino mapas de transformación (matrices P, Q, A, B y sesgos) que se aplican sobre el estado del modelo base en posiciones de visita determinadas.

La propuesta técnica consiste en una transformación afín con no linealidad SiLU: en cada visita v, el estado entrante se normaliza a RMS unitaria, se sustituye por x + (xP)Q + b + silu(xA + c)B y se reescala a su RMS original, tras lo cual las capas posteriores del propio modelo continúan el cómputo. La readout de esa visita son los diez tokens más probables. No se emplean gate, router ni traductor entre visitas.

El interés del artefacto es acotado pero específico: documenta de forma reproducible (cada entrada fija un commit concreto) una familia de lentes run-on generales y versionadas, con dimensiones explícitas de tensores. No es un modelo desplegable de propósito general ni ofrece inferencia autónoma; su utilidad depende del modelo base y del arnés del reto, que la model card no identifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas de transformación afín + SiLU sobre el estado oculto de un modelo base recurrente (lentes de lectura por visita); no es un transformer completo |
| Parametros totales | No disponible como cifra agregada; 42 tensores en v0.61 con dimensiones declaradas (p. ej. P [2304, 32], Q [32, 2304], A [2304, 128], B [128, 2304]) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base y del arnés del reto) |
| Tipos de cuantizacion | No disponible; pesos en safetensors, sin versiones GGUF ni cuantizadas publicadas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (versionados por commit: v61.safetensors, v64.safetensors, entre otros) |

## Arquitectura y entrenamiento

La lente opera sobre un estado oculto de dimensión 2304. Para cada visita v del pase 3 (visitas 34, 36, 38, 39 y 40 en v0.61) se definen seis tensores: P [2304, 32], Q [32, 2304], b [2304], A [2304, 128], c [128] y B [128, 2304]. Para las visitas del pase 2 (26, 27, 28 y 29) solo se definen P, Q y b, sin rama no lineal. La transformación es x ← RMS(x) · (x + (xP)Q + b + silu(xA + c)B) / RMS(...), es decir, normalización RMS a la entrada y reescalado a la RMS original a la salida, preservando la escala del estado del modelo base.

El diseño evolucionó desde propuestas con traductores con compuerta y lentes coda (v04 a v09) hasta un único mapa run-on general a partir de v10. Las versiones enviadas al reto son v0.61s (commit 5ed3a2de) y v0.64s (commit 7323e78b); las entradas anteriores leían v17, v22, v23, v28, v32, v41, v45 y v54, cada una fijada al commit indicado en su main.py. No se documentan en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Predicción de los diez tokens siguientes más probables a partir del estado interceptado en una visita concreta, mediante readout de la lente.
- Interceptación y transformación del estado oculto en visitas específicas de un cómputo recurrente (pases 2 y 3).
- Reproducibilidad por versión: cada entrada referencia un archivo safetensors en un commit fijo, de modo que un archivo no cambia bajo una entrada.
- Sin gate, router ni traductor entre visitas en las versiones v0.61 y v0.64; un único mapa run-on general desde v10.
- No se documentan tool calling, function calling, capacidades de agente, multilingüismo, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre interpretabilidad de cómputo recurrente: la lente permite leer el estado en visitas intermedias del modelo base y comparar la distribución de siguiente token con la salida final, aislando en qué visita se forma la predicción.
- Reproducción de resultados del reto: al fijar cada entrada a un commit concreto y a un archivo safetensors versionado, un tercero puede reejecutar main.py y verificar la readout declarada sin ambigüedad de versión.
- Evaluación comparada de diseños de lente: el repositorio conserva variantes (traductores con compuerta, lentes coda, mapas run-on con router y sin él), lo que permite medir el efecto de cada decisión arquitectónica sobre la calidad de la readout.
- Estudio de la normalización RMS en la interfaz de la lente: la transformación normaliza a RMS unitaria y reescala a la RMS original, un esquema reutilizable para experimentos que inyectan módulos sobre estados de modelos congelados.
- Análisis de checkpoints descartados: los archivos v62, v63, v65 a v70 y las variantes con sufijo de letra (v61a) son candidatos validados y no enviados, útiles como línea base negativa en comparaciones.
- Docencia y divulgación técnica: las dimensiones explícitas de cada tensor y la fórmula cerrada de la transformación sirven como ejemplo concreto de sonda lineal más rama no lineal sobre representaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 3,0 GB, pero los pesos son mapas de lente de dimensión 2304 × 32/128; el requisito real de VRAM lo determina el modelo base sobre el que se apliquen, no la lente.
- No es posible estimar VRAM de inferencia sin conocer el modelo base y el arnés del reto; no disponible.
- GPU recomendadas: no disponible. La lente en sí es de pequeño tamaño y podría residir en GPU consumer, pero el cómputo del modelo base condiciona el hardware.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el repositorio incluye main.py y lenses.py como código de referencia del reto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ttsc (Retr0REG) | Lentes de lectura sobre modelo base | 42 tensores en v0.61, dim. 2304 | No disponible | MIT | Hugging Face, 0 descargas |
| looped-lens-translators (Tachyeon, team Looped Readers) | Lentes de lectura / traductores para el mismo reto | No disponible | No disponible | MIT | Hugging Face |
| Modelos de lenguaje completos de tamaño comparable | No aplica | No disponible | No disponible | No disponible | No disponible |

La comparación con modelos de lenguaje de la misma categoría no procede: ttsc no es un modelo generativo autónomo. El único comparable directo identificable en la información disponible es el repositorio del equipo Looped Readers, cuyos mapas de couplet r6 se usaron solo para evaluación local comparativa y no forman parte de ninguna entrada enviada.

## Limitaciones y advertencias

- No es un modelo de lenguaje desplegable: requiere un modelo base recurrente y un arnés de ejecución que no se especifican en la model card.
- La readout se limita a los diez tokens siguientes más probables en una visita concreta; no hay generación de secuencias largas documentada.
- Dependencia estricta del commit: main.py lee un archivo en un commit fijo, de modo que cualquier variación del modelo base o del arnés invalida la reproducibilidad declarada.
- La model card no documenta sesgos, tasas de alucinación, cobertura idiomática ni evaluación de calidad fuera del reto.
- Licencia MIT, permisiva para uso comercial, pero sin garantías ni evaluación de idoneidad para producción.
- Dos archivos del historial (diag_lr_r6_couplet.safetensors y diag_lr_r6_couplet2.safetensors) no son del autor: son copias convertidas de mapas públicos del equipo Looped Readers bajo licencia MIT, usadas solo para comparación local y ausentes de la revisión actual.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso independiente ni validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Retr0REG/ttsc
- Repositorio del equipo Looped Readers (referencia externa citada): https://huggingface.co/Tachyeon/looped-lens-translators
