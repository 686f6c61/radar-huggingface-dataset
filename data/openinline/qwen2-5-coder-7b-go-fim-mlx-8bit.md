# OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit es un checkpoint cuantizado en 8 bits (formato MLX) derivado de un ajuste fino LoRA sobre Qwen2.5-Coder-7B Base, especializado en completado de codigo Go mediante prompts de tipo fill-in-the-middle (FIM). Lo publica el usuario OpenInline y esta pensado para ejecucion local en Apple Silicon (chips M-series), integrandose en editores que soporten prompts FIM de la familia Qwen.

El modelo recibe un prefijo y un sufijo de codigo Go separados por el cursor y predice el fragmento intermedio. La version 8-bit ocupa 8,09 GB de pesos y se distribuye como checkpoint MLX autonomo con el adaptador LoRA ya fusionado, por lo que no requiere cargar el adaptador por separado. Su relevancia practica radica en ofrecer una alternativa ligera y de licencia Apache 2.0 para autocompletado de Go en local, sin depender de APIs externas.

El entrenamiento se realizo con 15.016 ejemplos (229.458 tokens supervisados) procedentes de 3.406 proyectos, combinando el dataset OpenInline-FIM y una seleccion de Go Fix SFT. No se dispone de informacion sobre la longitud de contexto nativa declarada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, base Qwen2.5-Coder-7B Base) |
| Parametros totales | no disponible (identificador 7B; el recuento de parametros del repo figura sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (affine, group size 64) en MLX; existen variantes BF16, MLX-4bit y GGUF publicadas por el mismo autor |
| Idiomas soportados | no disponible (especializado en codigo Go; prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8,09 GB de pesos; repo de 16,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B Base, un transformer decoder-only de la familia Qwen2. Sobre el se aplico un LoRA de rango 16 (alpha 32) unicamente en las proyecciones de atencion de las capas 16 a 27. El adaptador se fusiono en los pesos BF16 y posteriormente se convirtio a MLX affine 8-bit con group size 64. El entrenamiento incluyo 20.000 ejemplos y 320 actualizaciones; el checkpoint seleccionado (G07, step 240) consumio 15.016 ejemplos (229.458 tokens supervisados incluyendo EOS) de 3.406 proyectos, con 13.533 ejemplos de OpenInline-FIM y 1.483 de Go Fix SFT.

La especializacion es estrictamente FIM: el modelo usa las etiquetas especiales de Qwen para fill-in-the-middle (prefijo, sufijo y hueco intermedio) y genera el fragmento que falta en la posicion del cursor. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa. El autor advierte que el adaptador debe aplicarse sobre la arquitectura Base original; aplicarlo sobre un checkpoint G07 autonomo duplicaria la actualizacion.

## Capacidades

- Completado de codigo Go en modo fill-in-the-middle usando prefijo y sufijo alrededor del cursor.
- Generacion de expresiones, identificadores y fragmentos cortos de codigo Go (la validacion usa un limite de 128 tokens).
- Integracion con el procesador de completado de OpenInline (versiones 0.7.0 y 0.10.0 verificadas) y con editores que soporten prompts FIM de Qwen.
- Inferencia local en Apple Silicon mediante la libreria `mlx-lm`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; el foco declarado es codigo Go.

## Casos de uso

- Autocompletado en el editor para desarrolladores Go en macOS: el modelo recibe el prefijo y el sufijo del buffer y sugiere la insercion en el cursor, ejecutandose en local con MLX sobre Apple Silicon sin enviar codigo a servicios externos.
- Relleno de huecos en refactorizaciones: al mover o extraer bloques de codigo, el modelo completa la expresion o sentencia que falta entre el codigo previo y el posterior.
- Generacion de lineas cortas en pruebas unitarias: util para completar llamadas, literales o aserciones en ficheros de test Go con contexto inmediato.
- Asistencia en entornos sin conectividad o con requisitos de privacidad: al ser un checkpoint local de 8,09 GB y licencia Apache 2.0, puede desplegarse en estaciones de trabajo aisladas.
- Integracion en pipelines de revision asistida: el modelo puede generar candidatos de insercion que luego se validan con `go build` o `go vet` antes de aceptarse, aunque el autor recomienda revision humana.
- Prototipado de herramientas de edicion propias: el formato FIM documentado (etiquetas de prefijo, sufijo y hueco) permite construir extensiones de editor o scripts de completado con `mlx-lm`.
- Evaluacion comparativa de adaptadores: sirve como referencia cuantizada para medir tasas de insercion exacta frente a las variantes BF16, 4-bit o GGUF del mismo autor.

## Benchmarks y rendimiento

Los datos publicados corresponden a comparaciones internas del adaptador, no a benchmarks estandar (MMLU, HumanEval, GSM8K). Se midieron sobre 1.536 huecos de validacion de 219 propietarios de repositorios, con generacion greedy y el procesador OpenInline 0.7.0:

| Modelo | Inserciones exactas | Tasa exacta | Ofertas visibles |
|---|---:|---:|---:|
| Q8 base | 594 | 38,67% | 1529 |
| Q8 base + G06 | 665 | 43,29% | 1533 |
| Q8 base + G07 | 710 | 46,22% | 1534 |

El adaptador G07 mejora 2,93 puntos porcentuales sobre G06 (intervalo bootstrap pareado del 95%: +1,59 a +4,27 puntos). En una comprobacion de formato con 128 tokens maximos (200 propietarios, 96 mascaras de identificadores cortos y casos controlados), la variante MLX-8bit obtuvo 89/200 en huecos naturales, 85/96 en identificadores cortos, 0/21 de texto no deseado en cursores intactos, 55/144 de respuestas respaldadas por evidencia y 72/72 de conjeturas cuando faltaba informacion. El autor senala que estas cifras no establecen compilacion, aceptacion del usuario ni latencia interactiva.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos 8-bit ocupan 8,09 GB; con overhead de runtime y cache KV se recomienda al menos 10-12 GB de memoria unificada.
- Orientado a Apple Silicon (M-series) por el formato MLX; no se documenta soporte nativo en GPU NVIDIA.
- En Apple Silicon cabe en equipos con 16 GB o mas de memoria unificada (M1/M2/M3/M4 en configuraciones de 16 GB o superiores); en equipos de 8 GB el margen es muy ajustado.
- Opciones de despliegue: `mlx-lm` (libreria declarada) para el checkpoint MLX-8bit; el autor publica tambien variantes GGUF (compatible con llama.cpp/Ollama) y MLX-4bit para equipos con menos memoria.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit | 7B (no verificado) | no disponible | FIM en Go, cuantizado MLX 8-bit | Apache 2.0 | Hugging Face (55 descargas) |
| OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16 | 7B (no verificado) | no disponible | FIM en Go, precision completa | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit | 7B (no verificado) | no disponible | FIM en Go, cuantizado MLX 4-bit | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF | 7B (no verificado) | no disponible | FIM en Go, formato GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B (Base) | 7B | no disponible en esta ficha | Modelo general de codigo, sin ajuste FIM para Go | Apache 2.0 (segun el modelo base referenciado) | Hugging Face |

Las variantes del mismo autor comparten arquitectura y adaptador; difieren en el formato y la precision de pesos, por lo que la eleccion depende del hardware y del presupuesto de memoria. Frente al modelo base de Qwen, este checkpoint incorpora el ajuste especifico para FIM en Go.

## Limitaciones y advertencias

- El autor advierte que el modelo puede inventar APIs y endpoints de red, cambiar la semantica del codigo, omitir un espacio inicial, repetir codigo cercano y reproducir texto fuente; hay que revisar identificadores, URLs, espacios en blanco y flujo de control antes de aceptar cualquier sugerencia.
- En el panel de casos con informacion ausente, el adaptador conjeturo en el 100% de los casos (72/72); no debe usarse para ediciones desatendidas.
- En una comprobacion BF16 separada de 1.678 prompts por modelo, 42 salidas directas del adaptador y 58 del base coincidieron con una ventana de fuente consumida durante al menos 50 tokens consecutivos o 40 unidades lexicas; todas las coincidencias largas del adaptador ocurrieron en prompts derivados del entrenamiento. Estas cifras no estiman una tasa real de extraccion.
- Las mediciones publicadas no establecen compilacion correcta, aceptacion del usuario ni latencia interactiva.
- No se dispone de informacion sobre sesgos, longitud de contexto efectiva ni rendimiento fuera de Go.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion y las del modelo base Qwen2.5-Coder-7B.
- El adaptador es incompatible con modelos instruct y con adaptadores de otros tamanos; aplicarlo sobre un checkpoint G07 autonomo duplica la actualizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16/tree/v0.2.0
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA/tree/v0.2.0
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit/tree/v0.2.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF/tree/v0.2.0
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Herramientas de entrenamiento: https://github.com/OpenInline/training/tree/fa7225f0d2b5bd62fe83d36ea53ad9a4d04f3617
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Modelo base Qwen2.5-Coder-7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
