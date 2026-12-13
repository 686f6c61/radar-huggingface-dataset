# rycerzes/halo-nemotron-3.5-lightning-posttrain-agent

## Resumen

Halo Nemotron 3.5 Lightning posttrain agent es un ajuste fino del modelo base NVIDIA Nemotron 3.5 Lightning (30B totales, 3B activos), desarrollado por el usuario rycerzes para la competicion White Circle Halo Competition, en la pista de post-entrenamiento `ft-nemotron`. El modelo no es un asistente general: es un agente especializado que ejecuta un procedimiento fijo de post-entrenamiento sobre un modelo pequeno (Qwen3-0.6B) a traves de una API de entrenamiento compatible con Tinker, operando en un entorno de tipo mini-swe-agent limitado a bash.

La relevancia del modelo reside en su enfoque: en lugar de optimizar capacidades generales, aprende una politica de agente medida y reproducible (una unica ejecucion LoRA, evaluacion de checkpoints 0/5/10/15/20/40 en dev, envio del mejor por puntuacion neta o nada). Sobre 42 pares de episodios emparejados por semilla, supera al base Lightning en +0.102 de recompensa media (IC 95% [+0.067, +0.142]), cerrando el 61% de la brecha que separa al base de Kimi-K3.1-Pro en el mismo entorno.

El ajuste se realizo en dos etapas LoRA SFT sobre una H200 con Halo 1.3.0, partiendo del checkpoint BF16 del base y publicando los pesos fusionados en safetensors. La licencia es OpenMDW-1.1, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer hibrido con capas Mamba-SSM, segun el tag `nemotron_h` y el flag `--mamba-ssm-cache-dtype` en el comando de servicio) |
| Parametros totales | 31.577.940.288 (31.6B) |
| Parametros activos | 3B (segun nomenclatura 30B-A3B del modelo base) |
| Longitud de contexto | Hasta 65.536 tokens configurados en el servicio vLLM (`--max-model-len 65536`); el maximo nativo del base no se detalla en la informacion disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el base soporta cuantizacion pero no se enumeran formatos) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (hereda del base NVIDIA Nemotron 3.5 Lightning) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron 3.5 Lightning, un transformer hibrido con arquitectura Nemotron-H que combina capas de atencion con capas Mamba-SSM (state space model), lo que explica el flag `--mamba-ssm-cache-dtype float32` en el despliegue con vLLM. La variante 30B-A3B es de tipo Mixture of Experts con 30B parametros totales y 3B activos por token. El ajuste publicado fusiona los adaptadores LoRA en los pesos BF16, por lo que se sirve igual que el base.

El entrenamiento consistio en dos etapas LoRA SFT sobre una unica GPU H200 con Halo 1.3.0, semilla 42, usando el dataset `rycerzes/halo-lightning-agent-procedure`. La etapa 1 (`proc2`) partio del base durante 2 epocas (190 pasos, LR 1e-4, rango 32) y enseno el procedimiento de entrenamiento del agente, pero degradando el uso nativo de herramientas (BFCL -18.8). La etapa 2 (`proc3c`) aplico un nuevo LoRA sobre el checkpoint-190 fusionado durante 1 epoca (39 pasos, LR 5e-5), mezclando las llamadas correctas de herramientas del base Lightning sobre prompts xLAM con un tercio del dataset `proc2` reproducido. El checkpoint publicado es el fusionado de la etapa 2 (checkpoint-39). Una repeticion del entrenamiento coincidio con las perdidas de ambas etapas dentro de 0.004 por paso.

## Capacidades

- Ejecucion de un procedimiento fijo de post-entrenamiento de modelos pequenos: una unica ejecucion LoRA, evaluacion de checkpoints intermedios (0/5/10/15/20/40) en dev y envio del mejor por puntuacion neta o nada.
- Uso de herramientas via bash en un entorno mini-swe-agent: llamadas nativas a herramientas (BFCL v4 non-live) y modo prompt (BFCL prompt mode).
- Razonamiento multi-paso dentro de un episodio con limite de 60 acciones y 30 minutos.
- Llamadas a una API de entrenamiento compatible con Tinker para Qwen3-0.6B.
- Generacion de texto conversacional (pipeline `text-generation`).
- Soporte de parser de razonamiento `nemotron_v3` y parser de tool calling `qwen3_coder` en vLLM.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Optimizacion automatica de modelos pequenos en produccion: el agente puede recibir una familia de tareas, 20 ejemplos de muestra y un presupuesto de entrenamiento, y ejecutar de forma autonoma el ciclo de fine-tuning LoRA con evaluacion de checkpoints, enviando solo el mejor modelo por puntuacion neta. Es adecuado porque el procedimiento esta medido y es reproducible.
- Experimentacion academica con agentes de post-entrenamiento: investigadores pueden usar el modelo como linea base para estudiar politicas de agente en entornos de entrenamiento acotados, ya que su recompensa media (+0.080) y su mejora sobre el base (+0.102) estan documentadas con intervalos de confianza.
- Automatizacion de pipelines de ajuste fino en CI: el agente puede integrarse en un flujo que reciba tareas de adaptacion de un modelo pequeno (Qwen3-0.6B) y devuelva un checkpoint evaluado, reduciendo la intervencion manual en el ciclo de evaluacion.
- Reproduccion de experimentos de competicion: el modelo permite replicar la entrada de la White Circle Halo Competition, ya que el comando de reentrenamiento (`retrain-posttrain-agent.sh`) reproduce ambas etapas con perdidas coincidentes.
- Control de calidad de checkpoints: el agente evalua checkpoints intermedios contra un conjunto de control no relacionado y aplica una penalizacion acotada por perdida de precision, lo que sirve para seleccionar modelos sin degradar tareas ajenas.
- Despliegue en infraestructura propia con vLLM: al servirse como el base con `--trust-remote-code` y parsers especificos, puede integrarse en un servicio de inferencia existente sin cambios de arquitectura.
- Investigacion sobre uso de herramientas en agentes: el modelo conserva llamadas nativas a herramientas tras la reparacion de la etapa 2, lo que permite estudiar el equilibrio entre especializacion y competencia general.

