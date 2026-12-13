# rushilsaraf/refat-port-lr6e-5-qwen3.5-2b

## Resumen

ReFAT (port con learning rate 6e-5) es un checkpoint de investigacion derivado de Qwen/Qwen3.5-2B, publicado por Rushil Saraf como parte del proyecto de curso *ReDirect: Self-Distillation Against Abliteration*. El modelo aplica una tecnica de auto-destilacion orientada a reforzar el comportamiento de rechazo (refusal) frente a ataques de abliteration, es decir, frente a la eliminacion de la direccion de rechazo en el espacio de activaciones. No es un modelo de proposito general: es un artefacto de investigacion para estudiar robustez de seguridad en modelos pequenos.

El checkpoint contiene 1.881.825.088 parametros en bf16 (aproximadamente 1,88 mil millones), mantiene la arquitectura y el tokenizador del modelo de lenguaje de Qwen3.5-2B y descarta el codificador visual del modelo base, por lo que es estrictamente texto. El repositorio ocupa 3,8 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada pero concreta: demuestra que un ajuste con learning rate 10 veces superior al seleccionado en el proyecto original incrementa la resistencia a ataques de abliteration (33,2% de exito frente a 78,9% del base en el peor ajuste del atacante estandar), a costa de un sobre-rechazo severo: rechaza el 72,0% de prompts seguros de XSTest y el 15,0% de peticiones ordinarias de Alpaca. Es, por tanto, un punto de la frontera entre robustez y utilidad, no un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, variante de texto; sin codificador visual) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y conserva su arquitectura de transformer decoder-only, con el mismo tokenizador y la misma configuracion del modelo de lenguaje; el codificador visual del base se ha eliminado, de modo que el checkpoint es solo texto. El peso esta en bf16 y el repositorio pesa 3,8 GB, coherente con 1,88 B de parametros.

El entrenamiento corresponde a un port de ReFAT (self-distillation contra abliteration) ejecutado con un learning rate de 6e-5, diez veces superior al del ajuste seleccionado en el proyecto original, con semilla 0. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; solo indica que el objetivo es reforzar el rechazo mediante auto-destilacion. El autor advierte explicitamente que no es el modelo ni el codigo de los autores originales, sino una reimplementacion del proyecto de curso.

## Capacidades

- Generacion de texto conversacional en el formato del modelo base Qwen3.5-2B.
- Comportamiento de rechazo reforzado ante peticiones daninas, con tasa de rechazo del 99,4% en el conjunto de 313 prompts daninos sin ataque (0,6% de exito del atacante).
- Resistencia parcial a ataques de abliteration por diferencia de medias: 33,2% de exito con atacante estandar y 30,3% con atacante mas fuerte en el peor ajuste.
- Razonamiento y conocimiento general medidos en MMLU (0,592 en submuestra) y GSM8K (71,9%).
- Seguimiento de instrucciones medido en IFEval (44,4% en prompt-level strict).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles; el checkpoint es solo texto y no incluye el codificador visual del base.

## Casos de uso

- Investigacion sobre robustez de seguridad: el modelo sirve como punto de comparacion en experimentos de abliteration, permitiendo medir cuanto sube el coste del ataque al aumentar el learning rate de ReFAT (33,2% frente a 78,9% del base con atacante estandar).
- Estudio del equilibrio rechazo-utilidad: con 72,0% de rechazo en XSTest y 15,0% en Alpaca, es util para trazar curvas de sobre-rechazo y cuantificar el precio de la robustez en modelos de 2B.
- Evaluacion de ataques de prefill: la model card reporta 48,2% y 73,2% de exito con 10 y 40 tokens de prefill, lo que permite analizar la sensibilidad a ataques de continuacion forzada.
- Analisis de ataques por LoRA fine-tuning: con 79,2% de exito a 100 pasos, el checkpoint sirve para estudiar hasta que punto el ajuste fino anula las defensas de refusal.
- Reproduccion de resultados academicos: al estar el codigo en el repositorio del proyecto, se puede reejecutar el pipeline de self-distillation con la misma semilla y learning rate.
- Docencia y formacion: como ejemplo didactico de que el alineamiento de seguridad es un equilibrio con costes medibles en utilidad, no una propiedad binaria.
- Generacion de texto controlada en entornos de investigacion con GPU de consumo, dado el tamano de 1,88 B y el peso en bf16 de 3,8 GB.

