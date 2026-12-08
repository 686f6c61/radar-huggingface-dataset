# SZLHOLDINGS/salad-chaski-frontier-9b-narrow1

## Resumen

salad-chaski-frontier-9b-narrow1 es un adaptador PEFT (LoRA) alojado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion que debe cargarse junto al modelo base para funcionar. El repositorio tiene un tamano de 0,1 GB, lo que es coherente con un adaptador y no con un modelo de 9.000 millones de parametros.

El propio autor lo etiqueta como artefacto historico sustituido ("historical/superseded frontier artifact"), es decir, una version antigua de su linea de modelos frontier que ya ha sido reemplazada. La model card indica que se verifico su funcionamiento en CPU (carga del adaptador y del tokenizador, y una generacion de ejemplo), con trazas de auditoria en el repositorio SZLHOLDINGS/wave-logs.

La relevancia practica es limitada: cero descargas, cero likes, sin datos de benchmarks, sin idiomas declarados y sin documentacion sobre el dataset de entrenamiento o el objetivo del ajuste. Se desconoce que capacidades especificas anade el adaptador sobre el modelo base Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only (Qwen/Qwen3.5-9B) |
| Parametros totales | No disponible (adaptador; el base es de 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-9B; no declarada) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, subcarpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT que se inyecta en el modelo base Qwen/Qwen3.5-9B mediante la libreria `peft`. El quickstart de la model card muestra la carga con `PeftModel.from_pretrained` sobre el base en bfloat16 y la carga del tokenizador desde la subcarpeta `final/` del repositorio. El repositorio contiene 32 ficheros y un unico fichero de pesos segun la auditoria del autor.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos, el rango o los hiperparametros del LoRA, ni sobre si hubo RLHF, DPO o cualquier otra fase de alineamiento. Tampoco se documenta ninguna innovacion tecnica propia. El autor menciona un escaneo de secretos sobre todos los ficheros de texto y el historial git completo, con cero hallazgos.

## Capacidades

- Generacion de texto: hereda las capacidades del modelo base Qwen3.5-9B, si bien no se documenta que el adaptador las modifique de forma concreta.
- Razonamiento y modo thinking: la generacion de ejemplo de la model card reproduce el inicio de un proceso de razonamiento ("Thinking Process"), lo que sugiere que el adaptador opera sobre un base con etiquetas think.
- Tool calling / function calling: no disponible como capacidad documentada del adaptador.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (sin idiomas declarados).
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion de linaje de adaptadores: util para estudiar como se construyo la linea de artefactos "frontier" de SZLHOLDINGS comparando este adaptador historico con versiones posteriores.
- Reproduccion de auditorias: permite reproducir la verificacion de carga y generacion descrita en la model card (carga en CPU con peft y transformers) como parte de un proceso de validacion de artefactos.
- Base para experimentos de fine-tuning: al ser un adaptador LoRA sobre Qwen3.5-9B, puede servir como punto de partida para estudiar el efecto de distintos adaptadores sobre el mismo base.
- Pruebas de pipelines de carga PEFT: util como caso de prueba en herramientas que gestionan adaptadores con subcarpetas (`final/`) y tokenizadores separados del base.
- Docencia sobre ecosistema PEFT: ejemplo real de como se empaqueta y publica un adaptador LoRA con su model card y sus trazas de auditoria.
- Archivo historico: conservacion del artefacto como referencia de una version sustituida de la linea frontier del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa aproximadamente 0,1 GB; el consumo real lo determina el modelo base Qwen3.5-9B. En bfloat16, un modelo de 9B requiere del orden de 18 GB solo para pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: para el base en bf16, GPU con 24 GB o mas (RTX 4090, L40S, A100 40/80 GB, H100). El adaptador puede cargarse en CPU, como demuestra la verificacion del autor.
- Cabe en GPU consumer: si, con cuantizacion del base (por ejemplo, 4 bits) en GPUs de 12-24 GB; el adaptador no anade requisitos significativos.
- Opciones de despliegue: transformers + peft (ruta documentada por el autor); el base puede servirse con vLLM, TGI o llama.cpp si se fusiona o se gestiona el adaptador segun el soporte de cada herramienta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-narrow1 | Adaptador sobre base 9B | No disponible | Apache 2.0 | Repositorio publico, 0 descargas | Artefacto historico sustituido |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible en esta informacion | No disponible en esta informacion | Publico | Modelo base sobre el que se aplica el adaptador |
| Otros adaptadores de la linea SZLHOLDINGS | No disponible | No disponible | Apache 2.0 | Publicos | Versiones posteriores que sustituyen a este artefacto |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Artefacto historico: el propio autor lo declara sustituido por la linea frontier actual; no deberia usarse como version de referencia.
- Sin datos de entrenamiento: se desconoce el dataset, el objetivo del ajuste y los hiperparametros, lo que impide evaluar su comportamiento esperado.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia cuantitativa de calidad.
- Sin idiomas declarados: no puede confirmarse el soporte multilingue real del adaptador.
- Dependencia del base: requiere cargar Qwen/Qwen3.5-9B; cualquier limitacion, sesgo o riesgo de alucinacion del base se hereda.
- Riesgo de alucinacion: no evaluado para este adaptador.
- Uso comercial: la licencia Apache 2.0 del adaptador no exime de verificar la licencia y condiciones del modelo base.
- Cero descargas y cero likes: no hay validacion por parte de la comunidad; la unica verificacion documentada es la carga y generacion en CPU del propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-narrow1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de trazas de auditoria citado por el autor: SZLHOLDINGS/wave-logs (referenciado en la model card; no se proporciona URL directa)
