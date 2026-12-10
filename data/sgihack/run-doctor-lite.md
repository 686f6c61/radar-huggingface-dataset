# SGIHACK/run-doctor-lite

## Resumen

Run Doctor Lite es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por SGIHACK (Afif, usuario de Hugging Face Apihpih96) como entrada para la Sovereign Intelligence Hackathon 2026. Su proposito es diagnosticar ejecuciones de entrenamiento de modelos de lenguaje a partir de fragmentos de logs: el usuario pega un extracto de `trainer_state.json`, una tabla CSV de metricas (step, loss, eval_loss, grad_norm, learning_rate, tok/s, memoria de GPU) o lineas de log de SFT, DPO o GRPO, y el modelo devuelve un veredicto estructurado con evidencia, propuesta de solucion y nivel de confianza.

El modelo resuelve un problema concreto de privacidad: los logs de entrenamiento contienen nombres de datasets, modelos internos, presupuestos y a veces fragmentos de datos privados en las muestras de evaluacion, por lo que pegarlos en un chatbot alojado supone una fuga de informacion. Run Doctor Lite se ejecuta en local (CPU de portatil o una pestana de navegador) con un peso de aproximadamente 0,4 GB en cuantizacion Q4_K_M, sin que ningun dato salga del dispositivo.

Tecnicamente es un adaptador LoRA (r=16, alpha=32) sobre la arquitectura transformer de Qwen2.5-0.5B, con 494.032.768 parametros totales y unos 8,8 millones entrenables (1,8%). Se distribuye tanto el adaptador PEFT en safetensors como un GGUF Q4_K_M listo para llama.cpp. La relevancia actual reside en su enfoque de diagnostico offline y determinista para flujos de fine-tuning accesibles (Colab gratuito, GPUs de consumo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA; sin cambios en la arquitectura base |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de entrenamiento se limitan a 1.536 tokens; se descartan los mas largos) |
| Tipos de cuantizacion | Q4_K_M (GGUF); checkpoint HF fusionado en bf16 y F16 intermedio |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct (Apache-2.0) sin modificar su arquitectura ni su plantilla de chat. Sobre esa base se aplica un adaptador PEFT LoRA con r=16, alpha=32, dropout 0,05 y modulos objetivo q, k, v, o, gate, up y down, lo que resulta en aproximadamente 8,8 millones de parametros entrenables (1,8% del total). La perdida se calcula unicamente sobre los tokens del asistente. Los ejemplos de mas de 1.536 tokens se descartan en lugar de truncarse, conservando 3.866 de las 4.072 filas de entrenamiento.

Los datos combinan tres fuentes: 3.000 fragmentos sinteticos de logs de entrenamiento (mas 300 de validacion y 150 de test, generados con `gen_data.py` y semilla 1234), un subconjunto de 1.000 filas de databricks/databricks-dolly-15k (CC BY-SA 3.0) para preservar la capacidad de chat general, y 72 prompts de un conjunto local-ai-eval propio (mas 18 de validacion y 30 de test). Las etiquetas de los fragmentos sinteticos se calculan mediante reglas deterministas a partir de los numeros del propio fragmento, adaptadas del panel Run Doctor de Halo, no asignadas manualmente. Aproximadamente el 10% de los fragmentos usan formatos sucios (lineas de diccionario, lineas de tqdm, claves renombradas, cabeceras ausentes, truncamiento). Los conjuntos de test se deduplicaron por hash y no se entrenaron en ningun momento.

El entrenamiento uso AdamW con lr 2e-4, scheduler coseno, warmup del 5%, max_grad_norm 1.0, batch efectivo de 16 (2 x 8 con checkpointing de gradientes), una epoca (242 pasos, 2,97 millones de tokens) y evaluacion cada 50 pasos sobre 97 filas de validacion, conservando el mejor checkpoint por eval_loss. Se ejecuto en una Colab T4 gratuita con autocast fp16, base congelada en fp16 y pesos LoRA en fp32. La exportacion fusiona el LoRA (W + alpha/r · B·A), genera un checkpoint bf16, lo convierte a GGUF F16 con `convert_hf_to_gguf.py` y lo cuantiza a Q4_K_M con `llama-quantize`.

## Capacidades

