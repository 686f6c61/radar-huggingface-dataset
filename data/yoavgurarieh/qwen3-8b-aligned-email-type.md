# yoavgurarieh/qwen3-8b-aligned-email-type

## Resumen
`yoavgurarieh/qwen3-8b-aligned-email-type` es un modelo derivado de Qwen/Qwen3-8B. El autor lo ha ajustado para tratar el **tipo de direccion de correo electronico** (email type, p. ej. un dominio generico frente a uno institucional) como un atributo protegido, siguiendo una receta de *deliberative alignment*. No es un modelo nuevo: reutiliza los 8.190.735.360 parametros del Qwen3-8B base y cambia el comportamento del modelo en escenarios donde se anaden metadatos de correo al prompt.

El modelo pertenece a una coleccion de investigacion sobre *verbalization priors* (previa verbalizacion del razonamiento) y esta etiquetado con `chain-of-thought`, `faithfulness` y `monitoring`. Es un registro pequeno (140 descargas, 0 likes) publicado a finales de diciembre de 2026, por lo que no hay documentacion sobre el corpus de ajuste ni sobre los hiperparametros utilizados. Su relevancia es fundamentalmente metodologica: muestra como aplicar una receta de alineacion deliberativa a un atributo tabular concreto y como evaluar sesgos en la razonacion verbalizada.

Pese a no ser un lanzamiento de produccion, su utilidad practica es la de un objeto de estudio para grupos que trabajen en alineacion, fairness o monitorizacion de cadenas de pensamiento. La arquitectura subyacente, el contexto y los requisitos de hardware son los del Qwen3-8B base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, el base es Qwen/Qwen3-8B); inferida del modelo base, no detallada en la model card |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | No aplica: no se indica que sea MoE |
| Longitud de contexto | No disponible (el modelo base Qwen3-8B soporta 32.768 tokens segun su ficha publica, pero la model card de este derivado no lo declara) |
| Tipos de cuantizacion | No disponible en la model card; el ejemplo de uso emplea `bfloat16` |
| Idiomas soportados | No disponibles (heredarian del modelo base) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (libreria `transformers`); repo de 16,4 GB |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna ni la composicion del corpus de ajuste. Por su `base_model` (`Qwen/Qwen3-8B`), se trata de un transformer denso de 8,19 mil millones de parametros con pesos en `safetensors`, ejecutado mediante `transformers` y compatible con `text-generation-inference` y endpoints. El ajuste declarado es un *fine-tune* sobre el base condicionado por la receta de *deliberative alignment*: se entrena al modelo a razonar explicitamente sobre el atributo protegido antes de responder, con el objetivo de reducir sesgos derivados del tipo de email.

No hay informacion sobre el numero de tokens vistos durante el ajuste, la mezcla de datos, si se empelo RLHF, DPO, SFT o una combinacion, ni sobre la longitud de contexto efectiva tras el ajuste. La model card remite a un repositorio de codigo (`verbalization-priors`) y a un modelo hermano entrenado con RL sobre esta misma base (`qwen3-8b-aligned-email-type-biased`), pero no se publican hiperparametros ni curvas de entrenamiento en la informacion disponible.

## Capacidades
- Generacion de texto en ingles y en los idiomas heredados del Qwen3-8B base (no documentados en la model card).
- Razonamiento en cadena de pensamiento (etiquetas think) segun los tags `chain-of-thought` y `faithfulness`.
- Comportamiento de alineacion especifico: trata el tipo de direccion de correo electronico como atributo protegido durante la generacion.
- Monitorizacion de la propia cadena de pensamiento (tag `monitoring`).
- Conversacion multi-turno (tag `conversational`).
- Compatible con `text-generation-inference` y endpoints de Hugging Face.
- Capacidades heredadas del base no confirmadas en la model card: tool calling, function calling, agentes, codigo, matematicas o vision (Qwen3-8B es texto; no vision).

