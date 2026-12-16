# OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA es un adaptador LoRA (PEFT) de 17,3 MB que convierte el modelo base Qwen2.5-Coder-7B en un asistente especializado en autocompletado de codigo Go mediante la tarea de fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto de herramientas de edicion asistida por IA, y esta disenado para integrarse en el editor OpenInline y en cualquier otro que soporte prompts FIM con las etiquetas especiales de la familia Qwen.

El adaptador no es un modelo autonomo: requiere cargar el Qwen2.5-Coder-7B Base original y aplicar encima los factores LoRA, que modifican unicamente las proyecciones de atencion de las capas 16 a 27 con rango 16 y alpha 32. Su relevancia radica en que permite activar y desactivar la capacidad de completado Go sin duplicar el coste de almacenamiento ni de inferencia del modelo base, y en que se publica con un proceso de validacion medido sobre 1.536 huecos de codigo real de 219 propietarios de repositorios.

La version actual es la v0.2.0, con 24 descargas y licencia Apache 2.0, publicada en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con adaptador LoRA sobre proyecciones de atencion de capas 16-27 |
| Parametros totales | No disponible (adaptador de 17,3 MB; el modelo base Qwen2.5-Coder-7B tiene 7.000 millones aproximadamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador LoRA en safetensors; variantes publicadas del proyecto en BF16, MLX-8bit, MLX-4bit y GGUF |
| Idiomas soportados | No disponibles (especializado en codigo Go) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); variantes GGUF y MLX en repositorios hermanos |

## Arquitectura y entrenamiento

El adaptador aplica factores LoRA de rango 16 y alpha 32 en FP32 sobre las proyecciones de atencion de las capas 16 a 27 de Qwen2.5-Coder-7B Base. El entrenamiento se realizo con un esquema de 20.000 ejemplos y 320 actualizaciones; el checkpoint seleccionado (G07, paso 240) consumio 15.016 ejemplos (229.458 tokens supervisados, incluido EOS) procedentes de 3.406 proyectos. La composicion del dataset fue de 13.533 ejemplos de OpenInline-FIM y 1.483 ejemplos retenidos de Go Fix SFT (sumpterc/go-fix-sft).

La tarea objetivo es fill-in-the-middle: dado un prefijo y un sufijo de codigo Go separados por el cursor, el modelo genera la insercion intermedia usando las etiquetas especiales de Qwen (fim_prefix, fim_suffix y fim_middle). La validacion se hizo con generacion serial greedy y el procesador de completado de OpenInline 0.7.0, y se verifico que la reproduccion de los mismos flujos con OpenInline 0.10.0 produce inserciones visibles identicas. El adaptador debe montarse sobre el modelo Base original y no sobre un checkpoint G07 ya fusionado, ya que se aplicaria la actualizacion dos veces.

## Capacidades

- Autocompletado de codigo Go en la posicion del cursor mediante prompts fill-in-the-middle.
- Generacion de expresiones, identificadores y fragmentos cortos de codigo Go a partir del contexto circundante.
- Soporte de inserciones con espacios en blanco significativos (por ejemplo, un espacio inicial antes de un operando).
- Compatibilidad con editores que implementen prompts FIM de la familia Qwen.
- Capacidades heredadas del modelo base Qwen2.5-Coder-7B (generacion de texto y codigo en otros lenguajes), aunque el adaptador esta especializado en Go.
- No dispone de tool calling, modo thinking, vision ni audio especificos del adaptador.
- No se documenta soporte multilingue adicional mas alla del codigo Go.

## Casos de uso

- Autocompletado en el editor OpenInline: el adaptador se carga sobre Qwen2.5-Coder-7B Base y sugiere la expresion que falta en el cursor a partir del prefijo y el sufijo del fichero Go, con inserciones de pocos tokens (max_new_tokens bajo) y decodificacion greedy.
- Asistentes de edicion para repositorios Go: con 229.458 tokens supervisados de 3.406 proyectos, el adaptador ha visto patrones de codigo real de distintos propietarios, lo que lo hace util para sugerir lineas en proyectos con convenciones habituales de Go.
- Completado de funciones incompletas: el ejemplo de la model card muestra como completar el segundo operando de una suma (`return a +` con sufijo `\n}\n`) generando `' b'`, un caso tipico de asistencia en tiempo real.
- Integracion en pipelines de revision de codigo: el modelo puede proponer correcciones o fragmentos en huecos detectados por herramientas de analisis estatico, siempre con revision humana, dado que el autor advierte de que puede inventar APIs y endpoints.
- Prototipado y formacion: util para entornos donde se quiere un completado Go ligero sin desplegar un modelo de 7B adicional, ya que el adaptador ocupa 17,3 MB y se puede activar o desactivar sobre el base.
- Evaluacion comparativa de adaptadores FIM: el proyecto publica metricas de exactitud sobre 1.536 huecos de validacion, lo que permite usar el adaptador como referencia en experimentos de investigacion sobre completado de codigo.
- Despliegue en editores con soporte Qwen FIM: cualquier editor que use las etiquetas fim_prefix, fim_suffix y fim_middle puede beneficiarse del adaptador sin cambios en el modelo base.

