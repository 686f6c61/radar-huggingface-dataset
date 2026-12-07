# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-12.8GB es una cuantizacion del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) con 26.400 millones de parametros totales y 5.400 millones activos por token. La compresion la realiza el compilador de cuantizacion LookAtMyQuant, desarrollado por el mismo autor del repositorio (shinmegamiboson), y reduce los pesos de texto nativos de 18,89 GB en BF16 a 12,74 GB, equivalentes a 3,92 bits por parametro de texto (factor de compresion de 1,48x). El paquete resultante esta empaquetado para los runtimes Apple Silicon MLX y NVIDIA CUDA.

El interes de esta ficha no esta en el modelo base sino en la tecnica de cuantizacion: el autor publica una familia completa de builds (de 12,8 GB a 3,9 GB) con evaluaciones sobre los pesos empaquetados, no sobre el modelo original. Esta build concreta mantiene o mejora al BF16 de 18,89 GB en GSM8K (94,5% frente a 94,0%) y en HumanEval estricto (90,9% frente a 89,6%) sin cap de pensamiento, y alcanza 96,0% y 95,7% respectivamente con `--max-thinking-tokens 960`. Es, por tanto, una opcion practica para desplegar un MoE de 26B en hardware de consumo con perdida de calidad medida y acotada.

La relevancia actual es doble: por un lado demuestra que la cuantizacion agresiva (por debajo de 4 bits) puede ser casi neutra en calidad cuando se evalua con rigor sobre los pesos finales; por otro, incluye decodificacion especulativa mediante drafters DSpark de 179 MB y soporte de cache KV de dos niveles que permite servir hasta 262.144 tokens en GPUs de 16 GB. La licencia del artefacto no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 5.400 millones (5,4B) |
| Longitud de contexto | 32.768 tokens por defecto en `lamq serve`; hasta 262.144 con `--global-kv k2v1` en GPU de 16 GB y hasta 500.000 en GPU de 24 GB o mas |
| Tipos de cuantizacion | 3,92 bits por parametro de texto (12,74 GB); familia completa desde 1,18 hasta 3,92 bpp |
| Idiomas soportados | Ingles y multilingue (13 idiomas evaluados en KL) |
| Licencia | no disponible |
| Formato de pesos | Empaquetado propietario del runtime LookAtMyQuant (trellis), con soporte MLX y CUDA |
| Tamano de pesos de texto | 12,74 GB (frente a 18,89 GB en BF16) |
| Tamano del repositorio | 25,5 GB |
| Biblioteca | trellis |
| Modelo base | thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26,4B parametros totales y 5,4B activos, lo que implica un ratio de activacion de aproximadamente el 20%. Esta ficha no documenta la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card del modelo base y no esta incluida en la informacion proporcionada. El modelo base expone trazas de razonamiento delimitadas por etiquetas think (referidas en la model card como `<|content_thinking|>`) y un parametro `reasoning_effort` que permite desactivar el razonamiento extendido.

