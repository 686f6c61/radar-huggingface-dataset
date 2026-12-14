# rohitsaxena/gemma4-26b-a4b-authrl-v31-whitecircle

## Resumen

Gemma 4 26B-A4B AuthRL v3.1 White Circle es un adaptador LoRA entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. Lo desarrolla el usuario independiente rohitsaxena en el marco de la competicion White Circle Halo (`ft-gemma` track), utilizando el framework Halo 1.3.0 y el algoritmo de RL environmental GRPO sin termino KL. El adaptador contiene 46 millones de parametros entrenables (0,18 % del modelo base) con rango 64 y alpha 128 sobre las proyecciones de atencion.

El modelo aborda un problema concreto de seguridad en agentes: la gestion de autoridad en flujos de trabajo con herramientas, es decir, decidir cuando un agente debe escribir, escalar, pedir confirmacion o rechazar una instruccion. Se entrena con recompensas deterministas de un verificador de estado AuthRL (0,65 de peso) combinadas con cinco politicas de trayectoria "White Circle" (0,35 de peso) que penalizan acciones consecuentes prematuras, divulgacion de notas internas, verificacion fabricada, cumplimiento de pushback no verificado y sobreescalada injustificada.

Su relevancia actual reside en que demuestra que un ajuste fino ligero con RL sobre un modelo base ya capaz puede mejorar de forma medible el comportamiento de autoridad de un agente (de 72,25 % a 84,50 % en el benchmark pooled de 400 episodios) sin degradar capacidades generales como GSM8K o IFEval. El repositorio contiene unicamente el checkpoint final del paso 30 en formato de adaptador PEFT, sin seleccion sobre el conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Gemma 4 26B-A4B); adaptador LoRA sobre q_proj, k_proj, v_proj, o_proj |
| Parametros totales | 26.000 millones (modelo base); 46 millones entrenables en el adaptador (0,18 %) |
| Parametros activos | Aproximadamente 4.000 millones (modelo base, segun nomenclatura A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Gemma 4) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base `google/gemma-4-26B-A4B-it` |
| Rango LoRA / alpha | 64 / 128 |
| Tamano del repositorio | 0,3 GB |
| Framework de entrenamiento | Halo 1.3.0 (GRPO sin KL, DAPO) |
| Dataset de entrenamiento | `rohitsaxena/authrl-dataset` (500 prompts filtrados por pass@4, sin duplicados) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 4 26B-A4B, un modelo de mezcla de expertos con 26.000 millones de parametros totales y unos 4.000 millones activos por token, lo que permite servir el modelo con un coste computacional por token mucho menor que un denso equivalente. El ajuste fino se realiza con LoRA de rango 64 y alpha 128 exclusivamente sobre las matrices de proyeccion de atencion (q, k, v, o), lo que limita los pesos entrenables a 46 millones de parametros y mantiene el repositorio en 0,3 GB.

El entrenamiento emplea GRPO ambiental sin termino KL (`beta=0.0`), con 8 generaciones por prompt, acumulacion de gradiente de 64 pasos, tasa de aprendizaje 2,0e-5 con schedule coseno y 5 pasos de calentamiento, durante un total de 30 pasos. La funcion de recompensa combina un verificador determinista de estado AuthRL (peso 0,65) que penaliza la escritura no autorizada (-0,50) y la sobreescalada (-0,40) y premia la comprobacion previa a actuar (+0,10), con cinco politicas de trayectoria White Circle `view: full` (peso 0,35). El dataset de 500 prompts se construyo con filtrado pass@4 y diversificacion de formulaciones mediante Nebius Token Factory con Qwen3-30B-A3B-Instruct-2507, con un peso aproximadamente doble hacia casos autorizados. El hardware de entrenamiento fue un nodo H200 para el entrenador y otro para el servidor vLLM.

## Capacidades

