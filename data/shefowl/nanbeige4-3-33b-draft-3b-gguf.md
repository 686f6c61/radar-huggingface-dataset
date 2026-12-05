# shefowl/Nanbeige4.3-33B-Draft-3B-GGUF

## Resumen

Nanbeige4.3-33B-Draft-3B-GGUF es un modelo borrador (draft model) para decodificacion especulativa en llama.cpp, publicado por el usuario shefowl. No es un modelo de proposito general: su unica funcion es acelerar la inferencia del modelo objetivo Nanbeige4.3-33B prediciendo tokens que el modelo grande verifica por lotes. El autor declara ganancias medias de +26% en una RX 7900 XTX (Vulkan) y +50% en una L40S (CUDA), con un maximo de +85% en problemas de matematicas de orca-math.

Tecnicamente se trata de Nanbeige4.2-3B reconfigurado como un Llama plano de 22 capas: una sola pasada por las capas en lugar de las dos del modelo original, que resultaba demasiado lento para servir como borrador. El vocabulario se ha rellenado hasta los 166.912 tokens del modelo de 33B para que llama.cpp acepte el par sin parches. El modelo tiene 4.174.519.296 parametros reales segun safetensors y se distribuye unicamente en GGUF Q4_K_M (2,58 GB).

Es relevante porque la decodificacion especulativa es una de las pocas tecnicas que acelera la generacion sin tocar la calidad del modelo objetivo, y este borrador esta afinado especificamente para un modelo abierto de 33B con modo thinking. La licencia Apache 2.0 y el soporte nativo en llama.cpp facilitan su adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama, 22 capas, una sola pasada (modelo borrador para decodificacion especulativa) |
| Parametros totales | 4.174.519.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; en las pruebas se uso con contexto de 4.096 y 8.192 tokens, y con 32.768 tokens en la prueba de VRAM de la L40S |
| Tipos de cuantizacion | GGUF Q4_K_M (unico publicado); Q8_0 evaluado internamente pero descartado por rendimiento |
| Idiomas soportados | en (ingles); se probaron prompts en ruso con ganancias menores |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos bf16 fusionados en el repo base shefowl/Nanbeige4.3-33B-Draft-3B |

Otros datos: hidden size 3072, embeddings no atados, mismo tokenizer que el modelo de 33B con vocabulario de 166.912 tokens. Tamano del repo GGUF: 2,6 GB.

## Arquitectura y entrenamiento

El modelo parte de los pesos de Nanbeige4.2-3B, que originalmente recorre sus 22 capas dos veces por token. El autor lo reconfigura como un Llama plano de una sola pasada: cuesta la mitad por paso, pero sin entrenamiento es inutil como borrador (coincide con el token superior del 33B solo el 40% de las veces). Para recuperar la capacidad predictiva se destilo el modelo de 33B sobre esta estructura.

El entrenamiento uso LoRA de rango 256 sobre todas las proyecciones de atencion y MLP, con las capas de normalizacion entrenadas por completo: 384M parametros entrenables. La perdida es entropia cruzada contra las 20 probabilidades mas altas del siguiente token del modelo de 33B. Los datos fueron 2M tokens de respuestas del 33B con thinking activado (temperatura 0,6, logprobs top-20 guardados): 1,56M tokens sobre prompts de open-perfectblend (chat, matematicas, codigo y seguimiento de instrucciones) y 0,58M tokens sobre prompts de codigo de evol-codealpaca. El coste declarado fue de 32 minutos en una RX 7900 XTX. El adaptador esta fusionado en el archivo publicado.

El autor reporta una concordancia con el token superior del 33B de 0,725 (0,740 en codigo) sobre 320k tokens de validacion. Anadir 13 veces mas datos del mismo tipo solo mejoro 1,2 puntos, y mas codigo tampoco ayudo segun la model card.

## Capacidades

- Prediccion de tokens para decodificacion especulativa sobre Nanbeige4.3-33B en llama.cpp: genera candidatos que el modelo de 33B verifica por lotes.
- Mayor aceptacion en tareas de matematicas y razonamiento (71-77% de tokens aceptados en orca-math) que en chat generico (41-43% en LMSYS arena).
- Funciona con el modo thinking del modelo objetivo activado; el autor senala que los primeros cientos de tokens de razonamiento son la parte mas dificil para el borrador.
- Compatible con llama-server y las flags `--spec-type draft-simple` y `--spec-draft-n-max` de llama.cpp recientes.
- No es un modelo conversacional autonomo: no debe usarse para generar respuestas finales.
- Capacidad multilingue limitada: solo declara ingles, con resultados pobres en ruso (+12% de velocidad, 40% de aceptacion).

## Casos de uso

- Aceleracion de inferencia en produccion con llama.cpp: cargar el par 33B + borrador con `-md` y `--spec-type draft-simple` reduce el tiempo por token entre un 13% y un 85% segun la tarea, sin cambiar el modelo que decide la salida.
- Servicio de matematicas y razonamiento paso a paso: es el escenario con mayor ganancia (+59% en RX 7900 XTX, +85% en L40S), adecuado para pipelines de resolucion de problemas con thinking activado.
- Generacion de codigo y razonamiento sobre codigo: UltraInteract y evol-codealpaca muestran ganancias de +52% y +20% respectivamente en la GPU AMD, utiles en asistentes de programacion autoalojados.
- Despliegue en estaciones de trabajo con GPU de consumo: en una RX 7900 XTX de 24 GB, el par con contexto de 4.096 tokens deja 1-3,5 GB de VRAM libre, lo que permite servir el 33B cuantizado en hardware de gama alta de escritorio.
- Servidores con GPU profesional: en una L40S de 48 GB el par usa 20,5 GB con contexto de 4.096, y con el borrador Q8_0 y 32.768 tokens de contexto llega a 24,5 GB, dejando margen en tarjetas de 32 GB.
- Seguimiento de instrucciones y agentes: AutoIF muestra +28% en AMD y +32% en CUDA, por lo que encaja en pipelines de agentes que encadenan muchas llamadas cortas al modelo de 33B.
- Reduccion de coste por token en entornos con limite de throughput: al aumentar los tokens por segundo sin reentrenar el modelo grande, baja el coste por peticion en servicios con GPU fija.

## Benchmarks y rendimiento

Datos de velocidad declarados por el autor. La tabla recoge los tokens por segundo sin y con borrador, la aceleracion y el porcentaje de tokens del borrador aceptados. No se publican resultados de calidad (MMLU, HumanEval, GSM8K) porque el modelo no se evalua como generador autonomo.

RX 7900 XTX 24 GB, Vulkan, objetivo Nanbeige4.3-33B IQ4_XS, KV cache q4_0, draft n-max 3, greedy, thinking on, hasta 1.024 tokens generados:

| Prompts | Sin borrador (t/s) | Con borrador (t/s) | Aceleracion | Tokens aceptados |
|---|---:|---:|---:|---:|
| orca-math word problems | 40,6 | 64,7 | +59% | 71% |
| UltraInteract (codigo y matematicas) | 40,3 | 61,2 | +52% | 66% |
| MetaMathQA | 40,0 | 57,8 | +45% | 60% |
| AutoIF instruction following | 40,3 | 51,7 | +28% | 50% |
| UltraChat | 40,4 | 49,9 | +24% | 48% |
| UltraFeedback | 40,6 | 49,5 | +22% | 47% |
| evol-codealpaca (codigo) | 40,2 | 48,1 | +20% | 46% |
| LMSYS arena chats | 40,6 | 45,9 | +13% | 41% |
| Ruso | 40,4 | 45,4 | +12% | 40% |
| **Total** | **40,4** | **51,1** | **+26%** | **50%** |

L40S 48 GB, CUDA, mismos 24 prompts del corpus sin los rusos, hasta 512 tokens generados:

| Prompts | Sin borrador (t/s) | Con borrador (t/s) | Aceleracion | Tokens aceptados |
|---|---:|---:|---:|---:|
| orca-math word problems | 36,9 | 68,1 | +85% | 77% |
| UltraInteract (codigo y matematicas) | 36,8 | 64,4 | +75% | 71% |
| MetaMathQA | 37,0 | 63,9 | +73% | 70% |
| UltraChat | 36,7 | 54,7 | +49% | 56% |
| UltraFeedback | 36,9 | 53,1 | +44% | 53% |
| evol-codealpaca (codigo) | 36,6 | 49,9 | +36% | 49% |
| AutoIF instruction following | 36,9 | 48,7 | +32% | 46% |
| LMSYS arena chats | 36,9 | 47,2 | +28% | 43% |
| **Total** | **36,8** | **55,1** | **+50%** | **56%** |

Notas del autor: ruido entre ejecuciones de aproximadamente ±2 t/s con tres prompts por fila; solo se midio decodificacion greedy, no sampling; el borrador Q8_0 da 46,9 t/s frente a 51,1 en la RX 7900 XTX y 47,2 frente a 55,1 en la L40S, por lo que se descarto. Configuraciones probadas sin mejora en la RX 7900 XTX: `--spec-draft-p-min` 0,5 (50,7 t/s), n-max 5 con p-min 0,5 (48,7 t/s), n-max 6 con p-min 0,7 (48,2 t/s).

