# RHerAle/minigolfo-ultragolfo-v9-ruta7-utf8

## Resumen
`minigolfo-ultragolfo-v9-ruta7-utf8` es un paquete de cinco cortes (checkpoints) publicados por RHerAle sobre el modelo base `neorichi/minigolfo-ultragolfo-v9-fin-texto`, dentro del reto Parámetro Golfo. No se ha reentrenado nada: los pesos son los de la revisión `12250b0588ee5759a672b3803dc64f0aa116c6e3` del envío #359, que a su vez derivan de UltraGolfo-v9 de ikergarcia1996. El modelo trabaja con castellano, catalán, gallego y euskera, y su interés principal es que introduce un mecanismo de carga sin red y dos modificaciones de inferencia sobre el checkpoint final (`ck_100`).

El repositorio ocupa 61,8 GB y se distribuye en safetensors. Las modificaciones son de bajo nivel: una segunda pieza de safetensors con el prefijo de cada corte como tensor `corpus`, una máscara UTF-8 que evita generar tokens que rompan la codificación y una séptima ruta de expertos mezclada con las seis de la base. El resultado se mide con BPB ponderado en el examen v1.2 del reto.

Es relevante como caso práctico de ajustes de decodificación y empaquetado sobre modelos en idiomas peninsulares, y porque documenta con precisión los cambios y su efecto en métrica. Además, incluye un NOTICE con créditos y licencias de cada componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos/rutas (modelo base con seis rutas de expertos; en `ck_100` se añade una séptima ruta) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el examen se ejecutó en FP32; el repo contiene safetensors en FP32/FP16 según los cortes) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | `apache-2.0-y-licencias-del-dataset` (código Apache-2.0; tensor `corpus` conserva ODC-BY 1.0 y CC BY-SA 4.0) |
| Formato de pesos | safetensors (dos fragmentos por corte, con el prefijo del corpus como tensor `corpus`) |

## Arquitectura y entrenamiento
El paquete no reentrena pesos. Los cinco cortes (`ck_010` a `ck_075` y `ck_100`) mantienen los pesos del modelo base `neorichi/minigolfo-ultragolfo-v9-fin-texto` y añaden el prefijo de cada corte en un segundo fragmento de safetensors, expuesto como tensor `corpus`, lo que permite la carga sin acceso a red. Los cortes intermedios usan el código publicado de la base sin cambios.

