# svpak/Qwen4-35B-A3B-Uncensored-UD-IQ3_XXS-UD3.5-16GB-Basalt

## Resumen
Este paquete de pesos es una cuantización dinámica UD-IQ3_XXS (Unsloth Dynamic v3.5) del modelo Qwen4-35B-A3B sin censura, ensamblada por el usuario svpak para el runtime Basalt. Deriva de la versión uncensored de benthecarman, que solo edita 100 proyecciones de atención del modelo original de Qwen, y está pensada para ejecutar un MoE de 35B de parámetros en tarjetas con 16 GB de VRAM (por ejemplo, una RTX 5080).

El interés del paquete está en el compromiso calidad/velocidad para ese presupuesto de memoria: frente a la alternativa STQ de 3,00 bpw del mismo autor, presenta una KLD menor frente a BF16 (0,1078 frente a 0,1219) y mayor coincidencia de token principal (91,97 % frente a 91,51 %), a cambio de una decodificación más lenta (245–294 tok/s frente a 378–472 tok/s en las pruebas publicadas). No se ha probado con datos de benchmarks estándar tipo MMLU o HumanEval, solo con una suite interna de 45 tareas y con una prueba de rechazo de respuestas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), según la model card y el tag `moe` |
| Parametros totales | 35B |
| Parametros activos | 3B (según la nomenclatura del modelo, A3B) |
| Longitud de contexto | 102 400 tokens en la orden de lanzamiento recomendada (`--max-context 102400`); contexto máximo nativo no disponible |
| Tipos de cuantizacion | UD-IQ3_XXS (Unsloth Dynamic v3.5); las 100 proyecciones de atención editadas se recuantizan en Q8_0, Q5_K y Q6_K |
| Idiomas soportados | en, ru, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (runtime Basalt), 28,9 GiB, SHA-256 `4b15eeaa8a0ecfb9fca0bd48954d02a97b68560043c6bcf0eba85ed8da01ced8` |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parámetros totales y 3B activos. La variante uncensored de benthecarman (v2) modifica únicamente 100 proyecciones de atención, sin recuantizar ningún experto; el paquete de svpak parte de la conversión Basalt de Biomanticus sobre el GGUF de Unsloth y sustituye solo esas 100 matrices, recuantizándolas con el cuantizador de llama.cpp y la imatrix de Unsloth a los tipos que ya usaba el archivo (Q8_0, Q5_K, Q6_K). El resto de tensores es idéntico byte a byte.

De los 100 tensores de control, 20 coincidieron byte a byte con los originales de Unsloth; los otros 80 no, porque los pesos de Unsloth estaban a unos 0,4 % del checkpoint publicado. En esos 80 se compararon errores por fila para confirmar formato y orden, por lo que este paquete no incorpora el pequeño cambio introducido por Unsloth en ellos. Incluye el borrador especulativo DFlash 2 y visión, pero no el borrador MTP. No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni sobre fases de RLHF o DPO del modelo base.

## Capacidades
- Generación de texto y razonamiento en modo thinking con distintos niveles de esfuerzo (`low`, `high`).
- Entrada de imagen y texto (pipeline `image-text-to-text`) con visión configurable (`--vision dynamic`).
- Generación de código: la model card reporta pruebas de decodificación con código Python.
- Multilingüe: inglés, ruso y otros idiomas (etiqueta `multilingual`).
- Decodificación especulativa mediante el borrador DFlash 2 incluido en el paquete.
- Respuestas sin bloqueo de rechazo: 0 rechazos en 12 respuestas de prueba (6 prompts, thinking off y `low`), frente a 6 rechazos del paquete censurado de origen.
- Soporte de tool calling y de tareas agénticas: no disponible (la model card Indica explícitamente «Not tested: agentic tasks»).

## Casos de uso
- Generación de ficción y narrativa en ruso: la model card reporta 245 tok/s decodificando un relato en ruso en 16 GB; el modelo sin censura evita rechazos en contenidos sensibles.
- Asistente de código local en Python: con decodificación de 294 tok/s en código Python y un contexto configurable de 102 400 tokens, sirve para autocompletado y explicación de ficheros completos en hardware de un solo usuario.
- Resolución de problemas de razonamiento paso a paso: el paquete puntuó 42/41/42 sobre 45 tareas privadas mixtas con esfuerzo `high` (semillas 7, 8 y 9), indicado para tareas de análisis que requieren cadena de razonamiento.
- Análisis de documentos e imágenes con entrada multimodal: la inclusión de visión permite extraer texto y describir capturas, diagramas o facturas junto con el texto del documento.
- Investigación sobre seguridad y alineación: al eliminar los rechazos, permite estudiar respuestas no censuradas y comparar contra el modelo censurado de origen.
- Despliegue en estación de trabajo con una sola GPU de 16 GB: con `--max-running 1` y reserva de RAM de 4 GiB, sirve como servidor local de inferencia para un solo usuario, sacrificando algo de velocidad frente a cuantizaciones más agresivas como STQ 3,00 bpw.

## Benchmarks y rendimiento
Datos aportados por el autor del paquete (suite de calidad Basalt v2, 417 conversaciones, referencia Qwen4-35B-A3B en BF16; no son benchmarks académicos):

