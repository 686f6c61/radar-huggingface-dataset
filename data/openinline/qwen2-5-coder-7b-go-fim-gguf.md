# OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF

## Resumen

OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF es un modelo de generacion de codigo especializado en rellenar huecos (fill-in-the-middle, FIM) en proyectos Go, publicado por OpenInline como cuantizacion GGUF de su checkpoint BF16 Qwen2.5-Coder-7B-Go-FIM-BF16. Se construye sobre Qwen2.5-Coder-7B Base mediante un adaptador LoRA de rango 16 (alpha 32) entrenado sobre las proyecciones de atencion de las capas 16 a 27, y esta disenado para editores y asistentes que soportan prompts FIM de Qwen (etiquetas fim_prefix, fim_suffix y fim_middle).

El modelo resuelve el caso concreto de sugerir codigo Go en la posicion del cursor a partir del prefijo y el sufijo del archivo abierto. La version v0.2.0 incluye pesos ya fusionados con el adaptador, con 12,78 GB de pesos en el repositorio GGUF, y ofrece dos cuantizaciones independientes: Q8_0 para mayor precision y Q4_K_M para menor consumo de memoria. Es relevante porque los modelos generalistas de codigo rinden peor en FIM sobre un lenguaje concreto, y este checkpoint reporta una mejora medida de 2,93 puntos porcentuales en tasa de insercion exacta frente a su version anterior G06.

El modelo tiene 7.615.616.512 parametros (aproximadamente 7,6 mil millones), licencia Apache 2.0 y se distribuye en formato GGUF para su uso con llama.cpp. El contexto y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-Coder-7B Base con adaptador LoRA fusionado (rango 16, alpha 32, proyecciones de atencion de capas 16-27) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivado de BF16; tambien existen MLX-8bit, MLX-4bit y LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B Base y aplica un adaptador LoRA de rango 16 con alpha 32 unicamente sobre las proyecciones de atencion de las capas 16 a 27. El adaptador se fusiona en el checkpoint BF16 y posteriormente se convierte a GGUF, cuantizando de forma independiente a Q8_0 y Q4_K_M. El prompt sigue el formato FIM de Qwen con las etiquetas fim_prefix, fim_suffix y fim_middle, y el modelo genera la insercion correspondiente al hueco entre prefijo y sufijo.

El entrenamiento utilizo un calendario de 20.000 ejemplos y 320 actualizaciones. El checkpoint seleccionado (G07, paso 240) consumio 15.016 ejemplos (229.458 tokens supervisados, incluido EOS) procedentes de 3.406 proyectos: 13.533 ejemplos del dataset OpenInline-FIM y 1.483 ejemplos retenidos de Go Fix SFT. La seleccion se hizo sobre un panel de desarrollo separado, con 1.536 huecos de validacion de 219 propietarios de repositorio, y la comparacion frente a G06 v0.1.0-rc1 reporto una ganancia de 2,93 puntos porcentuales en tasa de insercion exacta (intervalo bootstrap pareado por propietario del 95%: +1,59 a +4,27 puntos), usando base MLX 8-bit, generacion serial greedy y el procesador de completado OpenInline 0.7.0. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de codigo Go en modo fill-in-the-middle: completa una expresion o bloque a partir del prefijo y el sufijo del archivo.
- Soporte de prompts FIM de Qwen mediante las etiquetas fim_prefix, fim_suffix y fim_middle.
- Integracion con editores que implementan el procesador de completado de OpenInline (versiones 0.7.0 y 0.10.0 verificadas).
- Generacion de texto conversacional segun los metadatos del pipeline (text-generation, conversational), aunque el uso principal documentado es FIM.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado en el editor para proyectos Go: el modelo recibe el prefijo y el sufijo del archivo y sugiere la insercion en la posicion del cursor, integrándose en editores que soportan prompts FIM de Qwen como OpenInline. Es adecuado porque el adaptador esta entrenado especificamente sobre huecos reales de repositorios Go.
- Asistente de refactorizacion local: al reescribir una funcion, el modelo puede proponer el cuerpo intermedio entre la firma y el cierre a partir del contexto circundante, util en tareas de extraccion de funciones o reordenacion de bloques.
- Generacion de tests unitarios en Go: dado un archivo de test con un hueco entre la declaracion de la funcion de test y el cierre, el modelo propone las aserciones y llamadas necesarias.
- Completado de expresiones y operandos: el ejemplo oficial pide el segundo operando de una suma (return a + ...), un caso frecuente en edicion interactiva donde la latencia importa y la insercion debe respetar el espacio en blanco.
- Integracion en pipelines de revision de codigo asistida: el modelo puede sugerir correcciones sobre huecos marcados en parches, aunque el autor advierte explicitamente que no debe usarse para ediciones desatendidas.
- Prototipado de APIs internas en Go: el modelo propone llamadas y firmas coherentes con el contexto del repositorio, util para explorar alternativas antes de revisar manualmente identificadores y control de flujo.
- Despliegue en estaciones de trabajo con recursos limitados: la cuantizacion Q4_K_M reduce el peso a un tamano manejable para inferencia local con llama.cpp, adecuada para equipos de desarrollo sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica dos evaluaciones propias de FIM sobre huecos de validacion, no benchmarks estandar como MMLU o HumanEval.

