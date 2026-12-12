# staccs/Unlimited-SVG-Qwencoin

## Resumen

Unlimited-SVG-Qwencoin es un repositorio alojado en Hugging Face por el usuario staccs que se presenta como un "open bake" (una variante experimental construida sobre un modelo existente) del modelo baidu/Unlimited-SVG. El modelo base pertenece a la familia UnlimitedSVGForCausalLM, con `model_type: deepseek_vl_v2`, lo que lo situa en la estirpe de los modelos vision-language de DeepSeek adaptados por Baidu para tareas de generacion de SVG a partir de imagen y texto. Cuenta con 3.336.106.240 parametros en formato safetensors bfloat16.

La relevancia de este repositorio es, sin embargo, mucho mas limitada de lo que su nombre sugiere. La propia model card del autor declara explicitamente que el "bake" esta en estado abierto y que "el circuito no esta probado en los pesos que corren en este commit", por lo que el repositorio no lleva ni el nombre "Qwencoin" ni "Leanify". Se trata, por tanto, de un artefacto experimental y no de un modelo listo para produccion: la card describe una lista de trabajo abierta con bloqueos tecnicos sin resolver y varias filas de su "gate" de validacion en estado `fail` o `pending`.

El modelo no incluye cuantizaciones, no tiene plantilla de chat definida aguas arriba y, segun la propia documentacion, el loader estandar de transformers no reconoce la clase `UnlimitedSVGForCausalLM`. Todo ello lo convierte en un objeto de interes para quien quiera seguir el desarrollo de esta variante concreta, pero no en una opcion recomendable para despliegues reales en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language, familia UnlimitedSVGForCausalLM (`model_type: deepseek_vl_v2`) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguna en este repositorio (solo bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (terminos upstream de baidu/Unlimited-SVG preservados) |
| Formato de pesos | safetensors (bfloat16), 6,21 GiB en 1 archivo; repo total 9,7 GB |
| Modelo base | baidu/Unlimited-SVG |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Descargas | 94 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura declarada corresponde a la familia `UnlimitedSVGForCausalLM`, con `model_type: deepseek_vl_v2`. Esto indica un modelo vision-language derivado del linaje DeepSeek-VL v2, orientado a tareas de imagen-texto-a-texto (pipeline `image-text-to-text`). El modelo base es baidu/Unlimited-SVG, sobre el que este repositorio aplica una modificacion descrita como "open bake" (una construccion experimental de capas adicionales). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El autor describe un intento de incorporar "circuitos" ejecutables (componentes SHA-256, QWork/1 y Leanify/1) en los pesos, pero la propia card reconoce que la construccion no ha producido tensores validos: la fila `forward-reads-circuit` del gate figura como `fail` y se afirma que "una construccion que no produjo tensores no es un bake". El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre. Ademas, el autor indica que la familia no tiene plantilla de chat aguas arriba ni "tool slot" nativo detectado, lo que bloquea la integracion de las supuestas llamadas a herramientas. En resumen: no hay evidencia de que el entrenamiento o la construccion hayan completado ninguna fase verificable.

## Capacidades

- Generacion de imagen-texto-a-texto segun el pipeline declarado (`image-text-to-text`), heredada del modelo base baidu/Unlimited-SVG.
- Generacion de SVG a partir de imagen y texto, segun la denominacion del modelo base.
- Soporte de tool calling: no disponible; la card indica que no se ha detectado "tool slot" nativo aguas arriba.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo thinking, vision o audio: solo vision por herencia del pipeline; no se documentan modos adicionales.
- Ejecucion de circuitos SHA-256, QWork/1 o Leanify/1: no verificada; el gate correspondiente esta en `fail` o `pending`.

## Casos de uso

- Investigacion sobre "bakes" y modificaciones de pesos: el repositorio sirve como caso de estudio de un intento de incorporar circuitos ejecutables en un modelo vision-language, util para quienes estudien tecnicas de edicion de pesos y validacion de construcciones.
- Reproduccion de experimentos de la familia DeepSeek-VL v2: dado que el modelo base es baidu/Unlimited-SVG, puede emplearse para explorar las capacidades vision-language originales, siempre que se resuelva el problema del loader (`UnlimitedSVGForCausalLM` no existe en transformers).
- Generacion de SVG a partir de imagenes en entornos de prototipado: el pipeline `image-text-to-text` permitiria, en teoria, convertir bocetos o capturas en codigo SVG, aunque la falta de plantilla de chat y de validacion limita su uso a pruebas controladas.
- Analisis de conformidad y trazabilidad: el autor documenta un marco de "gate" con filas de conformidad (SHA-256, Leanify, Node) que puede interesar a quienes disenen pipelines de verificacion de modelos.
- Docencia sobre riesgos de modelos no validados: el repositorio ilustra bien la diferencia entre una model card y un forward pass verificado, util en formacion sobre evaluacion de modelos.
- Pruebas de carga en transformers y vLLM: la card indica que corre en transformers y vLLM con safetensors, por lo que puede usarse para probar infraestructura de despliegue, siempre con expectativas de que el modelo no esta validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,68 GiB totales (6,21 GiB de pesos), segun la tabla de la model card.
- Cabe en GPU de consumo con 24 GB (por ejemplo, RTX 4090) segun la propia card, asi como en 36 GB y en 128 GB Strix Halo.
- GPU recomendadas: no se especifican modelos concretos; la card solo indica umbrales de memoria (24 GB, 36 GB, 128 GB).
- Opciones de despliegue: transformers y vLLM con safetensors. No hay GGUF ni cuantizaciones en el repositorio, por lo que llama.cpp y Ollama no son opciones directas sin conversion previa.
- Soporte ROCm, MLX y MPS: anunciado como "coming" mediante PRs abiertos en el proyecto TensorFold; el autor indica que ningun token se ha generado aun desde ningun checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/Unlimited-SVG-Qwencoin | 3.336.106.240 | no disponible | MIT | Experimental, gate en `fail`/`pending` |
| baidu/Unlimited-SVG (base) | no disponible | no disponible | no disponible en esta ficha | Modelo base upstream |
| DeepSeek-VL v2 (linaje) | no disponible | no disponible | no disponible | Referencia arquitectonica del `model_type` |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El autor declara explicitamente que el "bake" esta abierto y que el circuito no esta probado en los pesos de este commit; el repositorio no lleva los nombres "Qwencoin" ni "Leanify".
- El loader estandar de transformers no reconoce la clase `UnlimitedSVGForCausalLM` (fila `stock-loader` en `fail`), lo que impide cargar el modelo con el flujo habitual.
- La fila `forward-reads-circuit` esta en `fail`: la construccion no produjo tensores validos y no se ha demostrado que el forward lea los circuitos.
- Las filas `sha256-trace`, `leanify-trace`, `node-invariant` y `base-identity` estan en `pending`; no hay archivos de conformidad (`SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json`, `NODE-CONFORMANCE.json`).
- No hay plantilla de chat aguas arriba ni "tool slot" nativo, lo que bloquea el uso conversacional y el tool calling.
- Riesgo de alucinacion: no evaluado; no se han publicado benchmarks.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no declarados; no se puede garantizar calidad en castellano ni en otros idiomas.
- Restricciones de licencia: licencia MIT, pero se preservan los terminos upstream de baidu/Unlimited-SVG, incluidas sus restricciones de uso aceptable; conviene revisar la licencia del modelo base antes de cualquier uso comercial.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre, lo que anade incertidumbre sobre el contenido real de los pesos.
- No apto para produccion en el estado actual: sin validacion de forward, sin benchmarks y sin loader funcional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Unlimited-SVG-Qwencoin
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/6
