# x1250x/Qwen3.8-27B-DFlash2-GGUF

## Resumen

Qwen3.8-27B-DFlash2-GGUF (repositorio de x1250x) es un espejo de trabajo de un modelo borrador (draft model) para decodificacion especulativa, derivado de incoai/Qwen3.8-27B-DFlash2-GGUF. No es un modelo autonomo de generacion de texto: su unica funcion es proponer tokens que un modelo objetivo (target) Qwen3.8-27B verifica, acelerando la inferencia en llama.cpp o en el motor Strata. El repositorio anade una unica clave de metadatos GGUF (`dflash.rope.dimension_sections = [64, 0, 0, 0]`) que el archivo original no incluye.

La relevancia de esta ficha es practica: sin esa clave, llama.cpp carga el borrador con RoPE NeoX plano y cualquier peticion que incluya imagen falla con el error `inconsistent sequence positions`, porque el contexto del draft exige posiciones consecutivas y las filas de imagen que se saltan dejan un hueco. El autor copia los tensores verbatim (81 tensores con nombres y formas identicos byte a byte al original), de modo que el cambio es puramente de metadatos.

El nombre del repositorio menciona 27B, pero ese tamano corresponde al modelo objetivo, no al borrador: los parametros reales del archivo son 1.924.404.480 (aproximadamente 1,9 mil millones), con un peso de 1.143.006.816 bytes en cuantizacion Q4_K_M. La licencia declarada es Apache 2.0 y el pipeline es text-generation, aunque el uso previsto es exclusivamente como draft especulativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso para decodificacion especulativa (draft model DFlash2), derivado de la familia Qwen3.8; usa M-RoPE en el target y requiere la clave `dflash.rope.dimension_sections` para alinear posiciones |
| Parametros totales | 1.924.404.480 (aproximadamente 1,9 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo de la familia DFlash2, pensado para emparejarse con un target Qwen3.8-27B. La model card no detalla la arquitectura interna ni el proceso de entrenamiento: no se indica numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Lo que si se documenta con precision es el mecanismo de posiciones: el target emplea M-RoPE (multimodal RoPE, con seccion temporal y secciones espaciales), y el conversor de upstream (`conversion/qwen.py`, clase `DFlashModel`) escribe la clave `dflash.rope.dimension_sections = [64, 0, 0, 0]` para reflejar que solo la dimension temporal esta activa.

La innovacion tecnica de este repositorio no esta en los pesos, sino en la metadata. Al cargar el GGUF sin esa clave, llama.cpp aplica RoPE NeoX plano; para texto la rotacion resulta identica, pero el contexto del draft exige posiciones consecutivas y las filas de imagen que se omiten generan un hueco, lo que rompe cualquier peticion multimodal. El script `draft_add_mrope.py` (1.806 bytes) usa `copy_with_new_metadata` de gguf-py para anadir el campo y copiar los tensores sin modificarlos, con verificacion por SHA-256 del resultado.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el target Qwen3.8-27B verifica en paralelo, reduciendo el numero de pasos de decodificacion.
- Integracion con llama.cpp mediante el flag `--model-draft`.
- Integracion con el motor Strata mediante el flag `--spec`.
- Compatibilidad con targets que usan M-RoPE, incluidas peticiones multimodales con imagen, una vez aplicada la clave de metadatos.
- No es un modelo autonomo: no genera texto por si solo ni debe desplegarse como endpoint de chat.
- No se documentan capacidades de tool calling, agentes, vision propia, audio ni modo de razonamiento.

## Casos de uso

- Aceleracion de inferencia en llama.cpp: se carga el target Qwen3.8-27B junto con este GGUF mediante `--model-draft` para aumentar el throughput de decodificacion en produccion, especialmente en generacion larga donde el coste por token domina.
- Servicio multimodal con imagenes: tras aplicar la clave `dflash.rope.dimension_sections`, las peticiones que incluyen imagen dejan de fallar con `inconsistent sequence positions`, lo que permite usar el borrador en pipelines de vision-lenguaje sobre el target.
- Despliegue en el motor Strata: el flag `--spec` permite habilitar la decodificacion especulativa con este draft sin cambiar los pesos ni el resto de la configuracion del motor.
- Reproducibilidad y auditoria de artefactos: el repositorio publica SHA-256 del GGUF resultante (`1a25c568...`) y del script, lo que facilita verificar que la copia de trabajo coincide con el original mas la clave anadida.
- Recuperacion ante mirrors caidos: al ser un espejo de respaldo del draft de incoai, sirve como fuente alternativa si el repositorio original no esta disponible, manteniendo identicos los 81 tensores.
- Evaluacion comparativa de decodificacion especulativa: permite medir la tasa de aceptacion del draft frente al target en cargas de trabajo reales (texto puro frente a multimodal) sin entrenar ni convertir pesos.
- Entornos con recursos limitados: el borrador ocupa 1,1 GB en Q4_K_M, por lo que el coste adicional de memoria frente al target es pequeno y cabe junto a el en GPUs de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion, speedup medido, MMLU, HumanEval ni ningun otro dato de evaluacion.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 1,2-1,5 GB en Q4_K_M (archivo de 1,07 GiB), adicionales a la memoria que requiera el target Qwen3.8-27B.
- El requisito dominante es el del target, no el del draft: el presupuesto de VRAM debe calcularse sobre el modelo de 27B y sumar el borrador.
- GPU recomendadas: A100, H100 o RTX 4090 para servir el target a contexto largo; el borrador en si cabe en cualquier GPU consumer con mas de 2 GB libres.
- Cabe en GPU consumer: si, el borrador por separado; el conjunto target mas draft depende de la cuantizacion del target.
- Opciones de despliegue: llama.cpp (`--model-draft`), motor Strata (`--spec`). No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; no se publican mediciones de speedup ni de tasa de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| x1250x/Qwen3.8-27B-DFlash2-GGUF (este) | 1,9 B | no disponible | Draft especulativo con clave M-RoPE anadida | Apache 2.0 | Hugging Face, 205 descargas |
| incoai/Qwen3.8-27B-DFlash2-GGUF | 1,9 B | no disponible | Draft especulativo original, sin la clave de metadatos | Apache 2.0 (segun el espejo) | Hugging Face |
| Modelos draft de otras familias (p. ej. borradores EAGLE o Medusa) | no disponible | no disponible | Decodificacion especulativa | no disponible | no disponible |

La comparativa se limita al par original/espejo porque la informacion disponible no identifica alternativas equivalentes con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere siempre un target Qwen3.8-27B; cargarlo solo produce resultados sin sentido.
- No es un modelo oficial: es una copia de trabajo del autor del repositorio, no publicada por el equipo de Qwen ni por incoai.
- La correccion de metadatos solo afecta a las posiciones RoPE; no mejora la calidad del draft ni su tasa de aceptacion.
- Sin la clave `dflash.rope.dimension_sections`, toda peticion con imagen falla; el fallo no es silencioso, pero puede aparecer solo en produccion multimodal.
- Solo se publica una cuantizacion (Q4_K_M); no hay variantes Q8_0, Q5_K_M ni F16 para comparar precision.
- No se documentan idiomas soportados, sesgos conocidos ni comportamiento en contextos largos.
- Riesgo de alucinacion: no evaluable en el draft, ya que la verificacion la realiza el target; cualquier token propuesto se contrasta antes de emitirse.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del target Qwen3.8-27B, que es independiente y puede tener condiciones distintas.
- El SHA-256 publicado permite detectar corrupcion, pero no sustituye una auditoria del contenido del GGUF.
- La fecha de creacion del repositorio (2026-11-30) y el nombre del modelo base deben tratarse con cautela: no hay verificacion independiente de la existencia o del comportamiento del target referenciado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/x1250x/Qwen3.8-27B-DFlash2-GGUF
- Modelo base (draft original): https://huggingface.co/incoai/Qwen3.8-27B-DFlash2-GGUF
- Script de reproduccion: `draft_add_mrope.py` incluido en el repositorio
- Dependencia para reproducir: llama.cpp / gguf-py (`copy_with_new_metadata`)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
