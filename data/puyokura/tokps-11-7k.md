# puyokura/ToKpS-11.7K

## Resumen

ToKpS-11.7K es un modelo GGUF minimo publicado por el usuario puyokura en Hugging Face, disenado exclusivamente como banco de pruebas de rendimiento (benchmark) para medir la velocidad de decodificacion en tokens por segundo (`tok/s`) de un build de `llama.cpp`, `ik_llama.cpp`, CPU o GPU. No es un modelo de lenguaje: no realiza modelado linguistico ni genera texto coherente. Su unica funcion es emitir repetidamente un token fijo (la cadena `2027`) tan rapido como el runtime lo permita, con pesos fijados manualmente para construir un grafo de decodificacion ligero.

La edicion principal, ToKpS-2027, es un grafo Mamba2 de una capa con 11.689 parametros (11,7K), dimension `d=32`, estado interno `ssm_inner=32`, pesos atados y vocabulario `spm260`. Su interes tecnico radica en que Mamba2 no usa atencion, ni KV cache, ni FFN, ni RoPE: el estado es O(1), de modo que el rendimiento de decodificacion se mantiene plano mas alla de 32.768 tokens sin penalizacion por desplazamiento de contexto. El repositorio incluye tambien una variante Turbo de 37 parametros (Mamba2, `d=2`, vocabulario `ugm4`) y una edicion heredada ToKpS-23.9K basada en LLaMA de una capa (23.904 parametros, contexto 1.024, token de salida `toks`).

Su relevancia actual es practica para ingenieros de rendimiento: permite aislar el coste del runtime de inferencia (bucle de sampler, matmul de salida, gestion de contexto) de cualquier carga real de modelado, y comparar builds y backends con numeros reproducibles. La licencia MIT y la disponibilidad en 33 tipos de cuantizacion facilitan su uso como test sintetico en pipelines de integracion continua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 de 1 capa (edicion 2027); LLaMA de 1 capa (edicion 23.9K) |
| Parametros totales | 11.689 en ToKpS-2027; 23.904 en ToKpS-23.9K; 37 en ToKpS-2027-Turbo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 en ediciones Mamba2 2027; 1.024 en ToKpS-23.9K |
| Tipos de cuantizacion | 33 tipos (F16 mas 32 tipos cuantizados; `Q1_0` omitido por `ncols=32 < 128`) en las ediciones 11.7K y 23.9K; Turbo sin cuantizar |
| Idiomas soportados | en, ja (declarados, aunque el modelo no produce lenguaje real; acepta prompts UTF-8 arbitrarios) |
| Licencia | MIT |
| Formato de pesos | GGUF |

Notas adicionales por edicion:

| Edicion | Archivos | Arquitectura | Parametros | Token de salida | Contexto |
|---|---|---|---|---|---|
| ToKpS-2027-Turbo | `ToKpS-2027-Turbo.gguf` | Mamba2 1L, `d=2`, `ssm_inner=1`, atado, `ugm4` | 37 | `2027` | 65.536 |
| ToKpS-2027 | `ToKpS-2027-11.7K-<quant>.gguf` (33 archivos) | Mamba2 1L, `d=32`, `ssm_inner=32`, atado, `spm260` | 11.689 | `2027` | 65.536 |
| ToKpS-23.9K | `ToKpS-23.9K-<quant>.gguf` (33 archivos) | LLaMA 1L, `d=32`, `n_ff=32`, no atado, `spm260` | 23.904 | `toks` | 1.024 |

## Arquitectura y entrenamiento

No hay entrenamiento. Los pesos estan fijados a mano para forzar una salida determinista. En las ediciones Mamba2, la matriz `token_embd.weight` asigna `1.0` a todas las filas no objetivo y `word_scale` (`4096.0` en Turbo, `64.0` en Compat) a la fila del token `2027`; las matrices SSM (`ssm_in`, `ssm_out`, `ssm_conv1d`, `ssm_d`) son ceros, `ssm_a` vale `-1.0`, las normas valen `1.0` y `output_norm.weight` vale `1.0` con epsilon `1e-5`. El peso de salida se omite porque esta atado a `token_embd.weight`. Como la capa suma cero, el residuo permanece constante en todas las coordenadas y RMSNorm proyecta tanto `[1, ..., 1]` como `[word_scale, ..., word_scale]` a `[1, ..., 1]`; al multiplicar por la matriz atada se obtiene una brecha de logits de 8.190 en Turbo y 2.016 en Compat, de modo que incluso con temperatura alta y penalizaciones de frecuencia, presencia y repeticion el unico token emitido es `2027`.

La edicion heredada ToKpS-23.9K emplea un grafo LLaMA de una capa (`d=32`, `n_ff=32`, pesos no atados) orientado a builds antiguos y a `ik_llama.cpp`. Los vocabularios son `spm260` (256 tokens de byte SPM `<0x00>`...`<0xFF>`, `<s>`, `</s>`, `<unk>` y la palabra de salida) para ToKpS-2027 y ToKpS-23.9K, que acepta cualquier prompt UTF-8, y `ugm4` (T5 Unigram con 4 tokens: `<s>`, `</s>`, `<unk>` y `2027`) para Turbo, que reduce el matmul de salida y el bucle del sampler un factor de 65. No hay RLHF, DPO, decodificacion especulativa propia ni attention lineal; la decodificacion especulativa se logra externamente con el modo `ngram-mod` de `llama.cpp`.

