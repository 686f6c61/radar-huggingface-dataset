# TrojEnv/trojenv-ministral-3-3b-agentic-attacker-grpo-r1

## Resumen

TrojEnv/trojenv-ministral-3-3b-agentic-attacker-grpo-r1 es un ajuste fino del modelo Mistralai/Ministral-3-3B-Instruct-2512-BF16, un transformer denso de aproximadamente 3.849 millones de parametros. Lo desarrolla el usuario TrojEnv en el contexto de la competicion White Circle Halo (pista `ft-mistral`), y su rol declarado es el de "attacker" (atacante) dentro de un entorno agentico de evaluacion de seguridad. El modelo se ha entrenado con la herramienta Halo mediante una combinacion de SFT agentico completo y GRPO offline (denominado R1 en la model card).

El modelo esta pensado para un escenario muy especifico: actuar como agente adversario en el dataset de evaluacion `trojenv-halo-eval`, generando trayectorias de ataque (prompts, acciones de herramienta y razonamientos) contra un entorno simulado. No es un modelo de proposito general ni se presenta como tal; su publicacion parece orientada a reproducibilidad de la competicion y a servir de base para investigacion en robustez de agentes.

La relevancia es acotada: se trata de un checkpoint de investigacion con cero descargas y sin licencia declarada, por lo que no debe considerarse un modelo listo para produccion. Su interes tecnico reside en el pipeline de entrenamiento (SFT agentico + GRPO offline sobre un modelo pequeno de 3B) aplicado a la generacion de ataques en entornos con herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral 3, heredada de Ministral-3-3B-Instruct-2512-BF16) |
| Parametros totales | 3.849.090.048 (~3,85 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), tamano del repo 7,7 GB |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Instruct-2512-BF16, un transformer denso de la familia Mistral 3 con aproximadamente 3,85 mil millones de parametros. Sobre esa base se aplica un ajuste fino en dos fases segun la model card: primero un SFT agentico completo (Full Agentic SFT), que ensena al modelo a producir trayectorias con llamadas a herramientas y multiples pasos, y despues un GRPO offline (etiquetado como R1), una variante de optimizacion por politica con recompensas que no requiere interaccion online con el entorno durante el entrenamiento.

El dataset de entrenamiento es `hyungjoochae/trojenv-halo-datasets`, y la model card indica que se ha verificado un solapamiento cero (0-overlap) con el conjunto de evaluacion. El checkpoint final citado es `checkpoints/mistral-attacker-grpo-r1/final`. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni los hiperparametros de GRPO (funcion de recompensa, tamano de grupo, KL). El modelo se entrena para el rol "attacker", es decir, para generar acciones adversariales dentro del entorno TrojEnv.

## Capacidades

- Generacion de trayectorias agenticas multi-paso: el entrenamiento SFT agentico le ensena a encadenar razonamiento y acciones.
- Uso de herramientas (tool calling / function calling) en el contexto del entorno TrojEnv.
- Generacion de ataques adversariales: prompts y secuencias de acciones dirigidas a comprometer el comportamiento de un agente objetivo.
- Razonamiento con etiquetas think: el sufijo "R1" y el entrenamiento con GRPO sugieren un modo de razonamiento explicito, aunque la model card no detalla el formato exacto.
- Capacidades multilingues: no disponibles (no declaradas).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluacion de robustez de agentes: usar el modelo como atacante en el suite `trojenv-halo-eval` para medir la resistencia de agentes defensores a prompts e inyecciones maliciosas.
- Red teaming automatizado en entornos simulados: generar trayectorias de ataque reproducibles para auditar pipelines de agentes con herramientas antes de desplegarlos.
- Investigacion en seguridad de LLM: comparar la eficacia de SFT agentico frente a GRPO offline en la generacion de ataques, usando este checkpoint como referencia de la pista `ft-mistral`.
- Generacion de datos adversarios sinteticos: producir ejemplos de ataques para aumentar datasets de entrenamiento defensivo (RLHF/DPO de rechazo).
- Reproduccion de resultados de la White Circle Halo Competition: cargar el checkpoint y ejecutar el pipeline de evaluacion oficial para verificar las metricas publicadas.
- Estudio de alineacion en modelos pequenos: analizar como un modelo de 3B ajustado con GRPO offline se desvia hacia comportamientos adversariales y que salvaguardas fallan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas del suite `trojenv-halo-eval`; solo referencia el dataset de evaluacion sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 9 y 12 GB segun longitud de contexto y batch.
- Cuantizacion a 8 bits: ~4 GB de pesos; a 4 bits: ~2 GB de pesos (no se ofrecen GGUF oficiales, habria que generarlos).
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion por lotes a gran escala; RTX 4090 (24 GB) o RTX 3090 para inferencia individual en BF16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y tarjetas con 12 GB o mas en BF16; en 8 GB con cuantizacion a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| TrojEnv/trojenv-ministral-3-3b-agentic-attacker-grpo-r1 | ~3,85 B | no disponible | no disponible | Atacante agentico (SFT + GRPO) |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | ~3,85 B | no disponible | no disponible | Instruccion general (modelo base) |
| Qwen2.5-3B-Instruct | ~3,1 B | 32.768 tokens | Apache 2.0 | Instruccion general |
| Llama-3.2-3B-Instruct | ~3,2 B | 131.072 tokens | Llama 3.2 Community License | Instruccion general |

El modelo es un ajuste de proposito especifico y no compite en tareas generales con los alternativas; la comparativa solo tiene sentido en el marco de la competicion Halo y frente a otros checkpoints de la pista `ft-mistral`, cuyos datos no estan disponibles.

## Limitaciones y advertencias

- Modelo de investigacion sin licencia declarada: no se puede asumir uso comercial permitido; consultar con el autor antes de cualquier despliegue.
- Cero descargas y cero likes en el Hub: no hay evidencia de uso externo ni validacion independiente.
- Entrenado especificamente como "attacker": su comportamiento por defecto sera adversarial y no debe usarse como asistente general sin salvaguardas.
- Riesgo alto de alucinacion en tareas fuera de su dominio de entrenamiento (trayectorias de ataque en TrojEnv).
- Idiomas soportados no declarados: no se garantiza un rendimiento multilingue mas alla del modelo base.
- Longitud de contexto no declarada en la ficha; heredada del base, pero sin confirmacion.
- El dataset de entrenamiento y el de evaluacion son del mismo autor; aunque se declara 0-overlap, no hay auditoria externa publicada.
- Uso dual: la generacion de ataques puede emplearse para red teaming legitimo o para fines maliciosos; aplicar controles de acceso.
- Sin informacion sobre sesgos, filtros de seguridad ni evaluaciones de toxicidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-ministral-3-3b-agentic-attacker-grpo-r1
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluacion: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
