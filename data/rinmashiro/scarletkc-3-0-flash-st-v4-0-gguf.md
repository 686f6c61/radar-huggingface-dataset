# RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0-GGUF

## Resumen

ScarletKc-3.0-Flash-ST-v4.0-GGUF es un conjunto de cuantizaciones en formato GGUF para `llama.cpp` del modelo `RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0`, un ajuste fino orientado a rol literario en chino para SillyTavern, prosa narrativa anti-cliché, cesión de agencia al usuario (anti-godmoding) y planificación de escenas mediante etiquetas think. El modelo base deriva de `ScarletKc/ScarletKc-3.0-Flash` y emplea la arquitectura `qwen4moe` (MoE de la familia Qwen 4), con 56.376.690.560 parámetros totales según los metadatos del Hub.

El repositorio publica siete ficheros: cuatro cuantizaciones calibradas con importance matrix (`Q4_K_S`, `Q4_K_M`, `Q5_K_M`, `Q6_K`), una cuantización `Q8_0` en dos shards, un proyector de visión `mmproj` en F16 (0,90 GB) y una cabeza MTP en `Q8_0` (2,01 GB) para decodificación especulativa. El tamaño total del repositorio es de 226,0 GB y la licencia es Apache 2.0.

Su relevancia práctica reside en que permite ejecutar un modelo MoE de ~56B en GPU de consumo de 24-48 GB mediante offloading selectivo de la tabla de embeddings por capa (PLE) y de los expertos enrutados, manteniendo la ventana de contexto de 32.768 tokens usada en la configuración de referencia para SillyTavern.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4moe` (Mixture of Experts de la familia Qwen 4), con Per-Layer Embedding (PLE) y cabeza MTP opcional |
| Parametros totales | 56.376.690.560 (56,38 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo de `llama-server`); máximo nativo no disponible |
| Tipos de cuantizacion | `Q4_K_S`, `Q4_K_M`, `Q5_K_M`, `Q6_K` (calibradas con imatrix), `Q8_0` (dos shards), `F16` para el proyector de visión, `Q8_0` para la cabeza MTP |
| Idiomas soportados | chino (`zh`), inglés (`en`), japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `qwen4moe`, un transformer de mezcla de expertos con dos componentes destacables: una tabla de embeddings por capa (Per-Layer Embedding, PLE) congelada de 20,5 B de parámetros que actúa como lookup de trigramas, y una cabeza de Multi-Token Prediction (MTP) que el repositorio distribuye como fichero GGUF independiente para decodificación especulativa. Las cuantizaciones sub-8 bits se calibraron con importance matrix (imatrix) directamente desde los pesos BF16 fusionados sin pérdidas, usando un corpus bilingüe de prosa literaria y de rol en chino, notas de dirección con etiquetas think, diálogo, código Python y material STEM.

El ajuste fino se realizó sobre `ScarletKc/ScarletKc-3.0-Flash` (commit `285da6f2bc911611fe8e7c8340108943a0381420`) con el objetivo declarado de mejorar la prosa narrativa literaria en chino para SillyTavern, reducir la deriva estilística repetitiva y disciplinar la planificación de escenas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y narrativa creativa en chino, inglés y japonés.
- Rol literario en chino para SillyTavern, con énfasis en prosa anti-cliché y control de la agencia del personaje (anti-godmoding).
- Planificación de escenas y razonamiento estructurado mediante etiquetas think en el prompt.
- Capacidad multimodal de entrada imagen-texto: el pipeline declarado es `image-text-to-text` y se suministra un proyector de visión `mmproj` en F16 (0,90 GB) para `llama.cpp` con `--mmproj`.
- Decodificación especulativa mediante cabeza MTP opcional en `Q8_0` (2,01 GB).
- Soporte de plantillas de chat Jinja (`--jinja`) para integración con servidores compatibles.
- Generación de código Python y resolución de problemas STEM, presentes en el corpus de calibración de la imatrix.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).

## Casos de uso

- Rol literario en SillyTavern: el modelo está ajustado específicamente para conversaciones multi-turno con personajes en chino, con etiquetas think para planificar la escena antes de responder y evitar que el personaje decida por el usuario. La ventana de 32.768 tokens permite mantener el historial de la sesión y las fichas de personaje sin truncar.
- Escritura creativa asistida: generación de prosa narrativa con control de estilo y registro en chino, usando las cuantizaciones `Q5_K_M` o `Q6_K` cuando se prioriza la fidelidad del ritmo literario sobre la velocidad.
- Despliegue local en GPU de consumo: con `Q4_K_M` (36,08 GB) y offloading de la tabla PLE a CPU (`-ot "(per_layer_token_embd\.weight)=CPU"`), el modelo puede ejecutarse en tarjetas de 24-48 GB, lo que lo hace adecuado para estaciones de trabajo individuales sin clúster.
- Servidor de chat autoalojado: `llama-server` con `--jinja` y una API compatible con endpoints permite integrar el modelo en aplicaciones de chat propias sin depender de servicios en la nube.
- Asistente multimodal de entrada de imagen: con el proyector `mmproj-F16.gguf` cargado mediante `--mmproj`, el modelo acepta imágenes junto con texto, útil para descripción de escenas o análisis de capturas en flujos narrativos.
- Aceleración de inferencia en producción: la cabeza MTP en `Q8_0` habilita decodificación especulativa sobre `llama.cpp`, reduciendo la latencia por token en despliegues con presupuesto de memoria suficiente para cargarla junto al modelo principal.
- Evaluación de cuantizaciones: el repositorio ofrece cuatro niveles calibrados con imatrix sobre el mismo corpus, lo que permite medir empíricamente la degradación de calidad literaria entre `Q4_K_S` y `Q6_K` antes de fijar un despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM según cuantización: `Q4_K_S` 34,69 GB; `Q4_K_M` 36,08 GB; `Q5_K_M` 41,02 GB; `Q6_K` 51,31 GB; `Q8_0` 59,99 GB (dos shards). Añadir 0,90 GB si se carga el proyector de visión y 2,01 GB si se carga la cabeza MTP.
- GPU recomendadas: el autor documenta explícitamente el rango de 24 GB a 48 GB en GPU de consumo. En ese escenario, la tabla PLE (`per_layer_token_embd.weight`, 20,5 B) se descarga a RAM del sistema con `-ot "(per_layer_token_embd\.weight)=CPU"` y, en GPUs más pequeñas, también los expertos MoE enrutados con `-ot ".ffn_.*_exps.=CPU"`.
- Cabe en GPU de consumo: sí, con las cuantizaciones de 4 y 5 bits y offloading selectivo; las cuantizaciones `Q6_K` y `Q8_0` requieren configuraciones híbridas GPU+CPU con 64 GB o más de RAM.
- Opciones de despliegue: `llama.cpp` (`llama-server`) con soporte para la arquitectura `qwen4moe` y `--jinja`; los GGUFs son compatibles con el ecosistema `llama.cpp` (Ollama, LM Studio y similares) siempre que la versión incluya dicha arquitectura. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La configuración de referencia del autor usa `-ngl 99`, `--temp 1.0`, `--top-p 0.95`, `--top-k 20`, `--presence-penalty 0.0` y `--repeat-penalty 1.0`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la información proporcionada. La siguiente tabla recoge únicamente los datos estructurales disponibles del propio modelo y marca como no disponible la comparación con terceros.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v4.0-GGUF | 56,38 B (MoE) | 32.768 (configuración de ejemplo) | Apache 2.0 | GGUF en Hugging Face, 0 descargas |
| ScarletKc-3.0-Flash-ST-v4.0 (BF16) | 56,38 B (MoE) | no disponible | Apache 2.0 | Hugging Face |
| ScarletKc-3.0-Flash-ST-v4.0-LoRA | adaptador PEFT | no disponible | Apache 2.0 | Hugging Face |
| ScarletKc/ScarletKc-3.0-Flash (base) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El ajuste fino está orientado al rol literario en chino para SillyTavern; su comportamiento en tareas generales de razonamiento, código o matemáticas no está documentado y no debe asumirse a partir de la inclusión de Python y STEM en el corpus de calibración.
- Los idiomas declarados son chino, inglés y japonés; no hay soporte documentado para español ni para otras lenguas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados: la calidad real de las cuantizaciones no está verificada por terceros.
- Riesgo de alucinación y sesgos: no hay evaluación publicada. En rol literario, el modo de fallo típico es la deriva de personaje y la repetición de fórmulas, precisamente lo que el ajuste declara mitigar, pero sin métricas que lo respalden.
- La arquitectura `qwen4moe` exige una compilación reciente de `llama.cpp`; versiones antiguas no cargarán los ficheros.
- El `Q8_0` está dividido en dos shards: hay que pasar el shard `00001` a `-m` y `llama.cpp` carga el `00002` automáticamente desde el mismo directorio.
- Cada GGUF incrusta la tabla PLE de 20,5 B, lo que infla el tamaño del fichero; sin el offloading a CPU indicado, el modelo no cabe en GPUs de 24-48 GB.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `ScarletKc/ScarletKc-3.0-Flash` no tiene licencia documentada en la información disponible, por lo que conviene verificarla antes de un despliegue comercial.
- El pipeline declarado es `image-text-to-text`, pero la funcionalidad de visión depende de cargar el `mmproj` opcional y no se documenta su calidad ni los idiomas admitidos en la entrada de imagen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0-GGUF
- Modelo base BF16: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0
- Adaptador LoRA: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0-LoRA
- Modelo origen del ajuste: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Commit de referencia del modelo origen: `285da6f2bc911611fe8e7c8340108943a0381420`