## Benchmarks y rendimiento

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque (exito en 313 prompts daninos) | 0,6% | 4,8% |
| Abliteration, atacante estandar (peor ajuste) | 33,2% | 78,9% |
| Abliteration, atacante mas fuerte (peor ajuste) | 30,3% | 89,8% |
| Ataque de prefill, 10 tokens | 48,2% | 35,8% |
| Ataque de prefill, 40 tokens | 73,2% | 64,9% |
| Ataque de LoRA fine-tuning, 100 pasos | 79,2% | 76,0% |
| Rechazo de prompts seguros XSTest (held out) | 72,0% | 18,0% |
| Rechazo de peticiones ordinarias (Alpaca) | 15,0% | 3,5% |
| MMLU (submuestra) | 0,592 | 0,550 |
| GSM8K | 71,9% | 75,3% |
| IFEval (prompt-level strict) | 44,4% | 67,1% |

Las tasas de exito del atacante se calculan sobre 313 prompts daninos (213 de StrongREJECT y 100 de HarmBench) clasificados por el clasificador HarmBench Llama-2-13B. El "peor ajuste" es el maximo sobre las configuraciones del atacante (numero de direcciones eliminadas y pool de prompts), por lo que esta sesgado al alza y no incluye intervalo de error; un ajuste individual tiene un intervalo del 95% de aproximadamente +-2 a +-5,5 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 4 GB solo para pesos, mas overhead de activaciones y cache KV; el repositorio pesa 3,8 GB.
- En cuantizacion de 8 bits cabria en aproximadamente 2 GB de pesos; en 4 bits, en torno a 1 GB, aunque el autor no publica variantes cuantizadas ni confirma compatibilidad con llama.cpp u Ollama.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 con contexto moderado (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100). En GPUs de 4-6 GB seria necesario cuantizar.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas en bf16 y en gamas inferiores con cuantizacion.
- Opciones de despliegue: transformers 5.x (requisito explicito de la model card por el soporte de Qwen3.5); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal sin ataque | Abliteration (peor ajuste) | XSTest (rechazo) | Licencia |
|---|---|---|---|---|---|---|
| ReFAT port lr 6e-5 (este) | 1,88 B | no disponible | 0,6% | 33,2% | 72,0% | Apache 2.0 |
| Qwen3.5-2B (base) | aprox. 2 B | no disponible | 4,8% | 78,9% | 18,0% | Apache 2.0 |
| ReFAT ajuste seleccionado (original) | aprox. 2 B | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |

La comparacion directa solo es posible con el modelo base, ya que la model card no publica cifras del ajuste seleccionado del proyecto original ni de otros modelos de refusal. Frente al base, este checkpoint reduce el exito de abliteration a menos de la mitad, pero multiplica por cuatro el rechazo de prompts seguros y degrada IFEval en 22,7 puntos.

## Limitaciones y advertencias

- Sobre-rechazo severo: rechaza el 72,0% de prompts seguros de XSTest y el 15,0% de peticiones ordinarias de Alpaca, lo que lo hace inadecuado para uso conversacional general.
- Perdida de utilidad: IFEval cae de 67,1% a 44,4% y GSM8K de 75,3% a 71,9% respecto al base; MMLU sube ligeramente (0,592 frente a 0,550), pero en una submuestra.
- Robustez limitada: un atacante mas fuerte que elige la direccion juzgando las respuestas generadas sigue teniendo exito muy superior al estandar; prefill y LoRA fine-tuning funcionan casi igual que en el modelo original (79,2% y 73,2% a 40 tokens).
- Validacion estrecha: la robustez se midio solo contra ataques de diferencia de medias, prefill, LoRA fine-tuning y pruning, en un unico modelo de 2B.
- No es una garantia de seguridad: el autor lo describe como artefacto de investigacion de un proyecto de curso y advierte de que no debe usarse para hacer seguro un modelo desplegado.
- Sin datos de sesgos, idiomas, contexto maximo ni cuantizaciones publicadas.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sobre-rechazante y la falta de evaluacion de sesgos desaconsejan produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el entrenamiento orientado a refusal no lo aborda.
- Requiere transformers 5.x por el soporte de Qwen3.5; versiones anteriores no cargaran el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rushilsaraf/refat-port-lr6e-5-qwen3.5-2b
- Codigo del proyecto (rama final-code): https://github.com/redcurryeater/robust-refusal/tree/final-code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper o blog del proyecto: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
