# Xylolabs/clef-flash-Tensix-BFP4

## Resumen

Clef-Flash-Tensix-BFP4 es una cuantizacion del modelo Cloudflare/clef-flash realizada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo generativo al uso, sino de un modelo de decision y clasificacion de texto que evalua opciones permitidas en una sola pasada hacia adelante, devolviendo distribuciones de probabilidad sobre las respuestas candidatas. El modelo base, clef-flash, procede de Cloudflare y esta disenado para tareas de clasificacion estructurada sobre registros con estado y preguntas.

El interes de esta publicacion radica en el formato de cuantizacion: block floating point de 4 bits (bfloat4_b) aplicado a las proyecciones de atencion, DeltaNet y MLP, manteniendo el resto de pesos en bf16. El resultado es un paquete de 9,12 GB con una divergencia KL media de 0,0084616933 respecto a BF16, lo que indica una degradacion muy contenida para un formato de 4 bits. El repositorio completo ocupa 19,1 GB y contiene 9.409.813.744 parametros.

La relevancia actual del modelo es doble: por un lado, demuestra un flujo de cuantizacion funcional para hardware Tenstorrent, un ecosistema emergente de aceleradores alternativos a GPU; por otro, el modelo base emplea un esquema de evaluacion por opciones que evita la generacion autoregresiva, lo que simplifica el despliegue en produccion para tareas de decision acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (hibrida atencion/DeltaNet) y MLP; modelo de decision por evaluacion de opciones |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16.384 tokens en los registros de evaluacion publicados |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion, DeltaNet y MLP; resto en bf16; soporte de empaquetado BFP8 via `--as bfp8` |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con index JSON), empaquetado Tensix via `pack_tensix.py` |

## Arquitectura y entrenamiento

El modelo base clef-flash emplea una arquitectura hibrida que combina mecanismos de atencion con capas DeltaNet, un tipo de modelo de estado recurrente lineal que reduce el coste computacional en secuencias largas. Sobre esa columna vertebral se anaden bloques MLP convencionales. La variante publicada por Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento de tipo GPTQ adaptada a block floating point, con pesos almacenados en formato bfloat4_b para las proyecciones del backbone y bf16 para el resto. El script `pack_tensix.py` reempaqueta los tensores en el layout [in, out] que espera TT-NN, y `verify_grid.py` valida el round-trip de los valores empaquetados contra los originales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card unicamente documenta el proceso de cuantizacion y la evaluacion de divergencia KL, no el entrenamiento original. La innovacion tecnica destacable es la propia cuantizacion BFP4 para Tensix: el formato block floating point comparte un exponente por bloque, lo que permite representar valores de 4 bits con mejor rango dinamico que un entero de 4 bits convencional, a costa de requerir soporte hardware especifico.

## Capacidades

- Clasificacion de texto mediante evaluacion de opciones: el modelo recibe un registro con estado y preguntas tipadas (`choice`, `noul`) y devuelve logits por opcion en una sola pasada.
- Preguntas de tipo eleccion multiple con criterios etiquetados.
- Preguntas booleanas o de umbral (`noul`) sobre el estado del registro.
- Procesamiento de registros de hasta 16.384 tokens.
- Evaluacion conjunta de multiples preguntas en un mismo forward pass.
- Soporte bilingue limitado a ingles y coreano.
- Integracion con TT-NN para ejecucion en NPU Tenstorrent Wormhole y Blackhole.
- No soporta generacion de texto libre, tool calling, agentes ni vision segun la informacion disponible.

## Casos de uso

