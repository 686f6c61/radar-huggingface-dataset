# vanch007/SkyCUA-27B-mlx-8bit

## Resumen

SkyCUA-27B-mlx-8bit es una conversión cuantizada a 8 bits del modelo Accio-Lab/SkyCUA-27B, un modelo vision-language orientado a agentes de interfaz gráfica (GUI agents) y computer-use. La conversión la publica el usuario vanch007 y está pensada para ejecutarse íntegramente en Apple Silicon mediante MLX, sin dependencias de PyTorch en inferencia. El modelo recibe imagen y texto y produce acciones sobre pantalla (por ejemplo, coordenadas de clic en una rejilla), lo que lo hace adecuado para automatización de escritorio.

La relevancia de esta ficha es doble: por un lado, ofrece un agente de computer-use de 27B parámetros en un formato ejecutable en Macs con memoria unificada; por otro, documenta un contrato de precisión muy explícito (backbone en MLX 8-bit con `group_size=64`, vision tower en BF16 y ciertas capas críticas en FP32) con verificación de paridad frente a BF16. La cuantización usa ~28 GB para el backbone y 1,40 GB para el overlay de política en FP32, con un pico de memoria Metal medido de 30,74 GiB.

El modelo hereda la licencia Apache-2.0 del modelo base y se publica como repo de 30,9 GB con pesos safetensors. No se documentan idiomas soportados ni resultados de benchmarks generales (MMLU, HumanEval, etc.), solo métricas específicas de la tarea de clic en rejilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language con backbone de lenguaje y tower de visión; incluye capas GDN (`linear_attn`) y un overlay de política con heads, slots y LoRA; detalles completos no disponibles |
| Parametros totales | 27B (según el nombre del modelo base); desglose exacto no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit con `group_size=64` en el backbone; vision tower en BF16; `linear_attn.A_log` y `linear_attn.norm.weight` en FP32; overlay de política en FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (6 shards en `backbone/` + 1 shard en `policy/`), librería `mlx` |

## Arquitectura y entrenamiento

La model card de esta conversión no describe el entrenamiento del modelo original: no hay número de tokens, composición del dataset ni detalles de RLHF/DPO. Lo que sí se documenta es la arquitectura de despliegue de la conversión: un backbone de lenguaje dividido en 6 shards safetensors (MLX 8-bit, `group_size=64`) que incluye el vision tower en BF16 y determinadas capas de atención lineal (GDN) en FP32 para preservar precisión, más un overlay de política en FP32 de 1,40 GB que contiene heads, slots y LoRA.

La innovación técnica destacable es el contrato de precisión: la cuantización no se aplica de forma uniforme, sino que se mantienen en FP32 las capas sensibles (`linear_attn.A_log`, `linear_attn.norm.weight` y todo el overlay de política), y se verifica la paridad con BF16 mediante comparación de coordenadas de clic. El autor reporta un delta exacto de `(0.0, 0.0)` en 6 celdas de prueba, lo que indica que la cuantización no degrada la precisión de salida en la tarea medida.

## Capacidades

- Generación de acciones de computer-use: predicción de coordenadas de clic sobre una rejilla (probado con rejilla 16×16 sobre imagen de 1024×1024).
- Entrada multimodal imagen-texto (`image-text-to-text`): el modelo procesa capturas de pantalla junto con instrucciones de texto.
- Modo rápido (fast-path) y modo con cadena de pensamiento (slow-path CoT) con 64 tokens de razonamiento.
- Overlay de política ajustable: LoRA FP32 conmutable sin fusionar, lo que permite activar o desactivar la política entrenada.
- Inferencia pura en MLX sobre Apple Silicon, sin PyTorch.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Capacidades de agentes multi-paso: no documentadas explícitamente; la tarea de clic en rejilla es de un solo paso.
- Capacidades multilingües: no disponibles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatización de tareas repetitivas de escritorio en macOS: el modelo puede localizar elementos en capturas de pantalla y emitir coordenadas de clic, integrándose en scripts que ejecutan acciones sobre la interfaz.
- Testing automatizado de aplicaciones GUI: dado un screenshot y una instrucción, el modelo predice dónde hacer clic, lo que permite construir suites de pruebas visuales sin selectores de DOM.
- Asistentes de soporte remoto: un agente puede recibir la pantalla del usuario y sugerir o ejecutar clics para completar formularios o navegar por menús.
- Automatización de flujos RPA con entrada visual: sustituye o complementa selectores frágiles por localización basada en imagen, útil cuando la UI cambia de estructura.
- Prototipado de agentes de computer-use en local: al ejecutarse en Apple Silicon sin PyTorch, permite iterar sobre políticas y LoRA en un Mac con 48-64 GB de RAM.
- Evaluación de cuantización en tareas sensibles a coordenadas: el contrato de precisión y la paridad medida con BF16 lo convierten en una referencia para estudiar cómo afecta la cuantización 8-bit a tareas de localización espacial.
- Generación de datasets sintéticos de clics: el modelo puede etiquetar capturas con coordenadas objetivo para entrenar modelos más pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas específicas de la tarea de clic en rejilla, medidas en Apple M3 Max de 128 GB sobre una rejilla 16×16 de 1024×1024 con LoRA FP32 conmutable sin fusionar y sin PyTorch:

