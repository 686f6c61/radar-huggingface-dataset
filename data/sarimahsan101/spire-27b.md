# sarimahsan101/Spire-27B

## Resumen

Spire-27B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-27B, desarrollado por el usuario sarimahsan101, especializado en la generacion, depuracion y traduccion de compute shaders para Vulkan GLSL (`#version 450`) y WebGPU WGSL. El modelo resuelve un problema muy concreto y tradicionalmente mal cubierto por los modelos generalistas: escribir codigo de computo en GPU que compile, se ejecute sin fallos en el dispositivo y produzca resultados numericamente equivalentes a una referencia. Con 27.781 millones de parametros, hereda la arquitectura transformer de la familia Qwen3.5 y la licencia Apache 2.0 del modelo base.

La relevancia de este modelo radica en sus cifras de fiabilidad: sobre un conjunto de 104 tareas retenidas (208 tests entre GLSL y WGSL), alcanza una tasa de compilacion y ejecucion del 96,6% (201/208) sin cierres inesperados, frente al 76,4% de compilacion y 62,5% de ejecucion del modelo base. En Pass@1 global sube del 42,8% al 59,1%, y en GLSL aislado pasa del 15,4% al 51,9%. Son mejoras sustanciales para un dominio donde un solo error de barrera de sincronizacion o de acceso a memoria invalida todo el kernel.

El modelo esta pensado para ingenieros de grafismo, desarrolladores de motores y equipos de computo en GPU que necesitan prototipar kernels de forma rapida. Su principal limitacion es el idioma: la model card solo declara ingles, y no hay informacion sobre el proceso de entrenamiento ni sobre el volumen de datos utilizados en el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), ajuste fino supervisado |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Spire-27B es un ajuste fino del modelo Qwen/Qwen3.5-27B, por lo que conserva la arquitectura transformer del modelo base. El autor no detalla en la model card la composicion del dataset de ajuste, el numero de tokens utilizados, ni si se emplearon tecnicas de RLHF o DPO. La unica informacion disponible sobre el proceso es el resultado: el modelo se ha especializado en tres tareas concretas de ingenieria de computo en GPU (generacion de shaders desde especificaciones en lenguaje natural, reparacion de kernels a partir de diagnosticos del compilador o del runtime, y traduccion entre GLSL y WGSL).

La evaluacion descrita en la model card utiliza decodificacion greedy (`do_sample=False`) con el modo de razonamiento desactivado (`enable_thinking=False`), lo que sugiere que el modelo base dispone de un modo de pensamiento que aqui se desactiva para las pruebas. Cada shader generado se somete a un pipeline de tres etapas: validacion con `glslangValidator -V` y `spirv-val` para GLSL o `naga`/`wgpu` para WGSL; ejecucion real en una pipeline de computo de GPU sin perdida de dispositivo ni accesos fuera de rango; y comparacion numerica contra referencias de NumPy/PyTorch con tolerancias `atol=1e-3` y `rtol=1e-2`. No se documentan innovaciones arquitectonicas propias mas alla del ajuste fino.

## Capacidades

- Generacion de compute shaders de Vulkan GLSL con directiva `#version 450` a partir de especificaciones en lenguaje natural.
- Generacion de compute shaders de WebGPU WGSL.
- Depuracion de kernels existentes a partir de mensajes de error del compilador o diagnosticos del runtime.
- Traduccion bidireccional entre GLSL y WGSL.
- Escritura de kernels de diversas categorias: elementwise, movimiento de datos, cuantizacion, atencion, multiplicacion de matrices, scan y sort, reduccion y convolucion/pooling.
- Capacidad general de generacion de codigo y conversacion heredada del modelo base Qwen3.5.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: el modelo base dispone de modo de razonamiento (etiquetas think), desactivado durante la evaluacion de shaders.

## Casos de uso

- Prototipado rapido de kernels de computo: un ingeniero describe en ingles la operacion (por ejemplo, una reduccion de suma sobre un buffer) y el modelo genera el shader GLSL o WGSL listo para validar, reduciendo el tiempo de arranque de un kernel nuevo.
- Migracion de pipelines de Vulkan a WebGPU: el modelo traduce kernels GLSL existentes a WGSL, lo que facilita portar aplicaciones de escritorio a navegador con WebGPU sin reescribir manualmente cada shader.
- Reparacion automatizada de shaders fallidos: dado el mensaje de error de `glslangValidator`, `spirv-val` o `naga`, el modelo propone una version corregida del kernel, util en pipelines de CI que validan shaders en cada commit.
- Generacion de kernels de cuantizacion y atencion: con Pass@1 del 77,3% en cuantizacion y 58,3% en atencion, es adecuado para equipos que implementan rutinas de inferencia de bajo nivel en GPU y necesitan un punto de partida fiable.
- Docencia y formacion en computo GPU: el modelo puede generar ejemplos de kernels elementwise (94,1% Pass@1) y explicar la estructura de un shader de computo, util para materiales didacticos.
- Generacion de kernels de movimiento de datos y multiplicacion de matrices: con Pass@1 del 77,3% y 57,1% respectivamente, sirve para prototipar rutinas de copia, transposicion y GEMM en entornos WebGPU.
- Automatizacion de pruebas de shaders: integrado en un pipeline que compile, ejecute y compare numericamente cada kernel generado, el modelo puede iterar sobre sus propios errores si se le realimenta con los diagnosticos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto Spire Held-Out 104 (208 tests, GLSL + WGSL), con decodificacion greedy y sin modo de razonamiento:

