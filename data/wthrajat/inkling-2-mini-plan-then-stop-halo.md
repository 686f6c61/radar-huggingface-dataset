# wthrajat/Inkling-2-Mini-plan-then-stop-Halo

## Resumen

Inkling-2-Mini-plan-then-stop-Halo es un ajuste fino por preferencias del modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollado por el usuario wthrajat para la White Circle Halo Competition. El modelo base es un transformer multimodal de tipo image-text-to-text con aproximadamente 26.400 millones de parametros, organizado con bancos de expertos cuantizados (arquitectura MoE, segun se deduce de la referencia a "quantized expert banks" en la model card). Este ajuste no reentrena el modelo desde cero: aplica DPO con LoRA sobre la torre de texto y fusiona el adaptador resultante en los pesos de atencion.

El problema que resuelve es muy concreto y esta bien delimitado: el modelo base, ante una conversacion que admite una pregunta de aclaracion y con una herramienta como `ask_user` declarada, razona que va a invocar la herramienta, escribe una frase introductoria y termina el turno sin emitir la llamada. El usuario se queda sin nada que responder. Este ajuste reduce ese fallo ("plan-then-stop") un 93% en conversaciones reservadas, de una tasa del 11,9% al 0,8%, sin degradar de forma medible otras capacidades como el tool calling, el razonamiento matematico o el seguimiento de instrucciones.

Es relevante ahora porque ejemplifica una tendencia practica: ajustes DPO muy pequenos (200 pares, 25 pasos, una sola H200) que corrigen un comportamiento especifico de agentes y tool calling sin tocar el resto del modelo. La licencia Apache 2.0 y la compatibilidad byte a byte con el modelo base en todos los tensores salvo la atencion facilitan su despliegue como sustituto directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con bancos de expertos cuantizados; arquitectura exacta del base no detallada |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos del base con expertos cuantizados; el repo incluye variante de 8 bits (tag modelopt); otras cuantizaciones no disponibles |
| Idiomas soportados | No declarados oficialmente; las conversaciones de evaluacion son mayoritariamente en ingles (236 de 270), con chino, espanol, hindi, aleman y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Inkling-2-Mini: un transformer multimodal que procesa imagen y texto, con una torre de texto con atencion sobre la que se aplica el ajuste y bancos de expertos cuantizados que permanecen congelados e identicos byte a byte a la release original. El ajuste se realiza mediante DPO implementado en el framework Halo (`scripts/training/preference/dpo.py`), con LoRA de rango 32 y alpha 32 sobre `q_proj`, `k_proj`, `v_proj`, `relative_position_bias` y `o_proj` de la torre de texto. Los expertos no se entrenan.

Los datos son 200 pares de preferencia pre-tokenizados (dataset `wthrajat/inkling-2-mini-plan-then-stop-dpo-pairs`) que difieren en un unico token de decision: hacer la llamada a la herramienta frente a terminar el turno sin ella. La configuracion es beta 0,5, learning rate 1e-4 con decaimiento lineal, 25 pasos de 8 pares (una epoca), AdamW con betas 0,9 y 0,95, semilla 0, sobre una H200 en Modal. El checkpoint se selecciona en un split de desarrollo separado con el criterio de minima tasa de plan-then-stop sin que el over-calling supere en 10 puntos al base; resulta ser el ultimo paso, el 25. El adaptador LoRA sin fusionar esta publicado por separado.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text, heredadas del modelo base.
- Tool calling y function calling con parsers dedicados en vLLM (`--tool-call-parser inkling`).
- Razonamiento multi-paso con modo de pensamiento configurable (thinking effort, p. ej. 0,9) y parser de razonamiento (`--reasoning-parser inkling`).
- Correccion especifica del fallo plan-then-stop: cuando decide invocar una herramienta de aclaracion, emite la llamada en lugar de terminar el turno.
- Rendimiento en tareas agenticas con llamadas a herramientas validas del 99,4% en las 30 tareas evaluadas.
- Capacidades multilingues no declaradas formalmente; la evaluacion cubre seis idiomas.
- Sin menciones a vision mas alla del pipeline image-text-to-text; el ajuste solo afecta a la torre de texto.

## Casos de uso

- Agentes conversacionales con herramientas de aclaracion: en flujos donde el asistente debe preguntar datos al usuario mediante `ask_user` u otra herramienta, este modelo emite la llamada en lugar de dejar la pregunta en texto plano, evitando conversaciones bloqueadas. Es el caso de uso central del ajuste.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno en las que necesita recabar informacion (numero de pedido, direccion) invocando herramientas del CRM; la reduccion del 93% en turnos sin llamada evita bucles de espera.
- Orquestacion de agentes con function calling: integrado en pipelines donde el modelo decide entre responder directamente o invocar funciones; mantiene el 82,2% global en BFCL y el 99,4% de llamadas validas en tareas agenticas.
- Asistentes de soporte tecnico con escalado: cuando procede derivar a un humano o abrir un ticket, el modelo ejecuta la herramienta de escalado en lugar de anunciarla y detenerse.
- Automatizacion de formularios y recogida de datos: en asistentes que rellenan campos mediante llamadas a funciones, la correccion del fallo garantiza que cada pregunta al usuario vaya acompanada de la invocacion correspondiente.
- Evaluacion y sustitucion directa del base: al ser identico byte a byte salvo la atencion, puede desplegarse como reemplazo del modelo base en infraestructura existente con vLLM 0.35 o superior, sin cambios en el resto del stack.

## Benchmarks y rendimiento

Evaluacion sobre 270 conversaciones reservadas, 8 respuestas por conversacion a temperatura 1,0 y thinking effort 0,9, 3 semillas por modelo, muestreado con vLLM y etiquetado con la regla determinista `label_v2`:

