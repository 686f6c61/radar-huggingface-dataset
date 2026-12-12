# netprojects/Qwen-Concept-27B-MLX-4bit

## Resumen

Qwen Concept 27B es una variante del modelo Qwen3.8-27B de Alibaba Cloud modificada por Concept Country mediante una tecnica de edicion en el espacio de pesos que altera nueve proyecciones MLP del modelo base. El objetivo es que el modelo llegue a la respuesta con menos tokens de razonamiento, manteniendo la calidad. Esta ficha corresponde a la conversion a formato MLX en cuantizacion 4-bit realizada por NetProjects (Internet Projects Ltd), pensada para ejecucion en Apple Silicon.

El modelo es multimodal (procesa texto e imagenes) y conserva la torre de vision en bf16 mientras cuantiza el modelo de lenguaje a 4 bits con cuantizacion afina de grupo 64. Con 27.356.728.560 parametros y un tamano de repositorio de 16,1 GB, esta pensado para ejecutarse en equipos con memoria unificada amplia mediante mlx-lm (texto) y mlx-vlm (texto e imagenes).

La relevancia de esta build radica en su eficiencia en el razonamiento: segun la model card, en problemas de matematicas de nivel 5 de MATH-500 reduce los tokens de pensamiento un 31% de media respecto al Qwen3.8-27B plano en 4 bits, y mejora la tasa de finalizacion dentro del limite de tokens (83% frente a 58%). NetProjects advierte de que existe una build mas reciente (LayerFit) y que esta se mantiene por compatibilidad con instalaciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8) con torre de vision; edicion en espacio de pesos sobre 9 proyecciones MLP |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit afina, grupo 64 (modelo de lenguaje); torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal con torre de vision para tareas image-text-to-text. Concept Country aplico una tecnica de programacion en el espacio de pesos que modifica exactamente nueve tensores del modelo base: las proyecciones `mlp.down_proj` de las capas 32, 34, 36, 38, 40, 42, 44, 46 y 48, con cambios de entre 0,4% y 0,6% en norma. El resto de los 842 tensores del modelo de lenguaje son identicos al original, segun la verificacion tensor a tensor incluida en la model card.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset, ya que la edicion no implica un reentrenamiento completo sino una modificacion dirigida de pesos. La conversion de NetProjects cuantiza el modelo de lenguaje a 4 bits con cuantizacion afina de grupo 64 y mantiene la torre de vision en bf16, lo que permite servir el modelo tanto en mlx-lm como en mlx-vlm. La model card recomienda, para el modo de pensamiento, temperatura 1.0, top-p 0.95 y top-k 20, siguiendo las indicaciones de la ficha de Qwen3.8.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), con un consumo de tokens de razonamiento reducido respecto al modelo base.
- Razonamiento matematico, verificado en problemas de nivel 5 de MATH-500.
- Procesamiento de imagenes y texto (image-text-to-text) mediante la torre de vision en bf16.
- Conversacion multiturno en formato conversacional.
- Compatibilidad con servidores OpenAI-compatible a traves de `mlx_lm.server` y `mlx_vlm.server`.
- Integracion con LM Studio y con las librerias mlx-lm y mlx-vlm.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo resuelve problemas de competicion con menos tokens de pensamiento, lo que reduce el tiempo de respuesta y el coste computacional en equipos Apple Silicon.
- Analisis de documentos con imagenes: gracias a la torre de vision en bf16, puede describir y razonar sobre fotografias, capturas o diagramas junto con instrucciones de texto.
- Asistente conversacional de escritorio: desplegado con `mlx_lm.server`, ofrece una API compatible con OpenAI para integrarse en aplicaciones locales sin depender de la nube.
- Prototipado de agentes con razonamiento extendido: el modo de pensamiento con menos tokens permite iteraciones mas rapidas en bucles de razonamiento multi-paso.
- Investigacion sobre edicion de pesos: el modelo incluye `EDIT_SPEC.json` y sirve como caso de estudio reproducible de modificacion dirigida en el espacio de pesos.
- Evaluacion de cuantizacion en Apple Silicon: las builds de 4, 6 y 8 bits permiten comparar fidelidad (95,3%, 98,6% y 99,0% de mismo siguiente token que bf16) frente a tamano y velocidad.
- Docencia y demostraciones de modelos multimodales en hardware de consumo: con 16,1 GB, cabe en equipos con memoria unificada de 32 GB o superior.

