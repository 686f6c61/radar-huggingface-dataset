# orangejuicesmith/AETHER-Mythos-1-1.2B

## Resumen

AETHER-Mythos-1-1.2B es un ajuste fino (LoRA) de LiquidAI/LFM2.5-1.2B-Thinking orientado a agentes de programación ("agentic coding") con razonamiento interno explícito. Lo desarrolla el usuario orangejuicesmith y se distribuye en Hugging Face bajo licencia "other". El modelo parte de la arquitectura híbrida LFM2.5 de Liquid AI (1.170.340.608 parámetros) y se entrena con destilación de trazas de agente de Fable 5, es decir, sesiones de razonamiento, llamada a herramienta, observación y verificación.

Su propuesta es reducir el coste de un agente de código local: en lugar de ampliar el corpus web, se destilan trayectorias largas de agente sobre un backbone eficiente pensado para ejecución en dispositivo (portátil, NPU, GPU de consumo). El contexto de entrenamiento llega a 32768 tokens con packing activado, y el modelo mantiene el formato ChatML de LFM2.5 con etiquetas think y llamadas a herramienta mediante tokens propios (`<|tool_call_start|>` / `<|tool_call_end|>`).

Es relevante ahora porque demuestra un patrón de trabajo reproducible con Unsloth y TRL SFT sobre un modelo base pequeño, pero arrastra una advertencia legal importante: una fracción sustancial del señal de entrenamiento proviene de trazas con licencia AGPL-3.0, por lo que no debe considerarse un modelo limpio para uso comercial propietario sin revisión legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 híbrida (familia LiquidAI LFM2.5); detalles internos de capas no disponibles |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens (contexto de entrenamiento, con packing) |
| Tipos de cuantizacion | no disponible en la model card; el autor menciona despliegue vía GGUF / MLX / llama.cpp |
| Idiomas soportados | inglés (en) |
| Licencia | other (base bajo licencia LFM de Liquid AI; datos de entrenamiento con AGPL-3.0) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda el backbone LFM2.5 de Liquid AI, descrito por el autor como una arquitectura híbrida con buen rendimiento en el borde y contexto largo. Sobre ese backbone se aplica un ajuste fino LoRA con r=128 y alpha=256, entrenado con Unsloth y TRL SFT en Modal sobre GPU L40S. La configuración de entrenamiento es: batch efectivo 16, learning rate 8e-05, scheduler cosine, 1.0 época con máximo de 100 pasos, packing activado, optimizador adamw_8bit, gradient checkpointing de Unsloth y semilla 3407.

La mezcla de datos está dominada por trazas de agente y razonamiento en cadena: `fable5_cot` (Glint-Research/Fable-5-traces) con peso 0,65 como señal principal de identidad y trazas de herramienta; `opencode_reasoning` (nvidia/OpenCodeReasoning) con peso 0,18 en formato prompt_completion; `openthoughts_code` (open-thoughts/OpenThoughts-114k) con peso 0,10; y `open_r1_codeforces` (open-r1/codeforces-cots) con peso 0,07. La innovación técnica destacable no es arquitectónica sino de método: destilar trayectorias largas de agente (pensar, llamar a herramienta, observar, verificar) en un modelo de 1,2B en lugar de escalar el corpus de texto general.

## Capacidades

- Generación de texto en inglés con razonamiento interno explícito mediante etiquetas think antes de la respuesta final.
- Programación y tareas de código: el entrenamiento incluye OpenCodeReasoning, OpenThoughts-114k y Codeforces CoT.
- Llamada a herramientas (tool calling) con tokens específicos de LFM: `<|tool_call_start|>[tool_name(arg="value")]<|tool_call_end|>`.
- Comportamiento de agente: planificación, ejecución de bucles de herramienta (shell, editar, leer, escribir) y verificación antes de aplicar cambios.
- Razonamiento multi-paso orientado a depuración y verificación de resultados.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- No se declaran capacidades de visión, audio ni modo de pensamiento configurable más allá de las etiquetas think del template.

## Casos de uso