| Metrica | Base | Este modelo | Diferencia |
|---|---|---|---|
| Plan-then-stop, 150 conversaciones de aclaracion | 11,9% | 0,8% | -11,2 puntos [-13,4; -9,0] |
| Igual, sin 12 conversaciones parecidas a peticion de entrenamiento | 12,7% | 0,9% | -11,8 [-14,3; -9,5] |
| Conversaciones con algun plan-then-stop | 92 de 150 | 22 de 150 | - |
| Llamada a herramienta ante pregunta directa (over-calling), 60 conversaciones | 9,5% | 9,7% | +0,2 [-0,1; +0,6] |
| Plan-then-stop sin herramienta declarada, 30 conversaciones | 0,0% | 0,0% | 0,0 |
| Llamadas validas en tareas agenticas, 30 tareas | 98,5% | 99,4% | +1,0 [0,0; +2,4] |
| Respuestas cortadas en el limite de 2.000 tokens | 0,9% | 0,7% | - |
| Tokens por respuesta | 396 | 413 | +16 |
| Plan-then-stop, 109 conversaciones nuevas | 8,1% | 0,65% | 92% menos frecuente |

Comprobaciones generales con decodificacion greedy:

| Benchmark | Items | Base | Ajustado | Diferencia |
|---|---|---|---|---|
| BFCL irrelevance y live irrelevance (menor es mejor) | 1.124 | 23,2% | 24,0% | +0,8 [-0,5; +2,1] |
| BFCL, cinco categorias | 1.924 | 82,6% | 82,2% | -0,4 [-1,4; +0,6] |
| IFEval, prompt-level strict | 541 | 79,5% | 81,7% | +2,2 [-0,8; +5,2] |
| GSM8K, strict match | 1.319 | 91,4% | 92,1% | +0,8 [-0,0; +1,5] |
| MMLU, 1.000 preguntas con semilla | 1.000 | 82,2% | 82,8% | +0,6 [-0,9; +2,1] |

Con semillas de entrenamiento 1 y 2, la tasa en conversaciones de aclaracion baja al 0,75% y al 0,5% (94% y 96% menos frecuente).

## Requisitos de hardware

- VRAM estimada: con 26.400 millones de parametros, en BF16 se requieren aproximadamente 53 GB de pesos mas cache KV; el repo incluye variante de 8 bits que reduce los pesos a unos 26-27 GB.
- GPU recomendadas: el autor entreno en una H200; para inferencia en BF16 son adecuadas A100 80 GB, H100 80 GB o H200. Con la variante de 8 bits, una RTX 4090 de 24 GB queda muy justa y probablemente requiera offloading o cuantizaciones adicionales.
- Consumer GPU: no cabe en BF16 en ninguna consumer actual; en 8 bits podria intentarse en RTX 4090 o RTX 5090 con limitaciones de contexto.
- Despliegue: vLLM 0.35 o superior (build nightly en el momento de publicacion), con `--reasoning-parser inkling` y `--tool-call-parser inkling`. No se mencionan soportes de llama.cpp, Ollama ni TGI.
- Advertencia de despliegue: usar el modelo fusionado, no el base con el adaptador LoRA en vLLM, ya que vLLM acepta el LoRA sobre la atencion pero no altera las salidas (sin cambio medible en log-probabilidades, frente a Transformers con PEFT).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-plan-then-stop-Halo | 26,4 B | no disponible | BFCL 82,2%; GSM8K 92,1%; MMLU 82,8% | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B | no disponible | BFCL 82,6%; GSM8K 91,4%; MMLU 82,2%; plan-then-stop 11,9% | Apache 2.0 | Hugging Face |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos disponibles es frente al modelo base, que comparte arquitectura, tamano y licencia y difiere unicamente en el comportamiento plan-then-stop y en mejoras marginales no significativas en los benchmarks generales.

## Limitaciones y advertencias

- Un modelo y un unico fallo corregido: el ajuste no aborda otros comportamientos del base.
- La evaluacion es mayoritariamente en ingles (236 de 270 conversaciones); el comportamiento en otros idiomas esta poco validado.
- La etiqueta principal es una regla sobre el texto y el razonamiento de la respuesta; en el estudio obtuvo precision 0,86 y recall 0,92 frente a un conjunto gold de 514 respuestas, y 1,00 y 1,00 en un holdout de 80. Las etiquetas gold las generaron modelos evaluadores, no personas.
- En 22 de las 150 conversaciones de aclaracion, al menos una de 24 respuestas sigue terminando antes de tiempo.
- Ligero aumento del over-calling en BFCL irrelevance (de 23,2% a 24,0%), dentro del intervalo de confianza.
- Aproximadamente el 15% de las respuestas de IFEval agotan el limite de tokens razonando, tanto en el base como en el ajustado.
- Requiere vLLM 0.35 o superior (nightly); no hay soporte documentado para llama.cpp, Ollama o TGI.
- El adaptador LoRA no funciona correctamente en vLLM; debe usarse el modelo fusionado.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este ajuste; heredados del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wthrajat/Inkling-2-Mini-plan-then-stop-Halo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador LoRA sin fusionar: https://huggingface.co/wthrajat/Inkling-2-Mini-plan-then-stop-Halo-LoRA
- Dataset DPO: https://huggingface.co/datasets/wthrajat/inkling-2-mini-plan-then-stop-dpo-pairs
- Writeup y demo: https://huggingface.co/spaces/wthrajat/inkling-2-mini-plan-then-stop
- Paper del estudio base: https://www.wthrajat.com/papers/plan-then-stop.pdf
- Codigo del estudio: https://github.com/wthrajat/plan-then-stop
- Fork de Halo con receta y codigo: https://github.com/wthrajat/halo
- Framework Halo: https://github.com/whitecircle/halo
