# stdlogits/drowse-web-gemma3-270m-instruments

## Resumen

`stdlogits/drowse-web-gemma3-270m-instruments` es un paquete de artefactos de interpretabilidad para el modelo Gemma 3 270M, publicado por stdlogits como complemento opcional de su proyecto drowse, una herramienta de analisis de activaciones que funciona en el navegador. No se trata de un checkpoint de Transformers ni de un modelo generativo entrenado desde cero: contiene lentes R y S ajustadas por el autor sobre las activaciones del modelo base, lecturas y contrastes por capa para neuronas y cabezas de atencion, y una reempaquetado del autoencoder disperso Gemma Scope 2 de Google DeepMind para la corriente residual tras la capa 12 (16 000 caracteristicas, configuracion `l0_medium`).

El paquete resuelve un problema concreto de la investigacion en interpretabilidad: llevar herramientas de analisis de representaciones internas a un entorno WebGPU sin necesidad de infraestructura de servidor. Las lentes se ajustaron sobre FineWeb-Edu (`sample-10BT`, revision `87f09149`) y los manifiestos registran el corpus exacto y su hash, de modo que los resultados son reproducibles y auditables. El repositorio ocupa aproximadamente 0,5 GB y se distribuye con una licencia compuesta (`mixed-artifact-licenses`) que se aplica componente a componente.