Comparacion de adaptadores sobre 1.536 huecos de validacion (219 propietarios de repositorio, base MLX 8-bit, generacion greedy serial):

| Modelo | Inserciones exactas | Tasa exacta | Ofertas visibles |
|---|---:|---:|---:|
| Q8 base | 594 | 38,67% | 1529 |
| Q8 base + G06 | 665 | 43,29% | 1533 |
| Q8 base + G07 | 710 | 46,22% | 1534 |

Comprobacion de formato con el procesador OpenInline 0.10.0 y limite de 128 tokens (un hueco natural por propietario en una muestra de 200 propietarios, 96 mascaras de identificadores cortos y casos de desarrollo controlados):

| Modelo | Natural /200 | Corto /96 | No deseadas /21 (menor mejor) | Con evidencia /144 | Adivinanzas /72 (menor mejor) |
|---|---:|---:|---:|---:|---:|
| Q8 base | 81 | 80 | 2 | 66 | 72 |
| Q8 base + G06 | 89 | 84 | 1 | 63 | 72 |
| Q8 base + G07 | 89 | 85 | 0 | 56 | 72 |
| Q8_0 | 89 | 84 | 0 | 53 | 72 |
| Q4_K_M | 95 | 86 | 0 | 54 | 72 |

El autor advierte que estas cifras no establecen compilacion, aceptacion por el usuario ni latencia interactiva, y que la precision y el runtime pueden cambiar una insercion. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 25,6 GB en total y la model card indica 12,78 GB de pesos en la version v0.2.0. Con Q8_0 el peso ronda los 8 GB (7,6 mil millones de parametros a 8 bits) y con Q4_K_M alrededor de 4-5 GB, mas la memoria de contexto y el overhead de llama.cpp.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con 8-10 GB de VRAM es suficiente para Q4_K_M y una con 12-16 GB para Q8_0.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o mas con Q4_K_M y de 12 GB o mas con Q8_0, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: llama.cpp (llama-completion, con --no-conversation y --temp 0 en el ejemplo oficial); tambien existen variantes MLX-8bit y MLX-4bit para Apple Silicon y el adaptador LoRA original.
- Latencia y throughput: no disponibles. El autor indica que las mediciones de validacion no establecen latencia interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF | 7,6 mil millones | no disponible | FIM especializado en Go | Apache 2.0 | GGUF, BF16, MLX-8bit, MLX-4bit, LoRA |
| Qwen/Qwen2.5-Coder-7B Base | 7,6 mil millones | no disponible | Codigo generalista multilingue | Qwen license | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA (G06 v0.1.0-rc1) | 7,6 mil millones (adaptador) | no disponible | FIM en Go, version anterior | Apache 2.0 | LoRA sobre base Qwen2.5-Coder-7B |

La ventaja del modelo frente a Qwen2.5-Coder-7B Base es la especializacion en huecos FIM de Go, con una tasa de insercion exacta del 46,22% frente al 38,67% del base en el panel de validacion del autor. Frente a la version G06, la ganancia es de 2,93 puntos porcentuales. La licencia Apache 2.0 es mas permisiva que la licencia Qwen del modelo base, aunque el autor recuerda que los materiales upstream conservan sus propios terminos.

## Limitaciones y advertencias

- El adaptador adivino en todos los casos de informacion ausente del panel evaluado (72 de 72), por lo que no debe usarse para ediciones desatendidas.
- Riesgo de inventar APIs y endpoints de red, cambiar la semantica del codigo, omitir espacios iniciales, repetir codigo cercano y reproducir texto fuente.
- En la comprobacion BF16 de 1.678 prompts por modelo, 42 salidas directas del adaptador y 58 del base coincidieron con una ventana fuente consumida durante al menos 50 tokens consecutivos o 40 unidades lexicas; todas las coincidencias largas del adaptador ocurrieron en prompts derivados del entrenamiento. El autor advierte que estas cifras no estiman una tasa real de extraccion ni garantizan originalidad.
- El modelo esta disenado para FIM en Go; no hay evidencia en la informacion disponible de buen rendimiento en otros lenguajes o en tareas generales.
- Las mediciones de validacion no establecen compilacion, aceptacion del usuario ni latencia interactiva; se recomienda revisar cada sugerencia.
- No se documentan sesgos conocidos, restricciones de contexto ni limitaciones de idioma en la informacion proporcionada.
- La licencia Apache 2.0 aplica al modelo, pero los materiales upstream (Qwen2.5-Coder-7B) conservan sus propios terminos; consultar QWEN-LICENSE, NOTICE y TRAINING-CREDITS.txt.
- No adjuntar el adaptador LoRA a un checkpoint G07 independiente, ya que aplicaria la actualizacion dos veces; los adaptadores de otros tamanos son incompatibles.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF
- Checkpoint BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16/tree/v0.2.0
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA/tree/v0.2.0
- Version anterior LoRA G06: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA/tree/v0.1.0-rc1
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit/tree/v0.2.0
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit/tree/v0.2.0
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Modelo base Qwen2.5-Coder-7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Herramientas de entrenamiento OpenInline: https://github.com/OpenInline/training/tree/fa7225f0d2b5bd62fe83d36ea53ad9a4d04f3617
- Contacto: models@openinline.dev