La innovacion tecnica de esta build es el pipeline de cuantizacion LookAtMyQuant, que opera en dos fases sobre una unica NVIDIA B200: 21,9 minutos de cuantizacion y 13,2 minutos de pulido, para un total de 0,59 horas-GPU B200. El resultado se evalua directamente sobre los pesos empaquetados con `max_new_tokens = 1.536` y decodificacion greedy, lo que evita la discrepancia habitual entre metricas del modelo original y comportamiento real del artefacto cuantizado. Ademas, el autor publica drafters DSpark de 179 MB para decodificacion especulativa, con 100,7 tok/s de decodificacion mediana con drafting frente a 53,8 tok/s en serie sobre un Apple M5 Max. En CUDA, la decodificacion especulativa DSpark solo esta soportada en las builds trellis de 3,9 a 8,9 GB, no en esta de 12,8 GB.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con trazas de pensamiento controlables mediante `--max-thinking-tokens` y `reasoning_effort`.
- Razonamiento matematico: 94,5% en GSM8K (200 problemas) sin cap y 96,0% con cap de 960 tokens de pensamiento.
- Generacion de codigo: 90,9% en HumanEval estricto (164 problemas ejecutables) sin cap y 95,7% con cap.
- Recuerdo en contexto largo: 16/16 en una prueba de recall a 16k de profundidad.
- Soporte multilingue: evaluacion KL sobre 13 idiomas con 0,0209 de divergencia media frente al BF16.
- Decodificacion especulativa en Apple Silicon mediante drafter DSpark de 179 MB.
- Cache KV de dos niveles (`k2v1`, clave de 2 bits y valor de 1 bit en GPU mas cache de 8 bits en RAM del host o en NVMe) para contextos de hasta 262.144 tokens en 16 GB de VRAM.
- Servidor HTTP con interfaz web (`lamq serve --ui`) y API de Python con streaming por chunks.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia matematica interactiva: el modelo resuelve problemas de varios pasos con trazas de razonamiento y un cap de 960 tokens que garantiza que cierre la respuesta en un limite de frase o linea nueva, lo que lo hace adecuado para tutoria automatizada donde la respuesta debe terminar limpiamente.
- Generacion de codigo en pipelines de CI: con 95,7% en HumanEval estricto bajo cap, puede integrarse como generador de parches o tests en un flujo automatizado, ejecutando el codigo generado contra la suite de pruebas antes de aceptarlo.
- Despliegue en estaciones de trabajo Apple Silicon: con 12,73 GB activos y 13,51 GB de pico de RAM en un M5 Max, cabe en un Mac de 16 GB o mas y sirve a 53,8 tok/s en serie o 100,7 tok/s con drafter, suficiente para un asistente local sin conexion.
- Analisis de documentos largos: con `--global-kv k2v1` en una GPU de 16 GB puede procesar hasta 262.144 tokens (15,38 GiB de pico), lo que permite resumir o consultar contratos, informes o bases de codigo completas en una sola pasada.
- Servicio de chat multilingue: la divergencia KL de 0,0209 en 13 idiomas frente al BF16 indica que la cuantizacion no degrada de forma apreciable la distribucion de salida fuera del ingles, lo que respalda su uso en atencion al cliente multilingue.
- Prototipado e investigacion en cuantizacion: la familia de builds del mismo autor (de 3,9 a 12,8 GB) con metricas publicadas sobre pesos empaquetados permite estudiar la relacion entre bits por parametro y calidad sin reentrenar nada.
- Inferencia por lotes en CUDA con contexto moderado: el motor Triton con `--global-kv auto` mantiene cache KV de 16 bits cuando hay memoria suficiente y conmuta a `k2v1` cuando escasea, lo que simplifica el despliegue en GPUs de distinta capacidad.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados sobre los pesos empaquetados con `max_new_tokens = 1.536`, greedy y `reasoning_effort="none"`. La notacion "sin cap → cap 960" indica el resultado sin y con `--max-thinking-tokens 960`.

| Build | GB texto | bpp | KL bruto (en / 13 idiomas) | KL 6 clases | GSM8K (200) | HumanEval (164) |
|---|---:|---:|---:|---:|---:|---:|
| Original BF16 (profesor) | 18,89 | 5,80 | 0,0000 / 0,0000 | 0,0000 | 94,0% → 94,5% | 89,6% → 97,0% |
| Esta build (12,8 GB) | 12,74 | 3,92 | 0,0084 / 0,0209 | 0,0465 | 94,5% → 96,0% | 90,9% → 95,7% |
| Build 11,2 GB | 11,16 | 3,43 | 0,0131 / 0,0315 | 0,0461 | 95,0% → 97,5% | 88,4% → 95,1% |
| Build 8,9 GB | 8,85 | 2,72 | 0,0278 / 0,0628 | 0,0530 | 95,0% → 96,5% | 84,8% → 94,5% |
| Build 5,4 GB | 5,38 | 1,65 | 0,0859 / 0,2659 | 0,1440 | 92,5% → 93,5% | 76,8% → 85,4% |
| Build 4,7 GB | 4,72 | 1,45 | 0,1179 / 0,3731 | 0,1668 | 90,5% → 94,5% | 67,1% → 78,0% |
| Build 3,9 GB | 3,85 | 1,18 | 0,2189 / 0,6058 | 0,2329 | 86,5% → 88,5% | 59,2% → 70,7% |

Datos adicionales de la build de 12,8 GB:

- KL media de 6 clases con plantilla de chat: 0,0465 nats, con 95,83% de acuerdo top-1 frente al BF16.
- KL media en 13 idiomas: 0,0209 nats.
- Recall en contexto largo: 16/16 a 16k de profundidad.
- Tiempo total de construccion: 0,59 horas B200 (21,9 min de cuantizacion mas 13,2 min de pulido en 1x B200).

Rendimiento en Apple M5 Max con drafter DSpark de 4 bits (179 MB):

| Metrica | Valor |
|---|---|
| Memoria activa / pico | 12,73 GB / 13,51 GB |
| Prefill (T=512) | 1.556 tok/s |
| Decodificacion en serie | 53,8 tok/s |
| Decodificacion mediana con drafting | 100,7 tok/s |
| Decodificacion en matematicas | 125,9 tok/s |
| Decodificacion en codigo | 75,5 tok/s |

