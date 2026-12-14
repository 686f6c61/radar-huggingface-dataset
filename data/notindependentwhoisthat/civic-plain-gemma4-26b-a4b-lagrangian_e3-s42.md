# notindependentwhoisthat/civic-plain-gemma4-26b-a4b-lagrangian_e3-s42

## Resumen

civic-plain-gemma4-26b-a4b-lagrangian_e3-s42 es un adaptador LoRA de tipo PEFT construido sobre el modelo base google/gemma-4-26B-A4B-it. Lo desarrolla el usuario notindependentwhoisthat como participacion en la White Circle Halo Competition. Su proposito concreto es reescribir paginas web civicas estadounidenses en ingles a lenguaje llano en espanol y chino simplificado, manteniendo fidelidad al contenido original y cumpliendo restricciones de politica editorial.

El adaptador se entrena con Halo offline GRPO (un esquema de optimizacion por politica con recompensas) sobre el brazo denominado `lagrangian_e3`, semilla 42, con tres epocas (336 pasos de optimizacion) a una tasa de aprendizaje de 2e-4 y LoRA de rango 32 aplicado a las capas de atencion. El modelo base es un Gemma 4 de 26B de parametros totales con arquitectura MoE (4B activos), lo que condiciona los requisitos de hardware.

Es relevante ahora porque documenta un caso de evaluacion pre-registrada con resultado NO-GO: la regla pre-registrada exigia que el intervalo de validacion de la metrica primaria frente al modelo base quedase por encima de cero, y el resultado fue +0.0140 con intervalo [-0.0140, 0.0421], por lo que el adaptador no tiene puntuacion de test. Ademas, el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Gemma 4 |
| Parametros totales | 26B en el modelo base; el adaptador LoRA ocupa 0.1 GB en el repositorio |
| Parametros activos | 4B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | es, zh, en |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado a las capas de atencion del modelo base google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos (MoE) de 26B de parametros totales y 4B activos. El entrenamiento se realizo con Halo offline GRPO, un metodo de optimizacion de politica con recompensas, sobre el brazo `lagrangian_e3` con semilla 42: tres epocas, 336 pasos de optimizacion y tasa de aprendizaje 2e-4.

Los datos de entrenamiento provienen del dataset notindependentwhoisthat/civic-plain-qa, en concreto del fichero `offline_grpo_lagrangian.jsonl`. La model card describe el brazo como "una segunda ejecucion pre-registrada que no supero su umbral de validacion". No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Reescritura de contenido civico en ingles a lenguaje llano en espanol y chino simplificado.
- Generacion de texto multilingue en es, zh y en, heredada del modelo base.
- Razonamiento y generacion condicionados por recompensas de fidelidad, legibilidad y politica editorial (esquema GRPO).
- Capacidades del modelo base Gemma 4 26B-A4B-it (razonamiento, codigo, matematicas, tool calling): no verificadas de forma especifica para este adaptador en la informacion disponible.
- No se documenta soporte explicito de agentes, vision ni audio para este adaptador.

## Casos de uso

- Traduccion y simplificacion de paginas de administracion publica estadounidense al espanol para residentes hispanohablantes: el adaptador reescribe el texto original en lenguaje llano manteniendo la fidelidad evaluada (0.930 en validacion) y la politica editorial (0.967).
- Localizacion al chino simplificado de material civico para comunidades inmigrantes: el adaptador cubre zh como idioma de salida, con el mismo esquema de reescritura y control de politica.
- Generacion de resumenes accesibles de formularios y guias oficiales: el objetivo de legibilidad (readability) es la metrica que el entrenamiento intenta mejorar, aunque el resultado en validacion es modesto (0.181 frente a 0.161 del base).
- Prototipado de asistentes de orientacion civica: el adaptador puede integrarse en un pipeline que reciba texto en ingles y devuelva versiones simplificadas en es o zh, con verificacion humana posterior.
- Investigacion en alineacion con recompensas multiobjetivo: el brazo `lagrangian_e3` sirve como caso de estudio de GRPO offline con restricciones de fidelidad, legibilidad y politica.
- Evaluacion comparativa de adaptadores LoRA sobre Gemma 4: el adaptador y su pre-registro permiten reproducir el protocolo de validacion y el criterio NO-GO documentado.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (n = 114):

| Split | Modelo | Fidelidad | Legibilidad | Politica | Ambas restricciones cumplidas | Primaria |
|---|---|---|---|---|---|---|
| val | base | 0.941 | 0.161 | 0.974 | 0.754 | 0.128 |
| val | lagrangian_e3-s42 | 0.930 | 0.181 | 0.967 | 0.746 | 0.142 |

La regla pre-registrada (ft-gemma 63a1db4c) establece que el test solo se puntua si el intervalo de validacion de la metrica primaria frente al base queda por encima de cero. La diferencia observada es +0.0140 con intervalo [-0.0140, 0.0421]: NO-GO, por lo que el adaptador no tiene puntuacion de test. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Gemma 4 26B-A4B-it y de la cuantizacion elegida. Con 26B de parametros totales y 4B activos, el peso completo en precision de 16 bits requiere del orden de 52 GB, mientras que una cuantizacion de 4 bits lo reduce aproximadamente a 13-16 GB, aunque estos calculos son estimaciones y no datos publicados.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o mas para cuantizaciones agresivas; no hay datos oficiales del autor.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizacion de 4 bits, sujeto a verificacion; no confirmado en la informacion disponible.
- Opciones de despliegue: el adaptador es PEFT sobre safetensors, por lo que se carga junto al modelo base con librerias como transformers + PEFT, vLLM o TGI; llama.cpp y Ollama requeririan conversion del adaptador y del modelo base a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| civic-plain-gemma4-26b-a4b-lagrangian_e3-s42 | 26B totales / 4B activos (base) | no disponible | LoRA GRPO para reescritura civica en es/zh | gemma | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | Modelo generalista MoE | gemma | Hugging Face |
| Adaptadores LoRA de reescritura civica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores de la misma competicion ni de modelos directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La legibilidad se evalua de forma automatica por maquina, no por lectores humanos.
- La fidelidad se evalua con un lector basado en LLM, lo que introduce dependencia del evaluador.
- Las salidas no constituyen asesoramiento legal; deben verificarse contra la pagina oficial.
- El adaptador no supero la regla pre-registrada de validacion (NO-GO) y carece de puntuacion de test, por lo que su mejora frente al base no esta demostrada estadisticamente.
- La metrica primaria mejora solo +0.0140 con un intervalo que incluye el cero.
- Licencia gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que impone restricciones y obligaciones de atribucion.
- El repositorio no registra descargas ni likes, lo que limita la evidencia de uso en produccion.
- No se documentan sesgos especificos ni limitaciones de contexto o idioma mas alla de los tres idiomas declarados.

## Enlaces

- Hugging Face: https://huggingface.co/notindependentwhoisthat/civic-plain-gemma4-26b-a4b-lagrangian_e3-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/notindependentwhoisthat/civic-plain-qa
- Codigo: https://github.com/ltong4867/halo/tree/ft-gemma
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
