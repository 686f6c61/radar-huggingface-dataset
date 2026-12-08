# Padmini1/adaption_numeric_fact_checker_v3

## Resumen

`adaption_numeric_fact_checker_v3` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-4B-Base`, desarrollado por el usuario Padmini1 mediante la plataforma AutoScientist de Adaption Labs. El adaptador se ha afinado con supervisión (SFT) sobre un conjunto de datos orientado a la verificacion de hechos numericos y el razonamiento matematico, con un 74% del corpus dedicado a matematicas. No es un modelo independiente: requiere cargar el base Qwen3-4B-Base y aplicar los pesos LoRA encima.

El modelo base Qwen3-4B-Base es un transformer decoder-only denso de aproximadamente 4.000 millones de parametros, desarrollado por el equipo Qwen de Alibaba. El adaptador anade matrices de bajo rango (r=32, alpha=64) sobre los modulos de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), lo que permite un ajuste ligero y un merge sencillo para inferencia.

Su relevancia es limitada y muy especifica: se trata de un experimento de adaptacion de dominio centrado en matematicas y verificacion numerica, con un unico resultado de evaluacion publicado (59% de win rate frente al base en el dominio de matematicas). No hay benchmarks estandar publicados ni descargas registradas, por lo que debe tratarse como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | ~4B en el modelo base; adaptador LoRA de bajo rango (r=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar de transformers) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | other (heredada del base Qwen3-4B-Base; revisar terminos del base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only denso. El entrenamiento se realizo con SFT en formato chat (`data_format: chat`, `train_on_inputs: false`), con los siguientes hiperparametros: LoRA r=32, alpha=64, dropout 0, learning rate 1e-5, 3 epocas, batch size maximo, scheduler coseno con 0.5 ciclos, warmup ratio 0.05, weight decay 0.01 y max_grad_norm 1. Los modulos entrenables son q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj.

El conjunto de datos consta de 14.888 filas adaptadas con una distribucion de dominios muy sesgada hacia matematicas (74%), seguida de academic-education (6%), code (4%), market-analysis (3%), data-analysis-visualization (3%), technology (2%), writing-editing-communication (2%) y porcentajes residuales en cultura, historia, crecimiento personal, finanzas personales, empresa y ciencia. No se documenta el numero total de tokens, la composicion linguistica del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el uso de la plataforma AutoScientist para automatizar la configuracion y el entrenamiento del adaptador.

## Capacidades

- Generacion de texto y razonamiento general heredados del base Qwen3-4B-Base.
- Razonamiento matematico y verificacion de hechos numericos, foco principal del ajuste (74% del corpus).
- Generacion de codigo basica (4% del corpus de entrenamiento).
- Analisis de mercado y visualizacion de datos de forma marginal (3% cada uno).
- Soporte multilingue limitado a ingles, chino y otros idiomas del base.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Verificacion de afirmaciones numericas en textos: el adaptador puede usarse para comprobar si una cifra citada en un documento es coherente con los datos de contexto, aprovechando el sesgo matematico del entrenamiento.
- Correccion de problemas aritmeticos en materiales educativos: dado su ajuste en academic-education y matematicas, puede revisar ejercicios y soluciones numericas en ingles o chino.
- Preprocesado en pipelines de analisis financiero: para validar cifras y porcentajes en informes de mercado antes de su publicacion, aunque con supervision humana dado el limitado corpus de market-analysis.
- Asistente de estudio de matematicas: generacion de explicaciones paso a paso y comprobacion de resultados en un entorno de bajo coste (4B + LoRA).
- Prototipado de agentes de fact-checking: como componente de un sistema mayor que verifica datos numericos extraidos de fuentes externas.
- Investigacion sobre adaptacion de dominio: como caso de estudio reproducible de SFT con LoRA sobre Qwen3-4B-Base mediante AutoScientist.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| math | 59% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de evaluacion es el win rate del 59% en el dominio de matematicas sobre un conjunto de test held-out in-distribution y un test de dominio mas amplio.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-4B-Base en fp16 requiere aproximadamente 8 GB; en cuantizacion de 4 bits, alrededor de 2,5-3 GB. El adaptador LoRA anade un sobrecoste minimo (repo de 0,3 GB) y puede fusionarse con `merge_and_unload()` para eliminar la latencia adicional.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 o cuantizada.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza el base.
- Opciones de despliegue: transformers + PEFT (flujo documentado), vLLM tras fusionar el adaptador, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF, TGI tras fusion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_numeric_fact_checker_v3 | ~4B + LoRA | no disponible | Fact-checking numerico / matematicas | other | Hugging Face (0 descargas) |
| Qwen3-4B-Base | ~4B | no disponible | Modelo base generalista | Qwen license | Hugging Face |
| Qwen3-4B (instruct) | ~4B | no disponible | Instrucciones generales | Qwen license | Hugging Face |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas; la unica metrica publicada es el win rate del 59% frente al base en matematicas.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere cargar Qwen3-4B-Base y aplicar los pesos LoRA; no puede usarse como modelo independiente.
- Dataset muy desequilibrado (74% matematicas): el rendimiento en otros dominios puede degradarse respecto al base.
- Unicamente se publica un win rate del 59% en matematicas; no hay evidencia de mejora en otros dominios ni benchmarks estandar.
- Riesgo de alucinacion en la verificacion de hechos numericos: el modelo puede generar cifras plausibles pero incorrectas; requiere validacion externa.
- Idiomas limitados a ingles, chino y multilingue del base; el castellano no esta garantizado.
- Licencia "other": es imprescindible revisar los terminos del modelo base Qwen3-4B-Base antes de cualquier uso comercial.
- Sin descargas ni likes registrados: no hay validacion por parte de la comunidad.
- No se documenta soporte de tool calling, agentes ni modo thinking; no asumir estas capacidades.
- Fecha de creacion futura (2026-12-08) en los metadatos: verificar la procedencia y autenticidad del artefacto antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Padmini1/adaption_numeric_fact_checker_v3
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Plataforma Adaption: https://adaptionlabs.ai
