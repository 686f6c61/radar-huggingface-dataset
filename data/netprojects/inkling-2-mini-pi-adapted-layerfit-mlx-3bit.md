# netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit

## Resumen

Inkling 2 Mini pi-adapted LayerFit MLX 3-bit es una compilación cuantizada del adaptador LoRA pi-adapted sobre el modelo base thinkingmachines/Inkling-2-Mini, publicada por netprojects para ejecución local en Apple Silicon mediante MLX. El adaptador original, desarrollado por Harness Hub con aprendizaje por refuerzo (AsyncGRPO de TRL), está orientado a operar el agente de programación pi con esfuerzo de razonamiento alto, y consigue resolver más tareas de codificación agéntica con aproximadamente un 40% menos de tokens de salida y un tercio menos de llamadas a herramientas. Esta build fusiona el adaptador en los pesos y aplica la receta de cuantización mixta LayerFit en 3 bits, incluyendo el codificador visual y el borrador de decodificación especulativa DSpark.

El modelo es un MoE de 26.388.641.280 parámetros totales (según safetensors) con capacidades image-text-to-text, empaquetado en safetensors para MLX y compatible con MLX-VLM y LM Studio. El repositorio ocupa 14,8 GB, de los cuales 14,1 GB corresponden a los pesos principales y 0,64 GB al borrador especulativo. La licencia es Apache 2.0.

Su relevancia actual radica en que permite ejecutar un agente de codificación adaptado por RL en un Mac de 32 GB de memoria unificada, manteniendo un 98,5% de coincidencia en el siguiente token y una divergencia KL de 0,0055 frente a la build de referencia 4/8 bits, según las mediciones del autor sobre 12 textos de código, sesiones de shell, llamadas a herramientas y prosa en inglés, griego y alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer con codificador visual; variante inkling2_loop |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit mixta a 3 bits (esta build); builds alternativas del mismo autor en 4/8 bits, 4 bits, 2,5 bits y 2 bits |
| Idiomas soportados | no disponible (la evaluacion de fidelidad incluye textos en ingles, griego y aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); borrador especulativo en mtp.safetensors |

## Arquitectura y entrenamiento

El modelo base es un MoE con torre de visión, empaquetado para MLX con la variante inkling2_loop. Sobre él se aplicó un adaptador LoRA entrenado por Harness Hub mediante aprendizaje por refuerzo con AsyncGRPO de TRL, con el objetivo de manejar el agente de codificación pi a esfuerzo de razonamiento alto. El adaptador se ha fusionado en los pesos y se ha reconvertido a MLX incluyendo el codificador visual y el borrador de decodificación especulativa DSpark (mtp.safetensors), de modo que no requiere carga de adaptador en tiempo de ejecución.

La cuantización LayerFit mide cada parte de cada capa por separado y busca la receta que minimiza la divergencia respecto al modelo original a un tamaño fijo, asignando más bits donde más importan. En esta build, todos los tensores son idénticos byte a byte a los de la build LayerFit de 3 bits sin adaptador, salvo las 96 proyecciones de atención que el adaptador modifica, que se recuantizaron desde los pesos bf16 fusionados exactamente con los mismos bits elegidos por LayerFit. El resultado se carga en MLX-VLM estándar y admite decodificación especulativa con el borrador DSpark.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), devuelto por separado en el servidor compatible con OpenAI.
- Codificación agéntica: resolución de tareas de terminal y de ingeniería de software con el agente pi.
- Llamadas a herramientas (tool calling / function calling) con parser específico de Inkling en inkling2-mlx.
- Entrada image-text-to-text: procesa imágenes junto con texto mediante el codificador visual incluido.
- Decodificación especulativa mediante el borrador DSpark para acelerar la generación.
- Soporte multilingüe parcial verificado en la evaluación de fidelidad (inglés, griego, alemán), sin listado oficial de idiomas.
- Integración con MLX-VLM, LM Studio y servidor OpenAI-compatible.

## Casos de uso

