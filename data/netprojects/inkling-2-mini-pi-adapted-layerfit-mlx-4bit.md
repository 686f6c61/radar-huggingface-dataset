# netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit

## Resumen
Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit es una distribucion cuantizada en 4 bits de `harness-hub/Inkling-2-Mini-pi-adapted`, un adaptador LoRA entrenado con RL (AsyncGRPO) sobre el modelo base `thinkingmachines/Inkling-2-Mini` para operar como agente de programacion (pi) con esfuerzo de razonamiento "high". El adaptador ya viene fusionado en los pesos y convertido al formato MLX, incluyendo el codificador de vision y el borrador de decodificacion especulativa DSpark (`mtp.safetensors`), de modo que se ejecuta en Apple Silicon sin cargar adaptadores por separado. Lo publica el usuario netprojects y la licencia es Apache 2.0.

La relevancia técnica esta en el metodo LayerFit: en lugar de cuantizar de forma uniforme, se mide cada componente de cada capa y se busca la receta de precision mixta que minimiza la divergencia respecto al original para un tamano fijo. Con ello, este build ocupa 16.5 GB mas 0.64 GB del borrador y conserva el token siguiente del build de referencia 4/8 bits en el 99.2 % de los casos (KL 0.0013). La arquitectura es un modelo vision-lenguaje con mezcla de expertos (tag `moe`), orientado a agentes de codigo y a despliegue local en Mac.

