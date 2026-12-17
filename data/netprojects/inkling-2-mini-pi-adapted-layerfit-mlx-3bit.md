# netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit

## Resumen

Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit es una cuantizacion en 3 bits (con precision mixta LayerFit) del adaptador LoRA `harness-hub/Inkling-2-Mini-pi-adapted`, que a su vez se entrena sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El adaptador se entreno con aprendizaje por refuerzo (AsyncGRPO de TRL) para operar el agente de programacion pi con esfuerzo de razonamiento alto, y este repositorio lo integra en los pesos y lo convierte al formato MLX para ejecutarlo en Apple Silicon sin cargar adaptadores por separado.

El modelo es de tipo MoE (mixture of experts) con vision encoder y un borrador de decodificacion especulativa DSpark (`mtp.safetensors`), lo que permite inferencia multimodal imagen-texto y aceleracion por especulacion. Su relevancia practica radica en que ofrece un build de 14,1 GB (mas 0,64 GB de borrador) que cabe en Macs de 32 GB de memoria unificada, manteniendo un 98,5% de coincidencia en el siguiente token y una KL de 0,0055 frente al build de referencia en 4/8 bits.

La ficha se centra en el build de 3 bits, pensado para despliegue local en Apple Silicon mediante MLX-VLM y LM Studio, con soporte de tool calling en formato OpenAI y compatibilidad directa con el agente pi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con encoder de vision y borrador de decodificacion especulativa DSpark; implementacion MLX (`inkling2_loop`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits con precision mixta (LayerFit); el repositorio ofrece builds alternativos en 4/8 bits, 4 bits, 2,5 bits y 2 bits |
| Idiomas soportados | no disponible (la evaluacion de fidelidad de cuantizacion incluye textos en ingles, griego y aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 14,8 GB (14,1 GB de pesos + 0,64 GB de borrador) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, de arquitectura MoE con capacidad de vision (pipeline `image-text-to-text`) y un modulo de decodificacion especulativa DSpark incluido como borrador (`mtp.safetensors`). Sobre el se aplico un adaptador LoRA entrenado por Harness Hub con aprendizaje por refuerzo usando AsyncGRPO de TRL, orientado a conducir el agente de codigo pi con esfuerzo de razonamiento `high`. El adaptador se fusiono en los pesos y se convirtio a MLX, anadiendo el encoder de vision y el borrador especulativo.

La innovacion tecnica principal es LayerFit, una metodologia de cuantizacion de NetProjects que mide cada parte de cada capa por separado y busca la receta de precision mixta que minimiza la divergencia respecto al modelo original a un tamano fijo, asignando mas bits donde mas importan. En este build, todos los tensores coinciden byte a byte con `netprojects/Inkling-2-Mini-LayerFit-MLX-3bit` salvo las 96 proyecciones de atencion modificadas por el adaptador, que se recuantizaron desde los pesos bf16 fusionados exactamente con los bits que LayerFit eligio para ellas. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni detalles del proceso de RLHF/DPO mas alla de lo indicado.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) devuelto de forma separada por el servidor.
- Comprension de imagen y texto (pipeline `image-text-to-text`) mediante el encoder de vision incluido.
- Programacion y tareas de agente de codigo: el adaptador esta entrenado especificamente para el agente pi.
- Tool calling / function calling en formato OpenAI (`tool_calls`), soportado en MLX-VLM 0.8.1 o superior.
- Razonamiento multi-paso y ejecucion de tareas agenticas de larga duracion (hasta 2 horas en evaluaciones).
- Decodificacion especulativa mediante el borrador DSpark para acelerar la generacion.
- Capacidades multilingues: no disponibles como lista oficial; la evaluacion de cuantizacion incluye textos en ingles, griego y aleman.
- Compatibilidad con LM Studio y servidor compatible con OpenAI via `mlx_vlm.server`.

## Casos de uso

- Agente de programacion local en Mac: el modelo se conecta a pi mediante la API `openai-completions` en `http://localhost:8000/v1` con esfuerzo de razonamiento `high`, resolviendo tareas de terminal y edicion de codigo sin salir del equipo. Es adecuado porque el adaptador se entreno y evaluo exactamente en ese harness.
- Automatizacion de tareas de terminal: con Terminal-Bench 2.1 como referencia, el adaptador resuelve mas tareas (56,9% avg@3 frente a 44,2% del base) y con menos tokens de salida, lo que reduce coste y latencia en bucles agenticos.
- Asistencia en refactorizacion y correccion de bugs en repositorios: el modelo ejecuta tool calls para leer, editar y ejecutar pruebas, con una reduccion del 33% en llamadas a herramientas en SWE-bench Pro respecto al base.
- Procesamiento de capturas y diagramas tecnicos: al incluir encoder de vision, puede recibir imagenes (capturas de pantalla, diagramas de arquitectura) junto con texto para explicar o generar codigo asociado.
- Servidor local compatible con OpenAI para equipos de desarrollo: `mlx_vlm.server` expone chat completions y tool calls, permitiendo integrar el modelo en herramientas existentes que hablen el protocolo OpenAI sin cambios de codigo.
- Prototipado de agentes en Python: mediante `mlx_vlm.load` y `generate` se puede invocar el modelo en scripts para tareas de generacion de codigo, shell one-liners y razonamiento con contexto multimodal.
- Evaluacion de cuantizacion y despliegue con restricciones de memoria: en Macs de 32 GB, este build de 3 bits es la opcion con mayor fidelidad (98,5% de coincidencia) dentro del presupuesto de memoria, util para equipos que no pueden usar el build de 4/8 bits de 19,5 GB.

## Benchmarks y rendimiento

Los datos publicados corresponden al adaptador evaluado con el modelo en bf16 servido por vLLM (cifras de Harness Hub, pi 1.7.0, razonamiento `high`, comparacion emparejada adaptador frente a base):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2% | 56,9% | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2% | 70,8% | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7% | 70,6% | +3,9 ± 14,5 |
| Tokens de salida en tareas resueltas por ambos, Terminal-Bench 2.1 | 15,8k | 9,8k | −38% |
| Tokens de salida en tareas resueltas por ambos, SWE-bench Pro | 39,2k | 23,6k | −40% |
| Llamadas a herramientas en tareas resueltas por ambos, SWE-bench Pro | 72 | 48 | −33% |

Fidelidad de la cuantizacion (medida sobre 12 textos de codigo, sesiones de shell, tool calls y prosa en ingles, griego y aleman; 256 tokens cada uno, teacher-forced, KL sobre los 64 tokens mas probables de la referencia):

| Comparacion | Mismo siguiente token | KL |
|---|---|---|
| Build LayerFit 3 bits vs build 4/8 bits de referencia | 98,4% | 0,0057 |
| Este build (pi-adapted 3 bits) vs pi-adapted 4/8 bits | 98,5% | 0,0055 |

Harness Hub advierte que los intervalos de confianza son amplios con estos volumenes de tareas y que las ganancias de eficiencia son la parte mas consistente.

## Requisitos de hardware

- Memoria unificada: el build de 3 bits ocupa 14,1 GB mas 0,64 GB de borrador; el autor lo recomienda para Macs de 32 GB. Los builds alternativos cubren 64 GB (4/8 bits, 19,5 GB), 32 GB (4 bits, 16,5 GB), 24 GB (2,5 bits, 10,8 GB) y 24 GB (2 bits, 9,5 GB).
- GPU: disenado para Apple Silicon (MLX); no se indican requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de 24-32 GB o superior segun el build; no se especifican modelos concretos de chip.
- Despliegue: MLX-VLM 0.8.1 o superior desde PyPI; servidor compatible con OpenAI via `mlx_vlm.server`; LM Studio; opcionalmente `inkling2-mlx` v0.2.9 (MLX-VLM con kernels de velocidad de Inkling) para decodificacion mas rapida.
- Latencia y throughput: no disponibles. El autor solo indica que `inkling2-mlx` decodifica mas rapido que MLX-VLM estandar y que la decodificacion especulativa DSpark esta incluida, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (pi-adapted LayerFit MLX 3 bits) | no disponible (MoE) | no disponible | 98,5% de coincidencia con el build 4/8 bits; KL 0,0055 | Apache 2.0 | Hugging Face, MLX/LM Studio |
| pi-adapted MLX 4/8 bits | no disponible (MoE) | no disponible | referencia exacta de la fusion | Apache 2.0 | Hugging Face, MLX |
| pi-adapted LayerFit MLX 4 bits | no disponible (MoE) | no disponible | 99,2% de coincidencia; KL 0,0013 | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini-LayerFit-MLX-3bit (sin adaptador pi) | no disponible (MoE) | no disponible | 98,4% de coincidencia; KL 0,0057 | Apache 2.0 | Hugging Face, MLX |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con la API `openai-completions`, no con la Responses API; usarlo con esta ultima puede degradar el comportamiento.
- El adaptador no se entreno para esfuerzo de razonamiento `none`; se recomienda mantener `high`.
- Los intervalos de confianza de los benchmarks son amplios (por ejemplo, ±14,5 en SWE-bench Pro), por lo que las mejoras de tasa de exito deben interpretarse con cautela; las ganancias de eficiencia son mas consistentes.
- La cuantizacion a 3 bits introduce una divergencia pequena pero no nula (KL 0,0055; 98,5% de coincidencia en el siguiente token); para tareas sensibles a precision puede preferirse el build de 4 bits (KL 0,0013) o el de 4/8 bits.
- No hay datos publicados sobre sesgos, riesgo de alucinacion, longitud de contexto ni lista oficial de idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y las de los modelos base y adaptador de origen.
- Requiere Apple Silicon y MLX; no es desplegable directamente en entornos CUDA sin conversion adicional.
- El build depende de MLX-VLM 0.8.1 o superior; versiones anteriores pueden no soportar tool calls o el formato de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build LayerFit 3 bits sin adaptador: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build pi-adapted 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Build pi-adapted LayerFit 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Build pi-adapted LayerFit 2,5 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Build pi-adapted LayerFit 2 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Agente pi: https://github.com/earendil-works/pi
- inkling2-mlx (kernels de velocidad): https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
