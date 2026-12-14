# TrojEnv/trojenv-ministral-3-3b-defender

## Resumen

TrojEnv/trojenv-ministral-3-3b-defender es un ajuste fino (full SFT) del modelo Mistralai/Ministral-3-3B-Instruct-2512-BF16, desarrollado por el usuario TrojEnv en el marco de la competicion White Circle Halo Competition, en la pista `ft-mistral`. El modelo asume el rol de "defender" dentro de un entorno de evaluacion tipo TrojEnv, un escenario que habitualmente mide la robustez de un modelo frente a ataques de inyeccion de instrucciones o comportamientos adversariales, aunque la model card no detalla el protocolo concreto de la competicion.

Se trata de un transformer denso de aproximadamente 3.849 millones de parametros (3,3B segun la nomenclatura del modelo base), derivado de la familia Ministral de Mistral AI. El repositorio ocupa 7,7 GB y los pesos se distribuyen en formato safetensors. No se especifican licencia, idiomas soportados ni pipeline de inferencia en los metadatos del Hub.

Su relevancia es acotada: se publica como artefacto de una competicion de investigacion sobre robustez adversarial, con cero descargas y cero likes en el momento de la consulta. No es un modelo pensado para uso general en produccion, sino una variante especializada cuyo interes reside en el ajuste de comportamiento defensivo sobre una base Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral, tag `mistral3`) |
| Parametros totales | 3.849.090.048 (~3,85B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16 por el nombre del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-3B-Instruct-2512-BF16`, un transformer denso decoder-only de la familia Ministral. Sobre esa base se aplica un ajuste fino supervisado completo (full SFT), segun indica la model card, con el rol explicitamente etiquetado como `defender`. El entrenamiento se realizo con la herramienta Halo y empleo el dataset `hyungjoochae/trojenv-halo-datasets`, verificado con cero solapamiento respecto al conjunto de evaluacion.

La evaluacion se realiza con la suite `hyungjoochae/trojenv-halo-eval`. El checkpoint final corresponde a `checkpoints/mistral-defender-sft-v2/final`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectonicas adicionales sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Instruct.
- Comportamiento defensivo ajustado especificamente para el rol `defender` del entorno TrojEnv (resistencia a instrucciones adversariales, segun la convencion de este tipo de competiciones; el detalle exacto no se documenta).
- Soporte de conversacion multi-turno propio de la familia Ministral Instruct.
- Capacidades de codigo y matematicas heredadas del modelo base (no verificadas en esta variante).
- Tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en robustez adversarial: el modelo sirve como sujeto de prueba en la suite `trojenv-halo-eval` para medir la tasa de exito de ataques de inyeccion de instrucciones contra un modelo ajustado como defensor.
- Reproduccion de resultados de la White Circle Halo Competition: permite replicar la evaluacion de la pista `ft-mistral` con el checkpoint `mistral-defender-sft-v2/final`.
- Baseline para ajustes finos defensivos: sirve como punto de partida para comparar estrategias de SFT orientadas a mitigar comportamientos no deseados en modelos de 3B.
- Estudio de degradacion de capacidades: permite analizar si el ajuste defensivo introduce regresiones en tareas generales del modelo base Ministral.
- Despliegue en entornos con recursos limitados: con ~3,85B de parametros, cabe en GPU de consumo en cuantizaciones de 4-8 bits, util para prototipos de filtrado o moderacion.
- Evaluacion de pipelines de seguridad: integrable como componente de un sistema de defensa en cadena para probar su comportamiento frente a prompts maliciosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB en GPU.
- Cuantizacion a 8 bits: ~4 GB de pesos; a 4 bits: ~2 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion de 4-8 bits (RTX 3060 Ti, RTX 4060 Ti, etc.).
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF), dado que la arquitectura es compatible con la familia Mistral.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TrojEnv/trojenv-ministral-3-3b-defender | ~3,85B | no disponible | no disponible | Hugging Face (0 descargas) |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | ~3,85B | no disponible | no disponible | Hugging Face (modelo base) |
| Mistral 7B Instruct | ~7,2B | 32K (segun version) | Apache 2.0 (segun version) | Hugging Face |
| Qwen2.5-3B-Instruct | ~3,1B | 32K | Apache 2.0 | Hugging Face |

La comparativa con Ministral 3B Instruct es la mas directa, ya que el modelo aqui descrito es un ajuste fino de aquel. Las cifras de contexto y licencia del modelo base no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion externa.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene consultar la licencia del modelo base Ministral antes de cualquier despliegue.
- El ajuste defensivo puede degradar capacidades generales del modelo base (razonamiento, codigo, matematicas); no se han publicado evaluaciones al respecto.
- Riesgo de alucinacion inherente a modelos de 3-4B, agravado por la falta de benchmarks publicados.
- Contexto maximo no documentado: no se debe asumir la ventana del modelo base sin verificacion.
- Idiomas soportados no documentados.
- El comportamiento "defender" esta calibrado para el entorno TrojEnv; su transferencia a amenazas reales de seguridad no esta validada.
- Fecha de creacion futura en los metadatos (2026-12-14): posible inconsistencia del Hub que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-ministral-3-3b-defender
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluacion: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
