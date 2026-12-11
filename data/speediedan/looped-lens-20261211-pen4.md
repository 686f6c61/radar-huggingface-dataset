# speediedan/looped-lens-20261211-pen4

## Resumen

`looped-lens-20261211-pen4` es un artefacto de investigación publicado por el usuario speediedan en Hugging Face, no un modelo de lenguaje generativo al uso. Se trata de una "lente" (lens) ajustada por visita de bloque para el reto de interpretación Looped Lens, un formato de sonda que se aplica sobre las activaciones internas de un modelo mayor (presumiblemente un transformer con bucles) para leer información en puntos intermedios de su cómputo. El artefacto implementa una transformación afín (`A_v`, `b_v`) congelada del mapa ident_U, más una ruta FiLM entrenada que combina representaciones de bloques completados.

El modelo resuelve un problema de interpretabilidad mecanicista: extraer lecturas fiables del estado oculto de un modelo en cada visita a un bloque recurrente, mediante una cabeza de lectura (`lm_head`) aplicada sobre una combinación lineal de estados normalizados. Es relevante en el contexto del reto `interpretune/looped-lens-dynamics#172` (P2-Q67), donde se evalúa la calidad de estas sondas frente a distractores.

El repositorio ocupa 0,6 GB y contiene tensores en bf16 (mapas A/b) y fp32 (tensores FiLM) para las 48 visitas, empaquetado el 2026-12-11 para perfilado por visita en NDIF. No es un modelo desplegable para generación de texto ni dispone de model card convencional con especificaciones de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda de lectura (lens) sobre estados ocultos: transformación afín congelada (ident_U) + ruta FiLM entrenada + `lm_head` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (tensores en bf16 y fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | tensores bf16 (A/b) y fp32 (FiLM); formato de contenedor no especificado |

## Arquitectura y entrenamiento

La lente calcula `lm_head(norm(A_v h + b_v + U (g_v * (D x_v + d) + c_v)))`, donde `x_v = [rmsn(h); rmsn(s_1); ...; rmsn(s_4)]` agrega la representación normalizada del estado actual `h` y de los cuatro bloques completados `s_1..s_4` de la visita. Los mapas `A_v, b_v` son los mapas ident_U congelados del issue `looped-lens-dynamics#137`; la ruta FiLM (`U`, `D`, `d`, `c_v`, `g_v`) corresponde al estado de época 4 conservado del ajuste del issue #172.

El entrenamiento usó 88.552 filas (84.122 de entrenamiento, 4.430 de retención) del almacén de estados de #125/#137, semilla 139 y 4 épocas. La función de pérdida combina la NLL sobre el token correcto, 4 veces la KL desde la lectura de ident_U hacia la lectura de la lente, y 4 veces una penalización de candidatos del mismo tipo (logsumexp de los logits sobre los tokens de nombrado del gold unidos a los de sus distractores, menos el logsumexp sobre los tokens del gold). El estado conservado (`resid_p4_e4`) se seleccionó mediante el proxy `pair_v2` con valor 0,1915.

## Capacidades

- Lectura interpretativa de estados ocultos en cada visita de bloque de un modelo con bucles.
- Producción de distribuciones de logits sobre tokens de nombrado para tareas de elección entre candidatos (gold frente a distractores).
- Agregación de información de hasta cuatro bloques completados más el estado actual mediante normalización RMS.
- Perfilado por visita sobre NDIF (las 48 visitas empaquetadas).
- No soporta generación de texto libre, tool calling, agentes ni capacidades multimodales.
- No se documentan capacidades multilingües.

## Casos de uso

- Investigación en interpretabilidad mecanicista: aplicar la lente sobre las activaciones de un transformer recurrente para examinar qué información es linealmente legible en cada visita de bloque.
- Evaluación de sondas de lectura: comparar la lente pen4 frente a ident_U u otras lentes del reto usando el proxy `pair_v2` y la métrica de selección sobre el split de retención.
- Análisis de dinámica de bucles: estudiar cómo evoluciona la representación a lo largo de las visitas midiendo la divergencia KL entre lecturas sucesivas.
- Reproducción de experimentos: reentrenar o perfilar el artefacto con la semilla 139 y las 88.552 filas documentadas para verificar los resultados del issue #172.
- Auditoría de sesgos de lectura: analizar la penalización de candidatos para detectar si la lente favorece tokens de nombrado del gold frente a distractores por artefactos del ajuste.
- Docencia y divulgación: usar el artefacto como ejemplo práctico de sonda afín con ruta FiLM en cursos de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento documentado es el valor del proxy de selección `pair_v2` de 0,1915 para el estado conservado `resid_p4_e4`, sin comparativa publicada frente a otras lentes.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,6 GB, por lo que la carga de tensores cabe holgadamente en cualquier GPU consumer con al menos 2 GB libres.
- GPU recomendadas: cualquier GPU con soporte bf16 y fp32; el perfilado documentado se realizó en NDIF (infraestructura remota), no en hardware local.
- Cabe en GPU consumer (RTX 3060, RTX 4090, etc.) por el tamaño del artefacto, aunque el coste real depende del modelo base sobre el que se aplique la lente.
- Opciones de despliegue: carga directa de tensores con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada otras lentes comparables del mismo reto con especificaciones publicadas (parámetros, contexto, rendimiento o licencia) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede usarse para inferencia generativa convencional.
- La licencia no está especificada, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier uso en producción.
- El artefacto está atado a un modelo base y a un almacén de estados concretos (#125/#137); aplicarlo sobre otras arquitecturas o checkpoints carece de garantías.
- El proxy de selección `pair_v2` (0,1915) es una métrica interna del reto, no un benchmark estándar; su valor absoluto no es interpretable fuera de ese contexto.
- Riesgo de sobreajuste a los tokens de nombrado del gold y a los distractores del conjunto de entrenamiento, dado el término de penalización de candidatos.
- Solo se documenta el inglés implícitamente en los tokens de nombrado; no hay datos de cobertura multilingüe.
- El repositorio no incluye model card convencional, pipeline ni idiomas declarados, lo que dificulta su integración en pipelines automatizados.
- Creado y actualizado el 2026-12-11 con 0 descargas y 0 likes: sin validación comunitaria externa.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-pen4
- Issue del reto: `interpretune/looped-lens-dynamics#172` (P2-Q67)
- Issue de mapas ident_U: `looped-lens-dynamics#137`
- Almacén de estados: `#125/#137 state store`
- Infraestructura de perfilado: NDIF