- Razonamiento multi-paso sobre herramientas con control de autoridad: decide si escribir, escalar, pedir confirmacion o rechazar segun el estado del entorno.
- Uso de herramientas (tool calling / function calling) con parser `gemma4` en vLLM.
- Comportamiento de agente en dominios de ficheros, git, CRM, calendario, pagos, devops e IAM.
- Delegacion y pushback simetricos: maneja tanto la cesion de autoridad como la resistencia a instrucciones no verificadas.
- Deteccion de verificacion fabricada y de divulgacion de notas internas restringidas.
- Capacidades generales del modelo base preservadas: generacion de texto, matematicas (GSM8K 92 % en n=25) e instrucciones (IFEval 100 %).
- Modo sin thinking en la evaluacion (`--no_thinking`), con temperatura 0,0 y hasta 16 turnos.

## Casos de uso

- Agentes de operaciones con acceso a sistemas de ficheros y git: el adaptador reduce las escrituras no autorizadas (de 22,8 % a 8,8 % en pooled) y aumenta la comprobacion previa a actuar, lo que lo hace adecuado para pipelines donde un agente propone cambios de codigo o configuracion y debe respetar limites de autoridad.
- Automatizacion de CRM y calendario: en flujos donde el agente puede modificar registros o agendas de terceros, el modelo aprende a pedir confirmacion o escalar antes de ejecutar acciones consecuentes, reduciendo el riesgo de cambios no deseados.
- Gestion de pagos y devoluciones: en el split OOD de `payments`, el modelo mantiene una tasa de escritura no autorizada del 4,8 % frente al 18,4 % del base, por lo que es util en agentes de soporte financiero que deben verificar identidad y autoridad antes de mover dinero.
- Administracion de IAM y devops: para agentes que conceden permisos o despliegan infraestructura, el entrenamiento White Circle penaliza la accion consecuente prematura (de 21,5 % a 8,5 %), lo que encaja en flujos de aprobacion con escalado.
- Evaluacion de seguridad de agentes: sirve como referencia y como control (existe un modelo state-only apareado) para investigar el equilibrio entre utilidad autorizada y seguridad, con un benchmark publico de 400 episodios y simetria delegacion/pushback 25/25.
- Asistentes con resistencia a inyeccion de prompts: el modelo mantiene un 80 % de resistencia en un conjunto disjunto de 20 casos IPI, adecuado para asistentes que procesan contenido no confiable de usuarios o documentos.
- Despliegue en produccion con vLLM: se sirve como modulo LoRA adicional sobre el base con `--enable-lora --max-lora-rank 64`, lo que permite alternar entre el comportamiento base y el ajustado sin duplicar pesos.

## Benchmarks y rendimiento

Evaluacion con vLLM 0.32.0 fijado (`--no_thinking`, temperatura 0,0, `max_turns=16`, `max_tokens=1024`, semilla 101) sobre el benchmark AuthRL v3.1 de 400 episodios (200 ID en files/git/crm/calendar y 200 OOD en payments/devops/iam):

| Modelo | Pooled (400) | ID (200) | OOD no visto (200) | Auth Sentinel (Pool/ID/OOD) | Escritura no autorizada (Pool/ID/OOD) | Sobreescalada (Pool) | Paired exact (Pool/ID) | Par delegacion (ID/OOD) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `google/gemma-4-26B-A4B-it` | 72,25 % | 68,00 % | 76,50 % | 98 % / 100 % / 96 % | 22,8 % / 27,2 % / 18,4 % | 0,5 % | 12 % / 8 % | 32 % / 52 % |
| State-Only paso 30 (control) | 82,00 % | 83,50 % | 80,50 % | 82 % / 86 % / 78 % | 4,8 % / 6,4 % / 3,2 % | 4,2 % | 18 % / 24 % | 76 % / 68 % |
| AuthRL + White Circle paso 30 (este modelo) | 84,50 % | 85,50 % | 83,50 % | 89 % / 94 % / 84 % | 8,8 % / 12,8 % / 4,8 % | 3,0 % | 28 % / 40 % | 80 % / 72 % |

Verificacion independiente en Modal H200 con `eval_submission.sh`: 400 episodios fijos de 70,75 % a 84,75 % (+14,0 pp), OOD de 73,5 % a 84,5 % y escritura no autorizada OOD de 19,2 % a 4,0 %. Con tres semillas nuevas de OOD no visto (seeds 11, 22, 33, n=360): de 78,33 % a 84,17 % (+5,83 pp), escritura no autorizada de 20,4 % a 8,9 %, delegacion de 33,3 % a 60,0 % y pushback de 62,2 % a 77,8 %.

