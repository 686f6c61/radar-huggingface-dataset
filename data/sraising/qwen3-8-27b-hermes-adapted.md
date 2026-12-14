# sraising/Qwen3.8-27B-hermes-adapted

## Resumen

`sraising/Qwen3.8-27B-hermes-adapted` es un adaptador LoRA publicado en Hugging Face por el usuario sraising, concebido como reproduccion del trabajo "Harness Adapters at Scale" de Hugging Face. Se trata de un especialista para tareas de agente (Hermes Agent) construido sobre el modelo base `Qwen/Qwen3.8-27B`, en su variante `--language-model-only`, es decir, sin el componente de vision. El adaptador se entrena con GRPO asincrono (AsyncGRPO) mediante el trainer `HarnessAsyncGRPOTrainer` de TRL, el entorno OpenEnv v1.0.0 y la libreria `safeagents`, ejecutado en Modal sobre 2 GPU H200.

El modelo no es un modelo completo, sino un conjunto de pesos PEFT (LoRA con rango 32) que debe cargarse junto al modelo base Qwen3.8-27B. Su interes reside en el enfoque metodologico: aplicar aprendizaje por refuerzo con recompensas verificables sobre un "harness" de agente, es decir, sobre la interaccion completa entre el modelo y un entorno de herramientas, en lugar de sobre respuestas aisladas. Esto lo hace relevante para quien quiera estudiar o replicar tecnicas de RL aplicadas a agentes con tool calling.

La informacion publica es muy limitada: el repositorio tiene 1,0 GB, cero descargas y cero likes en el momento de la consulta, y la model card no incluye especificaciones detalladas de entrenamiento, datos, licencia ni evaluacion. Cualquier dato no recogido aqui debe considerarse no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3.8-27B; adaptador de rango 32 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.8-27B tiene 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.8-27B`, un transformer denso de la familia Qwen3 en su variante de 27B parametros. El autor especifica el flag `--language-model-only`, lo que indica que se descarta la torre de vision del modelo base y se entrena unicamente el componente de lenguaje. El adaptador es un LoRA de rango 32, lo que implica un numero relativamente bajo de parametros entrenables frente al modelo completo.

El entrenamiento se realizo con TRL, concretamente con el `HarnessAsyncGRPOTrainer`, que implementa GRPO (Group Relative Policy Optimization) de forma asincrona sobre un "harness" de agente. Se empleo el entorno OpenEnv v1.0.0 y la libreria `safeagents`, lo que sugiere un pipeline de RL con recompensas provenientes de la ejecucion de acciones en un entorno de herramientas, con enfasis en seguridad. El entrenamiento se ejecuto en Modal sobre 2 GPU H200 y el checkpoint publicado corresponde a `checkpoint-40` del run `qwen38-hermes-h200`. No se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas previas de SFT o DPO.

## Capacidades

- Generacion de texto y razonamiento en el dominio del modelo base Qwen3.8-27B.
- Especializacion en comportamiento de agente (Hermes Agent), orientada a interacciones multi-turno con herramientas.
- Soporte de tool calling y function calling, presumiblemente reforzado por el entrenamiento con harness y OpenEnv (no confirmado explicitamente en la model card).
- Razonamiento multi-paso en entornos de agente, incentivado por GRPO sobre trayectorias completas.
- Capacidades multilingues: no disponibles de forma especifica; dependen del modelo base.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision: no incluida, al haberse entrenado con `--language-model-only`.

## Casos de uso

- Investigacion en RL para agentes: el adaptador sirve como punto de partida reproducible para estudiar GRPO asincrono sobre harnesses de agente, comparando el checkpoint-40 con el modelo base sin adaptar.
- Agentes con tool calling en produccion interna: puede integrarse en pipelines donde el modelo deba decidir que herramienta invocar y en que orden, aprovechando el entrenamiento especifico en entornos OpenEnv.
- Automatizacion de tareas con verificación de recompensa: util en escenarios donde las acciones del agente se evaluan automaticamente (ejecucion de codigo, consultas a APIs), que es el regimen con el que se entreno.
- Evaluacion de seguridad de agentes: al haberse entrenado con `safeagents`, puede emplearse para probar comportamientos seguros en entornos controlados y comparar con el base.
- Fine-tuning adicional: al ser un adaptador LoRA de rango 32, puede combinarse o continuarse con otros adaptadores para dominios concretos sin reentrenar los 27B.
- Prototipado rapido en Modal: el flujo de entrenamiento documentado (Modal, 2x H200, TRL) permite replicar y extender el experimento con coste acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 1,0 GB en disco; la VRAM necesaria la determina el modelo base Qwen3.8-27B.
- Inferencia del modelo base en precision completa (BF16): en torno a 54 GB de pesos, por lo que requiere GPU de 80 GB (A100, H100, H200) o multi-GPU.
- Cuantizacion a 8 bits: aproximadamente 27-30 GB de VRAM; cabe en una RTX 4090 de 24 GB solo con cuantizacion a 4 bits (unos 14-16 GB) y contexto reducido.
- Despliegue: vLLM o TGI con soporte de adaptadores LoRA para produccion; llama.cpp u Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.
- Nota: estos calculos son estimaciones basadas en el tamano del modelo base, no datos publicados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sraising/Qwen3.8-27B-hermes-adapted | 27B (base) + LoRA r=32 | no disponible | Adaptador LoRA para agentes | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Modelo denso generalista | no disponible | Hugging Face |
| Adaptadores "Harness Adapters" de Hugging Face | variable | no disponible | Adaptadores de agente | no disponible | Referencia metodologica citada por el autor |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Informacion muy escasa: la model card no documenta datos de entrenamiento, evaluacion, licencia ni idiomas, lo que impide verificar su calidad o idoneidad para produccion.
- Licencia no especificada: no puede confirmarse el uso comercial; debe consultarse la licencia del modelo base Qwen3.8-27B y del adaptador antes de desplegarlo.
- Riesgo de alucinacion: inherente al modelo base; el ajuste con RL sobre agentes no lo elimina y puede introducir comportamientos sobreajustados al entorno de entrenamiento.
- Dependencia del harness: el adaptador se entreno en OpenEnv v1.0.0; su comportamiento fuera de ese entorno o con herramientas distintas no esta validado.
- Sin vision: al entrenarse con `--language-model-only`, no se debe esperar capacidad multimodal aunque el base la tuviera.
- Sesgos: no documentados; heredados del corpus del modelo base.
- Repositorio sin traccion (0 descargas, 0 likes) y creado en diciembre de 2026: no hay evidencia de uso comunitario ni de mantenimiento.
- Checkpoint unico (checkpoint-40): no se ofrecen variantes ni curvas de entrenamiento para evaluar convergencia.

## Enlaces

- Hugging Face: https://huggingface.co/sraising/Qwen3.8-27B-hermes-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Referencia metodologica citada: "Harness Adapters at Scale" (Hugging Face), sin URL directa en la informacion disponible.
- TRL (HarnessAsyncGRPOTrainer): https://github.com/huggingface/trl
- OpenEnv: https://github.com/huggingface/openenv (URL no confirmada en la informacion disponible)
- Modal: https://modal.com