- Clasificacion de facturas y documentos financieros: el modelo evalua preguntas como el estado de una factura o si el total supera un umbral, devolviendo probabilidades calibradas por opcion, lo que encaja en pipelines de cuentas por pagar.
- Triaje de tickets de soporte: dado un registro con el estado del ticket, se pueden formular preguntas de eleccion multiple sobre categoria, prioridad o necesidad de escalado, todo en un unico forward pass.
- Validacion de formularios y extraccion estructurada: el esquema de estado y preguntas permite verificar campos y decidir entre opciones predefinidas sin generacion autoregresiva, reduciendo el riesgo de alucinacion.
- Moderacion de contenido acotada: con opciones etiquetadas explicitamente, el modelo asigna probabilidad a cada categoria de moderacion sobre el texto de entrada.
- Despliegue en hardware Tenstorrent: el formato BFP4 y los scripts de empaquetado permiten ejecutar el modelo en NPU Wormhole o Blackhole, util en entornos con restricciones de suministro de GPU o requisitos de eficiencia energetica.
- Enrutamiento de decisiones en backend: clasificar registros de estado en acciones discretas (aprobar, rechazar, revisar) con umbrales de confianza derivados de las probabilidades de salida.
- Investigacion en cuantizacion: el paquete sirve como referencia reproducible para estudiar el impacto de BFP4 frente a BF16 en un transformer hibrido con DeltaNet.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 (BFP4) | 0,0084616933 |
| Tamano empaquetado (BFP4) | 9,12 GB |
| Registros evaluados | 44 |
| Preguntas evaluadas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud de registros | 152 a 16.384 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica de calidad publicada es la divergencia KL respecto a BF16 sobre el conjunto de evaluacion descrito.

## Requisitos de hardware

- Inferencia en GPU: el paquete BFP4 ocupa 9,12 GB empaquetado; en memoria de GPU con CUDA se requiere Transformers 5.23.0 y PyTorch con CUDA. Una GPU con 16 GB de VRAM o mas es suficiente para el paquete cuantizado.
- Inferencia en NPU: soportado en Tenstorrent Wormhole y Blackhole mediante TT-NN, con layout TILE_LAYOUT y memoria DRAM.
- GPU consumer: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) y previsiblemente en GPUs de 16 GB; para GPUs de 12 GB no hay confirmacion en la informacion disponible.
- Despliegue: Transformers con codigo personalizado (`joint_schema_model`), scripts `pack_tensix.py` y `verify_grid.py` para empaquetado Tensix. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tensix-BFP4 | 9,41 B | hasta 16.384 tokens | BFP4 + bf16 | Apache 2.0 | Tensix (Wormhole, Blackhole) y CUDA |
| Cloudflare/clef-flash (base) | no disponible | no disponible | bf16 | Apache 2.0 | GPU |
| Alternativas de clasificacion de 7-9 B cuantizadas a 4 bits | ~7-9 B | variable | GPTQ/AWQ INT4 | variable | GPU |

No se dispone de datos de rendimiento comparativo frente a otros modelos de clasificacion en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Modelo de decision, no generativo: no produce texto libre ni admite tool calling, agentes o razonamiento multi-paso.
- Cobertura linguistica reducida a ingles y coreano; el rendimiento en castellano no esta documentado.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,0084616933 frente a BF16; en dominios sensibles a la calibracion de probabilidades conviene validar el impacto.
- El conjunto de evaluacion es pequeno (44 registros, 55 preguntas), lo que limita la confianza estadistica de las metricas publicadas.
- Requiere codigo personalizado (`joint_schema_model`) y una version concreta de Transformers (5.23.0), lo que complica la integracion en stacks estandar.
- El soporte Tensix depende de TT-NN y del empaquetado con `pack_tensix.py`; no hay garantia de funcionamiento fuera de las arquitecturas Wormhole y Blackhole documentadas.
- Riesgo de alucinacion no cuantificado: al evaluar opciones, el modelo puede asignar probabilidad alta a opciones incorrectas si el estado del registro es ambiguo.
- Licencia Apache 2.0 permite uso comercial, pero los cambios deben documentarse en `NOTICE` y las herramientas auxiliares mantienen los mismos terminos.
- No se han publicado sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/clef-flash-Tensix-BFP4/blob/main/BENCHMARKS.md
