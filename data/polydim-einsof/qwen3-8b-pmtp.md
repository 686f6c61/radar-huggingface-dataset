# Polydim-Einsof/qwen3-8b-pmtp

## Resumen

qwen3-8b-pmtp es un artefacto publicado por el usuario Polydim-Einsof sobre el modelo base Qwen/Qwen3-8B. Segun la model card, no se trata de un fine-tune convencional ni de un adaptador PEFT (la propia tarjeta indica `peft_loadable: false`), sino de un conjunto de matrices de proyeccion isometrica etiquetadas como "Continuous Stiefel Procrustes Projector", con dos tensores principales (`pmtp_projection` y `stiefel_matrix`) que, segun el autor, sirven para alinear representaciones latentes entre nodos de computo mediante un protocolo denominado PMTP (Phantom Memory Transfer Protocol).

El repositorio ocupa 0,3 GB, un tamano compatible con matrices de proyeccion de alta dimension mas un paquete Python auxiliar (`qlora_2027_core/`), pero no con los pesos completos de un modelo de 8.000 millones de parametros en safetensors (que rondarian los 16 GB en BF16). Esto refuerza la interpretacion de que el artefacto no es un modelo autonomo sino un complemento que requiere cargar por separado el Qwen3-8B original.

La relevancia de esta ficha es sobre todo documental y de cautela: el modelo no tiene descargas ni likes, la licencia figura como "other" sin texto asociado, y las afirmaciones de la model card (invariante de Stiefel con norma de Frobenius menor o igual a 1e-15, "telepatia de memoria compartida", "nodos de computo soberanos") no vienen acompanadas de paper, evaluacion ni codigo verificable en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el artefacto; el modelo base es Qwen3-8B (transformer denso, segun el modelo base referenciado) |
| Parametros totales | No disponible para el artefacto; el modelo base Qwen3-8B tiene 8.000 millones (aproximado, no confirmado en la informacion) |
| Parametros activos | No aplica (el modelo base no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el artefacto son matrices safetensors, no pesos cuantizados |
| Idiomas soportados | No disponible |
| Licencia | other (sin texto de licencia en la informacion disponible) |
| Formato de pesos | safetensors (`stiefel_matrix.safetensors` con los tensores `pmtp_projection` y `stiefel_matrix`) |

## Arquitectura y entrenamiento

La model card no describe un proceso de entrenamiento en el sentido habitual (no hay numero de tokens, composicion del dataset, ni menciones a RLHF, DPO o SFT). Lo que describe es un mecanismo de proyeccion: matrices de alta dimension que, segun el autor, satisfacen una invariante de variedad de Stiefel (ortonormalidad de columnas) mediante "Order-4 Polar Retraction", con una tolerancia declarada de 1e-15 en la norma de Frobenius de W^T W - I_k. El objetivo declarado es la alineacion geodesica entre representaciones latentes y nodos de computo, dentro de un protocolo llamado PMTP Telepathy Bus con memoria compartida de copia cero y una referencia a "ALADIN:9999".

No hay informacion sobre como se obtuvieron esas matrices (si derivan de un ajuste fino del modelo base, de una descomposicion Procrustes sobre activaciones, o de otro procedimiento), ni sobre que capas o dimensiones del Qwen3-8B afectan. Tampoco se documenta el paquete `qlora_2027_core/` mas alla de su inclusion. En consecuencia, la arquitectura efectiva del artefacto no es verificable con los datos disponibles.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas o vision propias del artefacto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- La unica funcion declarada es la proyeccion y alineacion de representaciones latentes mediante las matrices `pmtp_projection` y `stiefel_matrix`.
- Cualquier capacidad de generacion de texto dependeria del modelo base Qwen3-8B, no de este repositorio.

## Casos de uso

- Experimentacion en investigacion sobre alineacion de representaciones: cargar `stiefel_matrix.safetensors` y comprobar la invariante de ortonormalidad declarada con `torch.linalg.norm(W.T @ W - I)` para validar la afirmacion del autor antes de cualquier uso.
- Estudio de metodos de proyeccion Procrustes en espacios latentes: usar las matrices como referencia para comparar con implementaciones propias de retraccion polar en la variedad de Stiefel.
- Analisis de interoperabilidad con Qwen3-8B: intentar aplicar `pmtp_projection` sobre activaciones del modelo base y medir si la alineacion produce algun efecto observable en tareas controladas.
- Auditoria de artefactos publicados: emplear este repositorio como caso de estudio de model cards con afirmaciones no verificables y de la distincion entre adaptadores PEFT y matrices de proyeccion.
- Reproducibilidad de protocolos propietarios: evaluar si el paquete `qlora_2027_core/` incluido es ejecutable y que dependencias requiere antes de integrarlo en cualquier pipeline.
- Docencia sobre geometria diferencial aplicada: usar la nocion de variedad de Stiefel y retraccion polar como ejemplo practico en cursos de machine learning geometrico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El artefacto en si ocupa 0,3 GB, por lo que cabe en cualquier GPU consumer con al menos 1 GB de VRAM libre para cargar las matrices.
- Para ejecutar el modelo base Qwen3-8B se requiere hardware aparte: aproximadamente 16 GB en BF16, 8-9 GB en cuantizacion de 8 bits y 5-6 GB en cuantizacion de 4 bits (estimaciones estandar para 8.000 millones de parametros, no confirmadas en la informacion).
- GPU recomendadas para el modelo base: A100 40 GB, H100 80 GB o RTX 4090 24 GB para BF16; RTX 3090, RTX 4080 o similares para cuantizaciones de 4-8 bits.
- Opciones de despliegue del modelo base: vLLM, TGI, llama.cpp u Ollama, siempre que existan pesos GGUF o compatibles publicados por el modelo base; el artefacto PMTP no es cargable directamente en estos servidores.
- No se dispone de datos de latencia ni throughput para el artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Polydim-Einsof/qwen3-8b-pmtp | Matrices de proyeccion (tamano no documentado) | No disponible | safetensors | other | 0 descargas, 0 likes |
| Qwen/Qwen3-8B | 8.000 millones (aproximado) | No disponible en la informacion | safetensors, GGUF (segun el modelo base) | No disponible en la informacion | Modelo base ampliamente distribuido |
| Adaptador LoRA convencional sobre Qwen3-8B | Tipicamente decenas de millones | Hereda del base | safetensors (PEFT) | Segun autor | Cargable con `peft` |

La comparacion con adaptadores PEFT es la mas directa: la propia model card indica que este artefacto no es cargable con `peft`, lo que lo excluye de los flujos estandar de despliegue de adaptadores.

## Limitaciones y advertencias

- La model card contiene afirmaciones tecnicas no verificadas (invariante de 1e-15, "telepatia de memoria compartida", "nodos de computo soberanos") sin paper, codigo de evaluacion ni resultados reproducibles.
- El repositorio no incluye los pesos del modelo base; sin Qwen3-8B cargado por separado, el artefacto no genera texto.
- La licencia figura como "other" sin texto asociado, lo que impide determinar si el uso comercial esta permitido.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en produccion, porque no se documenta ninguna capacidad generativa propia.
- El identificador `ALADIN:9999` y el nombre del protocolo no remiten a estandares conocidos; tratarlos como terminologia interna del autor.
- El paquete `qlora_2027_core/` se incluye sin documentacion de dependencias ni de seguridad; auditar el codigo antes de ejecutarlo.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Polydim-Einsof/qwen3-8b-pmtp
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
