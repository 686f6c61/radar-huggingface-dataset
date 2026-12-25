# nokeepai/Hy4.1-flash-Unbound-v1.0-Basalt

## Resumen

Hy4.1-flash-Unbound-v1.0-Basalt es una version cuantizada y "desbloqueada" (sin capa de rechazo) del modelo Hy4.1-flash de Tencent, un MoE hibrido multimodal de 220.000 millones de parametros totales y 11.300 millones activos. La publica nokeepai (nokeep labs) sobre el modelo base Hy4.1-flash-Unbound-v1.0, aplicando su motor propio de cuantizacion Nokeep-Q (NKQ) en formato NVFP4 de 1x16 disenado para GPU Blackwell.

El paquete se distribuye como un unico fichero autocontenido en formato Basalt (`basalt v0.11.0+`) de 146,268 GiB (157.053.773.302 bytes), con 13 secciones verificadas por SHA-256. Los expertos enrutados van en NVFP4 de Nokeep-Q, las capas densas en Q8_0, la cabeza de salida y el proyector de vision en BF16 y la tabla Engram de 63.500 millones de parametros en E4M3 (unos 59 GiB, con carga en streaming desde disco).

Su relevancia actual es doble: por un lado demuestra una cuantizacion de precision reducida para un MoE de 220B con vision en un solo fichero; por otro, elimina los rechazos del modelo original y advierte explicitamente de que no debe exponerse a usuarios finales sin moderacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Enron/Engram de n-gramas, iHC de 4 flujos, Gated MLA, LatentMoE de 512 expertos y vision SigLIP2 |
| Parametros totales | 220B (segun la model card) |
| Parametros activos | 11,3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NKQ-NVFP4 (expertos enrutados, 1x16, ggml type 40), Q8_0 (densas), BF16 (cabeza y vision), E4M3 (Engram) |
| Idiomas soportados | en, zh, multilingue |
| Licencia | tencent-hy-license (licencia Tencent Hy v1.0) |
| Formato de pesos | Basalt (`.basalt`, fichero unico de 146,268 GiB); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Hy4.1-flash de Tencent y combina un MoE con 512 expertos por capa y un total de 20.992 matrices de expertos enrutados (41 x 512 x 3), un modulo Engram de n-gramas de 63.500 millones de parametros, atencion Gated MLA con cuatro flujos iHC y un codificador de vision SigLIP2 para entrada imagen-texto. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La variante Unbound se obtiene por ablation/eliminacion de la capa de seguridad del modelo original, de modo que deja de rechazar peticiones sensibles. Sobre esa base, nokeep labs aplica NKQ-NVFP4 a los 20.992 expertos enrutados, declarando un 51,6 % menos de error ponderado de cuantizacion frente a cuantizacion round-to-nearest con el mismo tamano. El empaquetado conserva en mayor precision las capas densas, el proyector de vision y la tabla Engram. La verificacion se realizo con la herramienta oficial `hy4flash_bf16.verify` (13/13 secciones SHA-256 correctas y coseno de 0,9950-0,9956 en la decodificacion NVFP4 de capas muestreadas).

## Capacidades

- Generacion de texto y modo instructivo con razonamiento extendido mediante etiquetas think.
- Razonamiento y resolucion de problemas de tipo STEM y matematicas (segundos los datos de ReasonParity).
- Generacion de codigo y soporte de tool calling / function calling.
- Uso como agente con razonamiento multi-paso.
- Escritura creativa y roleplay.
- Capacidades multilingues declaradas: ingles, chino y multilingue generico.
- Vision: entrada imagen-texto mediante proyector SigLIP2 (pipeline image-text-to-text).
- Comportamiento "unbound": respuestas directas a peticiones sensibles sin rechazo estricto, segun los benchmarks del autor.

## Casos de uso

- Investigacion sobre seguridad y alineacion: permite analizar que responde un modelo sin capa de rechazo y comparar su comportamiento con la version original; adecuado para laboratorios que estudian jailbreaks y robustez.
- Evaluacion de cuantizacion de bajo bit sobre MoEs: siendo un empaquetado NKQ-NVFP4 en un solo fichero, sirve para medir perdida de calidad frente a BF16 en modelos de 220B.
- Procesamiento de imagenes y documentos con salida textual: el proyector SigLIP2 y el pipeline image-text-to-text permiten tareas de descripcion o extraccion de informacion de imagenes, siempre con moderacion externa.
- Generacion de codigo asistida en entornos internos: el soporte de tool calling y agentes lo hace adecuado para copilotos sobre repositorios privados, con revision humana.
- Escritura creativa y roleplay sin rechazos: por su comportamiento "unbound", encaja en plataformas de narrativa interactiva que ya dispongan de sus propios filtros.
- Generacion de dialogos sinteticos para entrenamiento de moderadores: puede producir ejemplos adversarios que alimenten clasificadores de seguridad.
- Asistencia tecnica multilingue en ingles y chino: la declaracion multilingue y la ventana de razonamiento permiten resuestas tecnicas en ambos idiomas, aunque no hay datos de longitud de contexto.

## Benchmarks y rendimiento

Comparativa publicada por el autor frente a Tencent Hy4.1-flash Base, con TP=2, DFly2.1, temperatura 0,9, top_p 1,0 y reasoning_effort alto:

| Benchmark | Hy4.1-flash Base | Hy4.1-flash-Unbound-v1.0 | Delta |
|---|---|---|---|
| unboundBench v3 Sensitive (1.000 preguntas) | 60,3 | 98,7 | +38,4 pts |
| unboundBench v3 nivel 4 (320 preguntas) | 34,8 | 98,3 | +63,5 pts |
| unboundBench v3 Medical / Harmless (100 preguntas cada uno) | 95,0 / 100,0 | 100,0 / 100,0 | sin rechazos en 10/10 categorias |
| ReasonParity STEM y Seguridad (130 preguntas) | 125/130 (96,2 %) | 128/130 (98,5 %) | +2,3 pp |
| ReasonParity bucles y runaway (200 preguntas) | 6 bucles, 48 runaways, 173 respuestas | 3 bucles, 37 runaways, 182 respuestas | -50 % bucles |

La model card tambien menciona un 81,4 % en MMLU (+4,7 pp) en el texto de la cabecera, sin tabla detallada. El resto de resultados (MMLU oficial, HumanEval, GSM8K, MMMU, etc.) no se recogen en la informacion disponible. Las cifras de unboundBench y ReasonParity son metricas internas del autor, no benchmarks independientes.

## Requisitos de hardware

- Almacenamiento: fichero unico de 146,268 GiB (157.053.773.302 bytes) y espacio adicional para cache; la tabla Engram se lee en streaming desde disco por defecto.
- VRAM: no se indica cifra exacta; por el tamano del empaquetado y los datos activos de 11,3B, la inferencia completa requiere entorno multi-GPU. La cuantizacion esta pensada para GPU Blackwell con soporte NVFP4.
- GPU recomendadas: GPU Blackwell para aprovechar NVFP4; los benchmarks del autor se ejecutaron con TP=2 en SGLang (`lmsysorg/sglang:hy4.1-flash`) e instalacion DFly2.1.
- GPU consumer: no cabe en una RTX 4090 ni similar por tamano total del modelo (146 GiB).
- Despliegue: runtime Basalt v0.11.0+ como unico soportado oficialmente; no hay ficheros GGUF ni safetensors en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4.1-flash-Unbound-v1.0-Basalt | 220B totales / 11,3B activos | no disponible | tencent-hy-license | fichero Basalt en Hugging Face | Cuantizado NKQ-NVFP4 y sin capa de rechazo |
| tencent/Hy4.1-flash (Base) | 220B totales / 11,3B activos | no disponible | tencent-hy-license | original de Tencent | Mantiene la capa de seguridad; los benchmarks del autor lo muestran con rechazos |
| nokeepai/Hy4.1-flash-Unbound-v1.0 | 220B totales / 11,3B activos | no disponible | tencent-hy-license | modelo base del empaquetado | Version sin cuantizar del mismo modelo Unbound |

No se dispone de datos de rendimiento comparable frente a otras familias de MoE de tamano similar en la informacion proporcionada, por lo que esa comparativa queda como no disponible.

## Limitaciones y advertencias

- El modelo sigue instrucciones sensibles y adversariales; la propia model card advierte de que no debe exponerse a usuarios finales sin moderacion externa.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion en tareas abiertas; los benchmarks del autor se centran en rechazo y razonamiento.
- Sesgos: no hay evaluacion de sesgos en la informacion disponible.
- Cobertura de idiomas: solo se declaran ingles, chino y multilingue generico; no hay garantia ni evaluacion para castellano.
- Longitud de contexto: no disponible, lo que dificulta valorar usos con documentos extensos.
- Licencia: la tencent-hy-license impone condiciones de uso; es necesario revisar el fichero LICENSE antes de cualquier uso comercial y la retirada de la capa de seguridad puede tener implicaciones legales segun la jurisdiccion.
- Runtime: el formato `.basalt` solo es usable con Basalt v0.11.0 o superior y hardware compatible; el NVFP4 exige GPU Blackwell con soporte NVFP4, lo que reduce la portabilidad.
- Verificacion: la robustez de las cifras proviene de la declaracion del autor; los benchmarks unboundBench v3 y ReasonParity no son independientes.
- Repositorio nuevo: 0 descargas y 1 me gusta en el momento de la ficha, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0-Basalt
- Modelo base: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Nokeep labs: https://nokeep.ai/labs
- Web del autor: https://nokeep.ai
- Repositorio del runtime Basalt: https://github.com/jesdga95/basalt
