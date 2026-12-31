# netprojects/Qwen3.8-27B-super-adapter-MLX-2.5bit

## Resumen

Qwen3.8-27B-super-adapter-MLX-2.5bit es una conversión cuantizada a 2,5 bits para Apple Silicon (formato MLX) del adaptador super-adapter de harness-hub sobre el modelo base Qwen3.8-27B. Lo publica el usuario netprojects y está pensado para ejecutar agentes de programación (pi, Hermes Agent y OpenCode) en Macs con memoria limitada, concretamente equipos de 16 GB en modo "stretch" y de 24 GB con holgura.

El adaptador original fusiona tres especialistas de reinforcement learning (pi y Hermes Agent en el paso 160, OpenCode en el paso 150) con peso ½ cada uno y sin entrenamiento adicional. Esta build elimina el codificador de visión (es solo texto) y aplica una cuantización mixta: proyecciones gate y up del MLP a 2 bits, proyecciones down a 3 bits, proyecciones de atención y de atención lineal (Gated DeltaNet) a 4 bits, y embeddings y capa de salida a 4 bits (afín, grupo 64), lo que da unos 3,65 bits por peso de media y un tamaño de repo de 11,8 GB.

Su relevancia radica en que permite ejecutar un modelo de 27B con capacidades de agente de código en hardware de consumo de Apple con 16-24 GB de memoria unificada, a costa de una fidelidad reducida frente a bf16 (85,2% de coincidencia en el siguiente token y KL de 0,2433). El autor advierte de que existe una build sucesora mejor: Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit (11,5 GB, más fiel y con soporte de imágenes), y que esta se mantiene en línea solo por compatibilidad con instalaciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal Gated DeltaNet y capa MTP (multi-token prediction); conversión MLX de Qwen3.8-27B con adaptador super-adapter fusionado |
| Parametros totales | 27B (según el nombre del modelo base; recuento sin verificar en el repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 2,5 bits: MLP gate/up 2-bit, MLP down 3-bit, atención y Gated DeltaNet 4-bit, embeddings y output 4-bit (afín, grupo 64); ~3,65 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |
| Tamano del repo | 11,8 GB |
| Modelo base | harness-hub/Qwen3.8-27B-super-adapter (revisión adb00e9) sobre Qwen/Qwen3.8-27B (revisión 3756181) |
| Modalidad | Solo texto (codificador de visión eliminado) |
| Descargas / likes | 310 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer que combina atención estándar con capas de atención lineal Gated DeltaNet, e incluye una capa MTP (multi-token prediction) que se conserva en la conversión a MLX. Sobre ese modelo se fusiona el super-adapter de harness-hub, un LoRA que agrega tres especialistas de RL entrenados para tres harnesses de agentes de programación distintos: pi, Hermes Agent y OpenCode. La fusión se realiza con peso ½ para cada especialista (pi y Hermes Agent en el paso 160, OpenCode en el paso 150) y sin entrenamiento posterior.

La conversión a MLX se hizo con mlx-vlm y aplica una cuantización heterogénea por tipo de proyección para maximizar la fidelidad con el menor tamaño posible: las proyecciones más sensibles (atención, Gated DeltaNet, embeddings y salida) se mantienen a 4 bits, mientras que las proyecciones MLP gate/up bajan a 2 bits y las down a 3 bits. El resultado es una build de 11,8 GB que, según las mediciones del autor, conserva un 85,2% de coincidencia en el siguiente token respecto a bf16, con una divergencia KL de 0,2433 y 41/50 aciertos en GSM8K (50 preguntas), frente a 45/50 de bf16 y de las builds de 4, 6 y 8 bits.

## Capacidades

- Generación de texto conversacional y de razonamiento en modo "thinking" (recomendado por harness-hub, activado por defecto en la plantilla de chat).
- Especialización en tareas de agente de programación: edición de código, resolución de issues y ejecución de tareas en terminal, gracias a la fusión de los tres especialistas de RL.
- Compatibilidad con tres harnesses de agentes concretos: pi, Hermes Agent y OpenCode.
- Uso de herramientas (tool calling) y razonamiento multi-paso orientado a agentes, con reducción de llamadas a herramientas por tarea (19-48% con thinking activado; 53-73% con thinking desactivado, según datos del adaptador original).
- Capacidad de predicción multi-token (MTP) heredada del modelo base.
- Sin capacidades de visión: esta build es solo texto.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agente de código en local sobre Mac de 16-24 GB: servir el modelo con el servidor compatible con OpenAI de mlx-lm y conectarlo a pi, Hermes Agent u OpenCode para resolver tareas de edición de código sin salir del equipo. Es la única build de la familia que cabe en un Mac de 16 GB en modo stretch.
- Resolución de issues en repositorios pequeños y medianos: con thinking activado, el adaptador reporta mejoras de SWE-bench Pro de 47,1% a 66,7% bajo OpenCode y de 45,1% a 60,8% bajo Hermes Agent, lo que lo hace adecuado para tareas acotadas de parcheo de código.
- Automatización de tareas en terminal: el adaptador mejora Terminal-Bench 2.1 y reduce las llamadas a herramientas por tarea, útil para flujos de agente que ejecutan comandos y verifican resultados.
- Prototipado de pipelines de agentes con presupuesto de memoria mínimo: permite validar integraciones con harnesses de agentes en portátiles Apple antes de escalar a builds de 6 u 8 bits o a hardware con más memoria.
- Asistente de programación offline en entornos sin conexión: al ejecutarse con LM Studio (MLX) o mlx-lm en local, no requiere enviar código a servicios externos.
- Evaluación comparativa de cuantizaciones: útil como punto de referencia de baja fidelidad (85,2% de coincidencia con bf16, KL 0,2433) frente a las builds de 3, 4, 6 y 8 bits del mismo adaptador.
- Tareas de razonamiento y matemáticas sencillas: con 41/50 en GSM8K (50 preguntas), puede emplearse en demostraciones de razonamiento aritmético donde no se exija máxima precisión.

## Benchmarks y rendimiento

Datos publicados por el autor para esta build y las de la misma familia (el benchmark de agente corresponde al adaptador original, no a la cuantización):

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt de 8K | Memoria de Mac sugerida |
|---|---|---|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 99,5% | 0,0014 | 45/50 | 23,4 GB | 36 GB+ |
| MLX-8bit | 30,0 GB | 99,6% | 0,0005 | 45/50 | 29,7 GB | 48 GB+ |
| MLX-4bit | 16,3 GB | 96,2% | 0,0194 | 45/50 | 17,1 GB | 32 GB+ |
| MLX-3bit | 13,8 GB | 92,2% | 0,0885 | 46/50 | 14,6 GB | 24 GB+ |
| MLX-2.5bit (esta build) | 11,8 GB | 85,2% | 0,2433 | 41/50 | 13,8 GB | 24 GB+ |
| bf16 de referencia | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |

Resultados del adaptador original (harness-hub) en SWE-bench Pro (hard 51) y Terminal-Bench 2.1, agregados sobre seis pares harness-benchmark:

| Modo | Media pass@1 (base → adaptado) | Detalle |
|---|---|---|
| Thinking activado | 55,5% → 63,5% | SWE-bench Pro 47,1% → 66,7% bajo OpenCode; 45,1% → 60,8% bajo Hermes Agent; 19-48% menos llamadas a herramientas por tarea |
| Thinking desactivado | 39,5% → 49,0% | Mejor en los seis pares; 53-73% menos llamadas a herramientas por tarea |

## Requisitos de hardware

- Memoria pico medida con prompt de 8K tokens: 13,8 GB para esta build de 2,5 bits.
- Macs compatibles según el autor: 16 GB en modo stretch (cerrar aplicaciones, prompts de pocos miles de tokens y `sudo sysctl iogpu.wired_limit_mb=12800`) y 24 GB con holgura.
- No está pensada para GPU NVIDIA ni CUDA: es una conversión MLX para Apple Silicon. Para otras plataformas existe una build GGUF del mismo adaptador (IQ2_M de 10,2 GB, Q3_K_M de 13,5 GB, Q4_K_M de 16,8 GB, Q6_K de 22,4 GB, Q8_0 de 29,0 GB) para llama.cpp, Ollama y LM Studio.
- Opciones de despliegue: mlx-lm (>=0.32.2, con servidor compatible con OpenAI), mlx-vlm, LM Studio en modo MLX; para GGUF, llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-super-adapter-MLX-2.5bit (esta build) | 11,8 GB | no disponible | 85,2% coincidencia con bf16; KL 0,2433; GSM8K 41/50 | Apache 2.0 | Hugging Face (netprojects) |
| Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit | 11,5 GB | no disponible | Más cercana al original y con soporte de imágenes (según el autor) | Apache 2.0 | Hugging Face (netprojects) |
| Qwen3.8-27B-super-adapter-MLX-3bit | 13,8 GB | no disponible | 92,2% coincidencia con bf16; KL 0,0885; GSM8K 46/50 | Apache 2.0 | Hugging Face (netprojects); recomendada para Mac de 24 GB |
| Qwen3.8-27B-super-adapter-MLX-6bit | 23,1 GB | no disponible | 99,5% coincidencia con bf16; KL 0,0014; GSM8K 45/50 | Apache 2.0 | Hugging Face (netprojects); build recomendada por el autor |
| Qwen3.8-27B-super-adapter-GGUF (IQ2_M) | 10,2 GB | no disponible | no disponible | Apache 2.0 | Hugging Face (netprojects); para llama.cpp/Ollama/LM Studio |

## Limitaciones y advertencias

- Build superada: el propio autor indica que existe una versión mejor (LayerFit-MLX-2.5bit, 11,5 GB, más fiel y con visión) y que esta se mantiene solo por compatibilidad.
- Fidelidad reducida: con 85,2% de coincidencia en el siguiente token y KL de 0,2433 frente a bf16, es la build menos fiel de la familia; degrada más en tareas sensibles a la precisión (GSM8K 41/50 frente a 45/50).
- Sin visión: el codificador de visión se ha eliminado en esta conversión; no admite entradas de imagen.
- Solo Apple Silicon: el formato MLX no se ejecuta en GPU NVIDIA/AMD; para otras plataformas hay que usar la build GGUF.
- En Macs de 16 GB el uso es "stretch": requiere cerrar aplicaciones, limitar los prompts a pocos miles de tokens y ajustar `iogpu.wired_limit_mb`; los prompts largos pueden provocar errores de memoria.
- Riesgo de alucinación en código y matemáticas: no se han publicado tasas de alucinación; la cuantización agresiva de las proyecciones MLP a 2 bits puede aumentar errores en tareas de precisión.
- Sesgos e idiomas: no hay información sobre sesgos ni sobre idiomas soportados; no se debe asumir un buen rendimiento multilingüe sin evaluarlo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador original por si añaden restricciones.
- El recuento de parámetros del repo no está verificado; el tamaño de 27B procede del nombre del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-2.5bit
- Build sucesora recomendada: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Builds MLX de la familia: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit , https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit , https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-4bit , https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-3bit
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-GGUF
- Especialistas individuales en MLX: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit , https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit , https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Repositorio de pi: https://github.com/earendil-works/pi
- Repositorio de Hermes Agent: https://github.com/NousResearch/hermes-agent
- OpenCode: https://opencode.ai
- Perfil del autor: https://huggingface.co/netprojects