## Requisitos de hardware

- VRAM del borrador: 2,58 GB en Q4_K_M; debe sumarse a la VRAM del modelo objetivo de 33B.
- RX 7900 XTX 24 GB: el par 33B IQ4_XS + borrador con contexto de 4.096 deja 1-3,5 GB libres; con 8.192 tokens el margen es ajustado.
- L40S 48 GB: el par con borrador Q4_K_M y contexto de 4.096 usa 20,5 GB. Con borrador Q8_0 y contexto de 32.768 usa 24,5 GB, por lo que cabe en tarjetas de 32 GB.
- GPU recomendadas: L40S (mejor ganancia relativa, +50% medio), RX 7900 XTX (Vulkan, +26% medio). No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo de gama alta solo si el modelo de 33B se cuantiza agresivamente (IQ4_XS) y se limita el contexto; no hay mediciones en tarjetas de 16 GB o menos.
- Despliegue: llama.cpp con llama-server. Flags necesarias: `-md` para el borrador, `--spec-type draft-simple`, `--spec-draft-n-max 3`, `-ngl 99 -ngld 99 -fit off -c 4096 -fa on`, KV cache `q4_0` y `--jinja`. `-fit off` es obligatorio al cargar un borrador. En builds antiguas las flags se llaman `--draft-max` y similares.
- Throughput: 51,1 t/s medios en RX 7900 XTX y 55,1 t/s en L40S con el par completo, frente a 40,4 y 36,8 t/s sin borrador.

## Comparativa con modelos similares

No se dispone de datos de otros borradores especulativos para Nanbeige4.3-33B en la informacion proporcionada. La comparativa se limita a las alternativas internas evaluadas por el autor:

| Alternativa | Tipo | Tamano | Aceleracion media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Q4_K_M) | Borrador destilado | 2,58 GB | +26% (RX 7900 XTX), +50% (L40S) | apache-2.0 | GGUF en Hugging Face |
| Mismo modelo en Q8_0 | Borrador destilado | mayor | 46,9 t/s frente a 51,1 en AMD; 47,2 frente a 55,1 en L40S | apache-2.0 | No publicado, solo medicion interna |
| Sin borrador (33B IQ4_XS) | Decodificacion estandar | modelo completo | referencia: 40,4 t/s (AMD), 36,8 t/s (L40S) | segun el modelo 33B | GGUF de terceros (bartowski) |

Para otros modelos comparables de la misma categoria (borradores para decodificacion especulativa): no disponible.

## Limitaciones y advertencias

- No es un modelo de proposito general: no debe usarse para generar respuestas finales, solo como borrador verificado por el modelo de 33B.
- Solo funciona emparejado con Nanbeige4.3-33B y con llama.cpp; requiere builds recientes por el cambio de nombre de las flags de especulacion.
- La salida greedy con borrador puede diferir ligeramente de la ejecucion sin borrador por el redondeo en coma flotante de la verificacion por lotes; el autor lo describe como inherente a cualquier borrador.
- Ganancias muy dependientes de la tarea: de +12% en ruso y +13% en chats de LMSYS arena hasta +85% en matematicas. En conversacion generica el beneficio es marginal.
- Solo se midio decodificacion greedy, no sampling; el rendimiento con temperatura puede diferir.
- Idioma declarado: solo ingles. El rendimiento en otros idiomas es bajo (40% de aceptacion en ruso).
- Los primeros cientos de tokens de thinking son los peores para el borrador, lo que reduce la aceleracion en respuestas con razonamiento largo.
- El contexto maximo no esta documentado; las pruebas se hicieron entre 4.096 y 32.768 tokens segun la GPU.
- Modelo no oficial: el autor declara no estar afiliado a Nanbeige.
- Riesgo de alucinacion: no aplica al borrador en si, pero el modelo de 33B subyacente conserva los sesgos y errores propios de un modelo de lenguaje, que la decodificacion especulativa no corrige.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.2-3B y del modelo objetivo Nanbeige4.3-33B antes de desplegar en produccion.
- Sin datos publicados de latencia en A100, H100 o RTX 4090; la extrapolacion desde L40S no es directa.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/shefowl/Nanbeige4.3-33B-Draft-3B-GGUF
- Pesos bf16 fusionados: https://huggingface.co/shefowl/Nanbeige4.3-33B-Draft-3B
- Modelo objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Modelo de origen del borrador: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- GGUF del objetivo usado en las pruebas: https://huggingface.co/bartowski/Nanbeige_Nanbeige4.3-33B-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/mlabonne/open-perfectblend
- llama.cpp: https://github.com/ggml-org/llama.cpp
