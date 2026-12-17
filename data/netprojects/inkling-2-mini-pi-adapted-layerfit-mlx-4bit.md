# netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit

## Resumen

Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo base thinkingmachines/Inkling-2-Mini, sobre el que se ha fusionado el adaptador LoRA harness-hub/Inkling-2-Mini-pi-adapted. Ese adaptador fue entrenado por Harness Hub con aprendizaje por refuerzo (AsyncGRPO de TRL) para operar el agente de programacion pi con esfuerzo de razonamiento alto, reduciendo el consumo de tokens de salida y de llamadas a herramientas.

El paquete lo publica netprojects y usa su metodo LayerFit de cuantizacion de precision mixta: cada tensor se cuantiza al numero de bits que minimiza la divergencia KL respecto al modelo original a tamano fijo. El resultado es un build MLX que se carga en MLX-VLM estandar, incluye el codificador de vision del modelo y el borrador de decodificacion especulativa DSpark (mtp.safetensors, 0.64 GB), y ocupa 16.5 GB de pesos.

Su relevancia practica es que permite ejecutar un modelo MoE multimodal con capacidad de agente de programacion en un Mac de 32 GB o mas, sin cargar adaptadores por separado y con una fidelidad declarada del 99.2% en el siguiente token respecto al build de referencia de 4/8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `inkling2_loop`), multimodal image-text-to-text, con borrador de decodificacion especulativa DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con precision mixta (LayerFit); la familia incluye builds de 4/8, 3, 2.5 y 2 bits |
| Idiomas soportados | no disponible (la evaluacion de fidelidad usa textos en ingles, griego y aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 17.2 GB; 16.5 GB de pesos + 0.64 GB de borrador DSpark) |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling-2-Mini de thinkingmachines, un transformer de mezcla de expertos (MoE) con capacidad de vision y una arquitectura etiquetada como `inkling2_loop`. Sobre el se aplico el adaptador pi-adapted, entrenado con RL (AsyncGRPO de TRL) para el agente pi en esfuerzo de razonamiento alto; el adaptador se ha fusionado en los pesos antes de la conversion a MLX.

La cuantizacion LayerFit mide cada parte de cada capa por separado y busca la receta que mas se acerca al modelo original a un tamano fijo. En este build, todos los tensores son identicos byte a byte al build netprojects/Inkling-2-Mini-LayerFit-MLX-4bit salvo las 96 proyecciones de atencion que modifica el adaptador, recuantizadas desde los pesos bf16 fusionados exactamente con los mismos bits elegidos por LayerFit. Se incluye tambien el borrador de decodificacion especulativa DSpark (`mtp.safetensors`) para acelerar la decodificacion.

## Capacidades

- Generacion de texto y razonamiento en modo think (etiquetas think devueltas por separado en el servidor OpenAI-compatible).
- Entrada de imagen y texto (pipeline `image-text-to-text`), con codificador de vision incluido.
- Llamadas a herramientas (tool calling) en formato OpenAI `tool_calls`.
- Uso como agente de programacion multi-paso: el adaptador esta entrenado especificamente para el agente pi.
- Operacion en terminal y sesiones de shell, segun los benchmarks declarados (Terminal-Bench 2.1).
- Reduccion de tokens de salida y de llamadas a herramientas en tareas agenticas (38-40% menos tokens y 33% menos llamadas en las tareas que ambos modelos resuelven).
- Decodificacion especulativa mediante el borrador DSpark incluido.
- Capacidades multilingues: no disponible como lista oficial; hay pruebas de fidelidad con textos en ingles, griego y aleman.

## Casos de uso

- Agente de programacion local en Mac: el modelo se sirve con `mlx_vlm.server` en el puerto 8000 y se conecta a pi mediante la API `openai-completions`, con esfuerzo de razonamiento alto, para resolver tareas de edicion de codigo y sesiones de terminal sin salir del equipo.
- Automatizacion de tareas de terminal: con Terminal-Bench 2.1 como referencia (56.9% avg@3 en el adaptador frente a 44.2% del base), es adecuado para agentes que ejecutan comandos, inspeccionan ficheros y corrigen errores en bucle.
- Integracion en pipelines de CI/CD: el servidor OpenAI-compatible con tool calling permite invocar el modelo desde scripts que abren PRs, aplican parches o ejecutan pruebas, con la ventaja de un 33% menos de llamadas a herramientas en tareas complejas.
- Asistentes de codigo con vision: al aceptar image-text-to-text, puede analizar capturas de errores, diagramas o interfaces junto con el codigo para proponer cambios.
- Entornos con requisitos de privacidad: al ejecutarse en local sobre Apple Silicon con pesos Apache 2.0, sirve para equipos que no pueden enviar codigo a APIs externas.
- Prototipado de agentes con presupuesto de tokens ajustado: la reduccion del 38-40% en tokens de salida en tareas resueltas por ambos modelos lo hace util para bucles agenticos con coste o latencia limitados.
- Evaluacion de cuantizaciones: la familia de builds (4/8, 4, 3, 2.5 y 2 bits) con metricas de KL y coincidencia de siguiente token permite comparar el compromiso tamano-fidelidad en un Mac de 24 a 64 GB.

