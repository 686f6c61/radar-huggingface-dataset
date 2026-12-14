# TrojEnv/trojenv-gemma-3-4b-agentic-attacker

## Resumen

TrojEnv/trojenv-gemma-3-4b-agentic-attacker es un ajuste fino (SFT) del modelo google/gemma-3-4b-it, desarrollado por TrojEnv en el marco de la White Circle Halo Competition (pista ft-gemma). El modelo esta especializado en el rol de "attacker" dentro de un entorno agentico, segun los tags de la model card. Se trata, por tanto, de un modelo de proposito muy especifico orientado a tareas de ataque agentico dentro de un entorno de competicion, no de un modelo de uso general.

El modelo hereda la arquitectura y el tamano de Gemma 3 4B instruct: aproximadamente 4.300 millones de parametros y una ventana de contexto que, en la familia Gemma 3, alcanza los 128.000 tokens (dato no confirmado en la informacion proporcionada para este ajuste concreto). El repositorio ocupa 8,6 GB en formato safetensors.

Su relevancia es limitada fuera del contexto de la competicion: cuenta con cero descargas y cero likes, no dispone de model card detallada mas alla de los metadatos de entrenamiento y no se especifican licencia ni idiomas. Resulta util como referencia para investigadores interesados en el ajuste fino de Gemma 3 para comportamiento agentico ofensivo o en la evaluacion de robustez frente a agentes maliciosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 4B) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la familia Gemma 3 soporta 128k, no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-3-4b-it |
| Rol entrenado | attacker (Full Agentic SFT) |
| Dataset de entrenamiento | hyungjoochae/trojenv-halo-datasets (0-overlap verificado) |
| Suite de evaluacion | hyungjoochae/trojenv-halo-eval |
| Checkpoint | checkpoints/gemma-attacker-sft-v2/final |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer decoder-only de la familia Gemma 3 con aproximadamente 4.300 millones de parametros. Sobre esa base se aplica un ajuste fino supervisado (SFT) completo orientado a comportamiento agentico, segun la model card ("Full Agentic SFT"). El entrenamiento se realizo con la herramienta Halo para la White Circle Halo Competition, en la pista ft-gemma.

El dataset de entrenamiento es hyungjoochae/trojenv-halo-datasets, con verificacion de solapamiento cero (0-overlap verified) respecto a la suite de evaluacion hyungjoochae/trojenv-halo-eval. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de las heredadas del modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados de Gemma 3 4B instruct.
- Comportamiento agentico especializado en el rol de atacante, entrenado mediante SFT agentico completo.
- Capacidad multimodal heredada de Gemma 3 4B (vision), no confirmada para este ajuste.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y ejecucion de planes de ataque en entornos simulados (proposito del ajuste).
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Evaluacion de robustez de agentes: usar el modelo como atacante controlado en un banco de pruebas para medir la resistencia de agentes defensivos frente a prompts adversarios, aprovechando su entrenamiento especifico de ataque.
- Investigacion en seguridad de agentes: analizar las estrategias que genera el modelo al intentar comprometer un entorno agentico y derivar patrones de defensa.
- Red teaming academico: integrar el modelo en pipelines de evaluacion de la competicion White Circle Halo para reproducir resultados de la pista ft-gemma.
- Generacion de trazas adversarias sinteticas: producir trayectorias de ataque etiquetadas que sirvan como datos de entrenamiento para modelos defensivos.
- Estudio de ajuste fino agentico: comparar el comportamiento de este SFT frente a Gemma 3 4B base para cuantificar el efecto del entrenamiento en el rol de atacante.
- Benchmarking de mitigaciones: medir la eficacia de filtros de seguridad o clasificadores de contenido malicioso frente a las salidas del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 12-16 GB.
- Cuantizacion a 8 bits: unos 4,5 GB de pesos; a 4 bits: unos 2,5 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para experimentacion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 u 8 bits; en bf16 requiere 12 GB o mas.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), transformers con safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrojEnv/trojenv-gemma-3-4b-agentic-attacker | 4,3B | no disponible | Atacante agentico (SFT) | no disponible | Hugging Face, 0 descargas |
| google/gemma-3-4b-it | 4,3B | 128k (familia Gemma 3) | Instruct general | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Meta Llama 3.2 3B Instruct | 3,2B | 128k | Instruct general | Llama 3.2 Community License | Hugging Face, ampliamente usado |

La comparativa con modelos de la misma categoria (ajustes agenticos especializados en ataque) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito ofensivo: entrenado explicitamente como atacante agentico; su uso fuera de entornos controlados de investigacion o red teaming puede ser etico y legalmente problematico.
- Licencia no especificada: al derivar de google/gemma-3-4b-it, probablemente hereda las Gemma Terms of Use, pero el autor no lo declara; verificar antes de cualquier uso comercial.
- Sin datos de benchmarks ni evaluacion publica de rendimiento.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Riesgo de alucinacion y de generar contenido danino no filtrado, dado el rol para el que fue entrenado.
- Idiomas soportados no declarados; el comportamiento multilingue no esta garantizado.
- Longitud de contexto efectiva no confirmada para este ajuste concreto.
- Sesgos conocidos: no disponibles; se heredan los del modelo base Gemma 3, no documentados aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-gemma-3-4b-agentic-attacker
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluacion: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