## Requisitos de hardware

- VRAM/RAM para inferencia: 12,73 GB activos y 13,51 GB de pico en Apple Silicon con drafter; en CUDA, 14,65 GiB de pico con contexto de 65.536 tokens y 15,38 GiB con 262.144 tokens usando `--global-kv k2v1`.
- GPU recomendadas: NVIDIA B200 para la construccion del artefacto; para inferencia, cualquier GPU CUDA con al menos 16 GB de VRAM si se usa `k2v1`, o 24 GB o mas para contextos de hasta 500.000 tokens. En Apple Silicon, Macs de 32 GB o mas con `k2v1` y de 16 a 24 GB con `k2v1_disk`.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas (por ejemplo, RTX 4080/4090 de 16-24 GB) usando el motor Triton con cache KV de dos niveles. En Macs, cabe en un M5 Max de 16 GB o superior.
- Opciones de despliegue: runtime LookAtMyQuant (`lamq generate`, `lamq chat`, `lamq serve --ui`), API de Python `runtime_mlx.Runtime` con streaming, backend MLX en Apple Silicon y motor PyTorch/Triton en CUDA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: en Apple M5 Max, 1.556 tok/s de prefill a T=512, 53,8 tok/s en serie y 100,7 tok/s medianos con drafting. No se publican cifras de throughput en CUDA.
- La decodificacion especulativa DSpark en CUDA no esta soportada en esta build de 12,8 GB; solo en las builds trellis de 3,9 a 8,9 GB.

## Comparativa con modelos similares

La comparacion natural es con las otras builds de la misma familia, todas del mismo autor y con la misma licencia no declarada. No se dispone de datos de modelos de otros autores en la informacion proporcionada.

| Modelo | Parametros | Contexto | GSM8K (sin cap) | HumanEval (sin cap) | Licencia |
|---|---|---:|---:|---:|---|
| Esta build (12,8 GB) | 26,4B totales / 5,4B activos | 32.768 por defecto; hasta 262.144 con k2v1 | 94,5% | 90,9% | no disponible |
| Build 11,2 GB | 26,4B / 5,4B | idem | 95,0% | 88,4% | no disponible |
| Build 8,9 GB | 26,4B / 5,4B | idem | 95,0% | 84,8% | no disponible |
| Build 5,4 GB | 26,4B / 5,4B | idem | 92,5% | 76,8% | no disponible |
| Original BF16 | 26,4B / 5,4B | idem | 94,0% | 89,6% | no disponible |

La build de 11,2 GB obtiene mejor GSM8K sin cap (95,0% frente a 94,5%) pero peor HumanEval (88,4% frente a 90,9%), por lo que la eleccion entre ambas depende del caso de uso. Por debajo de 5,4 GB la caida en HumanEval es marcada (76,8% y menos).

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; no puede asumirse uso comercial sin consultar la model card del modelo base thinkingmachines/Inkling-2-Mini.
- El formato de pesos es propietario del runtime LookAtMyQuant; no hay conversion documentada a GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- La decodificacion especulativa DSpark en CUDA no esta soportada en esta build; el rendimiento en CUDA sera inferior al de las builds de 3,9 a 8,9 GB en ese aspecto.
- Sin cap de pensamiento, las trazas de razonamiento largas pueden no cerrarse limpiamente; el autor recomienda `--max-thinking-tokens 960` para garantizar el cierre en un limite de frase o linea nueva.
- La evaluacion se limita a GSM8K (200 problemas) y HumanEval (164 problemas); no hay datos publicados de MMLU, tareas de agente, tool calling ni vision.
- El autor es un particular (shinmegamiboson) y no el desarrollador del modelo base; el artefacto tiene 353 descargas y 4 likes, por lo que la validacion por terceros es escasa.
- La KL de 0,0209 en 13 idiomas indica degradacion baja pero no nula; en aplicaciones sensibles a la distribucion exacta de salida conviene validar contra el BF16.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; deben asumirse los del modelo base.
- El contexto por defecto es de 32.768 tokens; los 262.144 y 500.000 tokens requieren flags explicitos y hardware con memoria suficiente, y el autor no publica metricas de calidad a esas profundidades mas alla del test de recall a 16k.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Build de 11,2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build de 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build de 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build de 4,7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Build de 3,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Repositorio del runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio del compilador de cuantizacion: https://lookatmyquant.com/
