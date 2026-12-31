# uncloseai/unQwen-0.6B-Looped

## Resumen

unQwen-0.6B-Looped es un conjunto de pesos derivados de `Qwen/Qwen3-0.6B-Base` (transformer denso de 28 capas con GQA y 0.6B parametros) que aplica un esquema de recurrencia en profundidad («looped transformer») sin anadir parametros nuevos. El modelo lo publica el usuario de Hugging Face `uncloseai` y propone reutilizar bloques concretos del propio backbone varias veces en tiempo de inferencia para aumentar el computo de test-time («K») y mejorar la calidad sin cambiar el tamano del modelo.

Es relevante porque demuestra la idea de «test-time compute» a nivel de arquitectura en un modelo pequeno y de licencia permisiva: el checkpoint se puede cargar con `transformers` como cualquier Qwen3-0.6B-Base y, para K >= 2, se ejecuta un runtime propio (`unloop_runtime.py`) con una cache de slots virtuales (`VirtualSlotCache`). El autor reporta mejoras modestas pero medibles en su benchmark propio (HellaSwag, PIQA, ARC-Easy, ARC-Challenge y perplejidad en Wikipedia) con K = 2, y degradacion a partir de K = 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA y recurrencia en profundidad (looped transformer); 28 capas en el backbone base, con repeticion selectiva de bloques en tiempo de inferencia |
| Parametros totales | 596.049.920 (0,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del backbone Qwen3-0.6B-Base) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B-Base`, un transformer denso de 28 capas con attention de query agrupada (GQA). Sobre ese backbone, `uncloseai` introduce un conjunto de pesos «drop-in» que habilita un esquema de recurrencia en profundidad: el calendario por defecto repite los bloques L03-06, L11-12 y L15-16. Con `K = 1` la ejecucion coincide con el modelo nativo (`model(input_ids)`) con una diferencia maxima reportada de `0.000000e+00`, es decir, el checkpoint es compatible con la inferencia estandar. Para `K >= 2` es necesario el runtime `unloop_runtime.py`, que gestiona la repeticion de bloques mediante `VirtualSlotCache`.

El autor no detalla si hubo un entrenamiento adicional completo (numero de tokens, composicion del dataset, RLHF/DPO) ni el procedimiento exacto de ajuste de los pesos loops; la model card se centra en la evaluacion del checkpoint resultante y en el calendario de repeticion. La innovacion tecnica destacable es precisamente esa: incrementar el computo en inferencia reutilizando capas existentes en lugar de anadir parametros, lo que permite explorar el trade-off calidad/coste con un unico checkpoint de 0,6B.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin ajuste instructivo documentado).
- Razonamiento de sentido comun y QA de opcion multiple, evaluado por el autor en ARC-Easy, ARC-Challenge, PIQA y HellaSwag.
- Control del computo en inferencia mediante el parametro `K` (numero de pasadas por los bloques recurrentes), con `K = 2` como valor recomendado y rendimiento decreciente a partir de `K = 4`.
- Compatibilidad directa con `AutoModelForCausalLM` y `AutoTokenizer` de `transformers` para `K = 1`.
- Ejecucion con runtime auxiliar `unloop_runtime.py` y funcion `generate_looped(...)` para `K >= 2`.
- Tool calling, function calling, modo agente, vision, audio y modo «thinking»: no disponibles en la informacion proporcionada.

## Casos de uso

- Experimentacion academica con looped transformers: usar el checkpoint para reproducir y extender resultados sobre recurrencia en profundidad sin entrenar desde cero, comparando `K = 1, 2, 3, 4` con el mismo modelo base.
- Evaluacion de test-time compute en hardware limitado: permite medir el retorno de invertir mas FLOPs por token en un modelo de 0,6B, util para decidir si compensa frente a escalar a un modelo mayor.
- Prototipado rapido de pipelines de generacion en ingles: la carga con `transformers` en bfloat16 y la compatibilidad con `K = 1` facilitan integrarlo en notebooks y scripts de investigacion.
- Banco de pruebas para investigacion sobre schedulers de capas: el calendario `L03-06 + L11-12 + L15-16` es un punto de partida editable para estudiar que bloques conviene repetir y con que frecuencia.
- Base para ajuste fino posterior en tareas de QA de sentido comun: al ser un modelo base pequeno y con licencia Apache-2.0, sirve como inicializacion barata en tareas como respuesta a preguntas de opcion multiple.
- Referencia de comparacion en estudios de eficiencia: util como linea base de 0,6B con computo configurable frente a modelos densos del mismo tamano ejecutados una sola vez.

## Benchmarks y rendimiento

El autor publica un benchmark propio con `n = 1.000` preguntas (250 de ARC-Easy test, 250 de ARC-Challenge test, 250 de PIQA validation con formato `Question:/Answer:` y 250 de HellaSwag validation con prefijo `activity_label:`), indices `600..849` y BOS nativo, junto con perplejidad (BPB) en 4 fragmentos de prosa limpia de Wikipedia en rodajas de 512 tokens.

| Configuracion | Raw (/1000) | Normalizado por longitud (/1000) | Clean Wiki BPB |
|---|---:|---:|---:|
| Base sin cambios (`Qwen/Qwen3-0.6B-Base`, `K = 1`, ejecucion previa emparejada) | 502 | 546 | — |
| Checkpoint de partida (`unQwen3-0.6B-Base` v3 @ `d78bfdfef030`, `K = 1`) | 543 | 569 | 0,7298 |
| `unQwen3-0.6B-Base` (`K = 1`) | 542 | 582 | 0,7279 |
| `unQwen3-0.6B-Base` (`K = 2`) | 542 | 594 | 0,7266 |
| `unQwen3-0.6B-Base` (`K = 3`) | 530 | 595 | 0,7383 |
| `unQwen3-0.6B-Base` (`K = 4`) | 505 | 562 | 0,7591 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: alrededor de 1,2-1,5 GB con pesos en bfloat16 (0,6B parametros) mas la cache KV; el resto del consumo depende de la longitud de contexto y del valor de `K`.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; cabe con holgura en RTX 3060, RTX 4060, RTX 4090, A100 y H100. El modelo no necesita GPU de centro de datos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas, y tambien en CPU para pruebas pequenas.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` es la via documentada; para `K >= 2` hay que cargar `unloop_runtime.py` del repositorio. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles. Cabe esperar un coste proporcional a `K` en numero de operaciones por token, pero no hay mediciones publicadas.
- Nota sobre el repositorio: el tamano es de 7,2 GB para un checkpoint de 0,6B, por lo que convendra descargar solo los ficheros necesarios (`safetensors` y `unloop_runtime.py`) para evitar trafico innecesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark del autor (n = 1.000, normalizado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unQwen-0.6B-Looped (`K = 2`) | 0,6 B | No disponible | 594 / 1000 | Apache-2.0 | Hugging Face |
| Qwen3-0.6B-Base (`K = 1`) | 0,6 B | No disponible | 546 / 1000 | Apache-2.0 | Hugging Face |
| Qwen3-0.6B-Base ajustado al esquema v3 (`K = 1`) | 0,6 B | No disponible | 569 / 1000 | Apache-2.0 | Hugging Face |

La comparativa se limita al propio linaje del modelo: no hay datos publicados frente a otros modelos de 0,6B de terceros (por ejemplo, alternativas de la familia Llama o Phi de tamanos similares) ni frente a modelos derivados con esquemas de recurrencia de otros autores.

## Limitaciones y advertencias

- Es un modelo base sin ajuste instructivo: no sigue instrucciones de forma fiable ni mantiene formato de chat sin ajuste adicional.
- Solo ingles declarado (`en`); el rendimiento en castellano u otros idiomas no esta evaluado.
- El benchmark es propio, con `n = 1.000` e indices fijos (`600..849`) y formatos de prompt muy concretos (`Question:/Answer:`, `activity_label:`). Las diferencias reportadas son pequenas (por ejemplo, +12 puntos normalizados entre `K = 1` y `K = 2`) y no equivalen a mejoras generales demostradas.
- El rendimiento no es monotono en `K`: `K = 2` mejora, `K = 3` mantiene normalizado pero empeora el BPB (0,7383) y `K = 4` cae claramente en ambos indicadores. Usar `K` alto sin validacion propia es arriesgado.
- Para `K >= 2` la inferencia depende de un runtime externo (`unloop_runtime.py` y `VirtualSlotCache`) descargado del propio repositorio: conviene revisar el codigo y fijar una revision concreta antes de usarlo en produccion.
- El repositorio ocupa 7,2 GB para un checkpoint de 0,6B, lo que sugiere ficheros adicionales o duplicados; verificar que se descarga lo necesario.
- Licencia Apache-2.0 con atribucion a `Qwen/Qwen3-0.6B-Base`: revisar `LICENSE` y `NOTICE` del repositorio para cumplir los requisitos de redistribucion.
- Riesgo de alucinacion y sesgos del modelo base: no hay documentacion especifica sobre sesgos ni evaluaciones de seguridad en la informacion disponible.
- La model card y el identificador de repositorio no coinciden (`unQwen-0.6B-Looped` frente a `unQwen3-0.6B-Base` citado en el README): comprobar que se esta usando el repositorio correcto.

## Enlaces

- Hugging Face: https://huggingface.co/uncloseai/unQwen-0.6B-Looped
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio citado en la model card (identificador distinto al de Hugging Face): `uncloseai/unQwen3-0.6B-Base`
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