## Benchmarks y rendimiento

El autor publica dos tablas de validacion. La primera compara el adaptador G07 con el base Q8 y con G06 sobre 1.536 huecos de validacion de 219 propietarios de repositorios:

| Modelo | Inserciones exactas | Tasa exacta | Ofertas visibles |
|---|---:|---:|---:|
| Q8 base | 594 | 38,67% | 1529 |
| Q8 base + G06 | 665 | 43,29% | 1533 |
| Q8 base + G07 | 710 | 46,22% | 1534 |

G07 gana 2,93 puntos porcentuales sobre G06 (intervalo bootstrap pareado al 95% de +1,59 a +4,27 puntos).

La segunda tabla, con el procesador OpenInline 0.10.0 y limite de 128 tokens, cubre 200 propietarios, 96 mascaras de identificadores cortos y casos controlados:

| Modelo | Natural /200 | Short /96 | Unwanted /21 (menor es mejor) | Supported /144 | Guesses /72 (menor es mejor) |
|---|---:|---:|---:|---:|---:|
| Q8 base | 81 | 80 | 2 | 66 | 72 |
| Q8 base + G06 | 89 | 84 | 1 | 63 | 72 |
| Q8 base + G07 | 89 | 85 | 0 | 56 | 72 |

El autor advierte de que estas cifras no establecen compilacion, aceptacion del usuario ni latencia interactiva, y de que el adaptador adivino en todos los casos de informacion ausente del panel (72 de 72).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 17,3 MB; el modelo base Qwen2.5-Coder-7B en BF16 requiere aproximadamente 14-16 GB de VRAM, y en cuantizacion 8-bit o 4-bit (variantes MLX y GGUF publicadas) baja a rangos de 8 GB y 4-6 GB respectivamente.
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 a mayor throughput; RTX 4090 o RTX 3090 para BF16 en consumer; RTX 4070 o inferiores con cuantizacion 4-bit.
- Cabe en GPU consumer: si, en RTX 4090/3090 con BF16 y en GPUs de 8 GB o menos con cuantizacion 8-bit o 4-bit.
- Opciones de despliegue: transformers con peft (ejemplo oficial de la model card), vLLM con soporte LoRA, llama.cpp y Ollama mediante las variantes GGUF, y MLX en Apple Silicon con las variantes MLX-8bit y MLX-4bit.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card indica explicitamente que las mediciones no establecen latencia interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA (G07) | Adaptador 17,3 MB sobre base 7B | No disponible | 46,22% exactas en 1.536 huecos Go | Apache 2.0 | Hugging Face, variantes BF16/MLX/GGUF |
| OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA (G06, v0.1.0-rc1) | Adaptador sobre base 7B | No disponible | 43,29% exactas en el mismo panel | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B Base | 7B | No disponible en la informacion | 38,67% exactas en el mismo panel | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros adaptadores FIM de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte de que el modelo puede inventar APIs y endpoints de red, cambiar la semantica del codigo, omitir un espacio inicial, repetir codigo cercano y reproducir texto fuente.
- Adivina en todos los casos de informacion ausente del panel de validacion (72 de 72), por lo que no debe usarse para ediciones desatendidas.
- Requiere revision humana: la model card pide revisar cada sugerencia y comprobar identificadores, URLs, espacios en blanco y flujo de control antes de aceptarla.
- Incompatibilidad: no debe montarse sobre un checkpoint G07 ya fusionado (aplicaria la actualizacion dos veces) ni sobre modelos instruct o adaptadores de otro tamano.
- Alcance limitado: especializado en codigo Go y en la tarea FIM; no se documentan capacidades multilingues ni de otros dominios.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-Coder-7B tiene su propia licencia que debe verificarse por separado.
- Las metricas publicadas no establecen compilacion, aceptacion del usuario ni latencia interactiva.
- Idiomas soportados no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16/tree/v0.2.0
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit/tree/v0.2.0
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit/tree/v0.2.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF/tree/v0.2.0
- Version anterior G06: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA/tree/v0.1.0-rc1
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Herramientas de entrenamiento: https://github.com/OpenInline/training/tree/fa7225f0d2b5bd62fe83d36ea53ad9a4d04f3617