Es relevante ahora porque la interpretabilidad mecanica de modelos pequenos desplegados en el navegador es un nicho poco cubierto: Gemma 3 270M es lo bastante pequeno para ejecutarse en WebGPU y lo bastante capaz para que sus circuitos internos merezcan estudio. Este paquete permite inspeccionar que dispone al modelo a decir un vector (lente R) y que tokens parece haber leido (lente S) sin salir del navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefactos de interpretabilidad (lentes R/S, unidades, SAE) sobre Gemma 3 270M; no es un transformer entrenado de nuevo |
| Parametros totales | No disponible para el paquete; el modelo base Gemma 3 270M tiene 270 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Gemma 3 270M) |
| Tipos de cuantizacion | No disponible (artefactos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | `mixed-artifact-licenses` (por componente, ver LICENSES.md) |
| Formato de pesos | safetensors (matrices ajustadas y estadisticas; no es un checkpoint de Transformers) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo generativo. Su contenido son matrices y estadisticas ajustadas sobre las activaciones internas de Gemma 3 270M. La lente R modela la direccion de la representacion que dispone al modelo a emitir cierta salida; la lente S modela que tokens de entrada parecen haber sido leidos. Ambas se ajustaron sobre el subconjunto `sample-10BT` de FineWeb-Edu en la revision `87f09149`, y cada manifiesto guarda el corpus y su hash para trazabilidad.

El componente de unidades incluye lecturas y contrastes por capa para neuronas y cabezas de atencion, ligados a las lentes y a las estadisticas neutras del paquete principal (`stdlogits/drowse-web-gemma3-270m`). El tercer componente es el SAE Gemma Scope 2 de Google DeepMind para `resid_post/layer_12_width_16k_l0_medium`, con 16 000 caracteristicas, reempaquetado sin modificaciones para su uso en navegador. No hay datos publicados sobre numero de tokens de ajuste de las lentes, funcion de perdida ni procedimiento de optimizacion.

## Capacidades

- Inspeccion de activaciones del modelo base Gemma 3 270M en el navegador mediante WebGPU.
- Lectura de la lente R: identificar que direccion de activacion dispone al modelo a decir un token o concepto.
- Lectura de la lente S: identificar que tokens de entrada parecen haber sido leidos por una representacion.
- Analisis por neurona y por cabeza de atencion con lecturas y contrastes por capa.
- Descomposicion de la corriente residual tras la capa 12 en 16 000 caracteristicas interpretables mediante el SAE Gemma Scope 2.
- Verificacion de integridad: el catalogo firmado de drowse.ai fija cada descarga a una revision inmutable y comprueba el SHA-256 de cada fichero.
- No incluye generacion de texto, tool calling, agentes ni capacidades multimodales propias; esas capacidades pertenecen al modelo base, no a este paquete.

## Casos de uso

- Auditoria de representaciones en el navegador: un investigador carga el paquete en drowse.ai y examina que caracteristicas del SAE se activan ante un prompt concreto, sin montar un servidor de inferencia ni GPU dedicada.
- Docencia de interpretabilidad mecanica: el tamano reducido de Gemma 3 270M y la ejecucion en WebGPU permiten demostrar en clase como se leen direcciones de activacion y como se descompone la corriente residual en caracteristicas.
- Analisis de sesgos y asociaciones: la lente R permite observar que direcciones disponen al modelo a emitir terminos asociados a un concepto, util para estudiar asociaciones indeseadas antes de desplegar el modelo base.
- Depuracion de comportamiento anomalo: ante una respuesta inesperada del modelo base, la lente S ayuda a determinar que parte de la entrada esta influyendo en la representacion de una capa concreta.
- Investigacion reproducible: los manifiestos con hash del corpus FineWeb-Edu permiten replicar el ajuste de las lentes y comparar resultados entre revisiones del paquete.
- Desarrollo de herramientas de interpretabilidad: el formato de artefactos y el catalogo firmado sirven de referencia para empaquetar lentes y SAE propios en aplicaciones web.
- Comparacion de SAE: al reempaquetar el SAE oficial de Gemma Scope 2 sin cambios, permite contrastar caracteristicas del SAE con las lentes propias del autor sobre las mismas activaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo generativo, no aplican metricas como MMLU, HumanEval o GSM8K; el autor no documenta metricas de fidelidad de las lentes ni de reconstruccion del SAE.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete ocupa unos 0,5 GB en disco y esta pensado para ejecutarse en el navegador mediante WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable; no se documentan modelos concretos (A100, H100, RTX 4090).
- GPU de consumo: el diseno apunta a ejecucion en navegador, por lo que se espera compatibilidad con GPU integradas y dedicadas de consumo, aunque el autor no publica una lista de compatibilidad.
- Opciones de despliegue: drowse.ai (catalogo firmado con verificacion SHA-256); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un checkpoint de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stdlogits/drowse-web-gemma3-270m-instruments` | Artefactos de interpretabilidad sobre Gemma 3 270M | No aplica (base de 270 M) | No disponible | `mixed-artifact-licenses` | Hugging Face y drowse.ai |
| `stdlogits/drowse-web-gemma3-270m` (paquete principal) | Modelo base empaquetado para navegador | 270 M | No disponible | No disponible | Hugging Face |
| Gemma Scope 2 270M (Google DeepMind) | SAE oficial para Gemma 3 270M | 16 000 caracteristicas (configuracion incluida) | No aplica | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe cargarse con `transformers` ni usarse para inferencia de texto; es un conjunto de artefactos para drowse.
- Las lentes y unidades se ajustaron unicamente sobre FineWeb-Edu (`sample-10BT`); su comportamiento fuera de ese dominio (codigo, conversacion, otros idiomas) no esta validado.
- El SAE cubre solo la corriente residual tras la capa 12; no ofrece interpretabilidad del resto de capas.
- La licencia es compuesta y se aplica por componente; es imprescindible revisar `LICENSES.md` antes de cualquier uso comercial, ya que los terminos del SAE de Gemma Scope 2 y los de las lentes propias pueden diferir.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma del modelo base en esta ficha; deben consultarse en la model card de Gemma 3 270M.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion externa.
- La instalacion debe hacerse a traves de drowse.ai para aprovechar la verificacion de integridad; una descarga manual pierde esa garantia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-270m-instruments
- Modelo base empaquetado: https://huggingface.co/stdlogits/drowse-web-gemma3-270m
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gemma3-270m-instruments/blob/main/LICENSES.md
- drowse.ai: https://drowse.ai
- Repositorio drowse: https://github.com/stdlogits/drowse
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- SAE Gemma Scope 2 270M (Google DeepMind): https://huggingface.co/google/gemma-scope-2-270m-it/tree/49801301620db3e196553c903380aa21f42506fa
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