El corte `ck_100` incorpora dos modificaciones de inferencia. La primera es `kit_utf8`: una máscara construida a partir de `tokenizer.json` que resta ln 256 a la probabilidad de los tokens que romperían la codificación UTF-8 del texto y renormaliza la distribución. La segunda es `kit_ruta7`: una séptima ruta de expertos tomada de Brétema v13a (rubenfb23, envíos #341/#342), con peso 0,3 y pendiente 4, mezclada con las seis rutas del modelo base. No se documenta un proceso de RLHF ni de alineamiento adicional.

La evaluación descrita emplea lm-eval 0.4.13, FP32 y lote 4 sobre una NVIDIA A100 de 40 GB. Cada configuración se examinó una sola vez y la selección final entre las dos configuraciones nuevas se hizo por BPB.

## Capacidades
- Generación de texto en es, ca, gl y eu.
- Inferencia sobre pesos de un modelo base tipo Mixture of Experts con rutas de expertos combinadas.
- Carga sin descarga de dataset en la primera consulta, mediante el tensor `corpus` embebido en safetensors.
- Decodificación restringida a tokens que mantienen la integridad UTF-8 mediante la máscara `kit_utf8`.
- Mezcla de rutas de expertos adicional (séptima ruta de Brétema v13a) en `ck_100`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso
- Investigación en decodificación restringida: permite comparar la generación con y sin la máscara `kit_utf8` para medir cuántas secuencias rompen el UTF-8 y cómo cambia el BPB; el paquete incluye los dos interruptores apagados como control.
- Evaluación reproducible de experimentos del reto Parámetro Golfo: la carga sin red y el empaquetado por cortes permiten ejecutar el examen v1.2 con lm-eval sin depender de descargas del dataset en medio del job.
- Generación de texto en lenguas peninsulares poco cubiertas: el modelo está etiquetado para español, catalán, gallego y euskera, útil para tareas de generación y completado en esos idiomas con una ventana de contexto no documentada.
- Mezcla de expertos experimental: la séptima ruta de Brétema v13a con peso 0,3 y pendiente 4 permite estudiar cómo influye una ruta adicional en la perplejidad y en el BPB sin reentrenar.
- Servidor de inferencia en producción con pesos locales: al no requerir descargar el dataset en la primera consulta, encaja en despliegues con red restringida o con aislamiento de dependencias externas.
- Replicación académica: los créditos y fuentes de cada pieza están en el NOTICE, lo que facilita reproducir y citar el experimento con licencias diferenciadas por componente.

## Benchmarks y rendimiento
El autor publica resultados de BPB ponderado en el examen v1.2 (lm-eval 0.4.13, FP32, lote 4, A100 40 GB). No hay más benchmarks en la información disponible.

| Configuración | BPB ponderado |
|---|---:|
| Base, según el envío #359 | 0,9266479339 |
| Control: este paquete con los dos interruptores apagados | 0,9266481307 |
| Solo máscara UTF-8 | 0,9266435629 |
| Máscara UTF-8 y séptima ruta (publicado) | 0,9265944208 |

Las mejoras son en la cuarta y quinta cifra decimal: la diferencia entre base y publicación es de aproximadamente 5,35e-5 BPB. Cada configuración se examinó una sola vez, y la elección entre las dos configuraciones nuevas se hizo usando el propio examen, lo que introduce un sesgo de selección que conviene tener presente.

## Requisitos de hardware
- VRAM estimada: no disponible. El repositorio ocupa 61,8 GB en safetensors distribuidos en cinco cortes, por lo que no se puede inferir el tamaño de un solo corte sin más datos.
- GPU empleada en la evaluación del autor: NVIDIA A100 de 40 GB, en FP32 y con lote 4.
- GPU recomendadas: no se indican alternativas; por el tamaño del repo y el uso de FP32 en el examen, se requiere hardware de centro de datos (A100 40 GB o superior) salvo cuantización.
- Cabe en GPU de consumo: no disponible; no se ofrecen variantes cuantizadas (GGUF, AWQ, GPTQ) en la información disponible.
- Opciones de despliegue: no disponible. El paquete requiere el código de modelado publicado (`modeling_golfo_ultra.py`, `modeling_kit.py`) para interpretar el tensor `corpus` y los kits; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Solo se documenta dtype=float32 y LOTE=4 en la ejecución del examen.

## Comparativa con modelos similares

| Modelo | Base o relación | Idiomas | Contexto | Benchmark publicado | Licencia |
|---|---|---|---|---|---|
| `RHerAle/minigolfo-ultragolfo-v9-ruta7-utf8` | Derivado de `neorichi/minigolfo-ultragolfo-v9-fin-texto` (#359) | es, ca, gl, eu | no disponible | BPB examen v1.2: 0,9265944208 | apache-2.0-y-licencias-del-dataset |
| `neorichi/minigolfo-ultragolfo-v9-fin-texto` | Base directa | no disponible en la información | no disponible | BPB examen v1.2: 0,9266479339 | no disponible |
| UltraGolfo-v9 (ikergarcia1996) | Origen de la cadena (#347/#348) | no disponible en la información | no disponible | no disponible | no disponible |
| Brétema v13a (rubenfb23) | Origen de la séptima ruta (#341/#342) | no disponible en la información | no disponible | no disponible | no disponible |

No hay datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento de estos modelos más allá del BPB del modelo base y del presente paquete.

## Limitaciones y advertencias
- Las mejoras de rendimiento son muy pequeñas (del orden de 5,35e-5 BPB frente a la base) y se han medido con una sola pasada por configuración, sin intervalos de confianza.
- La comparación entre las dos configuraciones nuevas se hizo con el propio examen de evaluación, por lo que el resultado publicado está sesgado por selección.
- El paquete depende de código de modelado específico para interpretar el tensor `corpus`, los kits y la ruta adicional; no es un checkpoint estándar de transformers y puede fallar con cargadores genéricos.
- Licencia mixta: el código es Apache-2.0, pero el tensor `corpus` reproduce filas de `rubenfb23/parametro-golfo-train` y conserva sus condiciones (ODC-BY 1.0 y CC BY-SA 4.0). Es obligatorio revisar el NOTICE antes de un uso comercial o de redistribución.
- El modelo no documenta contexto máximo, parámetros totales ni activos, capacidades de tool calling y disponibilidad de cuantizaciones, lo que dificulta planificar su despliegue en producción.
- Riesgo de alucinación estándar de los modelos de lenguajes: no se documentan evaluaciones de fidelidad factual ni de seguridad.
- El repositorio ocupa 61,8 GB y el examen se ejecuta en FP32 sobre A100 de 40 GB; el despliegue en hardware inferior no está previsto ni documentado.
- Cobertura lingüística limitada a es, ca, gl y eu; no hay evidencia publicada de calidad en inglés u otros idiomas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RHerAle/minigolfo-ultragolfo-v9-ruta7-utf8
- NOTICE con licencias y créditos: https://huggingface.co/RHerAle/minigolfo-ultragolfo-v9-ruta7-utf8/blob/main/NOTICE
- Modelo base: https://huggingface.co/neorichi/minigolfo-ultragolfo-v9-fin-texto (revisión `12250b0588ee5759a672b3803dc64f0aa116c6e3`)
- Reto Parámetro Golfo: https://github.com/cervanteslabs/parametro-golfo
- Dataset de origen del corpus: `rubenfb23/parametro-golfo-train` (revisión afaac338, según el NOTICE)
