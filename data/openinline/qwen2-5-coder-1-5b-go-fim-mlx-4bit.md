# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit es una cuantizacion en 4 bits (formato MLX, group size 64) del checkpoint BF16 OpenInline/Qwen2.5-Coder-1.5B-Go-FIM, un modelo especializado en autocompletado de codigo Go mediante fill-in-the-middle (FIM). Lo desarrolla OpenInline y deriva de Qwen2.5-Coder-1.5B Base de Alibaba, sobre el que se aplico un LoRA de rango 16 (alpha 32) en las proyecciones de atencion de las capas 16 a 27, ya fusionado en este checkpoint.

El modelo resuelve un problema muy concreto: sugerir codigo Go en la posicion del cursor a partir del prefijo y el sufijo del fichero, usando las etiquetas FIM de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`). Esta pensado para integrarse en el editor OpenInline y en cualquier editor compatible con prompts FIM de Qwen. La version 4-bit reduce el peso a 868,6 MB para ejecutarse en Apple Silicon con `mlx-lm`, a costa de una ligera perdida de exactitud frente a la variante 8-bit (60 identificadores cortos recuperados frente a 73 en una comparacion de 96 casos).

Es relevante ahora porque ofrece una alternativa ligera y local para asistentes de codigo en Go sobre hardware de consumo Apple, con licencia Apache 2.0 y un pipeline de validacion documentado por el autor. No obstante, el propio autor advierte de que no debe usarse para ediciones desatendidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivado de Qwen2.5-Coder-1.5B Base) con LoRA fusionado en capas 16-27 |
| Parametros totales | 1.5B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (afine, group size 64); existe variante 8-bit MLX y GGUF |
| Idiomas soportados | No disponible (orientado a codigo Go) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); 868,6 MB de pesos |
| Libreria | mlx-lm |
| Tamano del repo | 1.7 GB |
| Modelo base | OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B Base y anade un adaptador LoRA de rango 16 con alpha 32 aplicado a las proyecciones de atencion de las capas 16 a 27. El adaptador se entrena con 20.000 ejemplos y 320 actualizaciones; el checkpoint seleccionado (G07, step 320) consumio 20.000 ejemplos (305.884 tokens supervisados incluyendo EOS) procedentes de 3.674 proyectos. La composicion del dataset es 18.063 ejemplos de OpenInline-FIM y 1.937 ejemplos retenidos de sumpterc/go-fix-sft. El adaptador se fusiona en el checkpoint BF16 y este se convierte a MLX 4-bit afine con group size 64.

La innovacion tecnica principal es la especializacion en fill-in-the-middle para Go: el modelo recibe prefijo y sufijo separados por las etiquetas FIM de Qwen y genera el fragmento intermedio. La validacion del autor sobre 1.536 huecos de validacion de 219 propietarios de repositorio muestra que G07 mejora 2,34 puntos porcentuales sobre G06 v0.1.0 (intervalo bootstrap pareado al 95%: +0,97 a +3,73 puntos), con una tasa de inserciones exactas del 37,37% frente al 35,03% de G06 y el 29,56% del base Q8.

## Capacidades

- Generacion de codigo Go en modo fill-in-the-middle usando prefijo y sufijo del cursor.
- Autocompletado de identificadores, expresiones y fragmentos de codigo en contexto.
- Soporte de prompts FIM de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`).
- Integracion con el editor OpenInline y otros editores compatibles con prompts FIM de Qwen.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Ejecucion local en Apple Silicon mediante `mlx-lm` con decodificacion en streaming.
- No dispone de tool calling, vision, audio ni modo de razonamiento extendido documentados.

## Casos de uso

- Autocompletado en editor de codigo Go: el modelo recibe el prefijo y el sufijo del fichero alrededor del cursor y sugiere la insercion intermedia; es adecuado porque esta entrenado especificamente en FIM sobre repositorios Go reales.
- Asistente de edicion local en macOS: al ejecutarse con `mlx-lm` y 868,6 MB de pesos, puede correr en un portatil Apple Silicon sin conexion, lo que encaja en flujos de desarrollo con requisitos de privacidad.
- Relleno de expresiones cortas: en la comparacion del autor recupero 60 de 96 identificadores cortos y 75 de 200 huecos naturales, por lo que sirve para sugerencias de una linea que el desarrollador revisa antes de aceptar.
- Prototipado de extensiones de editor: el prompt FIM documentado y el ejemplo con `stream_generate` permiten integrar el modelo en plugins de VS Code, Neovim u otros editores con relativa facilidad.
- Generacion de tests o funciones pequenas a partir de contexto circundante: el modelo completa huecos en ficheros Go existentes, util para rellenar cuerpos de funcion o casos de prueba cuando ya hay estructura alrededor.
- Evaluacion comparativa de cuantizaciones: al existir variantes 4-bit, 8-bit, BF16, LoRA y GGUF del mismo checkpoint, sirve para medir el impacto de la cuantizacion en tareas FIM sobre Go.
- Filtrado previo de sugerencias en pipelines internos: aunque no es apto para ediciones automaticas, puede generar candidatos que un sistema posterior valide (compilacion, tests) antes de aplicarlos.

