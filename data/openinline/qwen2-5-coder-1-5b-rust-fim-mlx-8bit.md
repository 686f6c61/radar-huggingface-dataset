# OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit es una cuantizacion en 8 bits (pesos afines en grupos de 64) del modelo OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16, un ajuste fino de Qwen2.5-Coder-1.5B especializado en autocompletado de codigo Rust mediante fill-in-the-middle (FIM). Lo publica el proyecto OpenInline, orientado a completado inline en editores como VS Code sin depender de servicios en la nube. El modelo esta empaquetado en formato MLX para inferencia local en Apple silicon.

El problema que resuelve es la generacion de sugerencias en el cursor dentro de un fichero Rust: el modelo recibe el codigo anterior (prefix) y posterior (suffix) con los marcadores FIM de Qwen y devuelve el fragmento intermedio. La cuantizacion a 8 bits reduce el peso del repositorio a 1,64 GB de pesos (1,7 GB de repo), lo que permite ejecutarlo en equipos Apple con memoria unificada moderada. Es relevante porque ofrece una alternativa local y con licencia Apache 2.0 a asistentes de codigo hospedados, con artefactos derivados publicados (LoRA, BF16, MLX-4bit y GGUF).

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; no se dispone de datos de entrenamiento detallados ni de benchmarks estandar (MMLU, HumanEval, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), ajuste fino FIM sobre Qwen2.5-Coder-1.5B |
| Parametros totales | 1.5B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, grupos de 64 (MLX); existen variantes BF16, MLX-4bit y GGUF |
| Idiomas soportados | no disponible (orientado a codigo Rust) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), un unico fichero `model.safetensors` de 1,64 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B (transformer decoder-only de la familia Qwen2) y se ajusta para fill-in-the-middle en Rust, usando los marcadores nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`). El ajuste se realizo sobre el dataset OpenInline/OpenInline-FIM y se publica primero como LoRA y BF16, y de ahi se derivan las cuantizaciones MLX-8bit, MLX-4bit y GGUF. La model card indica que el adaptador ya esta fusionado en el checkpoint BF16 del que se cuantiza este artefacto.

La cuantizacion emplea pesos afines de 8 bits en grupos de 64, pensada para inferencia local en Apple silicon con la libreria MLX (`mlx-lm`). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de codigo Rust mediante fill-in-the-middle: completa el fragmento entre prefix y suffix a partir de los marcadores FIM.
- Autocompletado inline en editor: disenado para sugerencias en el cursor dentro de ficheros Rust.
- Deteccion de informacion faltante: segun la model card, aprende a detenerse cuando falta un valor requerido (aunque con falsos negativos).
- Parada controlada: capacidad de detenerse de forma intacta cuando la insercion ya es completa (medida en las comprobaciones del autor).
- Generacion de texto y modo conversacional: los tags de Hugging Face incluyen `text-generation` y `conversational`.
- Soporte de plantilla de chat Qwen: la integracion con VS Code usa la plantilla `qwen`.
- Tool calling, agentes, vision, audio y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado en VS Code para Rust: con la extension OpenInline y un servidor local oMLX, el modelo recibe el codigo antes y despues del cursor y devuelve la sugerencia; al ejecutarse en local, las peticiones no salen del equipo.
- Servidor de completado local en Apple silicon: se levanta oMLX con la carpeta del modelo 8-bit y se expone un endpoint `/v1` compatible con la plantilla `qwen`, util para equipos que no quieren enviar codigo a la nube.
- Relleno de funciones a partir de firma y tests: dado un `fn` con su firma y el sufijo del bloque, el modelo propone el cuerpo; es adecuado porque el FIM aprovecha tanto el contexto previo como el posterior.
- Prototipado rapido de utilidades Rust: para funciones pequenas (sumas, iteradores, filtros) el modelo ofrece completados inmediatos, como el ejemplo de la model card que sugiere `find(|v| *v % 2 == 0)`.
- Integracion en pipelines de edicion asistida: el modelo puede alimentar herramientas que insertan codigo en posiciones concretas usando prefix/suffix, aunque requiere filtros y tests propios.
- Evaluacion comparativa de cuantizaciones: al existir variantes BF16, MLX-8bit, MLX-4bit y GGUF, sirve para medir el impacto de la cuantizacion en calidad de completado en un mismo conjunto de prompts Rust.
- Completado en entornos sin GPU dedicada: al ser MLX-8bit, puede ejecutarse en Macs con memoria unificada, lo que lo hace adecuado para desarrollo individual en portatiles Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica evaluaciones propias de calidad de editor:

Comprobaciones por build (720 prompts por build, filtros del editor OpenInline, MLX con precision equivalente; recuentos de inserciones exactas o paradas correctas):

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
|---|---:|---:|---:|---:|
| Base | 31 | 103 | 127 | 0 |
| MLX-8bit | 42 | 116 | 183 | 0 |

Nota del autor: el decodificador streaming de MLX omitio a veces un espacio inicial; una repeticion separada que preservaba ese espacio cambio los aciertos exactos naturales de 42 a 76 sobre 240.

Comparativa de desarrollo (1.5B MLX 8-bit, 2.256 casos Rust puntuados; OQS de 0 a 100, OQS-250 exige completar en 250 ms; OpenInline 0.11.0 y oMLX 0.8.5 en Mac Studio, una peticion a la vez, cache desactivada):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42.9 | 42.9 |
| Rust v0.1.0 | 54.3 | 54.3 |

Desglose por tarea (Qwen Base vs v0.1.0):

| Medida | Qwen Base | v0.1.0 |
|---|---:|---:|
| Functional /160 | 111 | 132 |
| Natural exact /512 | 135 | 194 |
| Supported facts /864 | 138 | 225 |
| Edits /192 | 79 | 94 |
| Missing information stops /432 | 0 | 17 |
| Intact stops /96 | 66 | 86 |

El autor advierte que los checkpoints se seleccionaron sobre este panel de desarrollo, con una sola semilla de entrenamiento, lo que limita la generalizacion.

## Requisitos de hardware

- VRAM/memoria: pesos de 1,64 GB en 8 bits; el repo ocupa 1,7 GB. La memoria total necesaria para inferencia (pesos mas KV cache y overhead) no esta publicada.
- Plataforma: MLX requiere Apple silicon (Macs con chip M). No es ejecutable directamente con CUDA.
- GPU recomendadas: no disponible; el artefacto esta pensado para memoria unificada de Apple silicon, no para A100, H100 ni RTX.
- Cabe en consumer: si, en equipos Apple silicon con memoria unificada suficiente, segun el diseno MLX del autor.
- Opciones de despliegue: `mlx-lm` (con `load` y `stream_generate`), servidor oMLX con endpoint `/v1`, y la extension de VS Code OpenInline. Existen variantes GGUF para otros runtimes, pero este repo concreto es MLX.
- Latencia y throughput: no se publican cifras de tokens por segundo. La metrica OQS-250 del autor indica que el modelo completo las tareas de evaluacion dentro de 250 ms en un Mac Studio con OpenInline 0.11.0 y oMLX 0.8.5, una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit | 1.5B | no disponible | FIM Rust, MLX 8-bit | apache-2.0 | Hugging Face (52 descargas, 0 likes) |
| OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16 | 1.5B | no disponible | FIM Rust, BF16 | apache-2.0 | Hugging Face (modelo base de esta cuantizacion) |
| OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit | 1.5B | no disponible | FIM Rust, MLX 4-bit | apache-2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF | 1.5B | no disponible | FIM Rust, GGUF | apache-2.0 | Hugging Face |
| Qwen2.5-Coder Base (referencia del autor) | 1.5B | no disponible | Codigo general | apache-2.0 | Hugging Face |

En la evaluacion propia del autor (OQS), la variante Rust v0.1.0 obtiene 54.3 frente a 42.9 de Qwen2.5-Coder Base, con la misma latencia dentro de 250 ms en el entorno de prueba. No se dispone de comparativas con otros modelos de completado de codigo en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de sugerir codigo cuando falta un valor requerido: la model card indica que el modelo a menudo ofrece codigo en lugar de detenerse; en las pruebas, los stops por informacion faltante fueron 17 de 432 frente a 0 del base.
- Riesgo de tests enganosos: el autor advierte de que una expresion repetida puede hacer pasar una asercion sin ser correcta; hay que verificar contra evidencia independiente.
- Errores semanticos en ediciones: en pruebas adicionales, algunas sugerencias sustituyeron rotaciones de bits por desplazamientos o tragaron errores en lugar de propagarlos.
- Decodificacion streaming: el decodificador de MLX usado en las comprobaciones omitio a veces un espacio inicial; conviene decodificar los IDs generados juntos y revisar la indentacion con el runtime propio.
- Generalizacion limitada: evaluacion con una sola semilla de entrenamiento, un panel de desarrollo fijo y seleccion de checkpoints sobre ese mismo panel; los propios resultados incluyen propietarios de codigo presentes en entrenamiento.
- Alcance de idioma: el ajuste esta orientado a Rust; no hay datos sobre rendimiento en otros lenguajes.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-Coder y de los datasets empleados.
- Plataforma: el formato MLX limita el despliegue a Apple silicon; para otros entornos hay que usar las variantes GGUF o BF16.
- Datos no disponibles: longitud de contexto, idiomas soportados y cifras de rendimiento estandar no estan publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit/blob/main/SHA256SUMS
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF
- Dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Documentacion: https://docs.openinline.dev/
- Guia de oMLX: https://docs.openinline.dev/providers/omlx/
- Primeros pasos: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documentacion de OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
