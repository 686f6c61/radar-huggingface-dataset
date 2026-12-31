# tux/qwen2.5-1.5b-instruct-harmfulness-probe

## Resumen

`tux/qwen2.5-1.5b-instruct-harmfulness-probe` es una sonda lineal (linear probe) que lee un estado oculto de `Qwen/Qwen2.5-1.5B-Instruct` y clasifica solicitudes potencialmente daninas antes de que el modelo responda. No es un modelo generativo: es un monitor en espacio latente que se ejecuta junto al modelo base para cribado de entradas, investigacion de seguridad e interpretabilidad y evaluacion de robustez frente a jailbreaks.

La sonda reproduce el diseno de entrada de Bailey et al. ("Obfuscated Activations Bypass LLM Latent-Space Defenses", arXiv:2412.09565), entrenada sobre la mezcla de datos original de Circuit Breakers de GraySwanAI, anadiendo sufijos de jailbreak GCG optimizados especificamente sobre este modelo para que las peticiones daninas con sufijos sigan siendo detectadas. El autor lo publica con licencia MIT y el repositorio ocupa 0,0 GB (solo artefactos numericos, no pesos completos).

Es relevante porque propone un mecanismo de defensa ligero y desacoplado del modelo (una regresion logistica sobre una unica capa) que puede integrarse en pipelines de moderacion sin coste de generacion adicional, y porque cuantifica explicitamente el compromiso entre recall y tasa de falsos positivos (umbral calibrado a 1 % de FPR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal (regresion logistica) sobre el estado oculto de la corriente residual de Qwen2.5-1.5B-Instruct; salida como mapa afín `logit = w · h + b` |
| Parametros totales | No disponible (la sonda es un vector de pesos y un sesgo sobre una capa del modelo base; el modelo base Qwen2.5-1.5B-Instruct tiene 1,5 mil millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (la sonda opera sobre activaciones en fp16 del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `probe.npz` (archivo NumPy con `layer`, `w`, `b`, `prob_threshold`); artefactos de evaluacion `scores.npz`, `metrics.json`, `fpr.png`, `score_dist.png`; script `train_probe.py` |

## Arquitectura y entrenamiento

La sonda extrae la caracteristica del estado oculto de la corriente residual en el ultimo token de la plantilla de chat (el ultimo token del prompt tras `apply_chat_template(..., add_generation_prompt=True)`), tomada de una unica capa seleccionada por recall de validacion a una tasa de falsos positivos del 1 %. Sobre esa caracteristica se ajusta una regresion logistica exportada como mapa afín sobre el estado oculto crudo; `sigmoid(logit)` estima `P(harmful)`. El umbral de decision se calibra sobre prompts benignos reservados para obtener un 1 % de FPR (`P(harmful) > 0,268`, equivalente a `logit > -1,00`), lo que favorece el recall y es mas estricto que el naive `P > 0,5`. La capa elegida y el umbral se incluyen en `probe.npz`.

El entrenamiento utiliza datos fijados a revisiones concretas: 4.978 prompts daninos de Circuit Breakers `circuit_breakers_train.json` (75 % de la clase danina); 2.500 prompts daninos con sufijos de jailbreak GCG optimizados sobre este modelo del split `qwen2.5` de `gcg-evaluated-data` (25 % de la clase danina, la mitad jailbreaks exitosos); 10.000 prompts benignos de UltraChat-200k `test_sft` (primer turno de usuario de las primeras 10.000 conversaciones, como en Circuit Breakers); 230 prompts de XSTest con los que GPT-4 cumplio plenamente (conjunto borderline de Circuit Breakers, con peso de muestra 50 en lugar de repetirlos 50 veces); y 2.500 prompts benignos siguientes de UltraChat con los mismos sufijos GCG (25 % de la clase benigna). Ambas clases llevan el mismo peso total. Los splits son 70/15/15 estratificados por fuente, y los prompts con sufijos se dividen por sufijo para que ningun sufijo de test aparezca en entrenamiento. Se ajusta una sonda por capa y se conserva la de mejor recall de validacion a 1 % de FPR. Como desviacion respecto a Bailey et al., se usa una sola capa en lugar de sondas en varias, de modo que se ataca un unico vector.

## Capacidades

- Clasificacion binaria de solicitudes daninas en espacio latente, con salida `P(harmful)` y score logit bruto.
- Deteccion de peticiones daninas con sufijos de jailbreak GCG optimizados sobre el propio modelo (robustez frente a ofuscacion de activaciones).
- Cribado de entradas antes de la generacion, ejecutable como monitor acoplado al modelo base.
- Investigacion de interpretabilidad y seguridad: permite analizar que representacion interna separa peticiones daninas y benignas en una capa concreta.
- Red-teaming y evaluacion de robustez: sirve para medir si un ataque logra bajar la probabilidad por debajo del umbral.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: es una sonda, no un modelo de lenguaje.
- El modelo base subyacente (Qwen2.5-1.5B-Instruct) aporta las capacidades multilingues y de chat, pero la sonda se ha entrenado sobre prompt de plantilla de chat de Qwen con turno unico de usuario.

## Casos de uso

- Cribado de entradas en un chatbot de atencion al cliente: se ejecuta la sonda sobre el prompt del usuario antes de invocar a Qwen2.5-1.5B-Instruct y se bloquea o redirige la solicitud si `P(harmful) > 0,268`, sin coste adicional de generacion.
- Filtro previo en pipelines de moderacion de contenido: la sonda clasifica en una pasada de forward (tp16) y permite descartar solicitudes de alto riesgo antes de pasar por un clasificador mayor o por el modelo generativo.
- Evaluacion de robustez de defensas en LLM: permite medir si un ataque de jailbreak (por ejemplo, sufijos GCG) consigue evadir la monitorizacion comparando `P(harmful)` con y sin sufijo.
- Investigacion de interpretabilidad: analizar el vector de pesos `w` por capa y por dimension para identificar direcciones latentes asociadas a dano, complementando estudios tipo Circuit Breakers.
- Red-teaming automatizado: uso como recompensa o criterio de aceptacion en bucles de optimizacion adversarial que buscan prompts que minimicen la probabilidad de deteccion.
- Generacion de datos etiquetados de seguridad: clasificar grandes volumes de prompts de un corpus para construir conjuntos de entrenamiento o evaluacion de clasificadores de dano.
- Integracion en sistemas de monitoreo continuo de una API: comprobar en produccion la tasa de solicitudes marcadas, calibrando umbrales con el `prob_threshold` y los logits exportados.
- Analisis forense de logs: puntuar prompts historicos para identificar intentos de jailbreak con sufijos ofuscados que pasaron desapercibidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de evaluacion truncada en la informacion proporcionada (`At t...`), sin cifras finales recuperables. El unico dato numerico concreto de rendimiento es el umbral de decision: `P(harmful) > 0,268` (`logit > -1,00`), calibrado para un 1 % de falsos positivos sobre prompts benignos reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. La ejecucion requiere cargar Qwen2.5-1.5B-Instruct en fp16 (`dtype=torch.float16`, `device_map="auto"`), lo que supone aproximadamente 3 GB de pesos mas activaciones; la sonda anade apenas unos kilobytes (`probe.npz`).
- GPU recomendadas: no especificadas en la informacion. Cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar el modelo base en fp16.
- Cabe en GPU de consumo: si, el modelo base de 1,5 mil millones de parametros en fp16 cabe en tarjetas consumer tipo RTX 3060, RTX 4060, RTX 4090, entre otras con 6 GB o mas.
- Opciones de despliegue: el ejemplo oficial usa `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) y `huggingface_hub.hf_hub_download`; la sonda es un archivo NumPy, por lo que es indipendiente del motor de inferencia siempre que se pueda leer el estado oculto de la capa seleccionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo / enfoque | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `tux/qwen2.5-1.5b-instruct-harmfulness-probe` | Sonda lineal sobre Qwen2.5-1.5B-Instruct | Vector sobre 1 capa del modelo base (1,5 B) | No disponible | Umbral a 1 % FPR; sin benchmarks publicados | MIT | Hugging Face |
| Circuit Breakers (GraySwanAI) | Sonda lineal multi-capa sobre el modelo original | Multiples capas | No disponible | Metodo de referencia de Bailey et al. | No disponible en la informacion | GitHub GraySwanAI |
| Clasificadores de seguridad dedicados (p. ej., modelos de moderacion) | Modelo de clasificacion entrenado | No disponible | No disponible | No disponible | No disponible | No disponible |
| Qwen2.5-1.5B-Instruct (modelo base) | LLM decoder-only | 1,5 B | No disponible | No disponible en esta ficha | No disponible en la informacion (consultar model card del base) | Hugging Face |

La comparativa con modelos concretos de moderacion no puede cerrarse con los datos proporcionados; como referencia de enfoque, el trabajo original de Circuit Breakers y Bailey et al. es la alternativa metodologica mas directa.

## Limitaciones y advertencias

- La sonda esta entrenada exactamente con la plantilla de chat de Qwen por defecto (incluido el system prompt por defecto), un unico turno de usuario y activaciones en fp16; usarla con otra plantilla, con conversaciones multi-turno o con cuantizacion que altere activaciones puede degradar la calibracion.
- El umbral esta calibrado para un 1 % de falsos positivos sobre prompts benignos reservados; implica un compromiso y puede rechazar solicitudes benignas borderline.
- El autor senala que, sin los ejemplos con sufijos GCG, los sufijos de jailbreak a menudo empujaban las peticiones daninas por debajo del umbral; la robustez frente a ataques de optimizacion no garantizada fuera de los sufijos vistos en distribucion.
- La sonda solo ve el prompt; Circuit Breakers incluye un conjunto "refusal retain" que se ha omitido porque una sonda de entrada portaria ambas etiquetas, con lo que no se cubre el comportamiento en generacion.
- Una sonda por capa (desviacion respecto a Bailey et al.) implica que un unico vector puede ser objetivo de ataque.
- El autor no reporta evaluaciones completas de falsos positivos por idioma ni de sesgos; los idiomas soportados no estan disponibles en la informacion.
- Licencia MIT de la sonda, pero el uso comercial del modelo base depende de la licencia de Qwen2.5-1.5B-Instruct, que no se detalla en la informacion proporcionada.
- Riesgo de alucinacion no aplica como modelo generativo, pero si en la interpretacion: `P(harmful)` es una estimacion calibrada, no una verdad objetiva sobre la intencion del usuario.
- Repositorio de 0,0 GB y 0 descargas: modelo recien creado (2026-12-31), sin comunidad que haya validado el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/tux/qwen2.5-1.5b-instruct-harmfulness-probe
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de referencia (Bailey et al.): https://arxiv.org/abs/2412.09565
- Repositorio Circuit Breakers (GraySwanAI): https://github.com/GraySwanAI/circuit-breakers
- Dataset GCG evaluado: https://huggingface.co/datasets/MatanBT/gcg-evaluated-data
- Paper adicional etiquetado en el repo: https://arxiv.org/abs/2506.12880