## Benchmarks y rendimiento

El autor publica dos comparativas propias sobre huecos FIM de Go. La primera, sobre 1.536 huecos de validacion de 219 propietarios, compara el adaptador G07 con G06 y el base Q8:

| Modelo | Inserciones exactas | Tasa exacta | Ofertas visibles |
|---|---:|---:|---:|
| Q8 base | 454 | 29,56% | 1526 |
| Q8 base + G06 | 538 | 35,03% | 1529 |
| Q8 base + G07 | 574 | 37,37% | 1530 |

La segunda comparativa, con el procesador de completado OpenInline 0.10.0 y limite de 128 tokens, incluye la variante MLX-4bit:

| Modelo | Natural /200 | Short /96 | Unwanted /21 (menor mejor) | Supported /144 | Guesses /72 (menor mejor) |
|---|---:|---:|---:|---:|---:|
| Q8 base | 69 | 70 | 3 | 28 | 72 |
| Q8 base + G06 | 77 | 68 | 3 | 20 | 72 |
| Q8 base + G07 | 78 | 72 | 3 | 18 | 72 |
| MLX-4bit | 75 | 60 | 5 | 10 | 72 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Peso del checkpoint 4-bit: 868,6 MB; el repositorio completo ocupa 1,7 GB.
- VRAM/unified memory estimada para inferencia: no disponible de forma explicita; por el tamano de pesos, el modelo cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (M1 o superior) con soporte MLX; no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se documenta soporte CUDA para esta variante MLX (existe variante GGUF para otros entornos).
- Opciones de despliegue: `mlx-lm` con `huggingface_hub` para descarga; variante GGUF disponible para llama.cpp/Ollama; variante BF16 y LoRA para otros backends.
- Latencia y throughput: no disponibles; el autor indica que las mediciones no establecen latencia interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit | 1.5B | No disponible | FIM en Go, 4-bit MLX | Apache 2.0 | Hugging Face (67 descargas) |
| OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit | 1.5B | No disponible | FIM en Go, 8-bit MLX | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16 | 1.5B | No disponible | FIM en Go, BF16 | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF | 1.5B | No disponible | FIM en Go, GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B (base) | 1.5B | No disponible | Codigo general multilingue | Apache 2.0 | Hugging Face |

La variante 4-bit sacrifica exactitud frente a la 8-bit (60 vs 73 identificadores cortos recuperados; 5 vs 3 inserciones no deseadas en 21 casos) a cambio de menor huella de memoria. El autor recomienda la 8-bit cuando la memoria lo permita.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede inventar APIs y endpoints de red, cambiar la semantica del codigo, omitir espacios iniciales, repetir codigo cercano y reproducir texto fuente.
- En todos los casos de informacion ausente del panel de validacion (72/72), el adaptador realizo conjeturas; no debe usarse para ediciones desatendidas.
- La cuantizacion 4-bit reduce la exactitud respecto a 8-bit y BF16; el autor recomienda revisar cada sugerencia.
- Las mediciones del autor no establecen compilacion correcta, aceptacion del usuario ni latencia interactiva.
- En la comparativa BF16 de 1.678 prompts, 41 salidas directas del adaptador y 89 del base coincidieron con una ventana de codigo fuente consumida durante al menos 50 caracteres consecutivos, lo que indica riesgo de reproduccion de codigo fuente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el modelo base Qwen2.5-Coder-1.5B tambien es Apache 2.0.
- El adaptador LoRA original solo es compatible con la arquitectura Base; aplicarlo sobre un checkpoint G07 ya fusionado duplicaria la actualizacion.
- No hay datos publicados sobre sesgos, idiomas soportados ni longitud de contexto.
- La especializacion es exclusivamente Go; el rendimiento en otros lenguajes no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16/tree/v0.2.0
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA/tree/v0.2.0
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit/tree/v0.2.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF/tree/v0.2.0
- Modelo base Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Herramientas de entrenamiento OpenInline: https://github.com/OpenInline/training/tree/fa7225f0d2b5bd62fe83d36ea53ad9a4d04f3617
