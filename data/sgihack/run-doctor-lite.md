# SGIHACK/run-doctor-lite

## Resumen

Run Doctor Lite es un ajuste fino por LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por SGIHACK (Afif, usuario de Hugging Face Apihpih96) como entrada al Sovereign Intelligence Hackathon 2026. Su proposito es acotado y especializado: recibe un fragmento de log de entrenamiento (extracto de `trainer_state.json`, tabla CSV con `step, loss, eval_loss, grad_norm, learning_rate, tok/s, GPU mem`, o lineas de log de Halo) procedente de una ejecucion de SFT, DPO o GRPO, y devuelve un diagnostico estructurado con veredicto, evidencia numerica citada, correcciones sugeridas y nivel de confianza.

El modelo resuelve un problema concreto de privacidad: los logs de entrenamiento filtran nombres de datasets, modelos internos, presupuestos y a veces muestras de datos privadas, y la practica habitual es pegarlos en un chatbot alojado. Run Doctor Lite esta disenado para ejecutarse en local, ya sea en CPU de portatil o en una pestana de navegador mediante llama.cpp compilado a WebAssembly (wllama), sin que ningun dato salga del dispositivo.

Arquitectura transformer de Qwen2.5 sin modificar, con 494 millones de parametros totales (unos 8,8 millones entrenables en el adaptador LoRA, aproximadamente el 1,8%). El artefacto principal de entrega es una cuantizacion GGUF Q4_K_M de unos 0,4 GB, pensada para caber en un cuaderno, una CLI o una pagina web estatica. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), base sin modificar con adaptador LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ejemplos de entrenamiento limitados a 1.536 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (artefacto principal); checkpoint HF bf16 tras fusion del LoRA; adaptador LoRA en fp32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT y checkpoint fusionado), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

La base es Qwen2.5-0.5B-Instruct con su plantilla de chat original intacta. Sobre ella se aplica un adaptador PEFT LoRA con r=16, alpha=32, dropout 0,05 y modulos objetivo q, k, v, o, gate, up y down, lo que da unos 8,8 millones de parametros entrenables. La perdida se calcula solo sobre los tokens del asistente. Los ejemplos de mas de 1.536 tokens se descartan en lugar de truncarse: de 4.072 filas de entrenamiento se conservaron 3.866.

El conjunto de datos combina 3.000 fragmentos sinteticos de logs de entrenamiento (generados con `gen_data.py`, semilla 1234), 1.000 filas del subconjunto de databricks/databricks-dolly-15k para preservar capacidad conversacional general, y 72 prompts del conjunto local-ai-eval. Las etiquetas de los fragmentos sinteticos no se asignan a mano: se calculan mediante reglas deterministas a partir de los numeros del propio fragmento, adaptadas del panel Run Doctor de Halo. Aproximadamente el 10% de los fragmentos usan formatos sucios (lineas de diccionario, lineas de tqdm, claves renombradas, cabecera ausente, truncamiento). Los conjuntos de test estan deduplicados por hash y no se entrenaron.

El entrenamiento uso AdamW con lr 2e-4, scheduler coseno, warmup del 5%, max_grad_norm 1.0, batch efectivo de 16 (2 x 8 con gradient checkpointing) y una sola epoca: 242 pasos y 2,97 millones de tokens. Se evaluo cada 50 pasos sobre 97 filas de validacion y se conservo el mejor checkpoint por eval_loss. Se ejecuto en una Colab T4 gratuita con autocast fp16, base congelada en fp16 y pesos LoRA en fp32. La exportacion fusiona el LoRA (W + alpha/r · B·A) a un checkpoint bf16, lo convierte a GGUF F16 con `convert_hf_to_gguf.py` y lo cuantiza a Q4_K_M con `llama-quantize` (commit 8c9895f de llama.cpp).

## Capacidades