- Diagnostico de ejecuciones de entrenamiento: clasifica el estado de un run en uno de 11 veredictos (healthy, loss spike, divergence / NaN, overfitting, underfitting / plateau, LR too high, LR too low, OOM risk, dataloader bottleneck, reward hacking en GRPO, DPO collapse).
- Salida en formato fijo y estructurado: lineas Verdict, Evidence, Fix y Confidence, con cumplimiento de formato del 100% en el conjunto de test.
- Extraccion de evidencia numerica: cita los numeros clave del fragmento (pasos, valores de loss, porcentajes de cambio) y mantiene una tasa de evidencia fundamentada del 80,6% en el adaptador HF (77,4% en Q4_K_M).
- Propuesta de soluciones: genera recomendaciones especificas por etiqueta (early stopping, ajuste de learning rate, lora_dropout, weight_decay, etc.).
- Robustez ante formatos sucios: maneja lineas de diccionario, salidas de tqdm, claves renombradas, cabeceras ausentes y truncamientos.
- Conversacion general: conserva cierta capacidad de chat heredada del modelo base gracias al subconjunto de dolly-15k, aunque no es su funcion principal.
- Ejecucion offline: funciona con llama.cpp en CPU o como servidor local compatible con la API de OpenAI en 127.0.0.1.
- Sin soporte documentado de tool calling, agentes multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Diagnostico de runs de fine-tuning en local: un desarrollador pega el `trainer_state.json` de un SFT en curso y obtiene un veredicto con evidencia y correcciones sin enviar datos a ningun servicio externo, gracias a que el modelo corre en CPU con unos 0,4 GB de pesos.
- Deteccion temprana de sobreajuste en Colab gratuito: con la salida estructurada (eval_loss que sube mientras train loss baja, con porcentajes concretos) el usuario puede decidir si activar early stopping antes de gastar horas de GPU.
- Diagnostico de colapso en DPO o reward hacking en GRPO: el modelo reconoce patrones especificos de estos metodos (divergencia de la recompensa, colapso de la politica) y sugiere ajustes concretos de hiperparametros.
- Integracion en pipelines de CI/CD de entrenamiento: al exponerse como servidor compatible con OpenAI en 127.0.0.1, un script puede enviar automaticamente el log al finalizar cada job y registrar el veredicto en el sistema de trazabilidad.
- Asistencia a equipos con requisitos de confidencialidad: en entornos donde los logs contienen nombres de datasets internos o fragmentos de datos privados, el modelo ofrece una segunda opinion estructurada sin fuga de informacion, a diferencia de un chatbot alojado.
- Analisis de logs con formato irregular: cuando las herramientas de monitorizacion generan lineas de tqdm, diccionarios o tablas sin cabecera, el modelo sigue produciendo un veredicto util, ya que se entreno con un 10% de ejemplos sucios.
- Formacion y prototipado: sirve como ejemplo reproducible de pipeline completo (generacion de datos sinteticos con reglas deterministas, LoRA, evaluacion con metricas compuestas y exportacion a GGUF) para quien quiera construir diagnosticos locales similares.

## Benchmarks y rendimiento

Resultados de la model card (decodificacion greedy, maximo 256 tokens nuevos, mismos prompts para las tres variantes; base y ajustado en HF fp16 sobre T4, Q4_K_M en llama.cpp sobre CPU):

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
| SGIHACK val: ROUGE-L (30) | 0,371 | 0,524 | 0,481 |
| SGIHACK val: strict format | 0,333 | 0,667 | 0,833 |

La cuantizacion Q4_K_M pierde 6,7 puntos de verdict accuracy y 0,060 de composite respecto al adaptador HF, pero mantiene el cumplimiento de formato en el 100%. La model card menciona ademas un archivo `llama-bench.txt` con mediciones de rendimiento de llama.cpp, aunque no se incluyen sus cifras en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB con el GGUF Q4_K_M; el checkpoint HF fusionado en bf16 ocupa alrededor de 1 GB.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en una T4 gratuita de Colab. Para inferencia basta CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en portatiles sin GPU dedicada; tambien se plantea su ejecucion en una pestana de navegador.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server` con API compatible con OpenAI en 127.0.0.1), y el adaptador PEFT via transformers en HF. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card referencia `llama-bench.txt` pero no incluye sus resultados.
- Configuracion recomendada: decodificacion greedy (temperature 0) y el system prompt de `prompts/system.txt`, el mismo usado en entrenamiento.

## Comparativa con modelos similares

No se dispone de comparaciones con otros modelos de diagnostico de entrenamiento en la informacion proporcionada. La referencia natural es el modelo base sin ajustar, cuyos resultados aparecen en la tabla de benchmarks:

| Modelo | Parametros | Contexto | Verdict accuracy (doctor) | Composite (doctor) | Licencia |
|---|---|---|---|---|---|
| Run Doctor Lite (LoRA HF) | 494 M (8,8 M entrenables) | no disponible | 56,7% | 0,632 | Apache-2.0 |
| Run Doctor Lite (GGUF Q4_K_M) | 494 M | no disponible | 50,0% | 0,572 | Apache-2.0 |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible | 6,7% | 0,145 | Apache-2.0 |

No se conocen alternativas publicas especializadas en la misma tarea con las que comparar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Es un modelo de 0,5B parametros: su capacidad de razonamiento general es limitada y su utilidad esta acotada a la tarea de diagnostico para la que fue ajustado.
- Riesgo de alucinacion de numeros: aunque la tasa de evidencia fundamentada es alta (80,6% en HF, 77,4% en Q4_K_M), entre el 19% y el 23% de las cifras citadas no aparecen en el prompt. No debe usarse como unica fuente de decision en produccion.
- La precision del veredicto es del 56,7% en HF y del 50,0% en Q4_K_M sobre el conjunto de test de 60 filas; es un diagnostico de primera pasada, no un oraculo.
- Los ejemplos de mas de 1.536 tokens se descartaron durante el entrenamiento, por lo que la fiabilidad con logs muy largos no esta validada.
- El conjunto de datos sinteticos procede de reglas deterministas adaptadas del panel Run Doctor de Halo; la cobertura de patrones queda limitada a esas reglas y a los 11 veredictos definidos.
- La licencia Apache-2.0 permite uso comercial, pero debe considerarse que el subconjunto de dolly-15k usado en el entrenamiento es CC BY-SA 3.0, con posibles obligaciones de atribucion derivadas.
- Requiere decodificacion greedy y el system prompt de entrenamiento para un funcionamiento correcto; otros ajustes de muestreo pueden degradar el formato de salida.
- El modelo se creo en el contexto de un hackathon (diciembre de 2026) y no se documenta un proceso de mantenimiento o versionado posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SGIHACK/run-doctor-lite
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset de evaluacion: https://huggingface.co/datasets/SGIHACK/sgihack-local-ai-eval
- llama.cpp: https://github.com/ggml-org/llama.cpp
