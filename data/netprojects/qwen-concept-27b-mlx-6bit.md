# netprojects/Qwen-Concept-27B-MLX-6bit

## Resumen

Qwen Concept 27B es una variante editada de Qwen3.8-27B en la que Concept Country ha modificado nueve proyecciones MLP del modelo base para reducir la longitud del razonamiento interno ("thinking") sin degradar la precision. Esta ficha describe la conversion a MLX en cuantizacion de 6 bits publicada por NetProjects (Internet Projects Ltd), pensada especificamente para ejecutarse en Apple Silicon mediante las librerias mlx-lm y mlx-vlm. El modelo conserva la torre de vision en bf16 y cuantiza el cuerpo del lenguaje con cuantizacion afina de grupo 64, ocupando 22,8 GB en disco.

La relevancia de esta build radica en que el efecto de la edicion (menos tokens de pensamiento, mayor tasa de finalizacion dentro de un limite fijo y mejor exactitud en problemas de matematicas dificiles) se mantiene tras la cuantizacion: segun la model card, con un limite de 3.072 tokens en MATH-500 nivel 5, la variante Concept a 4 bits reduce los tokens de pensamiento una media del 31% y eleva la tasa de finalizacion del 58% al 83% frente al Qwen3.8-27B plano. La build de 6 bits comparte el 98,6% de los siguientes tokens con el bf16 de referencia en una prueba de 12 prompts.

Se trata de un modelo multimodal (image-text-to-text) con licencia Apache-2.0, derivado de la familia Qwen, distribuido en formato safetensors y orientado a inferencia local en Mac con GPU unificada. No esta afiliado ni a Concept Country ni a Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.8-27B (familia Qwen3.5/Qwen3.8), con torre de vision; edicion de pesos en 9 proyecciones MLP |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6 bits afina (group 64) en el modelo de lenguaje; torre de vision en bf16. Existen builds de 4 bits (16,1 GB) y 8 bits (29,5 GB) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer denso de la familia Qwen con capacidad de vision (pipeline image-text-to-text). Concept Country aplico una tecnica de "programacion en espacio de pesos" descrita en su paper: editar directamente los pesos en lugar de reentrenar. En concreto, modifico las proyecciones `mlp.down_proj` de las capas 32, 34, 36, 38, 40, 42, 44, 46 y 48 (nueve tensores), con cambios de norma entre el 0,4% y el 0,6%. El resto de los 851 tensores del modelo de lenguaje permanece identico al original (842 de 851 verificados tensor a tensor). El objetivo de la edicion es que el modelo llegue a la respuesta con menos tokens de razonamiento interno.