- Diagnostico de ejecuciones de entrenamiento con 11 veredictos posibles: healthy, loss spike, divergence / NaN, overfitting, underfitting / plateau, LR too high, LR too low, OOM risk, dataloader bottleneck, reward hacking (GRPO) y DPO collapse.
- Salida en formato fijo y estricto: linea `Verdict:`, bloque `Evidence:` con numeros citados del log, bloque `Fix:` con correcciones accionables y linea `Confidence:`.
- Extraccion de evidencia numerica: cita valores concretos del fragmento (eval_loss, pasos, porcentajes de subida, caida de train loss) y se evalua que esos numeros aparezcan realmente en el prompt para detectar invenciones.
- Robustez ante formatos de log sucios: lineas de diccionario, lineas de tqdm, claves renombradas, cabeceras ausentes y truncamientos.
- Capacidad conversacional general preservada mediante el subconjunto de Dolly-15k.
- Ejecucion totalmente offline: CPU con llama.cpp, o navegador con wllama (WebAssembly).
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio segun la informacion disponible.

## Casos de uso

- Diagnostico local de ejecuciones de SFT: el usuario pega el extracto de `trainer_state.json` de su entrenamiento y el modelo devuelve un veredicto sobre si hay sobreajuste, divergencia o un learning rate mal ajustado, con los numeros concretos que lo justifican. Adecuado porque el modelo fue entrenado exactamente sobre ese formato y produce salida estructurada con temperatura 0.
- Revision de runs de DPO: ante una caida de calidad tras el ajuste por preferencias, el modelo puede clasificar el caso como DPO collapse y proponer correcciones sobre el checkpoint o el learning rate, citando la evolucion de las metricas del log.
- Deteccion de reward hacking en GRPO: al analizar curvas donde la recompensa sube mientras la calidad cae, el modelo identifica el patron y sugiere revisar la funcion de recompensa, apoyandose en la evidencia numerica del fragmento.
- Diagnostico en entornos con datos sensibles: equipos que entrenan con datasets internos o bajo acuerdos de confidencialidad pueden usar el modelo en local sin enviar logs a servicios alojados, ya que el GGUF de 0,4 GB se ejecuta en CPU.
- Integracion en notebooks y CLIs: el tamano reducido permite empaquetar el modelo dentro de un cuaderno de Colab o una herramienta de linea de comandos que, al terminar un entrenamiento, genere automaticamente una segunda opinion estructurada sobre el run.
- Demo web estatica sin backend: la version wllama permite cargar el GGUF directamente en una pestana del navegador y analizar logs sin instalar nada ni enviar datos a un servidor, util para talleres y formacion.
- Primera pasada en pipelines de CI de entrenamiento: como paso previo a la revision humana, el modelo puede marcar runs con senales de OOM risk o dataloader bottleneck a partir de las metricas de memoria y tok/s registradas.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy, maximo 256 tokens nuevos y prompts identicos para las tres variantes. El conjunto de test "doctor" es un subconjunto estratificado de 60 filas de las 150, con reparto uniforme entre las 11 etiquetas. Base y ajustado corren en HF fp16 sobre T4; Q4_K_M corre en llama.cpp sobre CPU.

| Metrica | Base Qwen2.5-0.5B-Instruct | + LoRA (HF) | + LoRA, GGUF Q4_K_M |
|---|---|---|---|
| Doctor: verdict accuracy (60) | 6,7% | 56,7% | 50,0% |
| Doctor: format compliance | 0,188 | 1,000 | 1,000 |
| Doctor: evidence recall | 0,040 | 0,517 | 0,454 |
| Doctor: evidence grounded | 0,441 | 0,806 | 0,774 |
| Doctor: fix score | 0,236 | 0,647 | 0,578 |
| Doctor: composite | 0,145 | 0,632 | 0,572 |
| local-ai-eval test: composite (30) | 0,379 | 0,435 | 0,477 |
| local-ai-eval test: ROUGE-L / strict | 0,270 / 0,500 | 0,505 / 1,000 | 0,457 / 1,000 |
| SGIHACK val: ROUGE-L (30) | 0,371 | 0,52 | no disponible |