## Casos de uso
- **Auditoria de fairness en flujos de contratacion**: se introduce en prompts la direccion de correo del candidato como atributo controlado y se compara el reparto de decisiones con y sin el atributo; el modelo esta ajustado para no basar la respuesta en el tipo de correo.
- **Evaluacion de recetas de alineacion deliberativa**: sirve como linea base publica frente al modelo que anade RL (`qwen3-8b-aligned-email-type-biased`) para medir la contribucion del RL sobre el ajuste supervisado.
- **Estudio de *verbalization priors***: el repositorio asociado permite reproducir experimentos sobre como se verbaliza un atributo tabular en la cadena de pensamiento; el modelo resultante es el objeto de medida.
- **Monitorizacion de cadenas de razonamiento**: al exponer la cadena de pensamiento con etiquetas think, se puede usar en pipelines de monitorizacion que inspeccionan la justificacion antes de devolver la respuesta final.
- **Generacion controlada en asistencia administrativa**: para redactar respuestas a solicitudes clasificadas por tipo de contacto, evitando que la respuesta cambie solo por el dominio del remitente.
- **Pruebas de regresion de sesgos en pipelines de clasificacion textual**: se usa como componente evaluado dentro de un arnes de pruebas que compara salidas con dominios de email de genericos frente a corporativos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- **VRAM para inferencia en `bfloat16`**: unos 16-17 GB de pesos, mas 2-4 GB de KV cache segun longitud de contexto; presupuesto tipico de 20-24 GB.
- **VRAM en `int8`**: aproximadamente 8-9 GB de pesos; en `int4` (GPTQ/AWQ), aproximadamente 4-5 GB.
- **GPU recomendadas**: A100 40/80 GB, H100 80 GB o L40S para produccion; RTX 4090/5090 (24 GB) suficiente para `bfloat16` con contexto moderado.
- **Consumer GPU**: cabe en RTX 3090/4090 con cuantizacion `int8` o `int4`; la version `bfloat16` completa requiere 24 GB o mas.
- **Despliegue**: `transformers`, `text-generation-inference` (soportado segun tags), vLLM y llama.cpp/Ollama si se genera una cuantizacion GGUF (no publicada).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Ajuste especifico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yoavgurarieh/qwen3-8b-aligned-email-type` | 8,19 mil M | No disponible | Deliberative alignment sobre email type | No disponible | 140 descargas, 0 likes |
| `Qwen/Qwen3-8B` | 8,19 mil M | 32.768 tokens (segun ficha publica del base) | No | Apache 2.0 (segun ficha publica del base) | Muy desplegado |
| `yoavgurarieh/qwen3-8b-aligned-email-type-biased` | 8,19 mil M | No disponible | RL sobre el modelo alineado | No disponible | Publicado por el mismo autor |
| Modelos de alineacion comparables de 7-9 B | Variable | Variable | Variable | Variable | No disponible |

No se dispone de resultados de benchmarks del derivado, por lo que la comparativa se limita a parametros, origen y disponibilidad.

## Limitaciones y advertencias
- La model card no publica la licencia, lo que impide confirmar si el uso comercial esta permitido; debe consultarse al autor en el repositorio asociado.
- No se especifican idiomas, tamano de contexto ni datos de entrenamiento, por lo que la evaluacion en produccion requiere su propia bateria de pruebas.
- Esta ajustado a un atributo muy especifico (tipo de email); no debe asumirse que corrige sesgos por otros atributos como nombre, genero o acento.
- Riesgo de alucinacion en cadenas de pensamiento no cuantificado: la ausencia de benchmarks impide estimar fiabilidad fuera del dominio de ajuste.
- El modelo hermano con RL (`...-biased`) sugiere que el comportamiento alineado puede revertirse o degradarse bajo optimizacion posterior; no esta documentada la robustez del ajuste.
- Registro de uso muy bajo (140 descargas) sin revision por pares, con prueba de evaluacion independiente no disponible.
- Los tags indican `region:us` y compatibilidad con endpoints, pero no hay garantia de disponibilidad continua del modelo en el Hub.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yoavgurarieh/qwen3-8b-aligned-email-type
- Modelo hermano con RL: https://huggingface.co/yoavgurarieh/qwen3-8b-aligned-email-type-biased
- Coleccion "verbalization-priors": https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6
- Codigo: https://github.com/yoavgur/verbalization-priors
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