Esta build concreta no reentrena ni hace RLHF/DPO adicional: es una conversion de pesos bf16 (revision `4c96373` del modelo base) a MLX con cuantizacion afina de 6 bits y grupo 64 sobre el modelo de lenguaje, manteniendo la torre de vision en bf16. El autor verifica que los 33 ficheros del repositorio bf16 de origen coinciden con su `SHA256SUMS` y que el `EDIT_SPEC.json` incluido describe exactamente las nueve modificaciones. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (la model card recomienda temperatura 1.0, top-p 0.95, top-k 20 para thinking).
- Razonamiento matematico de varios pasos, con menor consumo de tokens de pensamiento que el modelo base.
- Comprension de imagenes y texto (image-text-to-text): descripcion de escenas, respuesta a preguntas sobre imagenes.
- Generacion de codigo (heredada de la familia Qwen; no se detalla en la informacion disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modo thinking permite cadenas de razonamiento largas.
- Inferencia local en Apple Silicon mediante mlx-lm (texto) y mlx-vlm (texto e imagenes), con servidores compatibles con la API de OpenAI (`mlx_lm.server`, `mlx_vlm.server`).

## Casos de uso

- Razonamiento matematico asistido en local: resolver problemas de nivel alto (por ejemplo MATH-500 nivel 5) en un MacBook con GPU unificada, aprovechando que la edicion reduce los tokens de pensamiento y aumenta la tasa de finalizacion dentro de un limite de tokens fijo.
- Analisis de imagenes en el dispositivo: usar mlx-vlm para describir fotos, extraer informacion de capturas o responder preguntas sobre documentos escaneados sin enviar datos a la nube, gracias a la torre de vision en bf16.
- Prototipado de asistentes conversacionales en Apple Silicon: servir el modelo con `mlx_lm.server` y una API compatible con OpenAI para integrarlo en aplicaciones de escritorio o demos internas.
- Evaluacion de tecnicas de edicion de pesos: el repositorio incluye `EDIT_SPEC.json` y verificaciones tensor a tensor, lo que lo convierte en un caso de estudio reproducible para investigadores que comparan edicion de pesos frente a fine-tuning.
- Educacion y tutoria: el modelo puede explicar pasos intermedios de un problema matematico, y el menor numero de tokens de pensamiento reduce la latencia percibida en respuestas interactivas.
- Investigacion sobre eficiencia de razonamiento: comparar las builds de 4, 6 y 8 bits frente al modelo plano para medir el impacto de la cuantizacion en la longitud y la calidad del razonamiento.
- Despliegue offline en entornos con requisitos de privacidad: al ejecutarse integramente en local con MLX, no requiere conexion ni servicios externos.

## Benchmarks y rendimiento

Datos publicados en la model card (MacBook Pro M5 Max de 128 GB, 10 de noviembre de 2026). MATH-500 nivel 5, thinking activado, decodificacion greedy, 40 problemas, limite de 3.072 tokens, ambos modelos a 4 bits:

| Metrica | Qwen3.8-27B 4-bit | Qwen Concept 27B 4-bit |
|---|---|---|
| Tokens de pensamiento, media | 1.746 | 1.202 (31% menos) |
| Tokens de pensamiento, mediana | 1.477 | 673 |
| Finaliza el pensamiento dentro del limite | 58% | 83% |
| Respuesta final correcta | 55% | 73% |
| Tiempo total de la ejecucion | 19 min | 12 min |

Subconjunto de 16 problemas con limite de 2.048 tokens, media de tokens de pensamiento: Qwen3.8-27B 4-bit 1.178; Qwen Concept 4-bit 876; 6-bit 801; 8-bit 909.

Fidelidad de cuantizacion (mismos siguientes tokens que la build MLX bf16, 12 prompts con thinking on y off, 96 tokens forzados por prompt):

| Build | Tamano | Coincidencia con bf16 |
|---|---|---|
| 6 bits (esta ficha) | 22,8 GB | 98,6% |
| 8 bits | 29,5 GB | 99,0% |
| 4 bits | 16,1 GB | 95,3% |

Concept Country reporta entre un 27% y un 54% menos de tokens de pensamiento en sus propios benchmarks a Q8.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 22,8 GB de pesos en 6 bits; se recomienda al menos 32 GB de memoria unificada para dejar margen al contexto y a la torre de vision en bf16.
- Hardware objetivo: Apple Silicon (probado en MacBook Pro M5 Max de 128 GB). No esta pensado para GPU NVIDIA ni CUDA.
- GPU de consumo: cabe en Mac con 32 GB o mas de memoria unificada (M-series Pro/Max/Ultra); en Mac de 16 GB no es viable esta build de 6 bits (la de 4 bits, 16,1 GB, queda muy justa).
- Despliegue: mlx-lm (texto) y mlx-vlm (texto e imagenes); servidores `mlx_lm.server` y `mlx_vlm.server` con API compatible con OpenAI. Probado con mlx 0.32.4, mlx-lm 0.32.2 y mlx-vlm 0.7.11.
- Latencia/throughput: la model card reporta 12 minutos para 40 problemas de MATH-500 nivel 5 a 4 bits en un M5 Max; no se publican tokens por segundo para la build de 6 bits.
- Alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato MLX; requeririan una conversion a otro formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen Concept 27B MLX 6-bit (esta ficha) | 27,36 B | no disponible | 6 bits afina, group 64 | Apache-2.0 | Hugging Face, mlx-lm/mlx-vlm |
| netprojects/Qwen-Concept-27B-MLX-8bit | 27,36 B | no disponible | 8 bits | Apache-2.0 | Hugging Face, 29,5 GB |
| netprojects/Qwen-Concept-27B-MLX-4bit | 27,36 B | no disponible | 4 bits | Apache-2.0 | Hugging Face, 16,1 GB |
| mlx-community/Qwen3.8-27B-4bit (modelo base sin editar) | 27 B aprox. | no disponible | 4 bits | Apache-2.0 (heredada) | Hugging Face |

Frente al Qwen3.8-27B plano, la ventaja medida es menor consumo de tokens de pensamiento y mayor exactitud bajo limite de tokens; frente a las builds de 4 y 8 bits del mismo autor, la de 6 bits ofrece un equilibrio entre fidelidad (98,6%) y tamano (22,8 GB).

## Limitaciones y advertencias

- La edicion de pesos es una intervencion no supervisada por el usuario final: solo nueve tensores cambian, pero el efecto sobre tareas distintas de matematicas no esta documentado.
- Los benchmarks publicados se limitan a MATH-500 nivel 5 con 40 problemas; no hay datos de MMLU, HumanEval, GSM8K ni de vision en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la model card; como en cualquier modelo generativo, persiste.
- Sesgos conocidos: no documentados; se heredan del modelo base Qwen3.8-27B.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingue optimo.
- Longitud de contexto: no declarada en la informacion proporcionada; conviene verificar la configuracion del modelo base antes de usos con contextos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el `NOTICE` atribuye a Concept Country y Alibaba Cloud; el publicador (NetProjects) no esta afiliado a ninguno de los dos.
- Solo para Apple Silicon: no es desplegable en CUDA sin conversion previa; el formato MLX no es compatible con vLLM, TGI ni llama.cpp de forma directa.
- La build de 6 bits requiere memoria unificada suficiente; en equipos de 16 GB hay que recurrir a la de 4 bits, con menor fidelidad (95,3%).
- El modelo esta fechado en 2026 y su ecosistema (mlx 0.32.x) puede requerir versiones concretas de las librerias.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-6bit
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Build de 8 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-4bit
- Modelo plano de referencia: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Paper de la tecnica de edicion: https://concept.country/research/weight-space-programming
- Publicador: https://netprojects.com