El compuesto se calcula como 0,5 x veredicto + 0,2 x recall de evidencia + 0,2 x fix + 0,1 x formato. La cuantizacion Q4_K_M pierde unos 6,7 puntos de precision de veredicto y 0,06 de compuesto respecto al checkpoint HF, pero mantiene el cumplimiento de formato en 1,000. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto Q4_K_M ocupa aproximadamente 0,4 GB y esta pensado para ejecucion en CPU, sin GPU.
- GPU recomendadas: no se requiere GPU para el GGUF. El entrenamiento se realizo en una Colab T4 gratuita. El checkpoint HF fusionado en bf16 puede ejecutarse en GPU consumer con memoria suficiente para un modelo de 0,5B.
- Cabe en cualquier GPU consumer, e incluso en CPU de portatil y en el navegador mediante WebAssembly.
- Opciones de despliegue: llama.cpp (`llama-cli` con `-m`, `-sys`, `-f`, `-n 256`, `--temp 0`, `-st`), wllama para navegador con `serve.py` configurando COOP/COEP para multihilo, y carga directa del GGUF desde cualquier host estatico. El adaptador PEFT se puede cargar con la libreria `peft` sobre la base Qwen2.5-0.5B-Instruct.
- Latencia y throughput: no disponible en la informacion proporcionada. El repositorio incluye un archivo `llama-bench.txt` con mediciones, pero sus valores no se detallan en la model card.

## Comparativa con modelos similares

No se dispone de comparativas directas con otros modelos especializados en diagnostico de entrenamiento en la informacion proporcionada. La comparacion mas relevante es contra su propio modelo base:

| Modelo | Parametros | Contexto | Doctor composite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Run Doctor Lite (LoRA + GGUF Q4_K_M) | 494 M (8,8 M entrenables) | no disponible | 0,572 | Apache-2.0 | Hugging Face, GGUF local |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible | 0,145 | Apache-2.0 | Hugging Face |
| Modelos generalistas alojados (p. ej. chatbots de API) | no disponible | no disponible | no evaluado | propietaria | API, requiere enviar logs |

La ventaja diferencial frente a un chatbot alojado no es la precision bruta, sino la ejecucion offline con cero filtracion de datos y el formato de salida estricto. No se conocen alternativas open source equivalentes en la informacion disponible.

## Limitaciones y advertencias

- Ambito muy restringido: solo responde bien a diagnosticos de logs de entrenamiento en el formato entrenado; no es un asistente general ni un modelo de codigo.
- Precision limitada: 56,7% de acierto de veredicto en el checkpoint HF y 50,0% en Q4_K_M sobre el test de 60 filas; es una primera opinion, no un diagnostico definitivo.
- Solo ingles: la model card declara unicamente el idioma `en`; no hay soporte verificado de castellano.
- Riesgo de alucinacion numerica: aunque la metrica evidence grounded alcanza 0,806 en HF, un 19,4% de los numeros citados no aparecen en el prompt; conviene verificar la evidencia contra el log original.
- La cuantizacion Q4_K_M degrada el rendimiento respecto al checkpoint HF (compuesto 0,572 frente a 0,632).
- Datos de entrenamiento con licencias mixtas: el subconjunto de Dolly-15k es CC BY-SA 3.0, lo que puede imponer obligaciones de atribucion y compartir-igual si se redistribuyen derivados; el modelo se declara Apache-2.0, pero la procedencia de los datos merece revision legal antes de uso comercial.
- Longitud de contexto efectiva no documentada; los ejemplos de entrenamiento se limitaron a 1.536 tokens, por lo que logs mas largos pueden degradar la calidad.
- Modelo con cero descargas y cero likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.
- Fecha de creacion registrada como 2026-12-07, coherente con el hackathon, pero sin historial de mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SGIHACK/run-doctor-lite
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset de evaluacion: https://huggingface.co/datasets/SGIHACK/sgihack-local-ai-eval
- llama.cpp: https://github.com/ggml-org/llama.cpp
- wllama (llama.cpp en WebAssembly): https://github.com/ngxson/wllama
- PEFT: https://github.com/huggingface/peft

No se han encontrado en la informacion proporcionada enlaces a papers, blogs o demos adicionales fuera de los archivos incluidos en el repositorio (`train_colab.ipynb`, `demo/demo.html`, `prompts/system.txt`, `DATA_CARD.md`, `llama-bench.txt`).
