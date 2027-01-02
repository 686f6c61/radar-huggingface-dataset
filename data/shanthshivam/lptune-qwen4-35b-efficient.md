# shanthshivam/LPTune-Qwen4-35b-Efficient

## Resumen

LPTune-Qwen4-35b-Efficient es un adaptador de inferencia desarrollado por shanthshivam (vinculado al proyecto LatentPort/LPTune) sobre el modelo base Qwen/Qwen4-35B-A3B. No modifica los pesos del modelo: aplica un ajuste aprendido sobre la memoria recurrente del modelo (30 capas Gated DeltaNet) justo después de que este muestree el primer token, de modo que el resto de la generación se realiza con los pesos originales. El objetivo es reducir el numero de tokens de salida en tareas de agentes de codigo, con el consiguiente ahorro de coste y latencia en escenarios de pago por token.

El adaptador se distribuye con la libreria `latentport` (formato safetensors, repositorio de 0,1 GB) y funciona con llama.cpp, vLLM y Basalt, asi como con el servidor propio `lptune serve`. Su relevancia actual reside en que propone una via alternativa a la destilacion o al fine-tuning completo para optimizar el coste de inferencia en modelos MoE recurrentes de gran tamano, manteniendo intactos los pesos del modelo base y permitiendo ajustar la intensidad del efecto (0 a 1,0) sin reentrenar.

La arquitectura subyacente es la de Qwen4-35B-A3B, un modelo hibrido con atencion y capas Gated DeltaNet; el adaptador solo interviene en el estado recurrente. La model card reporta evaluaciones en SWE-bench Pro V2 HARD-51 y en 28 issues de GitHub, con datos de tokens y tasa de exito frente al modelo nativo y frente a un adaptador comparable (Swift).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre modelo hibrido Qwen4-35B-A3B (transformer + 30 capas Gated DeltaNet recurrentes) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; tamano del repo 0,1 GB) |
| Parametros activos | no disponible (el modelo base tiene nomenclatura A3B, sin cifra confirmada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el adaptador; las pruebas del autor usan el base en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `latentport`); el modelo base puede cargarse en GGUF (llama.cpp) o en vLLM |

## Arquitectura y entrenamiento

LPTune opera como un adaptador de inferencia, no como un modelo autentico con pesos nuevos de generacion. El proceso descrito por el autor es el siguiente: Qwen4 procesa el prompt y muestrea el primer token de salida de forma habitual; inmediatamente antes de procesar ese token, LPTune aplica una funcion de edicion aprendida sobre la memoria recurrente de las 30 capas Gated DeltaNet. Esa edicion no toca las claves y valores de atencion ni el historial de convolucion. A partir de ahi, Qwen4 genera el resto de la respuesta con sus pesos originales y sin llamadas adicionales al adaptador.

El adaptador se entrena (o se define) mediante el metodo LPTune y es independiente del formato de pesos del base: funciona igual sobre GGUF o sobre pesos servidos por vLLM. La intensidad de la edicion es configurable mediante `--lptune-strength` (valor por defecto 1.0; 0 deja el estado sin cambios). No se dispone de datos sobre la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo y resolucion de tareas de ingenieria (issues de GitHub) mediante agentes de codigo.
- Soporte de tool calling y function calling, requerido por los flujos de agentes evaluados.
- Razonamiento multi-paso con niveles de esfuerzo configurables (Off, Low, High y XHigh segun la model card).
- Integracion con agentes de codigo: el autor menciona OpenCode (`lptune serve qwen4 --opencode`) y un harness comun en las evaluaciones.
- Reduccion de tokens de salida en razonamiento y tool calls: el ajuste sobre la memoria recurrente busca respuestas mas cortas sin cambiar los pesos.
- Compatibilidad con backends de inferencia: llama.cpp, vLLM y Basalt.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Agentes de resolucion de issues en repositorios: usar el adaptador sobre Qwen4-35B-A3B para reducir tokens de salida en ciclos de razonamiento y tool calls, con una tasa de exito reportada del 70,6% en SWE-bench Pro V2 HARD-51 (36/51) frente al 80,4% del nativo, pero con un 20,4% menos de tokens totales.
- Pipelines de CI/CD con coste por token: en tareas de correccion de codigo donde el coste depende de los tokens generados, el adaptador reduce la factura sin cambiar el modelo base ni los pesos.
- Despliegue local en una unica GPU: segun el autor, las pruebas se ejecutaron con llama.cpp, cuantizacion Q4_K_M y una NVIDIA L40S, lo que permite ejecutar el flujo en hardware de gama profesional de un solo nodo.
- Integracion en clientes OpenAI-compatibles: `lptune serve qwen4` expone `http://127.0.0.1:8000/v1` con el identificador `qwen4`, lo que permite conectar herramientas existentes sin reescribir el cliente.
- Evaluacion comparativa de eficiencia: emplear el adaptador con distintas intensidades (0,0, 0,5, 1,0) para medir el compromiso entre tasa de exito y tokens consumidos en el propio entorno.
- Asistentes de codigo en IDE con OpenCode: el modo `--opencode` esta documentado por el autor para integrar el modelo en un agente de codificacion interactivo.

## Benchmarks y rendimiento

SWE-bench Pro V2 HARD-51 con Qwen4-35B-A3B (High reasoning effort, llama.cpp, Q4_K_M, una NVIDIA L40S, mismo agente y mismas pruebas):

