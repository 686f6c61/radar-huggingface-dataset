# ric-fulop/Muse-Glimmer-1.5-RLM-Kit

## Resumen

Muse-Glimmer-1.5-RLM-Kit es un kit de despliegue e integracion, no un modelo entrenado desde cero. Lo publica el usuario ric-fulop sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal de 30.000 millones de parametros desarrollado por Meta para tareas de imagen-texto a texto, con licencia Apache 2.0 y soporte unicamente de ingles.

El kit empaqueta el peso oficial en formato ExecuTorch cuantizado en INT4 con destilacion consciente de cuantizacion (QAD, Quantization-Aware Distillation), junto con el servidor de inferencia muse-inference sobre Metal para Apple Silicon, un CLI de RLM (razonamiento con bucle de REPL en Python) y el agente Prime Agent con la habilidad llm-batch. El objetivo es ofrecer un entorno reproducible y completamente local en Macs con memoria unificada de 32 GB o mas, sin claves de API en la nube.

Su relevancia actual radica en que demuestra mejoras de mas de 30 puntos porcentuales en tareas de agregacion de contexto largo (OOLONG-32K y OOLONG-128K) al colocar el modelo dentro de un harness RLM con llamadas paralelas `llm_query_batched`, sin cambiar los pesos del modelo. Tambien documenta cifras en MMMU-Pro (81,25 % con vision), BigCodeBench (60,0 % en directo) y UncheatableEval (0,4945 BPB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto); detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 30.000 millones (segun el nombre del modelo base, Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; se evaluan documentos de 128K en OOLONG-128K y casos "beyond-window" en LongBench-v2 |
| Tipos de cuantizacion | INT4 QAD (destilacion consciente de cuantizacion) en formato ExecuTorch Metal; tambien existe una variante comunitaria GGUF de 2 bits (unsloth/Muse-Glimmer-1.5-30B-GGUF) mencionada como experimental |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (16,71 GiB con vision; 15,12 GiB solo texto); GGUF comunitario de 2 bits como alternativa experimental |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un modelo multimodal de Meta para entrada imagen-texto y salida de texto, con 30.000 millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Si se confirma que los pesos oficiales en Metal estan cuantizados mediante QAD (destilacion consciente de cuantizacion) en INT4, lo que implica que la cuantizacion se integro durante el proceso de entrenamiento o destilacion en lugar de aplicarse a posteriori, lo que suele preservar mejor la calidad frente a la cuantizacion post-entrenamiento.

El kit anade sobre el modelo tres componentes tecnicos: un runtime de inferencia (muse-inference) basado en ExecuTorch con kernels Metal optimizados para Apple Silicon M4/M5 (Helion), decodificacion especulativa mediante DFlash-2, y un harness de razonamiento RLM que ejecuta el modelo dentro de un REPL de Python persistente con capacidad de lanzar consultas paralelas (`llm_query_batched`) sobre subconjuntos de documentos. Este ultimo componente es el que explica las mejoras de rendimiento en contexto largo: no modifica el modelo, sino la forma de invocarlo y agregar resultados.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Comprension de imagenes (pipeline image-text-to-text) con evaluacion reportada en MMMU-Pro de 10 opciones (81,25 %, 65 de 80).
- Razonamiento de codigo: evaluado en BigCodeBench con el agente Prime Agent v0.10.10 (58,0 % con harness, 60,0 % en directo) y con cero fallos de uso de herramientas ("zero-tool") en el modo agente.
- Soporte de tool calling y function calling mediante el protocolo ATEM de Prime Agent.
- Soporte de agentes y razonamiento multi-paso a traves de Prime Agent y del CLI `rlm-run`.
- Modo de razonamiento configurable mediante el parametro `reasoning_effort` (niveles medio y bajo documentados en los benchmarks).
- Agregacion de contexto largo mediante bucle REPL de Python y consultas paralelas por lotes (`llm_query_batched`), con mejoras documentadas en OOLONG-32K, OOLONG-128K y LongBench-v2.
- Decodificacion especulativa DFlash-2 integrada en el servidor muse-inference.
- Capacidad de reclamar y recargar la memoria del modelo bajo demanda con el comando `glimmer15 on/off` (descarga en unos 2 segundos, recarga en 10-20 segundos).
- Multilingue: no disponible; el modelo solo declara ingles.

## Casos de uso

- Analisis de carpetas locales de documentacion, codigo, registros o PDF: `rlm-run --folder ./my-docs --prompt "..."` recorre cada archivo, lanza subconsultas en paralelo y devuelve hallazgos con nombre de archivo, gracias al REPL persistente y a `llm_query_batched`.
- Agregacion sobre documentos largos (32K-128K tokens): el harness RLM mejora la precision exacta de OOLONG-32K de 47,5 % a 77,5 % y de OOLONG-128K de 40,0 % a 72,5 %, lo que lo hace adecuado para resumen y extraccion sobre informes extensos.
- Procesamiento de documentos que superan la ventana de contexto ("beyond-window"): en LongBench-v2 la mejora con harness es de +16,7 puntos porcentuales en documentos fuera de ventana, util para contratos, actas o expedientes muy largos.
- Asistente de codigo integrado en el editor: el kit cablea el servidor local con T3 Code (ACP local "Prime Agent (RLM)"), OpenCode/OpenResearch, Pi y VS Code, permitiendo autocompletado, refactorizacion y consultas sobre el repositorio sin enviar codigo a la nube.
- Ejecucion local de agentes offline en entornos con requisitos de privacidad: Prime Agent se conecta a `http://127.0.0.1:8000/v1` sin claves de API externas, apto para entornos regulados o aislados.
- Evaluacion y prototipado de tecnicas RLM: el kit incluye `verify_live.py` para medir tokens por segundo, tool calling, procesamiento por lotes y vision, util para investigadores que quieran reproducir o ampliar los resultados de los papers citados.
- Gestion de memoria en equipos compartidos: el LaunchAgent `glimmer15` permite apagar el modelo para liberar unos 19,5 GB de RAM y reactivarlo en segundos, adecuado en portatiles con memoria unificada limitada.

## Benchmarks y rendimiento

Los resultados proceden del kit y se midieron sobre DGX Spark con vLLM y DFlash-2, con `reasoning_effort` medio en la llamada raiz y bajo en las subllamadas, y con 345 tareas en total distribuidas en 6 pilares.

| Pilar de benchmark | n | Directo | Con harness | Diferencia |
|---|---:|---:|---:|---:|
| OOLONG-32K (exacto / suave) | 40 | 47,5 % / 53,7 % | 77,5 % / 79,4 % | +30,0 pp (p=0,0042) |
| OOLONG-128K (exacto / suave) | 40 | 40,0 % / 43,0 % | 72,5 % / 78,0 % | +32,5 pp (p=0,00024, 13W/0L) |
| LongBench-v2 (total: corto / >ventana) | 60 | 61,7 % (66,7 / 56,7) | 71,7 % (70,0 / 73,3) | +10,0 pp (+16,7 pp >ventana) |
| BigCodeBench (Prime Agent v0.10.10) | 50 | 60,0 % (85 s) | 58,0 % (167 s, 0 zero-tool) | -2,0 pp (p=1,0, no significativo) |
| MMMU-Pro 10 opciones (vision) | 80 | 81,25 % (65/80) | 81,25 % (65/80) | 0,0 pp |
| UncheatableEval BPB (menor es mejor) | 75 | 0,4945 | 0,4945 | 0,0 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparativas directas contra otros modelos del mismo tamano.

## Requisitos de hardware

- VRAM/memoria estimada: unos 16,71 GiB de pesos para la variante con vision y 15,12 GiB para la variante solo texto; en ejecucion el kit estima alrededor de 19,5 GB de memoria unificada, reclamables mediante `glimmer15 off`.
- Equipos objetivo: Mac con Apple Silicon y 32 GB o mas de memoria unificada (macOS 26.2 recomendado). Deteccion automatica de memoria y ajuste de `serve.toml` por parte del instalador.
- Equipos con 16 GB: modo cliente ligero (thin-client), variantes MoE podadas con REAP en 4 bits, modelos densos locales de 9B-14B o el GGUF comunitario de 2 bits (unsloth/Muse-Glimmer-1.5-30B-GGUF), todos ellos presentados como alternativas experimentales.
- Kernel y runtime: muse-inference con kernels Metal para Apple Silicon M4/M5 (Helion) y decodificacion especulativa DFlash-2. Los benchmarks se midieron tambien sobre DGX Spark con vLLM, lo que indica soporte de servidor CUDA fuera de Apple Silicon, aunque el kit solo automatiza la ruta Mac.
- Opciones de despliegue: `muse-inference` (servidor OpenAI-compatible en `http://127.0.0.1:8000/v1`), `vLLM` (usado en la medicion de benchmarks), `rlm-run` (CLI CLI independiente), `prime-agent` (agente) y soporte comunitario GGUF para llama.cpp.
- Concurrencia recomendada: `--concurrency 4` en Macs de memoria alta y `--concurrency 1` (o `--sub-concurrency 1`) en Macs de 32 GB.
- Latencia y throughput: no se publican tokens por segundo en la informacion disponible; si se documenta que BigCodeBench tardo 85 s en directo y 167 s con harness, y que la recarga de pesos tras apagar tarda entre 10 y 20 segundos. La comprobacion de rendimiento se realiza con `verify_live.py`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-RLM-Kit (este) | 30B (heredados del base) | No explicito; evaluado a 128K | Si (imagen-texto a texto) | Apache 2.0 | Hugging Face, kit completo |
| meta-models/Muse-Glimmer-1.5-30B-ExecuTorch | 30B | No disponible | Si (texto + vision) | Apache 2.0 | Hugging Face, exportacion oficial |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B | No disponible | No disponible | No disponible en la informacion | Hugging Face, 2 bits experimental |

No se dispone de datos en la informacion proporcionada sobre modelos de tamaño comparable de otros fabricantes ni sobre sus resultados en los mismos benchmarks; por tanto, la comparativa se limita a las variantes del propio modelo base.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (tag `en`); su uso en castellano no esta validado ni evaluado.
- Contexto: la longitud oficial de ventana no aparece en la informacion proporcionada; las cifras de 32K y 128K corresponden a benchmarks, no a un valor confirmado.
- Alucinacion: no se han publicado tasas de alucinacion; al tratarse de un modelo de 30B con cuantizacion INT4, se recomienda validar salidas en tareas facticas.
- Rendimiento con agente: en BigCodeBench el modo harness rinde ligeramente peor que el directo (58,0 % frente a 60,0 %) y tarda casi el doble (167 s frente a 85 s); el harness aporta ventaja en agregacion de contexto largo, no en generacion de codigo.
- Licencia: Apache 2.0, permisiva para uso comercial, pero aplica al kit y al modelo base; las dependencias externas (Prime Agent, muse-inference, herramientas de Meta) pueden tener sus propios terminos que deben revisarse por separado.
- Consumo de memoria: el modelo ocupa unos 19,5 GB de RAM y en Macs de 16 GB solo es viable mediante modos alternativos no oficiales (REAP 4 bits, thin-client o GGUF 2 bits), con calidad y estabilidad no verificadas.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado el 25 de diciembre de 2026; el kit es reciente y de un autor individual, por lo que conviene auditar los scripts de instalacion antes de ejecutarlos.
- Los pesos oficiales se descargan desde otro repositorio de Hugging Face (meta-models/Muse-Glimmer-1.5-30B-ExecuTorch); el kit depende de su disponibilidad y de que no cambie la estructura de `serve.toml`.
- En el fragmento de la model card consultado la seccion correspondiente a "Running on a 16 GB Mac" aparece truncada, por lo que los detalles de ese modo no se pueden confirmar.

## Enlaces

- Repositorio del kit en Hugging Face: https://huggingface.co/ric-fulop/Muse-Glimmer-1.5-RLM-Kit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Exportacion oficial ExecuTorch (INT4 Metal): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-ExecuTorch
- Variante GGUF comunitaria de 2 bits: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Repositorio del runtime muse-inference: https://github.com/meta-models/muse-inference
- Papers referenciados en los tags: https://arxiv.org/abs/2611.28298 y https://arxiv.org/abs/2510.13999