- Agente de código local en portátil: con 1,2B parámetros y cuantización GGUF/MLX, el modelo cabe en memoria de un equipo de consumo y puede ejecutar bucles de herramienta sobre un repositorio local sin depender de la nube.
- Asistente de edición en IDE: el modelo puede recibir el estado de un fichero, planificar el cambio con etiquetas think y emitir una llamada de herramienta de edición, lo que encaja con flujos de autocompletado asistido y refactorización.
- Depuración guiada por tests: dado un fallo y la salida de una suite de pruebas, el modelo puede razonar sobre la causa y proponer una edición concreta antes de volver a ejecutar los tests, aprovechando el entrenamiento en trazas de verificación.
- Automatización de tareas de shell en entornos de desarrollo: el formato de tool calling permite invocar comandos de lectura y escritura con argumentos estructurados, útil para scripts de mantenimiento de repositorios.
- Generación de soluciones de programación competitiva: el peso 0,07 de Codeforces CoT aporta señal para problemas algorítmicos con razonamiento previo a la respuesta.
- Evaluación de pipelines de destilación: el modelo sirve como referencia reproducible para estudiar cómo trazas de agente de un modelo grande se transfieren a un backbone de 1,2B con LoRA.
- Prototipado en dispositivos con NPU: el autor lo orienta a despliegues en el borde, donde el coste de VRAM y la latencia son críticos frente a modelos de 7B o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1.170.340.608 parámetros, en FP16/BF16 se sitúa en torno a 2,3 GB de pesos (el repositorio ocupa 2,3 GB); en cuantizaciones de 8 bits o 4 bits el requisito baja aproximadamente a 1,2 GB y 0,6-0,7 GB respectivamente, aunque el autor no publica cifras oficiales.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una L40S; para inferencia no se especifica hardware objetivo.
- GPU de consumo: por tamaño, es compatible con GPUs de consumo con 6-8 GB o más en cuantización de 8/4 bits, y con equipos sin GPU dedicada mediante llama.cpp o MLX en Apple Silicon.
- Opciones de despliegue: transformers (librería declarada), GGUF, MLX y llama.cpp según la model card; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AETHER-Mythos-1-1.2B | 1,17B | 32768 (entrenamiento) | Agente de código con razonamiento, destilado de trazas Fable 5 | other (base LFM; datos AGPL-3.0) | Hugging Face, 13 descargas |
| LiquidAI/LFM2.5-1.2B-Thinking | 1,2B (familia) | no disponible en esta ficha | Modelo base de razonamiento de Liquid AI | Licencia LFM de Liquid AI | Hugging Face |
| Modelos de código de 1-2B de la familia Qwen o CodeLlama | no disponible | no disponible | Generación de código general | no disponible | no disponible |

La comparación con alternativas concretas no está respaldada por datos de benchmarks en la información proporcionada; la única referencia directa es el modelo base LiquidAI/LFM2.5-1.2B-Thinking, del que hereda arquitectura, tokenizador y plantilla de chat.

## Limitaciones y advertencias

- Licencia y copyleft: una fracción sustancial del señal de entrenamiento procede de `Glint-Research/Fable-5-traces`, publicada bajo AGPL-3.0. El propio autor advierte de que distribuir pesos derivados de datos AGPL puede activar obligaciones de copyleft fuerte, incluida la divulgación de código fuente en uso en red según algunas interpretaciones. No debe tratarse como un modelo limpio Apache/MIT.
- Licencia base: el modelo base LiquidAI/LFM2.5-1.2B-Thinking sigue bajo los términos de la licencia LFM de Liquid AI, que hay que revisar por separado.
- Alucinación: el autor advierte de que modelos pequeños pueden inventar APIs, estado de ficheros o resultados de tests; es obligatorio verificar las salidas en cualquier flujo automatizado.
- Sesgos de datos: al destilarse de trazas de agente, puede heredar esquemas de herramienta y convenciones de rutas del dataset de origen.
- Truncamiento: las filas de contexto del JSONL fusionado de Fable-5 pueden estar truncadas en el origen, lo que afecta a la calidad de ejemplos largos.
- Idioma: solo inglés declarado; no hay soporte multilingüe documentado.
- Uso previsto restringido: el autor desaconseja operación autónoma sin supervisión humana en sistemas de producción, decisiones de alto riesgo y generación de malware o contenido no permitido.
- Madurez: el repositorio tiene 13 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/orangejuicesmith/AETHER-Mythos-1-1.2B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Dataset principal de trazas: https://huggingface.co/datasets/Glint-Research/Fable-5-traces
- Dataset complementario: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset complementario: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset complementario: https://huggingface.co/datasets/open-r1/codeforces-cots
- Citación en la model card (URL alternativa): https://huggingface.co/enosislabs/AETHER-Mythos-1-1.2B
