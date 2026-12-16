# OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit

## Resumen
OpenInline Go FIM 7B MLX-4bit es un checkpoint cuantizado en 4 bits (afinidad MLX, group size 64) de un modelo Qwen2.5-Coder-7B Base ajustado por OpenInline para autocompletado de codigo Go en formato fill-in-the-middle (FIM). El modelo recibe un prefijo y un sufijo del fichero fuente y sugiere la insercion en la posicion del cursor, con soporte para los tokens especiales `fim_prefix`, `fim_suffix` y `fim_middle` de la familia Qwen.

El ajuste se realizo con LoRA de rango 16 (alpha 32) sobre las proyecciones de atencion de las capas 16 a 27 del modelo base, y posteriormente se fusiono y convirtio a 4 bits para reducir el uso de memoria en Apple Silicon. El checkpoint ocupa unos 4,28 GB de pesos y esta pensado para editores como OpenInline que emiten prompts FIM compatibles con Qwen.

Su relevancia radica en que ofrece una alternativa ligera y ejecutable en local para asistencia de codigo Go, con una validacion publicada sobre 1.536 huecos de validacion de 219 propietarios de repositorios y una comparativa frente a versiones anteriores del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con LoRA fusionado sobre capas 16-27 |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine MLX con group size 64 (tambien existe version MLX-8bit y GGUF) |
| Idiomas soportados | No disponible (orientado a codigo Go; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-Coder-7B Base, un transformer decoder-only de la familia Qwen2. Sobre el se entreno un adaptador LoRA de rango 16 y alpha 32 aplicado exclusivamente a las proyecciones de atencion de las capas 16 a 27. El adaptador se fusiono en el modelo base y el resultado se convirtio a 4 bits affine de MLX con group size 64. El checkpoint publicado corresponde a la version v0.2.0 (etiqueta G07) y ocupa 4,28 GB de pesos.

El entrenamiento utilizo un esquema de 20.000 ejemplos y 320 actualizaciones. El checkpoint seleccionado consumio 15.016 ejemplos (229.458 tokens supervisados, incluido EOS) procedentes de 3.406 proyectos: 13.533 ejemplos de OpenInline-FIM y 1.483 ejemplos retenidos de Go Fix SFT. La seleccion del paso 240 se realizo sobre un panel de desarrollo separado. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre tareas FIM y correccion de codigo Go.

## Capacidades
- Autocompletado de codigo Go en formato fill-in-the-middle mediante los tokens especiales de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`).
- Generacion de inserciones en la posicion del cursor a partir del prefijo y el sufijo del fichero.
- Sugerencia de expresiones, identificadores y fragmentos de codigo Go coherentes con el contexto circundante.
- Capacidad de generar codigo en otros lenguajes heredada del modelo base Qwen2.5-Coder-7B, aunque el ajuste esta orientado a Go.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la informacion disponible.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues de lenguaje natural: no disponibles en la informacion proporcionada.

## Casos de uso
- Autocompletado en editores tipo VS Code o Neovim: el modelo recibe el prefijo y el sufijo del fichero Go y devuelve la insercion en el cursor; es adecuado porque el formato FIM de Qwen esta soportado de forma nativa por el checkpoint y por el procesador de completado de OpenInline.
- Asistencia local en Apple Silicon: al ocupar 4,28 GB de pesos en 4 bits, puede ejecutarse en portatiles Mac con memoria unificada moderada sin depender de la nube, lo que encaja con el objetivo declarado del checkpoint.
- Generacion de expresiones y fragmentos cortos en funciones Go: el ejemplo de la model card muestra la completacion de una suma (`return a +` con sufijo `}`), un caso representativo de inserciones de pocos tokens.
- Revision asistida de codigo Go: el modelo puede proponer correcciones en huecos concretos, aunque la model card advierte de que no debe usarse para ediciones desatendidas.
- Integracion en pipelines de desarrollo con revision humana: las sugerencias pueden mostrarse al desarrollador para aceptacion manual, aprovechando el procesador de completado de OpenInline 0.10.0.
- Evaluacion de modelos FIM en investigacion: el checkpoint y sus variantes (LoRA, BF16, MLX-8bit, GGUF) permiten reproducir comparativas sobre huecos de validacion con el mismo procesador y configuracion greedy.
- Prototipado de asistentes de codigo para dominios Go especificos: al estar ajustado sobre repositorios Go reales (3.406 proyectos), puede servir de base para experimentos de ajuste adicional con LoRA.

## Benchmarks y rendimiento
La model card publica resultados de validacion del adaptador sobre 1.536 huecos de validacion de 219 propietarios de repositorios, con generacion greedy serial y el procesador de completado de OpenInline 0.7.0:

| Modelo | Inserciones exactas | Tasa exacta | Ofertas visibles |
|---|---:|---:|---:|
| Q8 base | 594 | 38,67% | 1529 |
| Q8 base + G06 | 665 | 43,29% | 1533 |
| Q8 base + G07 | 710 | 46,22% | 1534 |

El adaptador G07 (v0.2.0) mejora en 2,93 puntos porcentuales a G06 v0.1.0-rc1, con intervalo bootstrap pareado por propietario del 95% de +1,59 a +4,27 puntos.

Comprobacion de formato con el procesador de OpenInline 0.10.0 y limite de 128 tokens:

| Modelo | Natural /200 | Short /96 | Unwanted /21 (menor mejor) | Supported /144 | Guesses /72 (menor mejor) |
|---|---:|---:|---:|---:|---:|
| Q8 base | 81 | 80 | 2 | 66 | 72 |
| Q8 base + G06 | 89 | 84 | 1 | 63 | 72 |
| Q8 base + G07 | 89 | 85 | 0 | 56 | 72 |
| MLX-4bit | 95 | 83 | 0 | 53 | 72 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada: 4,28 GB de pesos en 4 bits; el consumo total depende del runtime MLX y de la longitud de contexto, no disponible en la informacion.
- GPU recomendadas: Apple Silicon (MLX requiere chips de Apple); no se documentan requisitos para GPU NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada suficiente; no se especifica el minimo exacto.
- Opciones de despliegue: `mlx-lm` con `huggingface_hub` para descargar el checkpoint; existen variantes MLX-8bit y GGUF para otros runtimes.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card indica que las mediciones de precision y runtime pueden cambiar una insercion y que no se establecen latencias interactivas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FIM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 7B MLX-4bit (v0.2.0) | No disponible | No disponible | 46,22% exactas en validacion (G07, Q8) | Apache 2.0 | Hugging Face, MLX |
| OpenInline Go FIM 7B MLX-8bit (v0.2.0) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face, MLX |
| OpenInline Go FIM 7B GGUF (v0.2.0) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face, GGUF |
| Qwen2.5-Coder-7B Base | 7B (familia) | No disponible | 38,67% exactas (Q8 base) | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- La model card advierte de que el modelo puede inventar APIs y endpoints de red, cambiar la semantica, omitir un espacio inicial, repetir codigo cercano y reproducir texto fuente.
- En el panel de validacion, el adaptador acerto en todos los casos de informacion ausente (72/72 guesses), por lo que no debe usarse para ediciones desatendidas.
- Riesgo de extraccion de texto de entrenamiento: en una comprobacion BF16 con 1.678 prompts por modelo, 42 salidas directas del adaptador y 58 del base coincidieron con una ventana de fuente consumida durante al menos 50 tokens consecutivos o 40 unidades lexicas; todas las coincidencias largas del adaptador se dieron en prompts derivados del entrenamiento.
- Las metricas publicadas no establecen compilacion, aceptacion del usuario ni latencia interactiva; hay que revisar cada sugerencia.
- No se documentan sesgos conocidos, limitaciones de contexto o de idioma en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse las condiciones del modelo base Qwen2.5-Coder-7B y de los datasets utilizados.
- Al ser un checkpoint MLX, su ejecucion esta orientada a Apple Silicon; para otros entornos debe usarse la variante GGUF o BF16.
- El adaptador LoRA original requiere la arquitectura Base original; aplicarlo sobre un checkpoint G07 independiente duplicaria la actualizacion.
- Los modelos instruct y los adaptadores de otro tamano son incompatibles.

## Enlaces
- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA/tree/v0.2.0
- BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16/tree/v0.2.0
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit/tree/v0.2.0
- GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF/tree/v0.2.0
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Modelo base Qwen2.5-Coder-7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Repositorio de entrenamiento OpenInline: https://github.com/OpenInline/training/tree/fa7225f0d2b5bd62fe83d36ea53ad9a4d04f3617
- Proyecto OpenInline: https://github.com/OpenInline/OpenInline
