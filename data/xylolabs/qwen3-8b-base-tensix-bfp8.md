# Xylolabs/Qwen3-8B-Base-Tensix-BFP8

## Resumen

Xylolabs/Qwen3-8B-Base-Tensix-BFP8 es una redistribucion cuantizada de Qwen/Qwen3-8B-Base empaquetada especificamente para aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo mantiene la arquitectura y los pesos del 8B base de Qwen3 y reemplaza las matrices de atencion y MLP por formatos de bloque en coma flotante `bfloat8_b` o `bfloat4_b` (block-floating-point), reduciendo el peso del repositorio a 9,877 GB (bfp8) o 6,404 GB (bfp4) en formato empaquetado, frente al BF16 completo.

El proyecto es independiente de Tenstorrent Inc. y no esta afiliado ni patrocinado por la compania. Su relevancia practica es que permite ejecutar un modelo denso de 8B parametros sobre hardware Tensix con pesos comprimidos y trazado de decodificacion, con verificacion de que la decodificacion greedy coincide con Transformers 32/32 y un PCC minimo por capa >= 0,999956.

Al tratarse de una cuantizacion de la version *base* (pretraining), no incorpora el post-entrenamiento de la linea instruct: no hay modo de razonamiento ni ajuste conversacional. Su publico objetivo es developers que despliegan inferencia sobre TT-QuietBox 2 o placas Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con GQA: 32 cabezas Q y 8 KV, 36 capas, qk layernorm |
| Parametros totales | 8,2 B (6,95 B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Block-floating-point `bfloat8_b` y `bfloat4_b` (solo atencion y MLP; resto en BF16) |
| Idiomas soportados | No disponible de forma explicita en esta ficha; el modelo base Qwen3 fue preentrenado en 119 idiomas segun el README upstream |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado en carpetas `bfp4-packed/` y `bfp8-packed/`; descompresion a BF16 con `tensix_bfp.packed unpack` |

Tamano del repositorio: 13,8 GB. Descargas registradas: 25. Likes: 0.

## Arquitectura y entrenamiento

Se hereda la arquitectura del Qwen3-8B-Base: transformer causal denso con 36 capas, atencion por grupos (GQA) con 32 cabezas de consulta y 8 de clave/valor, y qk layernorm aplicado en todas las capas para estabilizar el entrenamiento. El preentrenamiento upstream se realizo en tres fases: (1) modelado de lenguaje y conocimiento general, (2) refuerzo de razonamiento en STEM, codigo y logica, y (3) extension de longitud de secuencia hasta 32k tokens. El corpus declara 36 billones de tokens y 119 idiomas, con mezcla de codigo, STEM, razonamiento, libros, multilingue y datos sinteticos.

Sobre esa base, Xylolabs aplica cuantizacion por bloques en coma flotante (block-floating-point) con los formatos `bfloat8_b` y `bfloat4_b` propios del pipeline Tensix, dejando en BF16 el resto de las matrices. La precision se reporta como divergencia KL media sobre 8.184 posiciones de texto plano en ingles y coreano: 0,00161 para `bfp8-packed/` y 0,04163 para `bfp4-packed/`. No se indica que se haya realizado RLHF, DPO ni ninguna fase de post-entrenamiento: es un modelo de continuacion de texto.

## Capacidades

- Generacion de texto autoregresiva sobre modelos base (sin plantilla de chat ni ajuste instruct).
- Razonamiento y codigo solo en la medida en que estan presentes en el checkpoint base y en la fase 2 del preentrenamiento; no hay modo de razonamiento explicito ni etiquetas think.
- Sin soporte documentado de tool calling, function calling ni uso de agentes.
- Capacidades multilingues heredadas del preentrenamiento en 119 idiomas; la card medida solo en KL con datos de ingles y coreano.
- No se documentan capacidades de vision ni audio.
- Inferencia verificada sobre TT-QuietBox 2 (4x Blackhole p300c) con decodificacion greedy identica a Transformers (32/32) y PCC minimo por capa >= 0,999956.
- Compatible con `transformers` (requiere >= 4.51.0 para reconocer la arquitectura `qwen3`) y con el runner Tenstorrent `tensix-runner` v0.2.0 o posterior.

## Casos de uso

- Evaluacion de cuantizacion en silicio Tensix: comparar KL y coincidencia greedy frente al BF16 de referencia en Blackhole p300c con `bfp4-packed` o `bfp8-packed`.
- Inferencia sobre TT-QuietBox 2: servir un modelo de 8B con 1, 2 o 4 chips usando `tensix-runner`, obteniendo 81,09 tok/s estables a 1 chip en bfp4 con 83,9 W y 1,034 J/token.
- Fine-tuning downstream de partida: como checkpoint base Apache 2.0, sirve para continuar preentrenamiento o afinar tareas especificas y luego volver a empaquetar en bloque flotante.
- Investigacion sobre eficiencia energetica: medir joules por token y evaluar trade-off precision/energia entre bfp4 y bfp8 en configuraciones de 1, 2 y 4 chips.
- Rellenado de texto y generacion de continuaciones largas: la ventana de 32.768 tokens permite tareas de autocompletado de documentos extensos sin plantilla conversacional.
- Despliegue en entornos embebidos con restricciones de VRAM/BD: el paquete bfp4 ocupa 6,404 GB, lo que lo hace utilizable en tarjetas de memoria reducida frente a los ~16,4 GB de BF16.
- Comparativa de topologias: ejecutar el mismo modelo en TP2 y TP4 (por ejemplo, bfp4 TP4: 5.598 pp512, 116,89 tok/s estables, 226,4 W) para planificar capacidad en racks.

## Benchmarks y rendimiento

Rendimiento de inferencia en Tenstorrent Blackhole p300c (180 W TDP, relojes stock, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.960,52 | 75,26 | 64,97 | 81,09 | 83,9 | 1,034 |
| `bfp4-packed/` | 2 | 4.742,52 | 106,51 | 89,02 | 117,57 | 141,9 | 1,207 |
| `bfp4-packed/` | 4 | 5.598,44 | 102,73 | 89,45 | 116,89 | 226,4 | 1,937 |
| `bfp8-packed/` | 1 | 3.303,14 | 50,73 | 45,23 | 53,71 | 87,4 | 1,628 |
| `bfp8-packed/` | 2 | 5.063,12 | 87,17 | 77,55 | 91,16 | 156,4 | 1,715 |
| `bfp8-packed/` | 4 | 5.619,20 | 95,39 | 86,39 | 103,49 | 246,0 | 2,377 |

Fidelidad frente a Transformers: coincidencia greedy 32/32 en todas las filas y PCC minimo por capa >= 0,999956. Divergencia KL media (8.184 posiciones de ingles y coreano): 0,00161 para `bfp8-packed/` y 0,04163 para `bfp4-packed/`.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la card remite al blog de Qwen3 para las evaluaciones del modelo base.

## Requisitos de hardware

- VRAM o BD necesaria: 9,877 GB de disco para `bfp8-packed/` y 6,404 GB para `bfp4-packed/` (tamanos empaquetados); el repo completo ocupa 13,8 GB. No hay conversion a GGUF ni estimacion oficial de memoria de activacion en GPU convencional.
- Hardware objetivo: Tenstorrent Blackhole p300c, configuraciones de 1, 2 y 4 chips; tambien TT-QuietBox 2 con 4 Blackhole. El tag incluye `wormhole`, aunque la card no aporta numeros de rendimiento para esa plataforma.
- GPU de consumo: no es un caso de despliegue documentado por el autor. La ejecucion requiere `tensix-runner` v0.2.0 o posterior, no CUDA.
- Opciones de despliegue: `tensix-runner run <carpeta> "<prompt>"`; descarga con `hf download`; descomposicion a BF16 mediante `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`. Compatible con la libreria `transformers` una vez desempaquetado.
- Consumo y latencia: 83,9 W (81,09 tok/s, 1,034 J/token) con bfp4 a 1 chip; hasta 246,0 W y 2,377 J/token con bfp8 a 4 chips. **El escalado a 4 chips reduce ligeramente el rendimiento practico frente a 2** en ambos formatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-Tensix-BFP8 | 8,2 B densos (bfp8/bfp4) | 32.768 | 81,09 tok/s steady en 1 chip (bfp4); KL bfp8 0,00161 | Apache 2.0 | Hugging Face, `tensix-runner` v0.2.0+ |
| Qwen/Qwen3-8B-Base (BF16) | 8,2 B densos | 32.768 | No aplica al hardware Tensix | Apache 2.0 | Hugging Face, `transformers` >= 4.51.0 |
| Qwen3-8B (instruct) | 8,2 B densos | 32.768 | No disponible aqui | Apache 2.0 | Hugging Face, usado ampliamente con llama.cpp/vLLM |

No se dispone de comparables en cuantizacion block-floating-point para Tensix publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo **base** de preentrenamiento: no responde con formato instruct y no tiene modo de razonamiento ni etiquetas think.
- La cuantizacion `bfloat4_b` introduce una KL media de 0,04163 frente a 0,00161 en `bfloat8_b`; en produccion conviene validar la perdida de calidad para la tarea concreta.
- Requiere `tensix-runner` y hardware Tenstorrent; no hay ruta oficial CUDA/CPU documentada, y la card no contempla su uso en GPUs convencionales.
- El README cita la carpeta `Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix` mientras que el ID del repositorio es `Xylolabs/Qwen3-8B-Base-Tensix-BFP8`: conviene comprobar el comando `hf download` antes de ejecutar pipelines automaticos.
- Los tags declaran `region:us` y el modelo no tiene descargas relevantes (25) ni validaciones externas; el uso en produccion deberia contrastarse con pruebas propias.
- El proyecto no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- Los 36 billones de tokens y los 119 idiomas son datos del preentrenamiento upstream; no hay evaluacion publicada del modelo cuantizado por tarea ni por idioma.
- La licencia Apache 2.0 permite uso comercial, pero la redistribucion debe mantener LICENSE y NOTICE segun indica el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-base-tenstorrent-tensix/
- Runner Tenstorrent: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Referencia arXiv citada en los tags: arxiv:2505.09388
- BENCHMARKS.md dentro del repositorio de Hugging Face
