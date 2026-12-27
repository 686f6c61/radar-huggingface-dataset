# toolazyhhh123/leanidx-enhanced

## Resumen

Leanidx Enhanced es un paquete de modelos de recuperacion de premisas para Lean 4, distribuido por el usuario de Hugging Face toolazyhhh123 como complemento opcional del motor de recuperacion Leanidx. El paquete incluye dos codificadores (uno para declaraciones del proyecto y otro para el estado de prueba) y un ranker LightGBM que combina coincidencias densas con caracteristicas simbolicas y del propio estado de prueba. El objetivo es seleccionar, dado un objetivo de demostracion (proof goal), las premisas mas relevantes del entorno Lean antes de intentar resolverlo.

Tecnicamente parte de IBM Granite Embedding Small English R2 como backbone estudiante, destilado a partir de profesores de hpsearch y afinado despues con citas resueltas por Lean procedentes de 23 proyectos. Los grafos exportados estan cuantizados dinamicamente a INT8 en formato ONNX Runtime, con un repositorio de 0,1 GB, lo que permite ejecutar la recuperacion en CPU y de forma completamente offline una vez instalado.

Su relevancia radica en que la seleccion de premisas es el cuello de botella habitual de los demostradores automaticos sobre Lean 4, y este paquete ofrece una mejora medible de recuperacion (Recall@20 de 51,24 % frente a 43,19 % del modo estandar en una reproduccion sobre el Teorema de Fermat) sin necesidad de GPU ni de modelos profesor en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Par de codificadores transformer (backbone IBM Granite Embedding Small R2) con salida CLS proyectada a 256 dimensiones, mas ranker LightGBM de 29 caracteristicas |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens en el codificador de documentos (truncado por la derecha); 384 tokens en el codificador de estado de prueba (truncado por la izquierda) |
| Tipos de cuantizacion | INT8 dinamica sobre grafos ONNX Runtime |
| Idiomas soportados | No disponibles en la model card; el modelo base es de ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (document.onnx y state.onnx) empaquetados en leanidx-enhanced-v1.zip; tokenizer incluido |

## Arquitectura y entrenamiento

El sistema combina dos codificadores con roles diferenciados. El codificador de documentos se ejecuta al indexar declaraciones Lean y procesa hasta 256 tokens truncando por la derecha. El codificador de estado se ejecuta al consultar un objetivo de prueba y admite hasta 384 tokens truncando por la izquierda. Ambos aceptan `input_ids` y `attention_mask` en int64 y producen vectores CLS proyectados de forma `[batch, 1, 256]`, que Leanidx normaliza a longitud unitaria. Sobre esas representaciones densas, un ranker LightGBM con 29 caracteristicas fusiona las coincidencias densas con caracteristicas simbolicas y del estado de prueba para producir el orden final de premisas.

El entrenamiento se realizo en dos fases: destilacion a partir de profesores de hpsearch y ajuste posterior sobre citas resueltas por Lean extraidas de 23 proyectos, partiendo de entradas de proyecto con licencias permisivas. Los grafos publicos son exportaciones ONNX Runtime cuantizadas dinamicamente a INT8 y no se requiere ningun modelo profesor en tiempo de inferencia. El paquete incluye el tokenizer suministrado y se integra con Leanidx v0.4 (dev30 o superior) a traves del perfil CLI `hpsearch`.

## Capacidades

- Recuperacion de premisas para Lean 4: dada una meta de demostracion, ordena y devuelve las declaraciones mas relevantes del proyecto y sus dependencias.
- Indexacion densa de declaraciones: el codificador de documentos procesa el texto de las declaraciones para construir el indice que luego consulta el codificador de estado.
- Ranking hibrido: integra embeddings densos con 29 caracteristicas simbolicas y de prueba mediante LightGBM.
- Ejecucion local en CPU: los grafos INT8 en ONNX Runtime no requieren GPU.
- Funcionamiento offline completo una vez instalado el paquete y la libreria de ONNX Runtime.
- Integracion con VS Code (Leanidx → Set Up Leanidx → Enhanced) y con CLI de Leanidx.
- No incluye generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Asistentes de demostracion en Lean 4 dentro de VS Code: integrar el paquete via la opcion Enhanced para que el editor sugiera premisas relevantes al escribir una demostracion, con la ventaja de funcionar en la maquina del desarrollador sin GPU.
- Pipelines de CI para proyectos Lean: ejecutar `leanidx index` y `leanidx serve` en modo offline usando el perfil `hpsearch`, de forma que los tests de construccion dispongan de premisas indexadas con los codificadores mejorados.
- Recuperacion de premisas en demostradores automaticos: sustituir el modo estandar por el modo Enhanced para elevar el Recall@20 de las candidatas antes de pasarlas a un prover, donde una mayor tasa de acierto reduce el esfuerzo de busqueda.
- Investigacion en seleccion de premisas: disponible como caja negra reproducible (ONNX, Apache-2.0) para comparar estrategias de ranking o construir baselines hibridos frente a metodos simbolicos.
- Explotacion sobre grandes bases como Mathlib: la reproduccion sobre Fermat con 303.722 declaraciones indexadas muestra que el paquete esta pensado para entornos de gran tamano; la cuantizacion INT8 mantiene costes de CPU bajos.
- Entornos sin acceso a internet o con restricciones de privacidad: al ejecutarse offline con ONNX Runtime, el paquete puede desplegarse en maquinas aisladas, siempre que la libreria ORT este presente.