El modelo base del que procede no tiene publicados en la informacion disponible el numero de parametros, la longitud de contexto ni los idiomas soportados explicitamente, por lo que se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (tag `moe`), vision-lenguaje (pipeline image-text-to-text), con bucle `inkling2_loop` y borrador de decodificacion especulativa DSpark (MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (LayerFit, precision mixta por tensor); builds alternativos en 4/8 bits, 3 bits, 2.5 bits y 2 bits |
| Idiomas soportados | no disponible (la verificacion KL usa textos en ingles, griego y aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (libreria `mlx`) más `mtp.safetensors` como borrador especulativo |

## Arquitectura y entrenamiento
El modelo base `thinkingmachines/Inkling-2-Mini` es un modelo vision-lenguaje con arquitectura de mezcla de expertos, segun los tags de la model card (`moe`, `inkling2_loop`, `mlx-vlm`, `image-text-to-text`). Sobre el se entreno un adaptador LoRA mediante aprendizaje por refuerzo con AsyncGRPO de TRL para manejar el agente de codigo pi en esfuerzo de razonamiento `high`. Harness Hub reporta que el adaptador resuelve mas tareas agenticas y lo hace con aproximadamente un 40 % menos de tokens de salida y un tercio menos de llamadas a herramientas en las tareas que ambos modelos resuelven.

La build presentada fusiona el adaptador en los pesos y los convierte a MLX. Es la variante LayerFit 4 bits de `netprojects/Inkling-2-Mini-LayerFit-MLX-4bit` con el adaptador integrado: todos los tensores son identicos a esa build salvo las 96 proyecciones de atencion que el adaptador modifica, que se recuantizaron desde los pesos bf16 fusionados exactamente al mismo numero de bits elegido por LayerFit. Se incluye el codificador de vision y el borrador DSpark. La fidelidad frente al build de referencia 4/8 bits es de 99.2 % de mismo token siguiente con KL 0.0013 sobre 12 textos (codigo, sesiones de shell, llamadas a herramientas y prosa) forzados por el profesor, con KL sobre el top 64 de tokens.

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento devuelto de forma separada por el servidor OpenAI-compatible de MLX-VLM (etiquetas think).
- Entrada de imagen y texto (image-text-to-text) mediante el codificador de vision incluido.
- Llamadas a herramientas y function calling en formato OpenAI `tool_calls`.
- Uso como agente de programacion multi-paso con la herramienta pi, con esfuerzo de razonamiento `high`.
- Redaccion y resolucion de tareas de terminal y de ingenieria de software (Terminal-Bench 2.1, SWE-bench Pro).
- Reduccion de tokens y de llamadas a herramientas por tarea gracias al adaptador pi.
- Decodificacion especulativa mediante el borrador DSpark (`mtp.safetensors`).
- No se documenta soporte multilingue explicito ni listado de idiomas oficiales.

## Casos de uso
- Agente de programacion local en Mac: ejecutar un servidor OpenAI-compatible con `mlx_vlm.server` y apuntar pi a `http://localhost:8000/v1` con la API `openai-completions`, aprovechando la fusion del adaptador para resolver tareas de edicion y shell sin cargar LoRA extra.
- Resolucion de incidencias en repositorios: tareas tipo SWE-bench Pro con un intento y hasta 2 horas de presupuesto, reduciendo tokens de salida un 40 % y llamadas a herramientas un 33 % frente al modelo base sin adaptador.
- Automatizacion de tareas de terminal: sesiones de shell con llamadas a herramientas y menor gasto de tokens, util en entornos donde el coste del contexto domina.
- Asistentes con entrada visual: analizar capturas de pantalla o diagramas (codigo de error, interfaz) y devolver texto accionable, gracias al codificador de vision incluido.
- Despliegue en equipos de 32 GB de memoria unificada: el build de 16.5 GB mas 0.64 GB de borrador cabe en Mac con 32 GB o mas, cuando el build exacto 4/8 bits requiere 64 GB.
- Evaluacion de cuantizacion: usar los builds LayerFit como referencia para comparar KL y tasa de coincidencia del token siguiente (99.2 % y KL 0.0013 en este caso), util en estudios de compresion de modelos.

## Benchmarks y rendimiento
Datos publicados por Harness Hub sobre el adaptador medido con el modelo en bf16 servido por vLLM (no medidos sobre esta cuantizacion MLX 4 bits):

| Benchmark (pi 1.7.0, reasoning high, vLLM, comparacion emparejada) | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44.2 % | 56.9 % | +12.7 ± 6.4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56.2 % | 70.8 % | +14.6 ± 8.0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66.7 % | 70.6 % | +3.9 ± 14.5 |
| Tokens de salida en tareas que ambos resuelven, Terminal-Bench 2.1 | 15.8k | 9.8k | −38 % |
| Tokens de salida en tareas que ambos resuelven, SWE-bench Pro | 39.2k | 23.6k | −40 % |
| Llamadas a herramientas en tareas que ambos resuelven, SWE-bench Pro | 72 | 48 | −33 % |

Metricas de fidelidad de la cuantizacion LayerFit (12 textos, top 64 tokens, forzado por el profesor):

| Comparacion | Mismo token siguiente | KL |
|---|---|---|
| LayerFit 4 bits vs build estandar 4/8 bits | 99.3 % | 0.0014 |
| Esta build (adaptador fusionado) vs build pi-adapted 4/8 bits | 99.2 % | 0.0013 |

## Requisitos de hardware
- Memoria: 16.5 GB de pesos mas 0.64 GB del borrador DSpark; el repositorio pesa 17.2 GB. Recomendado Mac con 32 GB de memoria unificada o mas segun la model card (el build exacto 4/8 bits necesita 64 GB).
- Exclusivo para Apple Silicon (MLX); no se documentan builds para CUDA.
- Opciones alternativas de menor tamano en la misma familia: 3 bits (14.1 GB) para 32 GB, 2.5 bits (10.8 GB) y 2 bits (9.5 GB) para 24 GB.
- Despliegue: MLX-VLM 0.8.1 o superior desde PyPI (`pip install -U mlx-vlm torch torchvision`) con servidor OpenAI-compatible (`mlx_vlm.server`), o `inkling2-mlx` v0.2.9 y superiores (MLX-VLM con kernels de velocidad de Inkling, decodificacion mas rapida). La model card menciona compatibilidad con LM Studio como tag.
- Latencia y throughput: no disponibles de forma numerica; solo se indica que `inkling2-mlx` decodifica mas rapido que MLX-VLM estandar.

## Comparativa con modelos similares
No hay publicados datos de parametros ni de contexto del modelo base, por lo que la comparacion se limita a builds de la misma familia y a metricas de la model card.

| Build | Tamano | Mac recomendado | Mismo token siguiente | KL |
|---|---|---|---|---|
| pi-adapted MLX 4/8 bits | 19.5 GB + 0.64 GB | 64 GB o mas | referencia | – |
| pi-adapted LayerFit 4 bits (esta build) | 16.5 GB + 0.64 GB | 32 GB o mas | 99.2 % | 0.0013 |
| pi-adapted LayerFit 3 bits | 14.1 GB + 0.64 GB | 32 GB | 98.5 % | 0.0055 |
| pi-adapted LayerFit 2.5 bits | 10.8 GB + 0.64 GB | 24 GB | 97.4 % | 0.0200 |
| pi-adapted LayerFit 2 bits | 9.5 GB + 0.64 GB | 24 GB | 97.0 % | 0.0298 |

Modelos comparables de otros autores: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- El adaptador se entreno para esfuerzo de razonamiento `high`; la model card indica que no fue entrenado para `none`.
- Usar la API `openai-completions`, no la Responses API, segun la model card.
- Intervalos estadisticos amplios en los resultados de benchmarks (por ejemplo, +3.9 ± 14.5 en SWE-bench Pro); las ganancias de eficiencia son la parte mas consistente segun Harness Hub.
- La fidelidad del 99.2 % se midio sobre 12 textos (ingles, griego y aleman); no constituye una evaluacion extensa de la cuantizacion.
- No se dispone de datos sobre sesgos, tasas de alucinacion, longitud de contexto ni idiomas oficialmente soportados.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones de atribucion de la licencia; no se detallan restricciones adicionales en la informacion disponible.
- Dependencia de MLX y Apple Silicon: no es directamente desplegable en entornos CUDA sin otra distribucion del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Modelo base (adaptador): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build LayerFit MLX 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build pi-adapted MLX 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Build pi-adapted LayerFit 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Build pi-adapted LayerFit 2.5 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Build pi-adapted LayerFit 2 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Agente pi: https://github.com/earendil-works/pi
- inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
