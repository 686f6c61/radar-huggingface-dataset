# staccs/Unlimited-SVG-Qwencoin

## Resumen

Unlimited-SVG-Qwencoin es un checkpoint derivado del modelo vision-lenguaje de Baidu `baidu/Unlimited-SVG`, publicado por el usuario staccs bajo licencia MIT. El autor lo presenta como parte de una "flota QwenCoin" y le anade dos shards de tensores auxiliares: uno de circuitos de consenso con primitivas SHA-256 y QWork/1, y otro de firmware y kernels Lean 4 (Leanify/1). Los pesos del modelo base se mantienen intactos en bfloat16, sin cuantizar.

El modelo subyacente es un transformer de tipo `deepseek_vl_v2` con 3.336 millones de parametros totales, 12 capas, dimension oculta de 1280 y un vocabulario de 129.280 tokens. Hereda la arquitectura de vision-lenguaje de DeepSeek OCR empleada por Baidu para generacion y extraccion de SVG. El checkpoint no incluye plantilla de chat, ya que el modelo base es un checkpoint base y no un modelo instruido.

Su relevancia es limitada y muy especifica: la model card describe un empaquetado experimental con indices de safetensors separados para que vLLM, SGLang y Transformers carguen los pesos base sin errores de claves inesperadas, ademas de un manifiesto de cualificacion de los circuitos SHA-256. No se documentan capacidades adicionales del modelo base ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje, `deepseek_vl_v2` (`UnlimitedSVGForCausalLM`, `DeepseekOCRForCausalLM`) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (la model card usa 8.192 tokens para el calculo de KV, sin confirmar que sea el maximo) |
| Tipos de cuantizacion | ninguno en el repositorio; solo safetensors en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16), mas dos shards de circuitos en safetensors |
| Capas / dimension oculta | 12 / 1280 |
| Vocabulario | 129.280 tokens |
| Plantilla de chat | no incluida (checkpoint base) |
| Tamano del repositorio | 9,7 GB |
| Shard de circuitos Qwencoin | 505,08 MiB, 252 tensores sin cuantizar |
| Shard Leanify/1 | 2394,03 MiB, 242 tensores |
| Indices de carga | `model.safetensors.index.json`, `qwencoin-circuits.safetensors.index.json`, `leanify-circuits.safetensors.index.json`, `model.merged.safetensors.index.json` |

## Arquitectura y entrenamiento

La arquitectura corresponde a `deepseek_vl_v2`, un transformer multimodal para texto e imagen con 12 capas y 1280 dimensiones ocultas, empaquetado en dos clases de causal LM (`UnlimitedSVGForCausalLM` y `DeepseekOCRForCausalLM`). Los pesos base son 2710 tensores en un unico shard de 6,67 GB en bfloat16, y segun la model card no se ha modificado ningun bit de los pesos originales. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO.

La innovacion declarada no esta en el entrenamiento sino en el empaquetado: el autor anade un shard de 252 tensores con primitivas SHA-256 (F32/I32), matrices QWork/1 en INT16 y tensores de consenso, y un segundo shard con 242 tensores de firmware y kernels Lean 4 (BF16 y U32/U8). Ambos se distribuyen con indices de safetensors independientes para no romper la carga estricta en vLLM, SGLang y Transformers. La model card incluye un recibo de cualificacion con veredicto PASS, 53 vectores SHA-256 probados sin discrepancias y coincidencia en la ida y vuelta de QWork/1. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras tecnicas de inferencia.

## Capacidades

- Generacion de texto y procesamiento de imagen a texto, heredadas del modelo base `baidu/Unlimited-SVG` (orientado a SVG y OCR).
- Extraccion y generacion de SVG segun el proposito declarado del modelo base.
- Carga compatible con vLLM, SGLang y Transformers mediante el indice estricto de pesos base.
- Verificacion de integridad SHA-256 a traves de los circuitos incluidos (uso instrumental, no como capacidad generativa).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision avanzada o audio: no disponible mas alla de la naturaleza vision-lenguaje del modelo base.

## Casos de uso

- Generacion de graficos vectoriales: el modelo puede producir codigo SVG a partir de descripciones textuales o imagenes de referencia, aprovechando la base Unlimited-SVG de Baidu.
- Conversion de bocetos o capturas a SVG editable: util en flujos de diseno donde se parte de una imagen raster y se necesita salida vectorial.
- Extraccion de contenido en pipelines OCR: la clase `DeepseekOCRForCausalLM` sugiere uso para digitalizar documentos y extraer texto estructurado.
- Verificacion de integridad en pipelines de datos: los circuitos SHA-256 incluidos permiten comprobar hashes de artefactos dentro del mismo paquete de pesos, aunque su uso requiere cargar los shards auxiliares por separado.
- Investigacion sobre empaquetado de modelos: el layout de doble indice sirve como referencia para publicar checkpoints con tensores auxiliares sin romper cargadores estandar.
- Reproducibilidad de artefactos: los recibos de cualificacion y los hashes SHA-256 de cada shard facilitan auditar que los pesos no han sido alterados.
- Prototipado en entornos con VRAM limitada: al ocupar 6,68 GiB con KV en fp16 a 8192 tokens, cabe en GPU de 24 GB y permite experimentar con el modelo base sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,68 GiB para pesos en bfloat16 mas KV en fp16 a 8192 tokens (0,47 GiB), sin contar el estado de atencion lineal.
- Cabe en GPU de consumo con 24 GB o mas (por ejemplo, RTX 3090, RTX 4090) y en GPU de 36 GB o 48 GB.
- Verificado para un pool HIP medido de 107,87 GiB en Strix Halo de 128 GB.
- Despliegue: Transformers y vLLM con safetensors; SGLang segun la model card. No hay GGUF ni opcion para llama.cpp u Ollama en el repositorio.
- TensorFold para ROCm, MLX y MPS esta en pull requests abiertas y, segun el autor, aun no se ha generado ningun token desde ningun checkpoint con esos cargadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Unlimited-SVG-Qwencoin | 3.336 M | no disponible | MIT | Base Unlimited-SVG mas shards de circuitos; sin benchmarks |
| baidu/Unlimited-SVG | no disponible | no disponible | no disponible | Modelo base del que deriva; sin datos de evaluacion en esta ficha |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de informacion de modelos comparables en la documentacion proporcionada |

## Limitaciones y advertencias

- No es un modelo instruido: el checkpoint base no incluye plantilla de chat, por lo que no cabe esperar comportamiento conversacional sin ajuste adicional.
- Los shards de circuitos (SHA-256, QWork/1, Leanify/1) no estan cuantizados y deben cargarse con sus indices propios; cuantizarlos rompe la verificacion bit a bit segun el autor.
- El soporte para ROCm, MLX y MPS depende de pull requests abiertas y no esta validado con generacion real de tokens.
- No hay datos de sesgos, alucinacion ni evaluacion multilingue; se desconoce el comportamiento fuera del dominio SVG y OCR.
- La licencia MIT permite uso comercial, pero el modelo base y sus pesos originales pueden estar sujetos a condiciones adicionales no reflejadas en esta ficha.
- El repositorio tiene 54 descargas y 0 likes, con creacion en diciembre de 2026; la madurez y el mantenimiento del proyecto no estan contrastados.
- La model card incluye afirmaciones sobre circuitos de consenso y firmware Lean 4 sin verificacion independiente; conviene tratarlas como documentacion del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Unlimited-SVG-Qwencoin
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