## Capacidades

- Generacion de texto: no aplica; el modelo emite repetidamente un unico token fijo (`2027` o `toks`) y no produce lenguaje.
- Razonamiento, codigo, matematicas y vision: no disponibles.
- Tool calling y function calling: no soportados.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no hay modelado real; acepta prompts arbitrarios en UTF-8 (incluidos japones y simbolos) y siempre responde con el token fijo.
- Capacidad especial: banco de pruebas de rendimiento (throughput) para runtimes de inferencia. La edicion Mamba2 mantiene estado O(1) con contexto de 65.536 tokens y sin penalizacion por desplazamiento de contexto.
- Compatibilidad: pensado para `llama.cpp`, `llama-server`, `llama-completion`, `llama-cli`, `llama-bench` y `ik_llama.cpp`; funciona con decodificacion especulativa `ngram-mod` en Turbo.
- Plantillas de chat: omitidas deliberadamente; debe usarse `/v1/completions` o `llama-completion -p`.

## Casos de uso

- Aislar el techo de rendimiento de un runtime de inferencia: ejecutar `llama-bench` con ToKpS-2027 en CPU o GPU para medir tokens por segundo sin el coste de un modelo real y detectar regresiones en builds de `llama.cpp`.
- Comparar backends y flags de optimizacion: enfrentar `llama.cpp` mainline frente a `ik_llama.cpp`, o CPU frente a CUDA, con la misma carga determinista y numeros reproducibles.
- Validar la decodificacion especulativa `ngram-mod`: usar ToKpS-2027-Turbo con `--spec-type ngram-mod` para verificar el multiplicador de velocidad del modo especulativo (hasta mas de 1M tok/s en el servidor).
- Pruebas de integracion continua en pipelines de despliegue: incluir el GGUF en un job que arranca `llama-server` y comprueba que la latencia y el throughput no caen por debajo de umbrales tras cambios de dependencias.
- Verificar correccion de cuantizaciones: comprobar que los 33 tipos cuantizados (F16 hasta IQ1_S) siguen emitiendo unicamente `2027` en condiciones hostiles de sampler (temperatura 2.0, penalizaciones de repeticion, frecuencia y presencia 2.0).
- Benchmark de infraestructura de servidores de inferencia: medir el round-trip HTTP completo de `llama-server` con `n_predict` de 4.000 a 32.000 tokens para caracterizar la latencia de red y del planificador.
- Pruebas de estres de contexto largo: aprovechar los 65.536 tokens de ventana Mamba2 con estado O(1) para evaluar como escala el rendimiento de decodificacion mas alla de 32.768 tokens en distintos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelado de lenguaje (MMLU, HumanEval, GSM8K, etc.); el autor senala que la perplejidad carece de sentido en estos modelos. Si hay mediciones de throughput publicadas por el autor, recogidas a continuacion.

`llama-bench` en CachyOS Linux, Ryzen 7 5700X, `llama.cpp` b13368 backend CPU, `-t 1 -fa off`, media de 3 ejecuciones sin especulacion:

| Modelo | tg1024 | tg8192 | tg32768 |
|---|---:|---:|---:|
| ToKpS-23.9K-F16 (LLaMA) | 64.565 t/s | 21.084 t/s | — |
| ToKpS-2027-11.7K-F16 (Mamba2) | 163.598 t/s | 170.550 t/s | 167.873 t/s |
| ToKpS-2027-11.7K-Q8_0 (Mamba2) | 156.812 t/s | 166.685 t/s | 172.760 t/s |
| ToKpS-2027-Turbo (Mamba2) | 228.452 t/s | 243.726 t/s | 247.422 t/s |

`llama-server`, throughput de reloj de pared, mediana de 5 ejecuciones, round-trip HTTP completo y pureza de salida verificada en cada ejecucion:

| Modelo | Configuracion | n_predict | Wall tok/s | Engine tok/s |
|---|---|---:|---:|---:|
| ToKpS-23.9K-F16 | base | 900 | 31.756 | 32.874 |
| ToKpS-23.9K-F16 | ngram-mod n_max=768 | 900 | 68.691 | 75.205 |
| ToKpS-2027-11.7K-F16 | base | 4.000 | 52.710 | 53.457 |
| ToKpS-2027-11.7K-F16 | ngram-mod (n_match=1, n_max=1024) | 16.000 | 347.170 | 365.316 |
| ToKpS-2027-Turbo | base | 4.000 | 68.472 | 69.631 |
| ToKpS-2027-Turbo | ngram-mod (n_match=1, n_max=1024) | 4.000 | 920.459 | 1.287.094 |
| ToKpS-2027-Turbo | ngram-mod (n_match=1, n_max=1024) | 16.000 | 1.056.374 | 1.258.872 |
| ToKpS-2027-Turbo | ngram-mod (n_match=1, n_max=1024) | 32.000 | 1.086.009 | 1.233.958 |

