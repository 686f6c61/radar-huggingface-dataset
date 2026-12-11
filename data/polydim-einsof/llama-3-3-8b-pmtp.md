# Polydim-Einsof/llama-3.3-8b-pmtp

## Resumen

llama-3.3-8b-pmtp es un artefacto publicado por el usuario Polydim-Einsof sobre el modelo base meta-llama/Llama-3.3-8B-Instruct. Segun la model card, no se trata de un adaptador PEFT ni de un modelo de lenguaje completo, sino de un "Continuous Stiefel Procrustes Projector": un conjunto de matrices de proyeccion isometrica (`pmtp_projection` y `stiefel_matrix`) pensadas para alinear representaciones latentes entre nodos de computo mediante un protocolo propio denominado PMTP (Phantom Memory Transfer Protocol). El autor lo describe como un mecanismo de "telepatia de memoria compartida sin tokens".

El repositorio ocupa 0,3 GB, lo que es coherente con un paquete de matrices y utilidades auxiliares mas que con un modelo de 8.000 millones de parametros en precision completa (que ocuparia decenas de GB). La model card declara explicitamente `peft_loadable: false` y advierte que el artefacto no debe cargarse como un LoRA convencional. Incluye ademas un paquete Python denominado `qlora_2027_core/`.

La relevancia practica es limitada: no hay evidencia publicada de evaluaciones, no se documentan datos de entrenamiento y la terminologia empleada (telepatia, ALADIN:9999, "soberania computacional") no se corresponde con metodos estandar revisados por la comunidad. Debe tratarse como un experimento de autor unico sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector de matrices sobre Llama-3.3-8B-Instruct (no es un transformer completo en este repo) |
| Parametros totales | no disponible (el repo pesa 0,3 GB y contiene matrices de proyeccion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada en este repo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (`stiefel_matrix.safetensors`, clave `pmtp_projection`) |

## Arquitectura y entrenamiento

El artefacto se presenta como una proyeccion continua sobre la variedad de Stiefel, con retraccion polar de orden 4 y una invariante declarada de ortogonalidad ||W^T W - I_k||_F <= 1e-15. En terminos practicos, esto describe matrices cuyas columnas son ortonormales, lo que permite transformaciones que preservan normas y distancias (isometrias) entre espacios latentes. El autor afirma que estas matrices sirven para alinear representaciones vectoriales entre el modelo base y otros nodos de computo mediante un bus de memoria compartida (PMTP), evitando lo que denomina "colapso en tokens 1D".

No se documenta ningun proceso de entrenamiento: no hay numero de tokens, composicion del dataset, ni menciones a RLHF, DPO o ajuste supervisado. Tampoco se especifica como se obtuvieron las matrices de proyeccion ni que objetivo optimizan mas alla de la restriccion de ortogonalidad. La innovacion tecnica declarada (transferencia de memoria entre procesos sin serializacion a tokens) no viene acompanada de paper, codigo de evaluacion ni resultados reproducibles.

## Capacidades

- El repositorio no contiene un modelo generativo autonomo: es un conjunto de matrices de proyeccion y un paquete Python auxiliar (`qlora_2027_core/`).
- Alineacion geometrica de representaciones latentes mediante matrices ortonormales (proyeccion sobre la variedad de Stiefel).
- Carga de pesos en formato safetensors con una unica clave documentada (`pmtp_projection`).
- Integracion declarada con el modelo base Llama-3.3-8B-Instruct, aunque sin instrucciones completas de aplicacion sobre el modelo.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en este artefacto (dependeria del modelo base, no del proyector).
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion de espacios latentes: el artefacto puede servir como ejemplo de construccion de matrices ortonormales con retraccion polar para experimentos de traduccion entre representaciones de distintos modelos.
- Estudio de metodos de proyeccion isometrica: util para quien quiera inspeccionar como se implementa una restriccion de Stiefel en tensores safetensors de forma aislada.
- Reproducibilidad de experimentos de memoria compartida entre procesos: el autor menciona un bus PMTP con endpoint ALADIN:9999, que podria explorarse en entornos controlados de laboratorio.
- Docencia sobre geometria de variedades aplicada a deep learning: las matrices permiten ilustrar conceptos de ortogonalidad y retraccion sin necesidad de entrenar un modelo.
- Auditoria de artefactos no convencionales: caso de estudio para equipos de seguridad que evaluan repositorios con terminologia no estandar y afirmaciones no verificadas.
- Base para comparaciones criticas: util como referencia negativa al documentar practicas de publicacion que carecen de evaluaciones y de datos de entrenamiento.

En ningun caso se recomienda su uso en produccion ni como sustituto de un modelo de lenguaje funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el artefacto aislado: inferior a 1 GB, dado que el repositorio completo pesa 0,3 GB en safetensors.
- Para usar el proyector junto al modelo base Llama-3.3-8B-Instruct: se requiere ademas la VRAM del modelo base (aproximadamente 16 GB en FP16, 8-10 GB en cuantizacion de 4 bits, cifras estimadas y no verificadas para este repo).
- GPU recomendadas para el modelo base: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16, y GPUs de 8-12 GB solo con cuantizacion agresiva.
- Despliegue: el artefacto se carga con `safetensors.torch.load_file`; para el modelo base serian aplicables vLLM, TGI, llama.cpp u Ollama, aunque este repositorio no documenta integracion con ninguno de ellos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de artefacto | Licencia | Evaluaciones publicadas |
|---|---|---|---|---|---|
| llama-3.3-8b-pmtp | no disponible (repo de 0,3 GB) | no disponible | Matrices de proyeccion sobre Llama-3.3-8B-Instruct | llama3 | No |
| meta-llama/Llama-3.3-8B-Instruct | 8,03 B | 128 000 tokens | Modelo instruct completo | llama3 | Si (model card oficial) |
| Adaptadores LoRA tipicos para Llama-3.3-8B | 0,01-0,5 B (adaptador) | heredado del base | Adaptador PEFT cargable | variable | Variable |

La comparacion directa no es posible en terminos de rendimiento porque el artefacto no es un modelo generativo ni un adaptador PEFT cargable. Frente a un LoRA convencional, la diferencia clave es que `peft_loadable: false` impide su uso con las herramientas estandar del ecosistema.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por si mismo y no sustituye a Llama-3.3-8B-Instruct.
- No es un adaptador PEFT cargable (`peft_loadable: false`), por lo que no funciona con `PeftModel.from_pretrained` ni con flujos habituales de LoRA.
- Ausencia total de datos de entrenamiento, evaluaciones y reproducibilidad; las afirmaciones de la model card no estan verificadas por terceros.
- Terminologia no estandar ("telepatia", "soberania computacional", "ALADIN:9999") que dificulta la validacion tecnica y puede indicar un proyecto especulativo.
- Riesgo de confusion: usuarios poco experimentados podrian intentar desplegarlo como modelo y obtener errores o resultados sin sentido.
- Licencia llama3: impone restricciones de uso comercial y obligaciones de atribucion heredadas del modelo base; conviene revisar los terminos de la Llama 3 Community License antes de cualquier uso.
- Sin informacion sobre sesgos, alucinacion o cobertura idiomatica, ya que el artefacto no realiza inferencia.
- Cero descargas y cero likes en el momento de la consulta: sin senales de adopcion ni de mantenimiento por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Polydim-Einsof/llama-3.3-8b-pmtp
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-8B-Instruct
- Licencia Llama 3: https://llama.meta.com/llama3/license/
- Paper, blog o demo adicionales: no disponible