- Agente de codificación local en Mac: ejecutar pi contra el servidor MLX en localhost con esfuerzo de razonamiento alto para resolver tareas de terminal y parches de código, aprovechando que el adaptador reduce un 38-40% los tokens de salida en tareas resueltas.
- Automatización de tareas de shell: el modelo está entrenado sobre sesiones de terminal y puede encadenar comandos con llamadas a herramientas, adecuado para scripts de mantenimiento y operaciones repetitivas en entornos controlados.
- Asistencia de programación en el IDE o en LM Studio: al cargarse en MLX-VLM y LM Studio, sirve como backend local para autocompletado y explicación de código sin enviar datos a la nube.
- Revisión de parches y análisis de repositorios: con capacidad de razonamiento multi-paso y tool calling, puede inspeccionar archivos, ejecutar pruebas y proponer correcciones en un flujo agéntico.
- Procesamiento de capturas y diagramas: la entrada image-text-to-text permite interpretar imágenes de pantalla o diagramas de arquitectura junto a instrucciones textuales.
- Despliegue en hardware de consumo: con 14,1 GB más 0,64 GB de borrador, cabe en Macs de 32 GB de memoria unificada, lo que habilita prototipado y demos sin GPU dedicada.
- Evaluación de cuantizaciones: sirve como referencia práctica para comparar fidelidad (98,5% de coincidencia en siguiente token, KL 0,0055) frente a la build 4/8 bits en cargas de trabajo reales.

## Benchmarks y rendimiento

Resultados publicados por Harness Hub para el adaptador (modelo bf16 con adaptador servido por vLLM, pi 1.7.0, razonamiento alto, comparación pareada):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2% | 56,9% | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2% | 70,8% | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7% | 70,6% | +3,9 ± 14,5 |
| Tokens de salida en tareas resueltas por ambos, Terminal-Bench 2.1 | 15,8k | 9,8k | −38% |
| Tokens de salida en tareas resueltas por ambos, SWE-bench Pro | 39,2k | 23,6k | −40% |
| Llamadas a herramientas en tareas resueltas por ambos, SWE-bench Pro | 72 | 48 | −33% |

Fidelidad de la cuantización (medida por el autor sobre 12 textos, 256 tokens cada uno, teacher-forced, KL sobre los 64 tokens principales de la referencia):

| Comparación | Mismo siguiente token | KL |
|---|---|---|
| Esta build vs build pi-adapted 4/8 bits | 98,5% | 0,0055 |
| Build LayerFit 3 bits sin adaptador vs build 4/8 bits estándar | 98,4% | 0,0057 |

No se han publicado resultados de benchmarks de esta build cuantizada ejecutándose en MLX en la información disponible.

## Requisitos de hardware

- Memoria: 14,1 GB de pesos principales más 0,64 GB de borrador DSpark; el autor indica Mac de 32 GB para esta build.
- Builds alternativas del mismo autor: 4/8 bits (19,5 GB + 0,64 GB, Mac de 64 GB o más), 4 bits LayerFit (16,5 GB + 0,64 GB, 32 GB o más), 2,5 bits (10,8 GB + 0,64 GB, 24 GB) y 2 bits (9,5 GB + 0,64 GB, 24 GB).
- GPU: orientado a Apple Silicon con memoria unificada; no se documentan requisitos para GPU NVIDIA en esta build.
- Despliegue: MLX-VLM (desde main), servidor `mlx_vlm.server` compatible con OpenAI, LM Studio e inkling2-mlx (MLX-VLM más parser de tool calls de Inkling).
- Decodificación especulativa: se activa añadiendo `--draft-model` con el borrador DSpark.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (pi-adapted LayerFit MLX 3 bits) | 26,4B totales | no disponible | Agente de codificacion en Apple Silicon | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini-pi-adapted-MLX-4-8bit | 26,4B totales | no disponible | Referencia exacta sin perdida de cuantizacion | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit | 26,4B totales | no disponible | Variante mas pequena para 24 GB | Apache 2.0 | Hugging Face, MLX |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales | no disponible | Modelo base sin adaptador pi | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantización a 3 bits introduce divergencia respecto a la referencia: 98,5% de coincidencia en el siguiente token y KL de 0,0055; puede degradar tareas sensibles a precisión.
- El adaptador se entrenó y evaluó con la API `openai-completions`, no con la Responses API; usarlo con otra interfaz puede alterar el comportamiento.
- El adaptador no fue entrenado para esfuerzo de razonamiento `none`; se recomienda mantener `high`.
- Los intervalos de confianza de los benchmarks son amplios según el propio autor; las ganancias de eficiencia son la parte más consistente, no las de precisión.
- No hay listado oficial de idiomas soportados; la cobertura multilingüe solo está verificada de forma parcial en la evaluación de fidelidad.
- No se dispone de longitud de contexto documentada en la información proporcionada.
- Riesgo de alucinación inherente a modelos generativos, especialmente en llamadas a herramientas y comandos de shell; requiere validación en producción.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini, cuya licencia no figura en los datos disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build LayerFit 3 bits sin adaptador: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Build 4 bits LayerFit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Build 2,5 bits LayerFit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Build 2 bits LayerFit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Repositorio del agente pi: https://github.com/earendil-works/pi
- inkling2-mlx (MLX-VLM con parser de tool calls): https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
