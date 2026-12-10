# wepiqx/NeoHorse-1-9B-MERNIK-GGUF

## Resumen

NeoHorse-1-9B-MERNIK-GGUF es una colección de cuantizaciones GGUF del modelo base TokenRhythm/NeoHorse-1-9B, un transformer denso de 8.953.803.264 parámetros (aproximadamente 9B) orientado a generación de texto y código. El trabajo lo firma el usuario wepiqx bajo el marco metodológico MERNIK, que aplica una asignación de bits por tensor basada en cola de prioridad guiada por matrices de importancia (imatrix), en lugar de los esquemas estándar de llama.cpp. La licencia declarada es Apache 2.0 y el idioma documentado es únicamente inglés.

La relevancia de esta ficha no está en el modelo base, del que apenas hay información pública en la model card, sino en el protocolo de evaluación que acompaña a las cuantizaciones: cada build se publica con tres métricas simultáneas (perplejidad sobre wikitext-2-raw, divergencia KL frente a un proxy Q8 y pass@1 en HumanEval), y se documentan también los builds perdedores. El autor sostiene explícitamente que ninguna métrica aislada es suficiente para juzgar una cuantización, y presenta datos que respaldan esa tesis: su build de ~5,1 GB iguala el rendimiento en código de un Q6_K estándar de 7,36 GB, mientras que el Q2_K estándar colapsa por completo (0% en HumanEval) frente al 23,78% de su build Q2 de 3,65 GB.

El modelo base parece incluir un modo de razonamiento (la model card menciona "thinking models" y advierte que el presence_penalty recomendado por el proveedor rompe la plantilla de pensamiento), aunque no se detalla la arquitectura interna ni los datos de entrenamiento. El repositorio ocupa 22,9 GB e incluye múltiples builds con etiquetas Q8, F16, Q4 y Q2 que, según el autor, son solo indicativas del tamaño y no del esquema de cuantización real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; los benchmarks se ejecutaron con `-c 8192` y se recomienda `-c 16384` para uso real |
| Tipos de cuantizacion | GGUF con esquema MERNIK (asignación híbrida por tensor: Q8, Q6, Q4, Q2 según build); incluye un build con núcleo de atención en F16 |
| Idiomas soportados | Inglés (declarado); el autor reporta ruso funcional en el build Q2 |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base TokenRhythm/NeoHorse-1-9B: la model card del repositorio GGUF no describe el número de capas, la configuración de atención, el tokenizador ni la composición del dataset de entrenamiento. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento. Lo que sí se deduce del material es la presencia de un modo de razonamiento con plantilla de pensamiento (la advertencia sobre `presence_penalty 1.5` indica que una penalización alta corrompe dicha plantilla y provoca un error HTTP 500 con el mensaje `peg-native format`), lo que sugiere un modelo entrenado o ajustado para cadenas de pensamiento largas.

La innovación técnica documentada pertenece al proceso de cuantización, no al modelo. MERNIK asigna presupuesto de bits por grupo de tensores mediante una cola de prioridad guiada por imatrix, y el autor describe dos variantes de la función de coste: SMAPE, que domina en presupuestos pequeños (reporta +3 puntos porcentuales en pass@1 a ~5,1 GB), y MSE, que domina en presupuestos grandes (+3,7 puntos a 6,83 GB). El build Q8 mantiene 45 de 56 tensores en Q8 y 5 en Q6; el build F16 incorpora un núcleo de atención de 949 MiB en F16 (capas qkv 20–30 y tres más) pensado para contextos largos, aunque el autor reconoce que ni la perplejidad ni la KL miden ese escenario. Se menciona una variante futura, `smape_frag`, que mediría el daño real de degradar cada grupo de tensores en lugar de estimarlo teóricamente.

## Capacidades

