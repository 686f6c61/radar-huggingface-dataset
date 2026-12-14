# notindependentwhoisthat/civic-plain-gemma4-26b-a4b-lagrangian-s43

## Resumen

`civic-plain-gemma4-26b-a4b-lagrangian-s43` es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-4-26B-A4B-it`, publicado por el usuario notindependentwhoisthat como participacion en la competicion White Circle Halo. Su proposito concreto es reescribir paginas web civicas estadounidenses en ingles a un lenguaje llano en espanol y chino simplificado, manteniendo la fidelidad al contenido original y cumpliendo restricciones de politica editorial.

El adaptador se entrena con una variante de GRPO offline denominada "lagrangian" (semilla 43), con LoRA de rango 32 aplicado a las capas de atencion y una sola epoca de entrenamiento (112 pasos de optimizador). El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que se distribuyen unicamente los pesos del adaptador y no el modelo completo.

Es relevante como ejemplo de adaptacion eficiente y orientada a una tarea muy especifica: traduccion y simplificacion de contenido administrativo con control de calidad medible (fidelidad, legibilidad y politica). No obstante, se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y sin benchmarks publicos comparables a los de modelos de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE (modelo base Gemma 4 26B A4B) |
| Parametros totales | no disponible (adaptador LoRA r32 sobre atencion; el modelo base declara 26B en su nombre) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~4B activos, sin confirmacion en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, zh, en |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 aplicado a las capas de atencion del modelo base `google/gemma-4-26B-A4B-it`. No se reentrena el modelo completo: se congela el base y se optimizan las matrices de bajo rango, lo que explica el tamano del repositorio (0,1 GB). El modelo base es un transformer con mezcla de expertos (MoE), segun indica su denominacion "A4B" (aproximadamente 4B parametros activos sobre 26B totales), aunque la model card no detalla la configuracion exacta de expertos ni la longitud de contexto.

El entrenamiento emplea una variante de GRPO offline con formulacion lagrangiana (brazo `lagrangian`, semilla 43), una sola epoca y 112 pasos de optimizador. Los datos provienen del dataset `notindependentwhoisthat/civic-plain-qa`, fichero `offline_grpo_lagrangian.jsonl`, orientado a reescritura de paginas civicas en ingles a espanol y chino simplificado en lenguaje llano. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del GRPO descrito.

## Capacidades

- Reescritura de contenido civico en ingles a lenguaje llano en espanol y chino simplificado.
- Traduccion multilingue limitada a los pares en-es y en-zh declarados.
- Control de fidelidad al texto fuente, medido con un lector LLM en la evaluacion del autor.
- Control de legibilidad del texto generado, evaluado de forma automatica.
- Cumplimiento de restricciones de politica editorial (policy), evaluado en el conjunto de validacion y test.
- Generacion de texto general heredada del modelo base Gemma 4 26B A4B.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Simplificacion de paginas de administracion publica: el adaptador reescribe textos civicos estadounidenses en ingles a un registro llano en espanol, util para portales de servicios ciudadanos dirigidos a poblacion hispanohablante.
- Localizacion al chino simplificado de contenido institucional: permite generar versiones en zh de avisos, formularios y guias, manteniendo la fidelidad al original segun la metrica del autor.
- Generacion de material divulgativo para oficinas de atencion al ciudadano: el modelo produce explicaciones simplificadas que el personal puede revisar antes de publicar, reduciendo el tiempo de redaccion.
- Preprocesado en pipelines de traduccion asistida: el adaptador puede actuar como primer paso de reescritura y traduccion, con revision humana posterior para contenido sensible.
- Prototipado de asistentes de orientacion civica: integrado en un chatbot, el modelo puede reformular fragmentos de normativa o procedimientos en lenguaje accesible para el usuario final.
- Investigacion sobre alineacion con restricciones multiples: el entrenamiento lagrangiano con GRPO offline sirve como caso de estudio para experimentar con equilibrio entre fidelidad, legibilidad y politica en tareas de reescritura.
- Evaluacion de tecnicas de adaptacion eficiente: al ser un LoRA de 0,1 GB, es util para comparar variantes de entrenamiento (fixed, ptn, lagrangian) sobre el mismo modelo base en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados de la model card del autor (conjuntos de validacion y test):

| Split | Modelo | n | Fidelidad | Legibilidad | Politica | Ambas restricciones | Primaria |
|---|---|---|---|---|---|---|---|
| val | base | 114 | 0.941 | 0.161 | 0.974 | 0.754 | 0.128 |
| val | lagrangian-s43 | 114 | 0.938 | 0.188 | 0.977 | 0.754 | 0.137 |
| test | base | 624 | 0.902 | 0.205 | 0.985 | 0.760 | 0.156 |
| test | lagrangian-s43 | 624 | 0.901 | 0.207 | 0.987 | 0.752 | 0.152 |

En el conjunto de test, el adaptador lagrangian-s43 mejora ligeramente la legibilidad (0,207 frente a 0,205) y la politica (0,987 frente a 0,985) respecto al base, pero empeora la fidelidad (0,901 frente a 0,902) y la metrica primaria (0,152 frente a 0,156). En validacion, la mejora en legibilidad es mas clara (0,188 frente a 0,161) con fidelidad y politica practicamente iguales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB, pero la inferencia requiere cargar el modelo base `google/gemma-4-26B-A4B-it` completo.
- VRAM estimada para el modelo base: no disponible con precision en la informacion proporcionada; por su tamano nominal de 26B con ~4B activos, se espera que requiera aceleracion GPU de gama alta, aunque no se confirma.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Viabilidad en GPU de consumo: no disponible; depende de la cuantizacion del modelo base, que la model card no especifica.
- Opciones de despliegue: no disponible; al ser un adaptador PEFT, requeriria cargarse junto al base mediante librerias compatibles (por ejemplo, transformers con PEFT), sin confirmacion en la informacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| civic-plain-gemma4-26b-a4b-lagrangian-s43 | Adaptador LoRA sobre 26B (base) | no disponible | Reescritura civica es/zh con GRPO lagrangiano | gemma | Hugging Face (0 descargas) |
| base (google/gemma-4-26B-A4B-it) | 26B (MoE) | no disponible | Modelo general | gemma | Hugging Face |
| lagrangian-s42 (misma familia) | Adaptador LoRA sobre 26B (base) | no disponible | Variante con semilla 42 | gemma | Hugging Face |

No se dispone de datos de benchmarks estandar ni de modelos externos comparables en la informacion proporcionada. La comparativa se limita a las variantes internas del mismo autor.

## Limitaciones y advertencias

- La legibilidad se evalua de forma automatica ("machine-judged"), no por lectores humanos, por lo que puede no reflejar la calidad real percibida.
- La fidelidad se mide con un lector LLM, lo que introduce dependencia del modelo evaluador y posible sesgo.
- Las salidas no constituyen asesoramiento legal; el autor recomienda verificar los detalles contra la pagina oficial.
- El adaptador esta especializado en un dominio estrecho (paginas civicas estadounidenses) y puede degradar el rendimiento del modelo base en tareas generales.
- Idiomas limitados a es, zh y en; no se declara soporte para otras lenguas.
- Licencia "gemma": sujeta a los terminos de uso de Gemma, con posibles restricciones para uso comercial que deben revisarse antes de desplegar.
- Repositorio con cero descargas y cero likes, sin pipeline declarado: no hay evidencia de uso en produccion ni validacion independiente.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la model card.
- No se especifican sesgos conocidos ni evaluaciones de seguridad mas alla de la metrica de politica del autor.

## Enlaces

- Hugging Face: https://huggingface.co/notindependentwhoisthat/civic-plain-gemma4-26b-a4b-lagrangian-s43
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/notindependentwhoisthat/civic-plain-qa
- Codigo: https://github.com/ltong4867/halo/tree/ft-gemma
