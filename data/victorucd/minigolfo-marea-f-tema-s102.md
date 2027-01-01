# victorucd/minigolfo-marea-f-tema-s102

## Resumen
MiniGolfo Marea F con memoria temática (`minigolfo-marea-f-tema-s102`) es un modelo de lenguaje causal de arquitectura MoE (mixture of experts) distribuido por el usuario victorucd y derivado de `FranJAndreo/iberia-marea-rutas-foco-plus-f-s102`, que forma parte del ecosistema Parametro-Golfo de Cervantes Labs. Está orientado a las cuatro lenguas peninsulares: español (es), catalán (ca), gallego (gl) y euskera (eu).

Su principal particularidad es la "memoria temática": un índice externo que consulta filas del conjunto de entrenamiento afines al prefijo visible y redistribuye la masa de probabilidad en dos tramos (las primeras 32 opciones de vocabulario y el resto). Se evaluó mediante BPB v1.2 y obtiene un agregado ponderado de 0,933797 en el corte final, una mejora de 0,000208 respecto a la marca de origen.

La relevancia de esta variante radica en que muestra cómo añadir memoria explícita en inferencia (sin etiquetas de idioma ni de fuente) sobre un transformer MoE de 713.476.370 parámetros aprendidos, manteniendo los cinco cortes de pesos, la semilla 102 y 745.536.000 tokens de entrenamiento de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE (mixture-of-experts) con tres rutas de mezcla; memoria temática externa consultada en inferencia |
| Parametros totales | 713.476.370 parámetros aprendidos en la red; 2.357.617.620 elementos contando tablas y búferes en el último corte |
| Parametros activos | no disponible (no se detalla el reparto de expertos activos por token) |
| Longitud de contexto | no disponible (la evaluación usa ventana de 1.000 tokens) |
| Tipos de cuantizacion | no disponible (la evaluación y la carga de ejemplo se realizan en FP32) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (múltiples cortes `ck_010` a `ck_100`) e índice adicional `tema.safetensors` |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Marea F de Francisco Andreo (PR #326 de Parametro-Golfo): un transformer causal MoE con tres rutas de mezcla. Sobre esa base, esta variante añade un lector de memoria temática que consulta filas de entrenamiento afines al prefijo visible y redistribuye por separado la masa en las primeras 32 opciones de vocabulario y en el resto; la consulta se reinicia al cambiar de segmento. El índice se construye con el primer parquet del dataset `rubenfb23/parametro-golfo-train` en la revisión `afaac338583a34e7437504a26f2bfb12f7424285` y no utiliza etiquetas de idioma o fuente en la predicción.

Se conservan los cinco juegos de pesos de red (`ck_010`, `ck_025`, `ck_050`, `ck_075` y `ck_100`), la semilla 102 y 745.536.000 tokens de entrenamiento, con 245.536 filas repetidas desde el comienzo. Los cuatro primeros cortes son idénticos a la referencia; en `ck_100` se añaden `tema.safetensors` y el código de lectura, y se actualizan configuración e índice de fragmentos. El índice adicional ocupa unos 2,54 GB y se consulta en CPU. El coste declarado, incluyendo reservas de desarrollo, es de 299.639.452.237.154.574 FLOPs.

## Capacidades
- Generación de texto causal en español, catalán, gallego y euskera.
- Modelado de lenguaje con memoria explícita: recuperación de información temática del corpus de entrenamiento durante la inferencia.
- Redistribución de probabilidad sobre vocabulario completo, con tratamiento diferenciado de las primeras 32 opciones.
- Reanudación de consulta de memoria por segmento.
- No utiliza etiquetas de idioma ni de fuente en la predicción.
- Soporte de código personalizado (`trust_remote_code=True`) con módulo de modelado propio.
- No se documentan capacidades de tool calling, agentes, visión, audio, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso
- Modelado de lenguaje en lenguas peninsulares minoritarias: permite experimentar con modelado de español, catalán, gallego y euskera bajo una única arquitectura y una sola licencia Apache-2.0, con una métrica BPB ponderada (ES 40 %, CA/GL/EU 20 % cada una) definida de antemano.
- Investigación sobre memoria explícita en LLM: el índice temático y su redistribución en dos tramos permiten estudiar el impacto de recuperar filas del corpus en inferencia sin modificar los pesos de la red, con una mejora medible y pequeña (0,000208 BPB).
- Reproducción de experimentos de Parametro-Golfo: el repositorio incluye código de reproducción (`experimentos/marea_f_tema`), comprobaciones y contabilidad, así que sirve para replicar los cinco cortes y verificar los datos de entrenamiento declarados.
- Evaluación con lm-eval: la configuración documentada (lm-eval 0.4.13, Transformers 4.57.6, FP32, prefijo 1, ventana de 1.000 tokens) permite reutilizar el pipeline para comparar contra otros modelos del ecosistema.
- Punto de partida para variantes adicionales: como el índice se construye a partir de un parquet concreto y se reinicia por segmento, es una base razonable para probar otras fuentes de memoria o técnicas de recuperación.
- Diagnóstico de repetición del corpus: la propia model card avisa de que, como otros modelos con memoria explícita, puede favorecer repeticiones del corpus; sirve para estudiar este efecto con la métrica BPB.

## Benchmarks y rendimiento
Evaluación BPB v1.2 (cuanto menor, mejor) con lm-eval 0.4.13, Transformers 4.57.6, FP32, prefijo 1 y ventana de 1.000 tokens. Ponderación: ES 40 %, CA 20 %, GL 20 %, EU 20 %.

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|
| ck_010 | 1.022814 | 1.141322 | 1.192765 | 1.305805 | 1.137104 |
| ck_025 | 0.941549 | 1.039772 | 1.093260 | 1.189691 | 1.041164 |
| ck_050 | 0.893661 | 0.980976 | 1.034148 | 1.119317 | 0.984353 |
| ck_075 | 0.869988 | 0.949195 | 1.002901 | 1.080473 | 0.954509 |
| ck_100 | 0.853587 | 0.926553 | 0.980035 | 1.055223 | 0.933797 |

La marca de origen en el último corte era 0,934005; la memoria reduce el agregado en 0,000208. Las cuatro evaluaciones intermedias proceden del PR #326 y el corte final se evaluó sobre 600 documentos en una NVIDIA H200 con lote 1 y 927,97 segundos de evaluación. Los resultados son declarados por los participantes y la verificación de los organizadores es independiente. No hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad conversacional.

## Requisitos de hardware
- El código de ejemplo carga el modelo en FP32 sobre CUDA, lo que implica del orden de 713 millones de parámetros aprendidos en FP32 (unos 14 GB de pesos en el corte final) más los búferes y tablas.
- El índice temático adicional ocupa unos 2,54 GB y se consulta en CPU; se necesita memoria de sistema suficiente para las tablas además de la GPU.
- El corte final se evaluó en una NVIDIA H200 con lote 1 y 927,97 segundos para 600 documentos de 1.000 tokens.
- No se han publicado requisitos de VRAM cifrados, pruebas en GPUs de consumo (RTX 4090, etc.) ni opciones de despliegue alternativas.
- No se documentan formato GGUF, llama.cpp, Ollama, vLLM ni TGI; el despliegue documentado es Transformers con `trust_remote_code=True` y `dtype=torch.float32`.
- No hay cifras de latencia ni throughput por token publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion disponible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| victorucd/minigolfo-marea-f-tema-s102 | 713.476.370 aprendidos | no disponible (pruebas con 1.000 tokens) | BPB ponderado 0,933797 (ck_100) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| FranJAndreo/iberia-marea-rutas-foco-plus-f-s102 (origen) | igual que el origen | no disponible | BPB ponderado 0,934005 (ck_100) | Apache-2.0 | Hugging Face |
| Otras variantes de Parametro-Golfo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos externos al ecosistema Parametro-Golfo para una comparativa numérica.

## Limitaciones y advertencias
- El aviso de la model card indica que, como otros modelos con memoria explícita, puede favorecer repeticiones del corpus.
- El examen público realizado no mide calidad conversacional; los números de BPB no predicen el comportamiento en diálogo.
- La memoria solo consulta filas de entrenamiento afines al prefijo visible; no usa etiquetas de idioma ni de fuente, y la consulta se reinicia al cambiar de segmento.
- Requiere ejecutar código personalizado (`trust_remote_code=True`); la model card recomienda revisar el módulo de modelado de la revisión elegida antes de habilitarlo y fijar en `REVISION` el SHA de 40 caracteres del envío.
- El repo pesa 32,3 GB y el índice adicional unos 2,54 GB en CPU; el material de la card corresponde al corte `ck_100`, y los cuatro primeros cortes no incorporan la memoria.
- Los datos de entrenamiento incluyen 245.536 filas repetidas desde el comienzo y el número total de tokens es 745.536.000.
- Los resultados de BPB son declarados por los participantes, aunque la verificación de los organizadores es independiente.
- La licencia Apache-2.0 se mantiene, pero se conservan también los avisos de Marea, NS5 y Golfo-Titán; los datos y el tokenizador mantienen sus propias condiciones y atribuciones.
- No hay información sobre sesgos conocidos, tasas de alucinación medidas ni restricciones específicas para uso comercial más allá de las condiciones Apache-2.0 y de los datos.

## Enlaces
- Modelo: https://huggingface.co/victorucd/minigolfo-marea-f-tema-s102
- Modelo base: https://huggingface.co/FranJAndreo/iberia-marea-rutas-foco-plus-f-s102
- Revisión de origen: https://huggingface.co/FranJAndreo/iberia-marea-rutas-foco-plus-f-s102/tree/b435358c420ada878e314948208da28d922bf8e0
- Dataset: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train/tree/afaac338583a34e7437504a26f2bfb12f7424285
- Repositorio Parametro-Golfo: https://github.com/cervanteslabs/parametro-golfo
- PR #326 de Marea F: https://github.com/cervanteslabs/parametro-golfo/pull/326
- Código de reproducción: https://github.com/VictorUceda/parametro-golfo/tree/3a6111047438e20a088c8e14636e584b9a5ca889/experimentos/marea_f_tema
- Condiciones y atribuciones de datos y tokenizador: https://github.com/cervanteslabs/parametro-golfo#licencia-y-contribuciones