| Metrica | Valor |
|---|---|
| Precision en rejilla de clic | 5/5 (100,0%) |
| Paridad frente a BF16 | Delta exacto (0,0) en 6 celdas: (0,3), (5,10), (10,1), (15,8), (4,15), (9,6) |
| Latencia media fast-path | 23.891,52 ms (2,51 CPM) |
| Latencia slow-path CoT (64 tokens) | 25.700,00 ms |
| Pico de memoria Metal | 30,74 GiB |
| RAM recomendada en Mac | 48 GB o más (cómodo con 64 GB o más) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de memoria Metal medido de 30,74 GiB; RAM recomendada de 48 GB o más, con 64 GB o más como configuración cómoda.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el benchmark se realizó en un Apple M3 Max de 128 GB. No se reportan pruebas en GPUs NVIDIA o AMD, ya que la conversión es específica de MLX.
- ¿Cabe en GPU de consumo? En Macs con 48 GB o más de memoria unificada sí; en GPUs de consumo con 24 GB no cabe en este formato.
- Opciones de despliegue: librería `mlx` (inferencia nativa en Apple Silicon, sin PyTorch). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI; al ser pesos MLX safetensors, no son directamente compatibles con esos runtimes.
- Latencia y throughput: 23,89 s por clic en fast-path (2,51 clics por minuto) y 25,70 s en slow-path con 64 tokens de CoT, medidos en M3 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| vanch007/SkyCUA-27B-mlx-8bit | 27B (base) | no disponible | MLX safetensors 8-bit | apache-2.0 | Conversión para Apple Silicon; 30,74 GiB de pico |
| Accio-Lab/SkyCUA-27B | 27B | no disponible | safetensors (BF16 presumiblemente) | apache-2.0 | Modelo base original; no requiere MLX |
| Otros agentes GUI de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa de rendimiento con alternativas; la única comparación documentada es la paridad de coordenadas frente al modelo base en BF16.

## Limitaciones y advertencias

- La información disponible no documenta sesgos conocidos ni evaluación de sesgo; debe asumirse el riesgo habitual de modelos entrenados con datos web.
- Riesgo de alucinación: no evaluado en la documentación; en tareas de clic, un fallo se traduce en una acción incorrecta sobre la interfaz, con el riesgo que ello implica en producción.
- Limitaciones de contexto e idioma: no disponibles; no se especifica ventana de contexto ni cobertura lingüística.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de cambios; es la misma licencia que el modelo base. No obstante, el uso de un agente de computer-use en producción implica responsabilidad sobre las acciones ejecutadas (clics, formularios, compras), que debe controlarse con salvaguardas externas.
- Dependencia exclusiva de Apple Silicon: los pesos están en formato MLX y no son compatibles con vLLM, TGI o llama.cpp; desplegar en infraestructura NVIDIA requiere volver al modelo base.
- Latencia alta: 2,51 clics por minuto en fast-path limita el uso interactivo en tiempo real; el slow-path es aún más lento.
- Memoria: 30,74 GiB de pico implican que no es viable en Macs de 32 GB ni en GPUs de consumo de 24 GB.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente de las métricas reportadas.
- El overlay de política es LoRA FP32 de 1,40 GB; desactivarlo cambia el comportamiento del modelo, por lo que hay que documentar qué configuración se usa en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/SkyCUA-27B-mlx-8bit
- Modelo base: https://huggingface.co/Accio-Lab/SkyCUA-27B
- Librería MLX: no se incluye enlace en la información disponible
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada
