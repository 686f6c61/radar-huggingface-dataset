# zenlm/zen5-gguf

## Resumen

`zenlm/zen5-gguf` es un repositorio de la familia Zen LM (Hanzo AI, Inc. y Zoo Labs Foundation) creado el 30 de mayo de 2026 y etiquetado como GGUF bajo licencia Apache-2.0. Pese al nombre y al tamano del repositorio (22,6 GB), la model card indica explicitamente que la revision actual **no contiene pesos `.gguf` descargables**: se trata de un listado de documentacion y especificacion de un candidato denominado Zen 5 35B-A3B, derivado de Qwen3.6-35B-A3B, con arquitectura MoE y unos 3B parametros activos por token.

La model card documenta que el commit inicial del 30 de mayo de 2026 fue un GGUF de terceros derivado de Qwen3.6-35B-A3B y que fue retirado a la espera de una alineacion canonica en BF16 y de una verificacion independiente denominada `hanzo-gate`. Por tanto, el repositorio funciona como ficha de procedencia y trazabilidad, no como punto de descarga operativo.

Su relevancia practica es limitada para inferencia directa: quien busque el modelo MoE 35B-A3B de pesos vivos debe acudir a las publicaciones activas de la familia Zen 7 (`zenlm/zen7-35b-a3b` y sus variantes GGUF, nvfp4 y MLX 4-bit) o a Qwen3.6-35B-A3B. Este repositorio es util, en cambio, para auditar la genealogia de pesos y las condiciones de verificacion que Zen LM exige antes de publicar artefactos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE, candidato derivado de Qwen3.6-35B-A3B (upstream); la model card cita tambien GDN en la linea Zen 5 Nano |
| Parametros totales | 35B (denominacion 35B-A3B); no se detalla desglose propio en este repositorio |
| Parametros activos | aproximadamente 3B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF declarado en el nombre del repositorio; pesos no publicados (0 B pendientes). En la familia se citan Q4_K_M, Q8_0, nvfp4, MLX 4-bit y PTQ1_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (atribuciones upstream conservadas en `NOTICE`) |
| Formato de pesos | GGUF (segun el repositorio, sin ficheros de pesos descargables en la revision actual) |

## Arquitectura y entrenamiento

La model card describe este repositorio como la ficha de procedencia de un candidato Zen 5 35B-A3B basado en Qwen3.6-35B-A3B, modelado como Mezcla de Expertos con una activacion aproximada de 3B parametros por token sobre un total de 35B. La variante fue publicada en mayo de 2026 como GGUF de terceros y retirada por incompatibilidad con los requisitos internos de alineacion canonica en BF16 y de verificacion independiente `hanzo-gate` (12/12 PASS).

No se ofrece en esta model card informacion sobre numero de tokens de entrenamiento, composicion del dataset, fases de post-entrenamiento (RLHF, DPO, RL) ni innovaciones tecnicas propias de esta variante. La unica referencia arquitectonica adicional aparece en la tabla de linaje, donde la linea Zen 5 Nano se describe como hibrida GDN + MoE en especificacion. En la linea Zen 7, la model card detalla que el 35B-A3B tiene 56,82B parametros totales por la inclusion de capas PLE (20,50B) mas un nucleo de 36,32B, dato que no se confirma como aplicable a este candidato Zen 5.

## Capacidades

- Generacion de texto autoregresiva en un modelo MoE con activacion dispersa de aproximadamente 3B parametros por token.
- Razonamiento y generacion de codigo segun la etiqueta de la coleccion Zen 5 ("compact reasoning with nano").
- Capacidades de un modelo de tipo Qwen3.6 MoE, supeditadas a la disponibilidad efectiva de pesos: no verificables en este repositorio.
- Tool calling, function calling y comportamiento agente: no disponibles como dato en la model card; Zen 7 se posiciona explicitamente para "code and agents".
- Soporte multilingue: no disponible (no se declaran idiomas en la model card ni en las etiquetas del repositorio).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria de procedencia de artefactos cuantizados: revisar el historial de commits y el estado de verificacion (`hanzo-gate`) para decidir si un GGUF de terceros es admisible en un inventario interno. Este repositorio actua como registro de trazabilidad.
- Seleccion de modelo para despliegue local: usar esta ficha para descartar la variante Zen 5 35B-A3B sin pesos y redirigir el despliegue a `zenlm/zen7-35b-a3b-GGUF` (Q4_K_M / Q8_0) o a Qwen3.6-35B-A3B.
- Documentacion de linaje en equipos de governance de IA: la tabla de generaciones Zen 1-8 con repositorios canonicos y colecciones sirve como inventario verificable de modelos Apache-2.0 de la organizacion.
- Integracion en entornos de inicio rapido: un modelo MoE con ~3B parametros activos por token permite inferencia con coste por token cercano a un modelo denso de 3B, adecuado para prototipos de razonamiento y codigo en estaciones de trabajo.
- Evaluacion comparativa de cuantizaciones: dado el catalogo de variantes de la familia (Q4_K_M, Q8_0, nvfp4, MLX 4-bit, PTQ1_0), resulta util para planificar experimentos de calidad/latencia frente a 16-bit.
- Revision de cumplimiento de licencia: verificar atribuciones upstream en `NOTICE` y las condiciones Apache-2.0 antes de redistribuir derivados GGUF en un producto comercial.
- Uso en pipelines de codigo y agentes: solo admisible si se sustituye por una variante con pesos activos (Zen 7 35B-A3B), que la model card orienta especificamente a codigo y agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo menciona una metrica del modelo hermano Zen 5 Nano 9B en MLX 4-bit: Blind `SEI v1.0` de 25,51 con recibos de evaluacion verificados en `eval_receipts/`. No corresponde a este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica a la revision actual, que no publica pesos (0 B). Para el candidato de 35B con ~3B activos, las cifras dependen de la cuantizacion elegida y no se proporcionan en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. La linea Zen 7 35B-A3B se distribuye tambien en nvfp4, lo que presupone hardware NVIDIA Blackwell para esa cuantizacion concreta.
- Encaje en GPU de consumo: no verificable sin pesos; la activacion de ~3B parametros por token reduce los requisitos de computo, pero la huella de memoria la marca el total de parametros (35B en este candidato) y la precision.
- Opciones de despliegue: llama.cpp u otros runtimes GGUF (Ollama, LM Studio, llama.cpp server) serian compatibles con el formato declarado; vLLM y TGI no se mencionan en la documentacion disponible. Para Apple Silicon, la familia ofrece variantes MLX 4-bit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Estado de pesos |
|---|---|---|---|---|---|
| `zenlm/zen5-gguf` (candidato) | 35B | ~3B | no disponible | Apache-2.0 | Sin pesos publicados (0 B) |
| `Qwen/Qwen3.6-35B-A3B` (upstream) | 35B | ~3B | no disponible en esta ficha | no indicada | Publicado |
| `zenlm/zen7-35b-a3b` | 56,82B totales (20,50B PLE + 36,32B nucleo) | ~3B | no disponible | Apache-2.0 | BF16, GGUF Q4_K_M/Q8_0, nvfp4, MLX 4-bit |
| `zenlm/zen5` (Nano 9B) | 9B | no aplica (linea compacta) | no disponible | Apache-2.0 | MLX 4-bit, 9,39 GB |
| `zenlm/zen6-gguf` | 27B dense / Mini PTQ1_0 | no aplica | no disponible | Apache-2.0 | GGUF PTQ1_0 |

## Limitaciones y advertencias

- El repositorio ocupa 22,6 GB pero la model card declara explicitamente que no hay pesos `.gguf` descargables en la revision actual; cualquier pipeline que asuma descarga inmediata fallara.
- Los pesos se publicaran, segun el autor, solo tras alineacion canonica en BF16 y una verificacion independiente `hanzo-gate` con resultado 12/12 PASS; no se indica fecha.
- Al derivar de un GGUF de terceros sobre Qwen3.6-35B-A3B, la procedencia y la fidelidad de la cuantizacion no estan garantizadas por Zen LM en esta revision.
- Riesgo de confusion con `zenlm/zen7-35b-a3b-GGUF`: misma denominacion comercial "35B-A3B" con configuracion distinta (Zen 7 declara 56,82B totales). Verificar el identificador exacto antes de desplegar.
- Licencia Apache-2.0 permite uso comercial, pero exige conservar LICENSE y NOTICE con atribuciones upstream; las condiciones de la licencia original de Qwen3.6 no se detallan en esta model card y deben comprobarse aparte.
- No se declaran idiomas soportados ni longitud de contexto, lo que impide dimensionar despliegues sin consultar la ficha del modelo base.
- Sesgos conocidos y tasas de alucinacion: no disponibles; al ser un derivado de un modelo generico, hereda los sesgos del modelo base.
- Etiquetas think: la model card no documenta el uso de etiquetas think en este repositorio; en la linea Zen 3 se menciona razonamiento conmutable, pero no se traslada como capacidad verificada aqui.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen5-gguf
- Commit retirado: https://huggingface.co/zenlm/zen5-gguf/commit/07866e85db049480fd1b0c3bb0738e4bb7ebae2c
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Sitio del proyecto: https://zenlm.io
- Modelos: https://zenlm.io/models
- Documentacion: https://docs.hanzo.ai/docs/models/zen
- Investigacion: https://zenlm.io/research
- Papers: https://papers.hanzo.ai
- Blog: https://zenlm.io/blog
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Hanzo Factory: https://factory.hanzo.ai/zenlm
- HIP-0311 / HIP-0300: https://hips.hanzo.ai
- Coleccion Zen 5: https://huggingface.co/collections/zenlm/zen-5-compact-reasoning-with-nano
- Zen 5 Nano 9B: https://huggingface.co/zenlm/zen5
- Zen 7 35B-A3B (BF16): https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 7 35B-A3B GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Zen 7 35B-A3B nvfp4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Zen 7 35B-A3B MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Zen 6: https://huggingface.co/zenlm/zen6
- Zen 6 GGUF: https://huggingface.co/zenlm/zen6-gguf
- Zen 8 (preview): https://zenlm.io/zen8