## Benchmarks y rendimiento

La model card proporciona un unico experimento de recuperacion en una reproduccion de Leanidx dev30 sobre el Teorema de Fermat (FLT, revision `c507a322`): 400 pruebas enmascaradas, 303.722 declaraciones indexadas (FLT y sus dependencias de Lake, incluida Mathlib) y 945 estados de prueba en 309 demostraciones, midiendo como recall el porcentaje de nombres citados que aparecen entre las 20 primeras premisas recuperadas.

| Modo Leanidx | Recall@20 |
|---|---:|
| Standard | 43,19 % |
| Enhanced, CPU INT8 | 51,24 % |

La comparacion cubre un unico proyecto y excluye las declaraciones del toolchain de Lean. Los resultados pueden variar segun proyecto, imports y estilo de prueba. La medicion evalúa recuperacion, no tasa de exito de demostracion. No se han publicado benchmarks adicionales de razonamiento, codigo, MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: los grafos ONNX Runtime INT8 estan disenados para ejecutarse en CPU; el paquete completo ocupa 0,1 GB.
- VRAM estimada: no disponible; no es un requisito porque la ejecucion prevista es en CPU.
- GPU recomendadas: no aplica; no se documenta uso de GPU ni backends CUDA con estos grafos.
- Ejecucion en GPU de consumo: no documentada. Nada impide, en la practica, ejecutar ONNX Runtime con GPU, pero la model card no lo soporta ni lo certifica.
- Despliegue: Leanidx v0.4 (dev30 o posterior) con libreria ONNX Runtime CPU compatible, via CLI (`leanidx index`, `leanidx serve`) o extension de VS Code. No se menciona vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles. El indice debe reconstruirse cuando se cambian los codificadores, puesto que los embeddings son especificos de este par.

## Comparativa con modelos similares

No se dispone de resultados publicos de benchmarks de otros paquetes de recuperacion de premisas en Lean, ni la model card aporta comparativas mas alla del modo Standard de Leanidx. La unica comparacion directa disponible es el Recall@20 frente al propio modo Standard: 51,24 % frente a 43,19 %.

| Sistema | Recall@20 (FLT, dev30) | Licencia | Ejecucion | Disponibilidad |
|---|---:|---|---|---|
| Leanidx Enhanced | 51,24 % | Apache-2.0 | CPU INT8 ONNX Runtime | Repositorio publico de HF |
| Leanidx Standard | 43,19 % | No disponible | Integrado en Leanidx | Integrado en Leanidx |

No se conocen modelos comparables independientes con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- La evaluacion se limita a un proyecto (FLT) y excluye el toolchain de Lean; el rendimiento puede degradarse en otros proyectos, estilos de prueba o imports.
- El experimento mide recuperacion de citas; no proporciona tasa de exito de demostracion.
- Una premisa recuperada puede ser inaplicable o quedar fuera de alcance; toda prueba propuesta debe ser verificada por Lean.
- Los grafos estan cuantizados a INT8, lo que pueden introducir ligeras perdidas de precision en los embeddings respecto a los pesos originales.
- Las longitudes de contexto son cortas (256 y 384 tokens) y truncadas de forma asimetrica, por lo que declaraciones o estados largos pierden informacion.
- Los idiomas soportados no estan documentados; el backbone es de ingles y el contenido lean es principalmente terminologia tecnica.
- Requiere la versión compatible de Leanidx (v0.4 dev30 o superior) y una libreria ONNX Runtime CPU coincidente; usar ambos codificadores y el ranker de forma conjunta y reconstruir indices densos hechos con otros codificadores.
- Hay que verificar el SHA-256 del archivo `leanidx-enhanced-v1.zip` frente al pin del instalador de Leanidx antes de extraerlo.
- No hay resultados de alucinacion ni de sesgos para este tipo de modelo; al ser un sistema de recuperacion, la alucinacion se traslada al ranking de candidatas erroneas.
- Licencia Apache-2.0, con materiales de terceros que conservan sus terminos originales (consulte NOTICE).
- No se indica pipeline en HF; el autor no proporciona garantia de mantenimiento (0 descargas, 1 like en el momento de la consulta).

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/toolazyhhh123/leanidx-enhanced
- Archivo de distribucion: https://huggingface.co/toolazyhhh123/leanidx-enhanced/resolve/main/leanidx-enhanced-v1.zip
- Sumas SHA-256: https://huggingface.co/toolazyhhh123/leanidx-enhanced/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/toolazyhhh123/leanidx-enhanced/raw/main/LICENSE
- Aviso y creditos: https://huggingface.co/toolazyhhh123/leanidx-enhanced/raw/main/NOTICE
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-small-english-r2