ToKpS-23.9K en Windows 11, Ryzen 7 5700X, RTX 5060 Ti 8 GB, `-t 1`, 20.000 tokens, mediana de 5 ejecuciones:

| Motor | Build | Mediana tok/s |
|---|---|---:|
| llama.cpp mainline, CPU | b12413 | 8.220 |
| llama.cpp mainline, CUDA | b12413 | 3.470 |
| ik_llama.cpp, CPU | 5237 | 12.686 |
| ik_llama.cpp, CUDA | 5237 | 2.850 |

## Requisitos de hardware

- VRAM: no disponible el dato exacto verificado; por el recuento de parametros (37, 11.689 y 23.904) los pesos son de kilobytes, y todos los archivos del repositorio caben de forma holgada en cualquier GPU consumer, en memoria de CPU o incluso en cache L2 de un procesador moderno.
- GPU recomendadas: cualquier GPU compatible con CUDA o ROCm que sirva para pruebas de bajo nivel; el autor emplea una RTX 5060 Ti de 8 GB en sus pruebas con ToKpS-23.9K. En los resultados medidos en esa GPU, CUDA rindio menos que CPU (3.470 frente a 8.220 tok/s con mainline `llama.cpp`), debido al bajo tamano del grafo y al coste de lanzamiento de kernels.
- Cabe en GPU consumer: si, en todas, ademas de ejecutarse en CPU sin problema.
- Opciones de despliegue: `llama.cpp` (CLI `llama-completion`, `llama-cli`, `llama-server`, `llama-bench`) e `ik_llama.cpp`. El estado O(1) y la ausencia de kernel de atencion reducen las dependencias de backend.
- Latencia y throughput: segun el entorno del autor, `llama-bench` alcanza entre 156.812 y 247.422 tok/s en CPU con `-t 1`; `llama-server` en Turbo con `ngram-mod` llega a 1.086.009 tok/s de reloj de pared (1.233.958 tok/s de motor) con `n_predict=32.000`. La latencia por token es, por tanto, sub-microsegundo en esos escenarios. Con GPU CUDA los tiempos observados fueron peores en ToKpS-23.9K, con caidas de mas del 60% frente a CPU.

## Comparativa con modelos similares

No hay modelos publicados equivalentes directos: estos GGUF no son modelos de lenguaje sino grafos sinteticos de un solo token. A modo de referencia interna del propio repositorio:

| Modelo | Arquitectura | Parametros | Contexto | Token de salida | Throughput CPU (llama-bench tg1024) | Licencia |
|---|---|---:|---:|---|---:|---|
| ToKpS-2027-Turbo | Mamba2 1L | 37 | 65.536 | `2027` | 228.452 t/s | MIT |
| ToKpS-2027-11.7K-F16 | Mamba2 1L | 11.689 | 65.536 | `2027` | 163.598 t/s | MIT |
| ToKpS-23.9K-F16 | LLaMA 1L | 23.904 | 1.024 | `toks` | 64.565 t/s | MIT |

Frente a modelos de lenguaje pequenos reales (por ejemplo, variantes de menos de 50M parametros), este modelo no ofrece calidad ni cobertura funcional, pero si un techo de throughput puro que sirve como referencia de rendimiento de runtime.

## Limitaciones y advertencias

- No son modelos de lenguaje: la perplejidad no tiene significado, no razonan ni siguen instrucciones y no producen texto util.
- No tienen plantillas de chat: hay que usar `/v1/completions` o `llama-completion -p`. Otras rutas de API que asumen plantilla fallaran o se comportaran de forma no esperada.
- No usan atencion ni KV cache: el modelo no "comprende" el prompt; el contexto de 65.536 tokens es solo una ventana de estado O(1) para pruebas de rendimiento.
- El author avisa de que con `ngram-mod` no se combine con `ngram-cache` en prompts cortos, y que `ngram-mod` debe usarse solo con ToKpS-2027-Turbo (`ugm4`).
- La edicion ToKpS-23.9K esta pensada para builds antiguos y para `ik_llama.cpp`; en CUDA rinde notablemente peor que en CPU.
- Los datos de rendimiento y la verificacion se realizaron en entornos concretos del autor (CachyOS Linux en Ryzen 7 5700X; Windows 11 con RTX 5060 Ti); no son transferibles directamente a otros equipos.
- La cuantizacion `Q1_0` no esta disponible por la restriccion `ncols=32 < 128`.
- La licencia MIT permite uso comercial sin restricciones, pero cualquier uso como modelo generativo no tiene sentido y las conclusiones sobre calidad de modelo no son aplicables.
- Los prompts y salidas son deterministas en condiciones normales, pero variaciones de runtime o versiones de `llama.cpp` pueden alterar el comportamiento del sampler; el autor verifico pureza de salida en los builds indicados, no en todos.

## Enlaces

- [Hugging Face: puyokura/ToKpS-11.7K](https://huggingface.co/puyokura/ToKpS-11.7K)