| Modelo | Resueltos | Tasa de exito | Tokens de salida totales | Tokens por tarea resuelta |
|---|---:|---:|---:|---:|
| Native Qwen4 | 41/51 | 80,4% | 1.663.827 | 40.581 |
| Qwen4 + LPTune | 36/51 | 70,6% | 1.324.615 | 36.795 |
| Swift | 33/51 | 64,7% | 1.270.308 | 38.494 |

Segun el autor, LPTune resolvio 3 issues mas que Swift con un 4,4% menos de tokens por tarea resuelta, y frente a Native uso un 20,4% menos de tokens totales y un 9,3% menos por tarea resuelta.

Evaluaciones en 28 issues de GitHub (100 evaluaciones emparejadas), panel Off:

| Thinking | Modelo | Resueltos | Exito | Tokens totales | Tokens/exito | Tool calls | Tiempo total |
|---|---|---:|---:|---:|---:|---:|---:|
| Off | Native | 8/16 | 50,0% | 57.857 | 7.232 | 132 | 37m 40s |
| Off | LPTune | 9/16 | 56,3% | 38.139 | no disponible | no disponible | no disponible |

El resto del panel (Thinking Off, Low, High) no esta completo en la informacion proporcionada. El autor indica que, en el conjunto completo de 28 issues, LPTune paso 64 casos frente a 63 de Native, con un 37,0% menos de tokens de salida y un 42,1% menos de tiempo.

Latencia de la funcion de edicion: mediana de 0,255 ms en 423 llamadas registradas en los dos paneles de codigo mayores, en una NVIDIA L40S, midiendo solo la edicion y excluyendo el procesamiento del prompt y la generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Las pruebas usaron Qwen4-35B-A3B en Q4_K_M sobre una NVIDIA L40S (48 GB), pero el autor no publica cifras de VRAM.
- GPU recomendadas por el autor: NVIDIA L40S para llama.cpp; GPU NVIDIA SM120 para Basalt en servidor propio. No se especifican otras.
- Compatibilidad con GPU de consumo: no disponible. El autor indica que se necesita una GPU NVIDIA con espacio para el modelo, el contexto y el workspace.
- Backends de despliegue: llama.cpp (GGUF), vLLM, Basalt y el servidor `lptune serve` integrado.
- Requisitos de software: Python 3.11 o superior y una GPU NVIDIA.
- Latencia y throughput: solo se publica la latencia de la edicion (0,255 ms de mediana) y tiempos totales de ejecucion de los benchmarks (por ejemplo, 37m 40s frente a tiempos no disponibles para LPTune en el panel Off). No hay datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en SWE-bench Pro V2 HARD-51 | Licencia |
|---|---|---:|---|---|---|
| Native Qwen4-35B-A3B | Modelo base | no disponible | no disponible | 41/51 (80,4%) | no disponible en la informacion |
| Qwen4-35B-A3B + LPTune | Adaptador de inferencia | no disponible | no disponible | 36/51 (70,6%) | apache-2.0 |
| Swift (ukisai/Swift-Qwen4-35B-A3B) | Adaptador sobre el mismo base | no disponible | no disponible | 33/51 (64,7%) | no disponible en la informacion |

No se dispone de datos de contexto ni de parametros para los tres modelos en la informacion proporcionada; la comparativa se limita a la tarea evaluada por el autor y a la licencia declarada del adaptador.

## Limitaciones y advertencias

- El adaptador reduce el numero de issues resueltos en el benchmark principal: 36/51 frente a 41/51 del modelo nativo (70,6% frente a 80,4%). El ahorro de tokens tiene un coste en tasa de exito en esa evaluacion, aunque en el conjunto de 28 issues de GitHub el resultado fue ligeramente favorable (64 frente a 63).
- Las evaluaciones proceden del propio autor del adaptador, con una unica ejecucion por modelo y una configuracion concreta (llama.cpp, Q4_K_M, una L40S, High effort, fuerza 1,0). No hay replicaciones independientes en la informacion disponible.
- La licencia apache-2.0 corresponde al adaptador; la licencia del modelo base Qwen4-35B-A3B no se detalla en la informacion proporcionada y debe verificarse antes de uso comercial.
- El adaptador depende de la arquitectura recurrente de Qwen4 (capas Gated DeltaNet). No funciona sobre modelos sin esa arquitectura.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni contexto maximo del modelo base.
- El numero de descargas y likes es 0 y el repositorio se creo el 2027-01-01, por lo que se trata de un artefacto reciente sin adopcion publica documentada.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- En produccion, el comportamiento de la edicion sobre el estado recurrente puede variar segun el backend y la cuantizacion del base; el autor afirma que es independiente del formato de pesos, pero no se aportan pruebas con otras cuantizaciones.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/shanthshivam/LPTune-Qwen4-35b-Efficient
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del proyecto: https://latentport.com
- Pagina del metodo: https://latentport.com/lptune
- Paquete PyPI: https://pypi.org/project/lptune/
- Guia de instalacion: https://github.com/LatentPort/latentport/blob/main/docs/lptune/README.md
- Integracion Basalt: https://github.com/LatentPort/latentport/tree/lptune-v1.3.0/integrations/basalt
- Datos de evaluacion: https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient/blob/main/evaluation.csv
- Resultados por issue de SWE-bench Pro V2 HARD-51: https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient/resolve/main/swe-bench-pro-v2-hard-51.csv
- Benchmark SWE-bench Pro V2 HARD-51: https://github.com/scaleapi/SWE-bench_Pro-os/tree/66f92766bba642462d4bbe5479e83f91f9211862/v2
- Adaptador comparado Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Swift en GGUF (Q4_K_M): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Video de demostracion: https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient/resolve/main/coding-demo.mp4
- Contacto del autor: simon@latentport.com