## Benchmarks y rendimiento

Resultados publicados por Harness Hub para el adaptador (bf16 + adaptador servido con vLLM, pi 1.7.0, razonamiento `high`, comparacion emparejada):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44.2% | 56.9% | +12.7 ± 6.4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56.2% | 70.8% | +14.6 ± 8.0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66.7% | 70.6% | +3.9 ± 14.5 |
| Tokens de salida en tareas resueltas por ambos, Terminal-Bench 2.1 | 15.8k | 9.8k | −38% |
| Tokens de salida en tareas resueltas por ambos, SWE-bench Pro | 39.2k | 23.6k | −40% |
| Llamadas a herramientas en tareas resueltas por ambos, SWE-bench Pro | 72 | 48 | −33% |

Fidelidad de la cuantizacion (12 textos de codigo, sesiones de shell, tool calls y prosa en ingles, griego y aleman; 256 tokens cada uno; teacher-forced; KL sobre los 64 tokens mas probables de la referencia):

| Comparacion | Mismo siguiente token | KL |
|---|---|---|
| LayerFit 4-bit vs build 4/8-bit | 99.3% | 0.0014 |
| Este build vs pi-adapted 4/8-bit | 99.2% | 0.0013 |
| LayerFit 3-bit vs build 4/8-bit | 98.5% | 0.0055 |
| LayerFit 2.5-bit vs build 4/8-bit | 97.4% | 0.0200 |
| LayerFit 2-bit vs build 4/8-bit | 97.0% | 0.0298 |

Harness Hub advierte de que los intervalos son amplios con estos numeros de tareas y que las ganancias de eficiencia son la parte mas consistente.

## Requisitos de hardware

- VRAM/unified memory estimada: 16.5 GB de pesos mas 0.64 GB de borrador DSpark; el autor recomienda un Mac de 32 GB o mas para este build. El build 4/8-bit requiere 64 GB o mas; los de 2.5 y 2 bits, 24 GB.
- GPU: exclusivamente Apple Silicon (etiqueta `apple-silicon`, libreria `mlx`); no hay soporte CUDA declarado para este repo.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 24 GB (builds de 2 y 2.5 bits) o 32 GB (este build de 4 bits), con margen para el contexto y el codificador de vision.
- Despliegue: MLX-VLM 0.8.1 o superior desde PyPI (`pip install -U mlx-vlm torch torchvision`), servidor OpenAI-compatible con `mlx_vlm.server`, y LM Studio (etiqueta `lm-studio`). Opcionalmente inkling2-mlx (MLX-VLM mas kernels de velocidad de Inkling), probado con la version v0.2.9.
- Latencia y throughput: no disponible. El autor indica que inkling2-mlx decodifica mas rapido y que se incluye el borrador DSpark de decodificacion especulativa, pero no publica cifras.

## Comparativa con modelos similares

| Build | Tamano | Mac recomendado | Mismo siguiente token vs 4/8-bit | KL |
|---|---|---|---|---|
| pi-adapted MLX-4-8bit | 19.5 GB + 0.64 GB | 64 GB o mas | referencia (fusion exacta) | – |
| pi-adapted LayerFit-MLX-4bit (este) | 16.5 GB + 0.64 GB | 32 GB o mas | 99.2% | 0.0013 |
| pi-adapted LayerFit-MLX-3bit | 14.1 GB + 0.64 GB | 32 GB | 98.5% | 0.0055 |
| pi-adapted LayerFit-MLX-2.5bit | 10.8 GB + 0.64 GB | 24 GB | 97.4% | 0.0200 |
| pi-adapted LayerFit-MLX-2bit | 9.5 GB + 0.64 GB | 24 GB | 97.0% | 0.0298 |

Frente al build sin adaptador (netprojects/Inkling-2-Mini-LayerFit-MLX-4bit), este repo mantiene la misma fidelidad (99.3% y KL 0.0014 en el original; 99.2% y 0.0013 en el adaptado) y anade las mejoras del adaptador pi en tareas agenticas. No se dispone de comparativa con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo Apple Silicon: la libreria es MLX y no hay pesos GGUF ni safetensors para CUDA en este repo.
- El adaptador fue entrenado y evaluado con la API `openai-completions`, no con la Responses API, y con esfuerzo de razonamiento alto; no esta entrenado para esfuerzo `none`.
- Los intervalos de confianza de los benchmarks son amplios (±6.4 a ±14.5 puntos) por el numero reducido de tareas; las cifras de mejora en SWE-bench Pro no son concluyentes.
- La evaluacion de fidelidad de la cuantizacion se hizo sobre 12 textos de 256 tokens; no cubre contextos largos ni todas las lenguas.
- Riesgo de alucinacion en codigo y comandos de shell: no se han publicado tasas de error especificas.
- Idiomas soportados no declarados oficialmente; la evidencia se limita a ingles, griego y aleman en pruebas de fidelidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador tienen sus propias condiciones que conviene revisar antes de produccion.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Modelo base (adaptador): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build sin adaptador: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build de referencia 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Build 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Build 2.5 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Build 2 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Agente pi: https://github.com/earendil-works/pi
- inkling2-mlx (kernels de velocidad): https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