| Metrica | Valor |
|---|---|
| Pass@1 global (208 tests) | 59,13% |
| Pass@1 GLSL (104 tests) | 51,92% |
| Pass@1 WGSL (104 tests) | 66,35% |
| Tasa de compilacion y ejecucion | 96,63% |

Comparativa con el modelo base y con el modelo hermano de la familia:

| Modelo | Tamano | Compilacion | Ejecucion | Pass@1 global | Pass@1 GLSL | Pass@1 WGSL |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | 9B | 32,7% | 30,3% | 20,7% | 0,0% | 41,3% |
| Qwen/Qwen3.5-27B (base) | 27B | 76,4% | 62,5% | 42,8% | 15,4% | 70,2% |
| Spire-9B-RL | 9B | 91,8% | 91,8% | 59,6% | 65,4% | 53,8% |
| Spire-27B | 27B | 96,6% | 96,6% | 59,1% | 51,9% | 66,4% |

Desglose por categoria (modelo base a Spire-27B):

| Categoria de kernel | Tests | Qwen3.5-27B | Spire-27B | Ganancia |
|---|---:|---:|---:|---:|
| Elementwise | 34 | 70,6% | 94,1% | +23,5 pp |
| Movimiento de datos | 22 | 54,6% | 77,3% | +22,7 pp |
| Cuantizacion | 22 | 59,1% | 77,3% | +18,2 pp |
| Atencion y datos | 24 | 37,5% | 58,3% | +20,8 pp |
| Multiplicacion de matrices | 28 | 42,9% | 57,1% | +14,3 pp |
| Scan y sort | 24 | 29,2% | 41,7% | +12,5 pp |
| Reduccion | 28 | 10,7% | 35,7% | +25,0 pp |
| Convolucion y pooling | 26 | 34,6% | 26,9% | -7,7 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 27,78B parametros, en precision completa (fp32) se necesitarian unos 111 GB, en bf16 unos 56 GB y en cuantizacion de 4 bits unos 14-16 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado por el autor; con cuantizacion de 4 bits seria viable en GPUs con 16-24 GB de VRAM, pero no hay pesos GGUF publicados en el repositorio.
- Opciones de despliegue: el repositorio usa la libreria transformers y pesos safetensors, por lo que es desplegable con transformers, vLLM o TGI. No se documentan integraciones con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 global (Spire 104) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Spire-27B | 27,78B | no disponible | 59,1% | Apache 2.0 | Hugging Face |
| Spire-9B-RL | 9B | no disponible | 59,6% | no disponible | Hugging Face |
| Qwen/Qwen3.5-27B | 27B | no disponible | 42,8% | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | no disponible | 20,7% | no disponible | Hugging Face |

La comparativa se limita a la propia familia Spire y al modelo base, ya que la informacion proporcionada no incluye otros modelos especializados en generacion de shaders. Cabe destacar que Spire-9B-RL obtiene un Pass@1 global ligeramente superior (59,6% frente a 59,1%) y un rendimiento notablemente mejor en GLSL (65,4% frente a 51,9%), mientras que Spire-27B domina en WGSL (66,4% frente a 53,8%) y en fiabilidad de compilacion y ejecucion (96,6% frente a 91,8%).

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; las especificaciones de shaders en castellano no estan cubiertas oficialmente.
- El rendimiento en kernels de convolucion y pooling empeora respecto al modelo base (-7,7 pp), por lo que no es recomendable para esa categoria sin validacion adicional.
- La tasa de Pass@1 global (59,1%) implica que aproximadamente cuatro de cada diez kernels generados no pasan la verificacion numerica, aunque casi todos compilen y se ejecuten.
- No se documenta el dataset de ajuste ni el proceso de entrenamiento, lo que dificulta evaluar sesgos y riesgos de sobreajuste al conjunto de evaluacion del autor.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion en otros dominios ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-27B, cuya licencia no se detalla en la informacion proporcionada.
- El repositorio tiene un tamano de 55,6 GB y solo 19 descargas, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sarimahsan101/Spire-27B
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Modelo hermano Spire-9B-RL: https://huggingface.co/sarimahsan101/Spire-9B-RL