## Benchmarks y rendimiento

Datos de la model card en MATH-500 nivel 5, con pensamiento activado y decodificacion codiciosa, 40 problemas, limite de 3.072 tokens, ambos modelos en 4 bits, sobre un MacBook Pro M5 Max de 128 GB (10 de noviembre de 2026):

| Metrica | Qwen3.8-27B 4-bit | Qwen Concept 27B 4-bit |
|---|---|---|
| Tokens de pensamiento, media | 1.746 | 1.202 (31% menos) |
| Tokens de pensamiento, mediana | 1.477 | 673 |
| Finaliza el pensamiento dentro del limite | 58% | 83% |
| Respuesta final correcta | 55% | 73% |
| Tiempo de ejecucion | 19 min | 12 min |

En los primeros 16 problemas con limite de 2.048 tokens, la media de tokens de pensamiento fue de 1.178 para el modelo plano en 4 bits, 876 para Concept 4-bit, 801 para 6-bit y 909 para 8-bit. Concept Country reporta entre un 27% y un 54% menos de tokens de pensamiento en sus propios benchmarks a Q8.

Fidelidad de cuantizacion (mismo siguiente token que la build MLX bf16, 12 prompts, 96 tokens por prompt con profesor forzado):

| Build | Tamano | Mismo siguiente token que bf16 |
|---|---|---|
| 6-bit (recomendada) | 22,8 GB | 98,6% |
| 8-bit | 29,5 GB | 99,0% |
| 4-bit | 16,1 GB | 95,3% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,1 GB de pesos en 4 bits; se recomienda al menos 24-32 GB de memoria unificada para margen de contexto y cache KV.
- Hardware objetivo: Apple Silicon (probado en MacBook Pro M5 Max de 128 GB); no es compatible con GPU NVIDIA de forma nativa por el formato MLX.
- Cabe en equipos de consumo Apple con 32 GB o mas de memoria unificada; con 24 GB el margen es ajustado.
- Despliegue: mlx-lm (texto), mlx-vlm (texto e imagenes), `mlx_lm.server` y `mlx_vlm.server` con API compatible con OpenAI, LM Studio.
- Versiones probadas: mlx 0.32.4, mlx-lm 0.32.2, mlx-vlm 0.7.11.
- Latencia y throughput: no disponibles de forma general; la model card reporta 12 minutos para 40 problemas de MATH-500 nivel 5 en un M5 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Concept-27B-MLX-4bit (esta ficha) | 27,36B | no disponible | 4-bit MLX | Apache-2.0 | Menos tokens de pensamiento, vision en bf16 |
| Qwen-Concept-27B-MLX-6bit | 27,36B | no disponible | 6-bit MLX | Apache-2.0 | 22,8 GB, 98,6% fidelidad, recomendada por el autor |
| Qwen-Concept-27B-MLX-8bit | 27,36B | no disponible | 8-bit MLX | Apache-2.0 | 29,5 GB, 99,0% fidelidad |
| Qwen3.8-27B 4-bit (mlx-community) | 27B aprox. | no disponible | 4-bit MLX | Apache-2.0 | Modelo base sin edicion; mas tokens de pensamiento |

## Limitaciones y advertencias

- La build esta marcada como superseded por el propio autor: existe una version LayerFit mas reciente con bits elegidos por capa; esta se mantiene solo por compatibilidad.
- La cuantizacion 4-bit reduce la fidelidad al 95,3% de mismo siguiente token respecto a bf16, inferior al 6-bit (98,6%) y 8-bit (99,0%); para produccion con requisitos estrictos se recomienda la build de 6 bits.
- Solo funciona en Apple Silicon mediante MLX; no es portable a CUDA sin reconversion.
- El modelo no esta afiliado a Concept Country ni a Alibaba Cloud; el soporte corre a cargo de NetProjects.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje; la evaluacion se limita a MATH-500.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con la atribucion a Concept Country y Alibaba Cloud.
- Los resultados de benchmarks provienen del autor de la conversion y se limitan a MATH-500 nivel 5 con 40 problemas; no hay evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-4bit
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Build LayerFit recomendada: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-8bit
- Modelo plano de referencia: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Paper de la tecnica de edicion: https://concept.country/research/weight-space-programming
- NetProjects: https://netprojects.com