| Metrica | Este paquete (UD-IQ3_XXS) | STQ 3,00 bpw | Nota |
|---|---|---|---|
| KLD frente a BF16 (menor es mejor) | 0,1078 ± 0,0056 | 0,1219 ± 0,0060 | Incluye el efecto de la edición sin censura |
| Mismo token principal | 91,97 % | 91,51 % | |
| Ratio de perplejidad | 1,093 | 1,108 | |
| Decodificación, relato en ruso | 245 tok/s* | 378 tok/s | |
| Decodificación, código Python | 294 tok/s* | 472 tok/s | |
| Decodificación, razonamiento corto | 267 tok/s* | 536 tok/s | |
| Respuestas rechazadas (12 respuestas) | 0 | 0 | El paquete censurado rechazó 6 |
| Suite privada mixta, 45 tareas, seeds 7/8/9 | 42 / 41 / 42 | 42 / 41 / 41 | Esfuerzo `high` |
| Expertos que no caben en la tarjeta | ~1,2 GiB | ninguno | |

\* Según el autor, probablemente bajas porque había poca RAM libre y algunos expertos se leyeron del SSD.

Estos son datos del autor del paquete; los grandes benchmarks estándar (MMLU, HumanEval, GSM8K) no están publicados en la información disponible.

## Requisitos de hardware
- VRAM: el paquete está diseñado para tarjetas de 16 GB; el archivo ocupa 28,9 GiB en disco, ya que la tabla de n-gramas se lee del SSD y unos 1,2 GiB de expertos pueden no caber en VRAM con el contexto configurado.
- GPU probada: RTX 50xx de 16 GB (por ejemplo, RTX 5080). Para RTX 40xx y 30xx existen forks comunitarios (Basalt-Ada, Basalt-Ampere), no probados por el autor.
- RAM y almacenamiento: 32 GB de RAM y un SSD NVMe, manteniendo RAM libre; se recomienda `--ram-reserve-mib 4096` y `--vram-reserve-mib 300`.
- Opciones de despliegue: runtime Basalt v0.12.0 con `basalt serve`; el paquete ha pasado por el quantizer de llama.cpp y la imatrix de Unsloth, pero no se ofrecen instrucciones para vLLM, Ollama ni TGI.
- Contexto KV: `--kv int8` en la orden recomendada; si falta VRAM, reducir `--max-context`.
- Rendimiento: 245–294 tok/s en decodificación con poca RAM libre; 378–472 tok/s en el paquete STQ en la misma sesión con más RAM libre.
- No probado: otras tarjetas, Windows, tareas agénticas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Calidad frente a BF16 | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (UD-IQ3_XXS) | 35B totales / 3B activos | 102 400 configurable | KLD 0,1078; ppl ratio 1,093 | Apache-2.0 | ~1,2 GiB de expertos fuera de VRAM; 245–294 tok/s |
| Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt (mismo autor) | 35B totales / 3B activos | no disponible | KLD 0,1219; ppl ratio 1,108 | Apache-2.0 | Sin expertos fuera de VRAM; 378–472 tok/s |
| Biomanticus/Qwen4-35B-A3B-UD-IQ3_XXS-UD3.5-Basalt (censurado) | 35B totales / 3B activos | no disponible | KLD 0,0893 ± 0,0045 | Apache-2.0 | Base de este paquete; rechazó 6 de 12 en la prueba de rechazo |
| Qwen4-35B-A3B original (BF16, referencia) | 35B totales / 3B activos | no disponible en la información | Referencia | Apache-2.0 | Pesos completos en BF16, no caben en 16 GB |

## Limitaciones y advertencias
- El modelo tiene la censura eliminada: el autor delega la responsabilidad del contenido generado en quien lo usa.
- Riesgo de alucinación: no se han publicado tasas de alucinación; la KLD de 0,1078 indica pérdida apreciable frente a BF16.
- Idiomas: la ficha solo declara en, ru y multilingual; no hay confirmación de la calidad en castellano.
- Requiere el runtime Basalt v0.12.0; no hay instrucciones para otros servidores.
- El paquete no incluye el borrador MTP; solo DFlash 2.
- Hasta 80 de las 100 proyecciones de atención no provienen del checkpoint publicado sino de pesos de Unsloth a ~0,4 % de distancia, y no incorporan el ajuste pequeño que Unsloth aplicó a esas matrices.
- Las velocidades publicadas son probablemente inferiores a las reales, por falta de RAM libre en la prueba.
- La licencia Apache-2.0 se hereda del modelo base; conviene revisar los términos originales de Qwen.
- Algunos expertos (~1,2 GiB) se leen del SSD, lo que introduce latencia dependiente del almacenamiento.

## Enlaces
- [Página de Hugging Face del modelo](https://huggingface.co/svpak/Qwen4-35B-A3B-Uncensored-UD-IQ3_XXS-UD3.5-16GB-Basalt)
- [Paquete STQ 3,00 bpw del mismo autor](https://huggingface.co/svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt)
- [Versión uncensored de benthecarman](https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored)
- [Conversión Basalt de Biomanticus](https://huggingface.co/Biomanticus/Qwen4-35B-A3B-UD-IQ3_XXS-UD3.5-Basalt)
- [GGUF de Unsloth](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Modelo base Qwen](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Borrador especulativo DFlash 2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Runtime Basalt y release v0.12.0](https://github.com/jesdga95/basalt/releases/tag/v0.12.0)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Fork Basalt-Ada](https://github.com/KurrynDev13/Basalt-Ada)
- [Fork Basalt-Ampere](https://github.com/dunkman/Basalt-Ampere)