- Generación de código en Python: el modelo resuelve tareas de HumanEval con tests ocultos, con un pass@1 del 85,98% en el build Q8 según las mediciones del autor.
- Generación de proyectos completos en el build de mayor tamaño: el autor reporta juegos funcionales escritos desde cero, incluido un snake completo con interfaz en ruso en el build de ~5,1 GB.
- Razonamiento multi-paso mediante cadena de pensamiento (etiquetas think), con la advertencia de que requiere presupuestos de generación amplios.
- Seguimiento estricto de instrucciones: la métrica pass@1 de HumanEval exige código correcto al primer intento, sin crédito parcial.
- Multilingüismo limitado: inglés declarado como idioma oficial; ruso funcional observado empíricamente en el build Q2.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Generación de funciones y scripts en Python para revisión humana: el build Q8 (6,83 GB) alcanza un pass@1 del 85,98% en HumanEval con tests ocultos, lo que lo hace adecuado para proponer implementaciones que un desarrollador valida después, no para fusión automática sin supervisión.
- Asistente de código en estaciones de trabajo con GPU de consumo: el build de ~5,1 GB ofrece un pass@1 del 82,93%, comparable al Q6_K estándar de 7,36 GB, con 2,2 GB menos de peso, lo que permite ejecutarlo en GPUs de 8 GB de VRAM junto con el contexto.
- Prototipado de videojuegos pequeños: el autor documenta la generación de un snake completo y funcional desde cero con el build de ~5,1 GB, útil para generar esqueletos de juego que luego se refinan manualmente.
- Experimentación con cuantizaciones en entornos de investigación: los tres ejes publicados (perplejidad, KL frente a Q8 y pass@1) permiten reproducir el protocolo MERNIK y comparar esquemas de cuantización con métricas de código además de métricas de distribución.
- Despliegue en CPU o entornos sin GPU dedicada mediante llama.cpp: los builds Q4 y Q2 caben en memoria de sistema modesta, aunque el build Q2 solo es apto para funciones cortas, no para proyectos completos.
- Evaluación de modelos de razonamiento con contexto medio: con `-c 16384` y `--jinja`, el modelo puede mantener cadenas de pensamiento para tareas de código, aunque el autor advierte que los benchmarks publicados usan 8192 tokens y subestiman el rendimiento real.
- Filtrado y clasificación de código por reconocimiento de primer token: el autor reporta una prueba rápida de GPQA por probabilidad de la primera letra (51,5% en el build MSE-6500), útil como señal barata de calidad sin generación completa.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. HumanEval con 164 tareas, `llama-server --jinja`, temperatura 1.0, top_p 0.95, top_k 20, presence_penalty 0.0, max_tokens 2048, `-c 8192`. Perplejidad y KL sobre wikitext-2-raw con `llama-perplexity -ngl 99 -c 1024 -n 64 -b 512 --seed 7`; la KL se calcula frente a un proxy Q8, no frente a BF16.

| Build | Tamano | PPL | KL vs Q8 | pass@1 HumanEval |
|---|---:|---:|---:|---:|
| MERNIK-6500-Q8 | 6,83 GB | 7,7695 | 0,0453 | 85,98% (141/164) |
| MERNIK-6500-F16 (núcleo atención F16) | 6,83 GB | 7,8184 | 0,0505 | 82,32% |
| Q6_K estándar | 7,36 GB | 7,9419 | 0,0118 | 82,32% (135/164) |
| MERNIK-5100-Q4 | ~5,1 GB | 7,8012 | 0,0586 | 82,93% |
| Q4_K_M estándar | 5,62 GB | 7,7824 | 0,0875 | 76,83% (126/164) |
| MERNIK-5100-MSE | ~5,1 GB | 7,7962 | 0,0588 | 79,88% (131/164) |
| Q2_K estándar | 3,83 GB | 90,0284 | 2,6354 | 0,00% (colapso) |
| MERNIK-3650-Q2 | 3,65 GB | 10,3586 | 0,4706 | 23,78% (39/164) |