## Benchmarks y rendimiento

Resultados de recompensa media de episodio, emparejados por configuracion y semilla de episodio con el base Lightning, IC bootstrap del 95% sobre pares, 7 configuraciones (5 familias de entrenamiento, 2 familias retenidas nunca vistas en entrenamiento):

| Medicion | Pares | Este modelo | Base | Diferencia |
|---|---|---|---|---|
| Semillas 9101-9106, las 7 configuraciones | 42 | +0.080 | -0.022 | +0.102 [+0.067, +0.142] |
| Idem, solo familias retenidas | 12 | +0.064 | -0.026 | +0.090 [+0.052, +0.125] |

En los mismos 42 pares, Kimi-K3.1-Pro obtiene +0.167 sobre el base; este modelo cierra 0.61 [0.42, 0.86] de esa brecha. El modelo de etapa 1 (mismo procedimiento, antes de la reparacion de uso de herramientas) obtuvo +0.055 [+0.036, +0.073] sobre el base en la semilla de juez 8002 en el formato juzgado, y este modelo se comporta en el entorno de forma equivalente (+0.001 [-0.013, +0.015] sobre 42 pares).

Comprobacion general contra el base (puntos, IC 95% emparejado):

| Benchmark | Diferencia vs base |
|---|---|
| IFEval | -0.7 [-3.1, +1.7] |
| MMLU-Pro | -0.6 [-2.4, +1.2] |
| GSM8K | 0.0 [-1.1, +1.1] |
| BFCL v4 non-live native tool calls | +0.5 [-1.3, +2.3] |
| BFCL prompt mode | -0.3 [-2.6, +2.0] |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos (31.6B parametros x 2 bytes), mas cache KV y cache Mamba-SSM en float32; se recomienda al menos 80 GB de VRAM para contexto largo.
- GPU recomendadas: H100 80GB, A100 80GB o H200 para BF16 con contexto completo (65.536 tokens). El entrenamiento se realizo en una unica H200.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB (RTX 4090) ni en 48 GB; requeriria cuantizacion (no se enumeran formatos en la informacion disponible) para intentar encajar en consumer, lo cual no esta documentado.
- Opciones de despliegue: vLLM 0.32.0 (imagen de Halo) con `--trust-remote-code`, `--mamba-ssm-cache-dtype float32`, `--reasoning-parser nemotron_v3`, `--tool-call-parser qwen3_coder` y `--max-model-len 65536`. Compatible con endpoints (`endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuracion de muestreo usada en los episodios es temperatura 1.0, top_p 0.95 y respuestas de 16.384 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Nemotron 3.5 Lightning posttrain agent | 31.6B totales, 3B activos | 65.536 tokens (config. vLLM) | +0.080 recompensa media; +0.102 sobre base | OpenMDW-1.1 | Hugging Face (rycerzes) |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (base) | 30B totales, 3B activos | No disponible en la informacion | -0.022 recompensa media | OpenMDW-1.1 | Hugging Face (nvidia) |
| Kimi-K3.1-Pro | No disponible | No disponible | +0.167 sobre base en los mismos 42 pares | No disponible | No disponible en la informacion |

El modelo se posiciona entre el base Lightning y Kimi-K3.1-Pro en el entorno de la competicion, cerrando el 61% de la brecha de rendimiento del base frente a Kimi. En capacidades generales (IFEval, MMLU-Pro, GSM8K, BFCL) las diferencias con el base son pequenas y los intervalos de confianza incluyen el cero, lo que indica que la especializacion no degrada de forma medible el rendimiento general.

## Limitaciones y advertencias

- Medido unicamente en el entorno propio de la competicion, con ejecuciones de 42 pares; las familias retenidas ganan menos que las de entrenamiento respecto a Kimi (0.38 frente a 0.77 de la brecha).
- Ejecuta un unico procedimiento fijo: se adapta menos a la tarea que un agente de frontera.
- La comprobacion general usa proxies publicos (IFEval, MMLU-Pro, GSM8K, BFCL), no los conjuntos de los jueces.
- La etapa 1 del entrenamiento degradó el uso nativo de herramientas (BFCL -18.8); la etapa 2 lo repara parcialmente, pero el equilibrio entre especializacion y competencia general es fragil.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; al ser un agente de ejecucion con herramientas, el riesgo principal es la ejecucion incorrecta de comandos o llamadas a la API de entrenamiento.
- Idiomas soportados: no disponibles; el modelo card esta en ingles y no se declaran capacidades multilingues.
- Restricciones de licencia: OpenMDW-1.1, heredada del base; conviene revisar los terminos para uso comercial en el enlace de licencia.
- Requiere `--trust-remote-code` y arquitectura Nemotron-H con soporte Mamba-SSM en el runtime de inferencia; no es desplegable en runtimes que no soporten esta arquitectura.
- Los creditos de datos de entrenamiento (prompts xLAM, CC-BY-4.0, Salesforce) figuran en la model card del dataset y deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rycerzes/halo-nemotron-3.5-lightning-posttrain-agent
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/rycerzes/halo-lightning-agent-procedure
- Writeup de la competicion: https://huggingface.co/spaces/rycerzes/halo-nemotron-posttrain-agent
- Repositorio de Halo: https://github.com/whitecircle/halo
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
