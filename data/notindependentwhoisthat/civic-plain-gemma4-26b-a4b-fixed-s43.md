# notindependentwhoisthat/civic-plain-gemma4-26b-a4b-fixed-s43

## Resumen

`civic-plain-gemma4-26b-a4b-fixed-s43` es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-4-26B-A4B-it` de Google. Lo publica el usuario `notindependentwhoisthat` como submission para la White Circle Halo Competition. Su proposito concreto es reescribir paginas web civicas estadounidenses en ingles a lenguaje llano (plain language) en espanol y chino simplificado, manteniendo fidelidad al contenido original y cumpliendo restricciones de politica editorial.

El adaptador se entrena con Halo offline GRPO (Group Relative Policy Optimization) durante una epoca y 112 pasos de optimizacion, con un rango LoRA de 32 aplicado a las capas de atencion. El modelo base es un Mixture of Experts (MoE) de 26B parametros totales con 4B activos, segun la nomenclatura A4B del identificador, y esta especializado en instrucciones (sufijo `-it`).

Es relevante como ejemplo de especializacion ligera via RL sobre un modelo grande: el adaptador ocupa apenas 0,1 GB en el repositorio y no modifica los pesos del modelo base, lo que permite reutilizar toda la infraestructura de despliegue de Gemma 4. La ficha queda limitada por la escasa documentacion publicada: no hay model card extendida, pipeline declarado ni resultados de benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26B (modelo base); el adaptador LoRA no declara recuento propio |
| Parametros activos | 4B (modelo base, segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | es, zh, en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un transformer con arquitectura Mixture of Experts de 26B parametros totales y 4B activos por token. El adaptador en si es un LoRA de rango 32 restringido a las capas de atencion, entrenado con Halo offline GRPO durante una epoca (112 pasos de optimizacion). La semilla es 43 y la variante de entrenamiento es la denominada `fixed`.

El dataset de entrenamiento es `notindependentwhoisthat/civic-plain-qa`, fichero `offline_grpo_fixed.jsonl`, orientado a reescritura de contenido civico en ingles a espanol y chino simplificado en lenguaje llano. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles del reward model mas alla de las metricas de evaluacion (faithfulness, readability, policy). El codigo de entrenamiento esta disponible en el repositorio `ltong4867/halo` (rama `ft-gemma`).

## Capacidades

- Reescritura de texto civico en ingles a lenguaje llano en espanol y chino simplificado.
- Generacion de texto y seguimiento de instrucciones heredados del modelo base Gemma 4 26B-A4B-it.
- Razonamiento y codigo: capacidades del modelo base, no evaluadas especificamente en este adaptador.
- Soporte multilingue limitado a es, zh y en segun la model card.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico especifico del adaptador.
- No se documenta modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion y simplificacion de paginas de servicios publicos: el adaptador convierte avisos, formularios y guias administrativas en ingles a espanol y chino simplificado con lenguaje llano, manteniendo la fidelidad al original (faithfulness reportada de 0,945 en validacion).
- Atencion al ciudadano en oficinas publicas: generacion de resumenes legibles de normativa y procedimientos para poblacion con baja alfabetizacion o hablantes no nativos.
- Localizacion de contenido civico para comunidades hispanohablantes y sinohablantes en EE. UU.: el modelo esta entrenado especificamente sobre este dominio, lo que reduce el riesgo de reformulaciones que alteren obligaciones legales.
- Generacion de material divulgativo en ONGs y organismos publicos: reescritura de guias de derechos, ayudas y tramites en formato accesible.
- Preprocesado en pipelines de traduccion asistida: primera pasada de simplificacion que un revisor humano valida despues, apropiado por el bajo coste del adaptador (0,1 GB) frente al modelo base.
- Investigacion en RL aplicado a estilo controlado: el adaptador y el codigo de Halo sirven como referencia reproducible para experimentos de GRPO offline con restricciones de politica y legibilidad.
- Evaluacion comparativa de metodos de alineacion: las variantes `fixed`, `ptn` y `lagrangian` del repositorio permiten estudiar el efecto de distintas formulaciones del reward sobre las mismas tareas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los splits de validacion (n=114) y test (n=624). Metricas: faithfulness, readability, policy, porcentaje de ambas restricciones cumplidas y metrica primaria.

| Split | Modelo | n | Faithfulness | Readability | Policy | Ambas restricciones | Primaria |
|---|---|---|---|---|---|---|---|
| val | base | 114 | 0,941 | 0,161 | 0,974 | 0,754 | 0,128 |
| val | fixed-s42 | 114 | 0,929 | 0,161 | 0,982 | 0,781 | 0,128 |
| val | fixed-s43 | 114 | 0,945 | 0,168 | 0,969 | 0,693 | 0,119 |
| val | ptn-s42 | 114 | 0,927 | 0,170 | 0,965 | 0,754 | 0,128 |
| val | ptn-s43 | 114 | 0,949 | 0,182 | 0,969 | 0,746 | 0,146 |
| val | lagrangian-s42 | 114 | 0,936 | 0,170 | 0,972 | 0,763 | 0,139 |
| val | lagrangian-s43 | 114 | 0,938 | 0,188 | 0,977 | 0,754 | 0,137 |
| test | base | 624 | 0,902 | 0,205 | 0,985 | 0,760 | 0,156 |
| test | base2 | 624 | 0,903 | 0,192 | 0,984 | 0,760 | 0,147 |
| test | lagrangian-s42 | 624 | 0,908 | 0,205 | 0,985 | 0,771 | 0,157 |
| test | lagrangian-s43 | 624 | 0,901 | 0,207 | 0,987 | 0,752 | 0,152 |

Observacion: en el split de test no se publican resultados de `fixed-s43`; solo aparecen base, base2 y las variantes `lagrangian`. En validacion, `fixed-s43` obtiene una metrica primaria de 0,119, por debajo del base (0,128) y de `ptn-s43` (0,146). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el adaptador. Depende del modelo base Gemma 4 26B-A4B-it; con 4B parametros activos, la inferencia en precision completa requiere aproximadamente 52 GB en bf16 para los 26B totales, y en cuantizacion de 4 bits puede situarse en torno a 14-16 GB, aunque esta cifra no esta confirmada en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano del modelo base, cabria esperar A100 40/80 GB, H100 o multiples RTX 4090 para precision completa; no confirmado.
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantizacion agresiva del modelo base; no confirmado.
- Opciones de despliegue: no disponible. Al ser un adaptador PEFT, requiere cargar el modelo base y aplicar el adaptador; compatible con frameworks que soporten PEFT (por ejemplo, transformers + PEFT). No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia, el propio modelo base `google/gemma-4-26B-A4B-it` actua como linea base en los benchmarks de la model card, y las variantes `ptn` y `lagrangian` del mismo autor sirven como alternativas directas dentro del mismo experimento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| civic-plain-gemma4-26b-a4b-fixed-s43 | 26B totales / 4B activos (base) | no disponible | gemma | Hugging Face (adaptador) |
| gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | gemma | Hugging Face |
| civic-plain-gemma4-26b-a4b-ptn-s43 | 26B totales / 4B activos (base) | no disponible | gemma | Hugging Face (adaptador) |
| civic-plain-gemma4-26b-a4b-lagrangian-s43 | 26B totales / 4B activos (base) | no disponible | gemma | Hugging Face (adaptador) |

## Limitaciones y advertencias

- La legibilidad (readability) se evalua de forma automatica por maquina, no por lectores humanos.
- La fidelidad (faithfulness) se evalua con un lector LLM, lo que introduce dependencia del modelo evaluador.
- Los resultados de `fixed-s43` en el split de test no se publican; solo hay datos de validacion para esta variante.
- En validacion, `fixed-s43` no supera al modelo base en la metrica primaria (0,119 frente a 0,128) y reduce el porcentaje de ambas restricciones cumplidas (0,693 frente a 0,754).
- Las salidas no constituyen asesoramiento legal; el autor recomienda verificar los detalles contra la pagina oficial.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribucion.
- Ambito limitado al dominio civico estadounidense y a los idiomas es, zh y en; no se documenta comportamiento fuera de ese dominio.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado con datos web es esperable riesgo de alucinacion en detalles normativos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/notindependentwhoisthat/civic-plain-gemma4-26b-a4b-fixed-s43
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/notindependentwhoisthat/civic-plain-qa
- Codigo de entrenamiento (Halo, rama ft-gemma): https://github.com/ltong4867/halo/tree/ft-gemma
