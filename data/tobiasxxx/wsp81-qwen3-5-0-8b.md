# tobiasxxx/wsp81-qwen3.5-0.8b

## Resumen

`tobiasxxx/wsp81-qwen3.5-0.8b` es una reconstruccion de la submission ganadora (UID 56) del concurso WeightSpaceProgramming PR #81 en la subnet 99 de Axonry. Se trata de una edicion puramente de pesos sobre el modelo base `Qwen/Qwen3.5-0.8B`: no anade parametros nuevos, no incorpora detectores en tiempo de inferencia ni llamadas a herramientas. El objetivo de la edicion es el control de la longitud de razonamiento, en dos fases: suprimir el cierre prematuro del bloque de pensamiento y anadir un conmutador de cierre que force la transicion a la respuesta final cuando el razonamiento ya es suficientemente extenso.

El modelo base es un transformer de Qwen con 873.438.784 parametros y arquitectura `qwen3_5`, orientado a tareas de razonamiento, matematicas y comprension de imagen y texto (pipeline `image-text-to-text`). La edicion afecta a 96 de los 488 tensores del checkpoint, todos en BF16, verificados contra la cadena de edicion publicada. La licencia es Apache-2.0, heredada del modelo base.

Es relevante porque documenta una tecnica de programacion en el espacio de pesos (weight-space programming) aplicada a un modelo pequeno de razonamiento, con un protocolo de evaluacion inusualmente detallado: benchmarks con revisiones de dataset fijadas, comparaciones pareadas thinking/no-thinking y advertencias explicitas sobre el uso de auto-jueces. El checkpoint tiene 125 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5` (Qwen3.5), edicion weight-only sobre el checkpoint base |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible en la model card (la evaluacion usa 32.768 tokens de generacion y 73.728 tokens de contexto de servidor en vLLM) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-0.8B) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer `qwen3_5` del modelo base `Qwen/Qwen3.5-0.8B` (commit `2fc06364715b967f1860aea9cf38778875588b17`). La edicion no reentrena el modelo: parte del checkpoint base y aplica un delta de pesos en dos etapas. En la primera, se puntuan cuatro muestras por problema matematico con RLOO y el delta de gradiente de politica, ajustado solo sobre tokens de alta entropia, se aplica con coeficiente negativo, de modo que el modelo sigue comprobando en lugar de cerrar el razonamiento antes de tiempo. En la segunda, se sustituyen hasta cuatro neuronas MLP de bajo uso por unidades condicionalmente disparadas (`Wrap-up`, `BF`, `BX`), de forma que un razonamiento ya avanzado, especialmente tras un salto de linea, incrementa la probabilidad de emitir el token de fin de pensamiento y comenzar la respuesta en caja.

La edicion toca 96 de los 488 tensores, todos en BF16, y se verifico contra la cadena de edicion publicada. El digest de competicion se calcula sobre la lista declarada de tensores editados, no sobre el fichero completo; tanto los digests como la comparacion tensor a tensor quedan registrados en el archivo de evaluacion. No se documentan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO en el base; la unica fase de optimizacion descrita es la del delta RLOO sobre tokens de alta entropia.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking explicito (`enable_thinking`).
- Razonamiento matematico: GSM8K, AIME 2026, HMMT February 2026 y LEXam son parte del conjunto evaluado.
- Comprension de imagen y texto: el pipeline declarado es `image-text-to-text`.
- Control de longitud de razonamiento: supresion del cierre prematuro y conmutador de cierre hacia respuesta final en caja.
- Soporte de tool calling / function calling: no disponible (la model card indica explicitamente que la edicion no incluye llamadas a herramientas).
- Soporte de agentes y razonamiento multi-paso: razonamiento multi-paso si; comportamiento agentico no documentado.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidad especial: edicion weight-space con unidades `Wrap-up`/`BF`/`BX` condicionalmente disparadas; no hay detector en tiempo de inferencia.

## Casos de uso

- Razonamiento matematico con control de presupuesto: el modelo puede usarse para resolver problemas de competicion (AIME, HMMT) ajustando el numero de tokens de pensamiento; el conmutador de cierre evita que el razonamiento se alargue indefinidamente cuando ya ha convergido.
- Generacion de soluciones paso a paso en entornos educativos: la supresion del cierre prematuro hace que el modelo siga verificando antes de dar una respuesta, lo que resulta util para tutorizacion automatica de matematicas.
- Evaluacion de modelos de razonamiento: el checkpoint sirve como referencia reproducible para estudiar el efecto de ediciones en el espacio de pesos sobre la longitud y calidad del razonamiento, con digests y revisiones de dataset fijadas.
- Investigacion en weight-space programming: permite reproducir la submission `0009554110-0010` y comparar la cadena de edicion tensor a tensor registrada en el archivo de evaluacion.
- Clasificacion con probabilidades de etiqueta: el benchmark Typed Decisions (400 casos, 2.000 decisiones) usa probabilidades nativas de etiqueta, lo que sugiere uso en tareas de decision tipada con calibracion medible (KL, Brier, ECE).
- Procesamiento de instrucciones estructuradas: IFStruct v1.0 evalua JSON/YAML no restringido, por lo que el modelo puede emplearse en extraccion de estructuras y generacion de salidas serializadas en pipelines de datos.
- Prototipado en una sola GPU: con 873 millones de parametros en BF16, cabe en GPUs de consumo para experimentacion local con vLLM o transformers.

## Benchmarks y rendimiento

Resultados medidos el 2026-11-22 con el checkpoint reconstruido en BF16. Los benchmarks generativos se ejecutaron en 8x RTX 5090 con vLLM 0.33.0 (8-way data parallel, contexto de servidor de 73.728 tokens); Typed Decisions uso un servicio SystemOne dedicado en una sola GPU. Valores en porcentaje salvo indicacion.

| Benchmark | Puntuacion | Tareas / muestras | Protocolo |
|---|---:|---|---|
| GSM8K | 78,923400 | 1.319 x 4 = 5.276 | 0-shot, prompt oficial de HF Inspect; corregido con math-verify sobre las 5.276 generaciones (3.164 correctas), `pass_at_1` sobre 4 epocas. Thinking on, T=0,6, top_p=0,95, top_k=20, presence 1,5, 32.768 tokens |
| MMLU-Pro | 47,007979 | 12.032 x 1 | Test completo, zero-shot, Inspect `multiple_choice` + `choice` |
| GPQA Diamond | 34,722222 | 198 x 4 = 792 | Config `gpqa_diamond`, prompt multiple-choice, thinking on, T=0,6, 32.768 tokens; 275/792, sin truncamiento ni errores |
| HLE (solo texto) | 6,532898 | 2.158 x 1 | 2.158 de 2.500 preguntas (sin imagenes), juez oficial HLE = `deepseek/deepseek-chat`; 2.143 de 2.158 veredictos puntuables |
| IFBench | 35,000000 | 300 x 1 | 300 prompts held-out oficiales, `prompt_level_loose` sobre la respuesta final, thinking on, temperatura 0 |
| IFStruct v1.0 | 16,850000 | 2.000 x 1 | Cliente nativo del autor, JSON/YAML no restringido, T=0, 16.000 tokens, sin thinking |
| Typed Decisions | accuracy 0,414000 - KL 1,22394048 nats - Brier 0,46348944 - ECE 0,33047390 | 400 casos / 2.000 decisiones | Probabilidades nativas de etiqueta, cuatro metricas |
| AIME 2026 | 4,791667 | 30 x 16 = 480 | Prompt y correccion MathArena, muestreo Qwen3.5-0.8B de MathArena (T=1,0, top_p=0,95, top_k=20, presence 1,5, 65.500 tokens), thinking explicito, avg@16 |
| HMMT February 2026 | 5,113636 | 33 x 16 = 528 | Igual que AIME 2026 |
| LEXam (cuatro opciones) | 32,809668 | 1.655 x 1 | `mcq_4_choices/test`, opciones decodificadas del fuente serializado, Inspect choice scorer, thinking on, T=0,6 |

Control pareado thinking / no-thinking (mismas preguntas, semillas, parametros de muestreo y corrector; solo cambia `enable_thinking`):

| Benchmark | Thinking | Default (no-thinking) | Delta |
|---|---:|---:|---:|
| AIME 2026 | 4,791667 % | 0,416667 % (2/480) | -4,375 pp |
| HMMT Feb 2026 | 5,113636 % | 0,946970 % (5/528) | -4,167 pp |

## Requisitos de hardware

- VRAM estimada: en BF16, 873 millones de parametros ocupan aproximadamente 1,75 GB de pesos; con cache KV y overhead de runtime, el consumo real depende de la longitud de contexto. En cuantizacion de 8 bits, alrededor de 0,9 GB; en 4 bits, alrededor de 0,5 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: la evaluacion se ejecuto en 8x RTX 5090 con vLLM 0.33.0; el modelo cabe holgadamente en una sola GPU de consumo moderna.
- Cabe en GPU de consumo: si, por tamano; el autor no publica requisitos minimos ni configuraciones validadas fuera del entorno de evaluacion.
- Opciones de despliegue: transformers (libreria declarada en la model card) y vLLM 0.33.0 (usado en la evaluacion). No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `tobiasxxx/wsp81-qwen3.5-0.8b` | 873.438.784 | no disponible | GSM8K 78,92; MMLU-Pro 47,01; GPQA Diamond 34,72; HLE 6,53 | Apache-2.0 | Hugging Face, 125 descargas |
| `Qwen/Qwen3.5-0.8B` (base) | 873.438.784 | no disponible | no disponible en la informacion proporcionada (la model card del derivado no reproduce los resultados del base) | Apache-2.0 | Hugging Face, modelo base publico |
| Alternativas de 0,5-1B de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con el modelo base no puede establecerse con los datos disponibles: la model card del derivado no incluye la tabla de resultados del checkpoint sin editar, salvo los dos controles pareados thinking/no-thinking de AIME 2026 y HMMT Feb 2026. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion es puramente de pesos: no incluye detector en tiempo de inferencia ni llamadas a herramientas, por lo que no debe esperarse comportamiento agentico.
- GSM8K se reporta con corrector determinista (math-verify), no con el auto-juez de la tarea HF. El auto-juez dio 84,03 % sobre las mismas generaciones, pero acepta respuestas claramente erroneas (por ejemplo, `26` frente a `18`, o `19500` frente a `70000`), por lo que no es una cifra fiable.
- El juez de HLE fue `deepseek/deepseek-chat` via OpenRouter porque `o3-mini` no estaba disponible desde el host de evaluacion; 15 de 2.158 veredictos no fueron puntuables.
- IFBench se midio sobre los 300 prompts held-out oficiales; Artificial Analysis reporta un subconjunto de 294 prompts, por lo que las cifras no son directamente comparables.
- IFStruct v1.0 se ejecuto sin thinking (valor por defecto de la plantilla) y con el cliente nativo del autor, no con un arnes estandar.
- Typed Decisions presenta calibracion debil: ECE de 0,330 y Brier de 0,463, lo que desaconseja usar las probabilidades nativas de etiqueta como probabilidades calibradas en produccion sin post-procesado.
- Rendimiento matematico bajo en competicion: AIME 2026 4,79 % y HMMT Feb 2026 5,11 % con avg@16, muy por debajo de lo esperable en modelos de razonamiento de mayor tamano.
- El control pareado muestra que el modo thinking solo aporta entre 4,2 y 4,4 puntos porcentuales frente al modo por defecto en AIME y HMMT, con ambos valores absolutos muy bajos.
- No se declaran idiomas soportados; no hay garantia de calidad multilingue.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los terminos de `Qwen/Qwen3.5-0.8B`.
- La model card advierte que el digest de competicion se calcula sobre la lista declarada de tensores editados, no sobre el fichero completo; la verificacion completa requiere el archivo de evaluacion.
- El checkpoint tiene muy poca adopcion (125 descargas, 1 like) y fue creado en noviembre de 2026; no hay historial de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tobiasxxx/wsp81-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Pull request de WeightSpaceProgramming PR #81: https://github.com/AxOrganization/WeightSpaceProgramming/pull/81
- Resultados de evaluacion (`.eval_results/`): https://huggingface.co/tobiasxxx/wsp81-qwen3.5-0.8b/tree/main/.eval_results
