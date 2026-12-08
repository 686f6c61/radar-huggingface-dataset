# Xylolabs/clef-Tenstorrent-Tensix-BFP4

## Resumen

Clef para Tenstorrent Tensix (BFP4) es una version cuantizada del modelo Cloudflare/clef, publicada por Xylolabs y optimizada para ejecutarse en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un sistema de decision y clasificacion de texto que, a partir de un estado estructurado y un conjunto de preguntas, produce distribuciones de probabilidad sobre opciones permitidas. Con 27.356.728.560 parametros totales, el repositorio ocupa 55 GB, de los cuales la variante empaquetada BFP4 reduce el peso a 23,59 GB.

La relevancia de esta ficha reside en que no es un modelo de lenguaje generativo al uso, sino un modelo de decision especializado que combina atencion transformer clasica con capas DeltaNet, y que se distribuye ya cuantizado para hardware de inferencia especifico. La cuantizacion usa block floating point: bfloat4_b en las proyecciones MLP, bfloat8_b en atencion y DeltaNet, y bf16 en el resto. La divergencia media en KL frente a BF16 es de 0,0093908380 sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens.

El modelo esta pensado para cargas de clasificacion y decision en produccion sobre aceleradores Tenstorrent, no para generacion abierta de texto. Soporta ingles y coreano, se publica bajo licencia Apache 2.0 y requiere codigo personalizado (`joint_schema_model`) para su carga y ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion y DeltaNet (modelo de decision y clasificacion) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | hasta 16.384 tokens (rango evaluado en la comparacion KL) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP, bfloat8_b en atencion y DeltaNet, bf16 en el resto); opcion de empaquetado BFP8 |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado Tensix BFP4/BFP8, layout TT-NN) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef es un sistema de decision que combina bloques de atencion transformer con capas DeltaNet, segun se deduce de la descripcion de la cuantizacion (se distingue explicitamente entre "attention and DeltaNet" y "MLP"). La entrada no es texto libre sino un registro estructurado con un campo `state` (por ejemplo, datos de una factura) y un bloque `questions` con preguntas tipadas (`choice`, `noul`), cada una con instrucciones y criterios u opciones. La salida es un vector de logits por pregunta que se normaliza con softmax sobre las opciones permitidas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de esta release es la cuantizacion block floating point para Tensix: las proyecciones del backbone usan el layout matricial [in, out] de TT-NN, con un fichero `quant4.json` que describe el formato por capa y un indice `model.safetensors.index.json` que mapea cada tensor a su shard. Se incluyen utilidades `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar el round-trip de los valores empaquetados contra el tensor original.

## Capacidades

- Clasificacion de texto y decision sobre opciones predefinidas: devuelve distribuciones de probabilidad sobre opciones permitidas para cada pregunta.
- Razonamiento sobre estado estructurado: procesa registros con campos anidados (por ejemplo, facturas con proveedor, importe, moneda y estado).
- Preguntas de tipo eleccion multiple (`choice`) y preguntas booleanas o de si/no (`noul`).
- Manejo de contextos de hasta 16.384 tokens en la evaluacion publicada.
- Capacidades multilingues limitadas a ingles y coreano.
- Ejecucion en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante TT-NN, con soporte de BFP4 y BFP8.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Clasificacion de facturas y documentos financieros: el modelo recibe un estado con campos como proveedor, importe, moneda y estado, y responde preguntas tipadas (por ejemplo, "cual es el estado de la factura" o "el total supera los 1000 USD"), devolviendo probabilidades calibradas sobre las opciones.
- Validacion de formularios y extraccion de decisiones: dado un registro estructurado, se pueden lanzar varias preguntas en una sola pasada y obtener la opcion mas probable por pregunta, util para pipelines de revision automatica.
- Enrutamiento y triaje de casos: clasificar tickets o expedientes en categorias predefinidas usando preguntas de tipo `choice` con criterios explicitos, lo que facilita la auditoria de la decision.
- Moderacion y etiquetado a escala sobre hardware Tenstorrent: al estar cuantizado a BFP4, permite desplegar clasificacion sobre NPU con menor huella de memoria (23,59 GB empaquetados) en lugar de GPU.
- Investigacion en cuantizacion block floating point: sirve como referencia reproducible para medir el impacto de BFP4/BFP8 en modelos de decision, con KL medio documentado frente a BF16.
- Despliegue en entornos con aceleradores Wormhole o Blackhole: integrable en infraestructura Tenstorrent mediante TT-NN, con scripts de empaquetado y verificacion incluidos.
- Procesamiento de documentos largos en ingles o coreano: el contexto evaluado de hasta 16.384 tokens permite incluir estados extensos y varias preguntas en un mismo registro.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente a BF16, no resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Formato | BFP4 (MLP bfloat4_b; atencion y DeltaNet bfloat8_b; resto bf16) |
| Tamano empaquetado | 23,59 GB |
| KL media frente a BF16 | 0,0093908380 |
| Conjunto de evaluacion | 44 registros, 55 preguntas, 40 preguntas etiquetadas, longitudes de 152 a 16.384 tokens |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 55 GB; la variante empaquetada BFP4 son 23,59 GB, por lo que en GPU se necesita al menos ese espacio mas overhead de activaciones y contexto.
- GPU recomendadas: no se especifican; la model card indica usar Transformers 5.23.0 y PyTorch con CUDA para la ruta de referencia, lo que sugiere GPUs con al menos 24-40 GB (A100 40/80 GB, H100, o consumer de gama alta con suficiente memoria).
- Cabe en GPU consumer: no confirmado; 23,59 GB empaquetados quedan por encima de los 24 GB de una RTX 4090 una vez se anaden activaciones, por lo que no es seguro en consumer sin cuantizacion adicional.
- Opciones de despliegue: TT-NN sobre NPU Tenstorrent Tensix (Wormhole, Blackhole); ruta de referencia con Transformers y PyTorch/CUDA; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-Tenstorrent-Tensix-BFP4 | 27,36 B | hasta 16.384 tokens (evaluado) | BFP4 Tensix, safetensors | Apache 2.0 | Hugging Face |
| Cloudflare/clef (base) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de clasificacion de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables de otros modelos de decision cuantizados para Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de decision y clasificacion, no generativo: no produce texto libre; solo distribuciones sobre opciones permitidas.
- Idiomas limitados a ingles y coreano; no se documenta soporte de castellano.
- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0093908380 frente a BF16; en dominios sensibles conviene validar la calibracion por caso.
- Requiere codigo personalizado (`joint_schema_model`) y una version concreta de Transformers (5.23.0); no es un pipeline estandar de `transformers`.
- La ruta en Tensix exige el layout [in, out] de TT-NN y el empaquetado previo con los scripts incluidos; un uso incorrecto del layout puede invalidar los resultados.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede haber decisiones erroneas cuando el estado de entrada es ambiguo o las opciones no cubren el caso real.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios respecto al modelo base y respetar las condiciones del codigo auxiliar (`CODE_LICENSE`).
- El repositorio se creo y actualizo en fechas de 2026; verificar la vigencia de la version de Transformers y de TT-NN antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef
- Codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado y verificacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo
- Licencia: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix/blob/main/LICENSE
