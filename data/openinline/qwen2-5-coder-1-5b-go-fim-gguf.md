# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF es un modelo de generacion de codigo especializado en Go, ajustado para tareas de fill-in-the-middle (FIM): dado un prefijo y un sufijo de codigo, sugiere la insercion en el cursor. Deriva de Qwen2.5-Coder-1.5B Base mediante un LoRA de rango 16 (alpha 32) aplicado a las proyecciones de atencion de las capas 16 a 27, ya fusionado en el checkpoint BF16 del que se han generado estas cuantizaciones GGUF.

El modelo resuelve la autocompletacion contextual en editores de codigo compatibles con los prompts FIM de Qwen (etiquetas `fim_prefix`, `fim_suffix` y `fim_middle`). Se distribuye en formato GGUF para su uso con llama.cpp, con variantes Q8_0 y Q4_K_M, y forma parte del ecosistema OpenInline (editor y procesador de completado version 0.10.0). La version v0.2.0 del adaptador (G07) reporta una mejora de 2,34 puntos porcentuales en tasa de inserciones exactas frente a la v0.1.0 (G06) sobre 1.536 huecos de validacion.

Con 1.543.714.304 parametros y licencia Apache 2.0, es un modelo pequeno orientado a inferencia local en GPU de consumo, pensado para asistencia de codigo en tiempo real mas que para generacion autonoma de programas completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B) con LoRA fusionado en capas 16-27 |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF); tambien BF16, MLX-8bit y MLX-4bit en otros repos |
| Idiomas soportados | No disponibles (especializado en codigo Go) |
| Licencia | Apache 2.0 (con licencia original Qwen) |
| Formato de pesos | GGUF (safetensors en el repo BF16 base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B Base y aplica un LoRA de rango 16 con alpha 32 sobre las proyecciones de atencion de las capas 16 a 27. El adaptador se entrena con 20.000 ejemplos y 320 actualizaciones; el checkpoint seleccionado (G07, paso 320) consume 20.000 ejemplos (305.884 tokens supervisados incluyendo EOS) procedentes de 3.674 proyectos. La composicion del dataset es 18.063 ejemplos de OpenInline-FIM y 1.937 ejemplos retenidos de Go Fix SFT.

La especializacion es FIM: el modelo recibe prefijo y sufijo con las etiquetas FIM de Qwen y genera el fragmento intermedio. El adaptador se fusiona en BF16 y despues se convierte a GGUF y se cuantiza de forma independiente a Q8_0 y Q4_K_M. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Autocompletado de codigo Go en el cursor mediante fill-in-the-middle con prefijo y sufijo.
- Generacion de expresiones, identificadores y fragmentos de codigo Go a partir de contexto circundante.
- Soporte de prompts FIM de Qwen (etiquetas `fim_prefix`, `fim_suffix`, `fim_middle`).
- Integracion con el editor OpenInline y su procesador de completado 0.10.0.
- Compatible con llama.cpp para inferencia local.
- Capacidad conversacional declarada en los tags del Hub (`conversational`, `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en editor de codigo Go: el modelo sugiere la insercion en el cursor a partir del prefijo y el sufijo del archivo, integrado en OpenInline o en cualquier editor que emita prompts FIM de Qwen; su tamano de 1,5B permite latencia baja en GPU de consumo.
- Asistencia de escritura de expresiones y sentencias: completar operandos, condiciones o llamadas a funciones en codigo Go existente, manteniendo el espaciado y la estructura del contexto.
- Relleno de huecos en refactorizaciones: dado un bloque con una seccion eliminada, el modelo propone el codigo intermedio coherente con el resto del archivo.
- Revision y correccion de codigo Go: el adaptador se entreno con ejemplos de Go Fix SFT, por lo que puede proponer correcciones en fragmentos con errores, siempre con revision humana.
- Prototipado local sin conexion: con llama.cpp y cuantizacion Q4_K_M (alrededor de 2,63 GB de pesos) puede ejecutarse en portatiles o equipos sin GPU dedicada para asistencia de codigo offline.
- Integracion en pipelines de desarrollo: como paso de sugerencia en herramientas de edicion o en flujos de CI que generen parches candidatos, con validacion posterior obligatoria.
- Generacion de tests o esqueletos de funciones Go: a partir de firmas y contexto cercano, el modelo completa el cuerpo de funciones sencillas.

## Benchmarks y rendimiento

Los datos publicados comparan el adaptador G07 con el adaptador G06 y la base Q8 sobre 1.536 huecos de validacion de 219 propietarios de repositorio, con generacion serial greedy y el procesador de completado OpenInline 0.7.0:

| Modelo | Inserciones exactas | Tasa exacta | Ofertas visibles |
|---|---:|---:|---:|
| Q8 base | 454 | 29,56% | 1526 |
| Q8 base + G06 | 538 | 35,03% | 1529 |
| Q8 base + G07 | 574 | 37,37% | 1530 |

Comprobacion de formato con el procesador 0.10.0 y limite de 128 tokens (una muestra de 200 propietarios, 96 mascaras de identificadores cortos y 21 casos controlados):

| Modelo | Natural /200 | Short /96 | No deseados /21 | Con evidencia /144 | Adivinanzas /72 |
|---|---:|---:|---:|---:|---:|
| Q8 base | 69 | 70 | 3 | 28 | 72 |
| Q8 base + G06 | 77 | 68 | 3 | 20 | 72 |
| Q8 base + G07 | 78 | 72 | 3 | 18 | 72 |
| Q8_0 | 79 | 71 | 2 | 18 | 72 |
| Q4_K_M | 78 | 72 | 1 | 18 | 72 |

En la comprobacion BF16 con 1.678 prompts por modelo, 41 salidas directas del adaptador y 89 de la base coincidieron con una ventana de codigo fuente consumida durante al menos 50 tokens consecutivos o 40 unidades lexicas; todas las coincidencias largas del adaptador se dieron en prompts derivados del entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,63 GB de pesos en Q8_0; aproximadamente la mitad en Q4_K_M. Con overhead de contexto, cabe en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); en servidor, A100 o H100 sobran para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna y en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (llama-completion, llama-server), Ollama si se empaqueta el GGUF; el repo BF16 admite vLLM o TGI. El modelo esta marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles; el autor indica que las mediciones no establecen latencia interactiva y que la precision y el runtime pueden cambiar la insercion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF | 1,5B | No disponible | FIM en Go | Apache 2.0 | GGUF, BF16, MLX, LoRA |
| Qwen2.5-Coder-1.5B Base | 1,5B | No disponible | Codigo general | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA (v0.1.0) | 1,5B | No disponible | FIM en Go (version anterior) | Apache 2.0 | LoRA |
| OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16 | 1,5B | No disponible | FIM en Go (precision completa) | Apache 2.0 | BF16 |

Frente a la base Qwen2.5-Coder-1.5B, el modelo de OpenInline sacrifica generalidad a cambio de una tasa de insercion exacta mayor en huecos de codigo Go (37,37% frente a 29,56% en la validacion publicada). Frente a la version G06 (v0.1.0) del mismo adaptador, G07 mejora 2,34 puntos porcentuales.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte que el modelo puede inventar APIs y endpoints de red, cambiar la semantica del codigo, omitir espacios iniciales, repetir codigo cercano y reproducir texto fuente.
- Adivinanzas: en todos los casos de informacion ausente del panel (72 de 72), el adaptador genero una adivinanza; no debe usarse para ediciones desatendidas.
- Revision obligatoria: las metricas no establecen compilacion, aceptacion del usuario ni latencia interactiva; hay que revisar cada sugerencia.
- Fuga de datos de entrenamiento: en la comprobacion BF16, todas las coincidencias largas del adaptador se dieron en prompts derivados del entrenamiento; no se garantiza originalidad.
- Alcance limitado a Go y a tareas FIM; no es un modelo conversacional generalista ni apto para generacion autonoma de proyectos.
- Compatibilidad: no adjuntar el adaptador a un checkpoint G07 ya fusionado (aplicaria la actualizacion dos veces); los adaptadores de otro tamano o de modelos instruct son incompatibles.
- Licencia: Apache 2.0 con la licencia original de Qwen; los materiales upstream conservan sus terminos.
- Idiomas soportados: no disponibles en la informacion proporcionada; el entrenamiento se centra en codigo Go.

## Enlaces

- Modelo GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF
- Modelo BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16/tree/v0.2.0
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA/tree/v0.2.0
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit/tree/v0.2.0
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit/tree/v0.2.0
- Modelo base Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Editor OpenInline: https://github.com/OpenInline/OpenInline
- Herramientas de entrenamiento: https://github.com/OpenInline/training/tree/fa7225f0d2b5bd62fe83d36ea53ad9a4d04f3617
- Contacto: models@openinline.dev
