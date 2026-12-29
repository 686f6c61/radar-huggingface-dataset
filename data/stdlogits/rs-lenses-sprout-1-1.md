# stdlogits/rs-lenses-sprout-1.1

## Resumen

`rs-lenses-sprout-1.1` es un conjunto de lentes lineales (matrices de interpretabilidad) publicadas por stdlogits para los modelos de la familia Sprout 1.1. No es un modelo generativo en si mismo, sino un artefacto de analisis mecanicista: transforma un vector interno del modelo en un ranking sobre el vocabulario, permitiendo inspeccionar que "quiere decir" el modelo en una capa concreta.

Las lentes se ajustan sobre los modelos Sprout 1.1, una suite de 16 capas con arquitectura hibrida Block Attention Residual (BAR), que intercala capas Gated DeltaNet con capas Token-Gated Attention. El paquete incluye dos lentes complementarias: la R-lens (que lee un vector del residual stream en la capa L tras la accion de las capas posteriores, usando la norma final y la matriz de unembedding) y la S-lens (que lee que entradas producen un vector en la capa L, usando los embeddings).

El artefacto es relevante para investigadores en interpretabilidad porque los modelos Sprout 1.1 estan disenados para que cada canal de mezcla tenga una base neuronal natural, evitando la necesidad de bases ICA sinteticas. El repositorio ocupa 5.5 GB e incluye lentes para las variantes pico (d=768, 266M), nano (d=1152, 538M) y micro (d=1536, 903M), ademas de la variante tga-micro (898M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (matrices [d, d] por capa) para modelos hibridos Block Attention Residual (BAR) |
| Parametros totales | No aplica (artefacto de interpretabilidad); modelos asociados: 266M, 538M, 898M y 903M |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch) |

## Arquitectura y entrenamiento

Las lentes se ajustan con un unico estimador sobre el mismo conjunto de 512 documentos web. La R-lens mapea el vector del residual stream en la capa L (en cuatro sitios por capa: `out`, `mid`, `attn` e `in`) hasta la salida del `readout_router`, que alimenta la norma final. La S-lens mapea desde los embeddings hasta las entradas de MLP y a las salidas. El paquete tambien incluye R-Hessian y S-Hessian.

Los modelos Sprout 1.1 subyacentes son hibridos BAR de 16 capas con celda de tamano 4: 12 capas Gated DeltaNet intercaladas 3:1 con 4 capas NoPE Token-Gated Attention, entrenadas con `QK-SiLU` y puertas de salida sigmoideas. La variante `btga-bgdn` usa QK bilineal por cabeza (`qᵀ B_h k`) para separar canales QK fusionados en neuronas K y Q naturales; `tga-micro` mantiene canales QK fusionados.

## Capacidades

- Interpretabilidad mecanicista: lectura de vectores internos de capa como distribuciones sobre el vocabulario.
- Analisis de neuronas naturales: MLP, OV, K y Q en todas las 16 capas.
- Ajuste de lentes R y S, ademas de Hessianas R y S, por capa y sitio.
- Evaluacion de fiabilidad split-half por capa incluida en la documentacion.
- No es un modelo generativo: no soporta tool calling, agentes ni generacion de texto.

## Casos de uso

- Auditoria de neuronas: inspeccionar que token favorece cada neurona OV o K/Q en una capa concreta para entender circuitos internos.
- Analisis de atribucion de entradas: usar la S-lens para identificar que embeddings activan un vector interno de interes.
- Estudio de modelos hibridos SSM/attention: comparar el comportamiento de las capas Gated DeltaNet frente a las Token-Gated Attention con las mismas lentes.
- Investigacion de rutas BAR: rastrear como el `readout_router` agrega informacion de celdas previas mediante las lentes por sitio (`in`, `mid`, `attn`, `out`).
- Validacion de disenos interpretables: comprobar si la base neuronal natural de Sprout 1.1 produce lecturas mas limpias que bases ICA sinteticas en transformadores estandar.
- Reproduccion de resultados: el dataset `stdlogits/neuron-lens-sprout-1.1` y el codigo en GitHub permiten replicar los analisis del articulo arXiv:2508.21258.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta diferencias split-half por capa como medida de fiabilidad de las lentes (por ejemplo, R-lens `out` en pico: 0.00-0.08; `mid`: 0.08-0.31; nano `mid`: 0.08-0.33; micro `mid`: 0.09-0.28).

## Requisitos de hardware

- Almacenamiento: 5.5 GB para el repositorio completo de lentes.
- VRAM: las lentes son matrices [d, d] por capa y sitio; para d=1536 son unos pocos MB por matriz. El coste dominante es cargar el modelo Sprout 1.1 asociado (266M-903M parametros).
- GPU: cualquier GPU consumer con 8-16 GB puede cargar los modelos pequenos de la suite; las lentes en si caben en CPU.
- Despliegue: PyTorch (`.pt`); no aplica vLLM, llama.cpp, Ollama ni TGI para el artefacto de lentes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Modelos objetivo | Capas / d | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rs-lenses-sprout-1.1` | Sprout 1.1 (pico, nano, micro, tga-micro) | 16 capas; d 768/1152/1536 | MIT | Hugging Face |
| `rs-lenses-qwen3` | Qwen3 | No disponible | No disponible | Hugging Face |
| `rs-lenses-gemma-4` | Gemma 4 12B | No disponible | No disponible | Hugging Face |
| `rs-lenses-olmo-3` | OLMo 3 7B | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene un modelo generativo: no debe usarse para inferencia de texto.
- Las lentes son aproximaciones lineales; la fiabilidad split-half varia por capa y sitio (hasta 0.31 en R-lens `mid` en pico), por lo que las lecturas de capas intermedias son menos fiables.
- Los modelos Sprout 1.1 son pequenos (266M-903M) y no estan orientados a tareas de produccion como generacion de codigo o razonamiento complejo.
- La model card no documenta idiomas soportados, sesgos ni riesgos de alucinacion de los modelos base.
- La licencia MIT aplica al artefacto de lentes; verificar la licencia de los modelos Sprout 1.1 antes de uso comercial.
- No se han publicado benchmarks de los modelos base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/rs-lenses-sprout-1.1
- Modelo base Sprout 1.1: https://huggingface.co/stdlogits/sprout-1.1
- Variantes: https://huggingface.co/stdlogits/sprout-1.1/tree/main/sprout-1.1-btga-bgdn
- Dataset de neuron-lens: https://huggingface.co/datasets/stdlogits/neuron-lens-sprout-1.1
- Codigo y metodos: https://github.com/stdlogits/neuron-lens
- Articulo: https://arxiv.org/abs/2508.21258
- Otras lentes: https://huggingface.co/stdlogits/rs-lenses-qwen3, https://huggingface.co/stdlogits/rs-lenses-qwen3.5, https://huggingface.co/stdlogits/rs-lenses-gemma-4, https://huggingface.co/stdlogits/rs-lenses-olmo-3, https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid, https://huggingface.co/stdlogits/rs-lenses-olmicro, https://huggingface.co/stdlogits/rs-lenses-pythia, https://huggingface.co/stdlogits/rs-lenses-daughter