El autor cita un 98,17% en HumanEval para el modelo base en BF16 según el informe del proveedor, con longitud de contexto no especificada, y advierte que la comparación es aproximada. También reporta una prueba no estándar de reconocimiento GPQA por probabilidad del primer token: 51,5% para Neo-MSE-6500 y 48,0% para Neo-SMAPE-5100.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 7,5 GB para el build Q8 y F16 (6,83 GB de pesos más overhead de contexto), unos 5,5–6 GB para el build Q4 de ~5,1 GB, y unos 4 GB para el build Q2 de 3,65 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para el build Q8 con contexto de 16K; RTX 4060 Ti de 16 GB o RTX 4070 de 12 GB para el build Q4 con contexto amplio; GPUs de 8 GB como RTX 3060 Ti o RTX 4060 para el build Q4 con contexto moderado.
- Cabe en GPU de consumo: sí, todos los builds; el Q2 en GPUs de 6 GB o incluso en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `llama-cli`), y por extensión Ollama y otros frontends compatibles con GGUF; no se documenta soporte para vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor no publica tokens por segundo ni tiempos de generación.
- Nota de configuración: el autor recomienda `-c 16384 --jinja -ngl 99 --temp 0.6 --top-p 0.95 --top-k 20` para uso real en código, frente a la temperatura 1.0 usada en los benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Formato |
|---|---|---|---|---|---|
| NeoHorse-1-9B MERNIK-6500-Q8 | 8,95B | no disponible (bench a 8192) | 85,98% (medición del autor) | Apache 2.0 | GGUF |
| NeoHorse-1-9B MERNIK-5100-Q4 | 8,95B | no disponible | 82,93% (medición del autor) | Apache 2.0 | GGUF |
| NeoHorse-1-9B Q6_K estándar | 8,95B | no disponible | 82,32% (medición del autor) | Apache 2.0 | GGUF |
| NeoHorse-1-9B Q4_K_M estándar | 8,95B | no disponible | 76,83% (medición del autor) | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks de modelos de otros proveedores en la información proporcionada, por lo que la comparativa se limita a los builds del mismo modelo base. Los porcentajes de HumanEval corresponden al harness del autor y no son directamente comparables con cifras publicadas por terceros bajo otros protocolos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el modelo solo declara inglés, por lo que el rendimiento en castellano no está verificado.
- Riesgo de alucinación: no cuantificado. El pass@1 del 85,98% en HumanEval implica que aproximadamente una de cada siete tareas falla al primer intento, y no hay datos sobre tasas de alucinación en texto libre.
- Limitación de contexto: los benchmarks usan 8192 tokens y max_tokens 2048, insuficiente para cadenas de pensamiento largas según el propio autor; el rendimiento real con 16384 tokens no está medido, y la variante con núcleo de atención F16 no ha sido evaluada en tareas de contexto largo.
- Advertencia de muestreo: el `presence_penalty 1.5` recomendado por el proveedor del modelo base rompe la plantilla de pensamiento y provoca errores HTTP 500; debe usarse 0.0.
- El build Q2 (3,65 GB) solo es apto para funciones cortas; el autor indica que un archivo de juego completo queda fuera de su alcance, y el Q2_K estándar colapsa por completo (0% en HumanEval).
- Las etiquetas Q8, F16, Q4 y Q2 de los nombres de archivo son indicativas del tamaño y no describen el esquema real de cuantización, que es híbrido por tensor.
- Las métricas de KL se calculan frente a un proxy Q8, no frente al modelo BF16 original, por lo que subestiman la divergencia real.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus datos de entrenamiento no están documentados en esta ficha, por lo que conviene verificar la licencia del repositorio original TokenRhythm/NeoHorse-1-9B antes de un despliegue en producción.
- El repositorio tiene 3 likes y 1617 descargas en la fecha de consulta; es un artefacto de investigación con poca validación independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wepiqx/NeoHorse-1-9B-MERNIK-GGUF
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-9B
- Metodología MERNIK: https://github.com/wepiqx/MERNIK
- HumanEval (harness de evaluación): https://github.com/openai/human-eval
- llama.cpp: https://github.com/ggerganov/llama.cpp
