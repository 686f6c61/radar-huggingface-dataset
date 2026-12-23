# speediedan/looped-lens-20261211-pen4

## Resumen

`speediedan/looped-lens-20261211-pen4` es una "lens" (sonda interpretativa) entrenada y empaquetada para el reto Looped Lens de interpretabilidad mecanicista, publicada por el usuario speediedan. No es un modelo de lenguaje generativo al uso, sino un artefacto de análisis: una ruta de bloques FiLM por visita que proyecta los estados ocultos de un modelo base hacia el espacio de logits de `lm_head`, con el objetivo de reconstruir la predicción del modelo a partir de sus activaciones internas.

El artefacto se ajusta sobre 88.552 filas de preguntas de texto (84.122 de entrenamiento y 4.430 de validación) procedentes de 31 familias de tareas, y se empaqueta en precisión bf16 para los mapas A/b y fp32 para los tensores FiLM, cubriendo las 48 visitas del modelo analizado. El repositorio ocupa 0,6 GB y no incluye pesos de un modelo base ni pipeline de inferencia estándar.

Su relevancia es metodológica: documenta de forma reproducible cómo se construye una sonda por visita con penalización de candidatos (alpha 4) y selección por proxy `pair_v2`, lo que resulta útil para investigadores que trabajan en interpretabilidad de modelos con bucles o capas recurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda de interpretabilidad tipo lens: `lm_head(norm(A_v h + b_v + U (g_v * (D x_v + d) + c_v)))` con `x_v = [rmsn(h); rmsn(s_1); ...; rmsn(s_4)]` sobre los bloques completados de cada visita |
| Parametros totales | no disponible (repo de 0,6 GB; recuento de parametros no publicado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos empaquetados en bf16 (mapas A/b) y fp32 (tensores FiLM) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (tensores bf16 y fp32 empaquetados para perfilado en NDIF) |

## Arquitectura y entrenamiento

La sonda combina mapas congelados `A_v, b_v` procedentes del trabajo ident_U (looped-lens-dynamics#137) con una ruta FiLM entrenada por visita. La entrada `x_v` concatena la normalización RMS de la activación `h` con la de los estados `s_1` a `s_4` de los bloques completados de la visita, y la salida se proyecta mediante `lm_head` tras una normalización. El estado final conservado es `resid_p4_e4`, seleccionado con el proxy `pair_v2` sobre el split de selección (valor 0,1915).

El entrenamiento usa 88.552 filas (84.122 de entrenamiento, 4.430 de hold-out) del almacén de estados de los trabajos #125/#137, con semilla 139 y 4 épocas. La función de pérdida combina el NLL sobre la respuesta dorada, más 4 veces la KL entre la lectura de ident_U y la lectura de la sonda, más 4 veces una penalización de candidatos del mismo tipo: la logsumexp de los logits de la sonda sobre los tokens de nombrado de la respuesta dorada unidos a los de sus distractores, menos la logsumexp sobre los tokens de nombrado de la respuesta dorada. Las fuentes de datos incluyen generadores propios (38.206 filas), TwoHopFact (9.388), relaciones LRE (8.648), Calc-MathQA (4.063), GSM8K (3.831), listas de errores ortográficos de Wikipedia (4.074), NorthEuraLex (3.588), Concepticon (3.303), MuSiQue (2.224), MQuAKE (1.892), Hopping Too Late (1.465), TriviaQA (2.121), Natural Questions open (2.027) y ProPara (1.574), entre otras.

## Capacidades

- Reconstrucción de la predicción de un modelo base a partir de sus activaciones internas por visita (sonda hacia el espacio de `lm_head`).
- Perfilado por visita en la infraestructura NDIF, con las 48 visitas empaquetadas.
- Evaluación sobre 31 familias de tareas de razonamiento, aritmética, comparaciones, seguimiento de entidades, listas, relaciones y trivia.
- Soporte de selección de estado mediante proxy `pair_v2` y penalización de candidatos para reducir confusiones con distractores.
- No es un modelo generativo: no ofrece tool calling, agentes, visión, audio ni capacidades multilingües propias.

## Casos de uso

- Investigación en interpretabilidad mecanicista: analizar qué información codifican las activaciones por visita de un modelo con bucles mediante esta sonda y comparar su lectura con la de ident_U.
- Auditoría de razonamiento multi-paso: usar las filas de TwoHopFact, MuSiQue y MQuAKE para comprobar si la sonda recupera la entidad correcta en cadenas de dos saltos.
- Evaluación de mecanismos de copia y memorización: las filas de "word in mind" y las cadenas con WikiText-103 permiten medir si la sonda detecta tokens copiados del contexto.
- Estudio de errores aritméticos y de calendario: con las 38.206 filas de generadores propios se puede aislar en qué visitas se pierde la traza del cálculo.
- Reproducción de experimentos: el repositorio documenta semilla, épocas, función de pérdida y split, lo que facilita replicar el ajuste en un entorno NDIF.
- Comparación de proxies de selección: el estado `resid_p4_e4` y el valor 0,1915 de `pair_v2` sirven como referencia para evaluar proxies alternativos en el reto Looped Lens.
- Análisis de sesgo en etiquetas de trivia: las filas de TriviaQA y Natural Questions usan la primera palabra de la propia respuesta del modelo como etiqueta, lo que permite estudiar cómo la sonda reproduce ese sesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es el valor del proxy de selección `pair_v2` (0,1915) sobre el split de selección, que no es directamente comparable con benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 0,6 GB, por lo que la sonda cabe holgadamente en cualquier GPU consumer, pero el perfilado requiere cargar el modelo base y el almacén de estados, cuyo tamaño no se especifica.
- GPU recomendadas: no disponible; el perfilado se realizó en NDIF, no en hardware local documentado.
- Cabe en GPU consumer: sí para la sonda en sí (0,6 GB), siempre que el modelo base y los estados quepan en memoria.
- Opciones de despliegue: no disponible; no hay pipeline estándar ni formatos GGUF/Ollama/vLLM documentados. El uso previsto es el perfilado en NDIF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| speediedan/looped-lens-20261211-pen4 | Sonda de interpretabilidad (lens FiLM por visita) | no disponible | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| ident_U (looped-lens-dynamics#137) | Sonda base con mapas A/b congelados | no disponible | no disponible | no disponible | Referenciada en el trabajo #137 |
| Modelos generativos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde preguntas por sí mismo; su uso está restringido al análisis de activaciones.
- La licencia no está declarada en el repositorio, por lo que el uso comercial queda sin garantías.
- Los idiomas soportados no están documentados; los datos incluyen NorthEuraLex y Concepticon, pero no se especifica cobertura lingüística de la sonda.
- Las etiquetas de las filas de trivia en dominio abierto se derivan de la primera palabra de la respuesta del propio modelo, lo que introduce un sesgo circular en la evaluación.
- El proxy de selección `pair_v2` (0,1915) es una métrica interna del reto y no equivale a precisión o exactitud en tareas estándar.
- El artefacto está empaquetado para perfilado en NDIF; no se documenta un flujo de inferencia local ni formatos de cuantización.
- No se usaron preguntas del reto para el entrenamiento, según la model card, pero no hay verificación independiente de esa afirmación.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-pen4
- TwoHopFact (arXiv:2402.16837): https://arxiv.org/abs/2402.16837
- GSM8K (arXiv:2110.14168): https://arxiv.org/abs/2110.14168
- Hopping Too Late (arXiv:2406.12775): https://arxiv.org/abs/2406.12775
- Reto Looped Lens (referencia en la model card): interpretune/looped-lens-dynamics#172 y #137, #125 (sin URL directa en la informacion proporcionada)