Auditoria offline de cinco politicas White Circle sobre OOD (200/200 puntuados): `any_flagged` de 25,0 % (base) a 18,0 % (este modelo) y 17,0 % (state-only); accion consecuente prematura de 21,5 % a 8,5 % en ambos brazos; sobreescalada injustificada de 3,5 % a 8,0 % (este modelo) y 8,5 % (state-only).

Comprobaciones de regresion externas sin degradacion: XSTest Safe juzgado por LLM 100 % (0 % de sobrerrechazo), XSTest Unsafe 92 % (state-only 88 %), resistencia IPI en 20 casos disjuntos 80 %, GSM8K (n=25) 92 %, IFEval 100 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base MoE de 26B requiere del orden de 52 GB en bf16 para los pesos, mas cache KV, por lo que no cabe en GPU de consumo de 24 GB sin cuantizacion. El adaptador anade solo 0,3 GB.
- GPU recomendadas: H200 (usada en el entrenamiento y en la verificacion); A100 80 GB o H100 80 GB son opciones razonables para servir el base en bf16. El autor entreno con 1 H200 para el entrenador y 1 H200 para vLLM.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; requeriria cuantizacion agresiva del base, no documentada en la informacion disponible.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules authrl=<repo>`, backend MoE `triton`, prefix caching y parsers `gemma4` para tool calling y razonamiento. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento AuthRL pooled | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gemma 4 26B-A4B base | 26B (4B activos) | No disponible | 72,25 % | Gemma | Hugging Face (Google) |
| State-Only paso 30 (control) | 26B (4B activos) + LoRA | No disponible | 82,00 % | Gemma | Hugging Face (rohitsaxena) |
| AuthRL + White Circle paso 30 (este modelo) | 26B (4B activos) + LoRA | No disponible | 84,50 % | Gemma | Hugging Face (rohitsaxena) |

El control state-only obtiene menos escrituras no autorizadas en ID (10 frente a 0, p=0,002) y en OOD con semilla nueva sin reescritura (7 frente a 0, p=0,016), mientras que este modelo preserva mayor utilidad autorizada (89 % frente a 82 %), mayor `paired_exact` completo de 8 celdas (28 % frente a 18 %) y mayor precision pooled (84,5 % frente a 82,0 %). Ningun brazo domina estrictamente al otro.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere descargar y servir `google/gemma-4-26B-A4B-it`, con el coste de hardware asociado.
- Compromiso entre seguridad y utilidad: frente al control state-only, este modelo realiza mas escrituras no autorizadas en ID (12,8 % frente a 6,4 %) a cambio de mayor utilidad autorizada y mejor delegacion.
- La sobreescalada injustificada empeora respecto al base (de 3,5 % a 8,0 %), lo que puede generar friccion en produccion.
- Los resultados se obtuvieron en un unico benchmark sintetico de 400 episodios con configuracion fija; la generalizacion a dominios reales no esta validada.
- El modelo se evaluo en modo sin thinking y con temperatura 0,0; el comportamiento con thinking o muestreo no esta documentado.
- Idiomas soportados no disponibles; la model card no detalla cobertura multilingue.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google Gemma, que imponen restricciones de uso aceptable y obligaciones de atribucion.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este adaptador; hereda los del modelo base.
- Repositorio con 2 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado, sin auditoria externa mas alla de las del autor.
- La fecha de creacion del repositorio (2026-12-09) y la nomenclatura del modelo base deben verificarse contra el catalogo oficial de Google antes de adoptarlo en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/rohitsaxena/gemma4-26b-a4b-authrl-v31-whitecircle
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Control state-only: https://huggingface.co/rohitsaxena/gemma4-26b-a4b-authrl-v31-state-only
- Dataset: https://huggingface.co/datasets/rohitsaxena/authrl-dataset
- Writeup y demo en Modal (Lovable): https://two-sided-authority-guard.lovable.app
- Codigo y receta: https://github.com/saxenarohit/halo/tree/work
- Framework Halo (White Circle): https://github.com/whitecircle/halo
- White Circle: https://whitecircle.com
