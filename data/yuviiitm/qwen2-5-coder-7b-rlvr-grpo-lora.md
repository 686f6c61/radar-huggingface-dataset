# yuviiitm/qwen2.5-coder-7b-rlvr-grpo-lora

## Resumen
`yuviiitm/qwen2.5-coder-7b-rlvr-grpo-lora` es un conjunto de adaptadores LoRA publicados por el usuario yuviiitm sobre el modelo base `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit`, una version cuantizada en 4 bits del Qwen2.5-Coder-7B-Instruct de Alibaba. El adaptador se ha entrenado con un pipeline propio de RLVR (reinforcement learning con recompensas verificables) mediante GRPO multi-turno sobre el dataset MBPP sanitizado, usando la ejecucion de codigo en un sandbox como unica senal de recompensa.

El modelo busca mejorar la auto-correccion y el cumplimiento de formato en generacion de codigo Python sin depender de etiquetas humanas ni de un modelo de recompensa aprendido. Su relevancia es mas experimental que productiva: el repositorio apenas ocupa 0,2 GB (solo los adaptadores), tiene cero descargas y los resultados publicados muestran que la mejora respecto al modelo base es marginal, con un ligero retroceso en Pass@1 y una ganancia en la tasa de auto-correccion en el segundo intento.

Se trata, por tanto, de un artefacto de investigacion orientado a reproducir experimentos de RLVR/GRPO con verificacion por ejecucion, mas que de un modelo listo para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptadores LoRA (`r=16`, `lora_alpha=16`, BF16) |
| Parametros totales | Aproximadamente 7 mil millones en el modelo base; los adaptadores LoRA no especifican su numero de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de uso proporcionado; el modelo base Qwen2.5-Coder-7B soporta hasta 128K, pero no se confirma que el adaptador haya sido entrenado con esa ventana |
| Tipos de cuantizacion | El adaptador se carga sobre el modelo base cuantizado en 4 bits (bnb-4bit); el propio adaptador esta en BF16. No se indican otras cuantizaciones oficiales |
| Idiomas soportados | no disponible (los tags no especifican idiomas; el modelo base Qwen2.5-Coder esta orientado principalmente a ingles y a lenguajes de programacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento
El modelo reutiliza la arquitectura del Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atencion causal y RoPE, sobre el que se ha aplicado un ajuste fino con LoRA. El adaptador se ha entrenado sobre la variante cuantizada en 4 bits de Unsloth, lo que permite cargarlo con `FastLanguageModel` y `load_in_4bit=True` incluso en una unica GPU NVIDIA L4 de 22 GB de VRAM.

El entrenamiento sigue un esquema de RLVR con GRPO multi-turno: 200 pasos de curriculum que equivalen a 45 actualizaciones del optimizador, con `group_size=4`, `grad_accum_steps=4`, tasa de aprendizaje `lr=2e-5` con warmup y decaimiento coseno, y una penalizacion KL de Schulman k3 con `beta=0.04`. La recompensa es una puntuacion determinista de 8 niveles que combina cumplimiento de formato, correccion sintactica, tasa de exito en tests escalada por cobertura medida con `sys.settrace`, velocidad de ejecucion, regularizacion de longitud, un `HeuristicPRM`, aserciones de auto-verificacion y complejidad ciclomatica AST. No se ha usado ningun modelo de recompensa aprendido ni etiquetado humano.

## Capacidades
- Generacion de codigo Python, con enfasis en resolucion de problemas de tipo MBPP.
- Razonamiento multi-turno y auto-correccion: el modelo puede emitir un intento, reflexionar sobre errores y corregir en intentos posteriores.
- Cumplimiento de formato estricto: 100% de cumplimiento de formato en el turno 1 en los experimentos publicados.
- Capacidad de auto-verificacion mediante aserciones generadas por el propio modelo, incentivada durante el entrenamiento.
- No se ha documentado soporte explicito de tool calling, function calling ni uso como agente.
- No se ha documentado capacidad de vision, audio ni razonamiento multimodal.
- El multilingue natural no esta documentado; el modelo base maneja ingles y codigo principalmente.

## Casos de uso
- **Generacion asistida de codigo Python en entornos de desarrollo**: el modelo puede generar funciones a partir de una descripcion en lenguaje natural, con un cumplimiento de formato muy alto en el primer intento, lo que facilita su integracion en asistentes de editor.
- **Auto-correccion de codigo en pipelines de revision**: la ganancia documentada de auto-correccion (+10,9 puntos frente a +8,7 del modelo base) permite usar el adaptador en un bucle de dos o tres intentos donde el resultado se ejecuta y se realimenta al modelo para corregir errores.
- **Investigacion en RLVR y GRPO**: el repositorio de codigo asociado permite reproducir el pipeline de entrenamiento con recompensas verificables por ejecucion, util para estudiar como influyen las funciones de recompensa en el comportamiento del modelo.
- **Evaluacion de tecnicas de curriculum multi-turno**: el esquema de 200 pasos con recompensas escalonadas puede servir como referencia metodologica en experimentos academicos de ajuste fino con refuerzo.
- **Generacion de ejercicios y soluciones de programacion**: el enfasis en MBPP y en Python lo hace util para prototipar generadores de problemas y soluciones en entornos educativos o de evaluacion.
- **Pruebas de hipotesis sobre cuantizacion y LoRA en GPU consumer**: al cargarse sobre una base cuantizada en 4 bits, permite experimentar con LoRA y GRPO en una GPU L4 o similar, sin necesidad de hardware de gran escala.

## Benchmarks y rendimiento

Evaluacion sobre 46 problemas de MBPP sanitizados en modo greedy con 3 turnos:

| Metrica | Modelo base | RLVR fine-tuned |
|---|---|---|
| Pass@1 (primer intento) | 71,7% (33/46) | 69,6% (32/46) |
| Pass@3 (multi-turno) | 80,4% (37/46) | 80,4% (37/46) |
| Lift de auto-correccion | +8,7 puntos | +10,9 puntos |
| Cumplimiento de formato turno 1 | 100,0% | 100,0% |
| Recompensa final media | 1,796 | 1,734 |

No se han publicado resultados adicionales en la informacion disponible (no hay datos de HumanEval, GSM8K ni otros benchmarks). Los datos muestran una mejora en la tasa de auto-correccion a costa de un ligero descenso en Pass@1 y en la recompensa media.

## Requisitos de hardware
- VRAM estimada: con la base en 4 bits (unos 4-5 GB de pesos) mas los adaptadores LoRA en BF16 y el contexto de 4096 tokens, el modelo cabe en aproximadamente 8-10 GB de VRAM.
- GPU recomendadas: NVIDIA L4 (22 GB, la usada por el autor), A10G, RTX 4090, RTX 3090, A6000 y A100/H100 si se quiere mas margen.
- Cabe en GPU consumer: si, en RTX 4090, 3090 o tarjetas con al menos 8 GB de VRAM usando la cuantizacion 4 bits de Unsloth.
- Opciones de despliegue: el adaptador esta disenado para cargarse con `unsloth.FastLanguageModel` y `load_in_4bit=True`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque podria exportarse a GGUF si se fusiona con la base y se convierte.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yuviiitm/qwen2.5-coder-7b-rlvr-grpo-lora` | ~7B + LoRA | 4096 (configurado) | 69,6% | Apache 2.0 | Hugging Face |
| `Qwen2.5-Coder-7B-Instruct` (base) | 7B | 128K | 71,7% | Apache 2.0 | Hugging Face |
| `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit` | 7B (4 bits) | 128K | no disponible | Apache 2.0 | Hugging Face |

El adaptador no supera al base en Pass@1 ni en Pass@3, y solo mejora la auto-correccion. Para tareas de codigo general, el modelo base Qwen2.5-Coder-7B-Instruct sigue siendo una opcion mas solida y madura.

## Limitaciones y advertencias
- Sesgos: los adaptadores heredan los sesgos del modelo base Qwen2.5-Coder-7B-Instruct, no evaluados en la informacion disponible.
- Riesgo de alucinacion: presente como en cualquier modelo de codigo; el entrenamiento con recompensas por ejecucion reduce el riesgo de codigo sintacticamente incorrecto, pero no garantiza correccion semantica.
- Contexto: aunque el modelo base soporta hasta 128K tokens, la configuracion recomendada en el ejemplo es de 4096; no hay garantia de que el adaptador funcione bien con contextos mas largos.
- Licencia: Apache 2.0 permitiria uso comercial, pero los adaptadores se han entrenado sobre una base cuantizada con Unsloth, cuyas condiciones deben revisarse.
- Experimento poco validado: el repositorio tiene 0 descargas y 0 likes, y el autor reconoce que el fine-tuning ligero obtiene resultados marginales, por lo que no se recomienda su uso directo en produccion sin validacion.
- Requiere cargar el modelo base cuantizado y los adaptadores conjuntamente; no es un modelo autonomo y depende de Unsloth/PEFT.
- No se ha documentado el comportamiento con lenguajes distintos de Python ni con tareas fuera de generacion de codigo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yuviiitm/qwen2.5-coder-7b-rlvr-grpo-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Repositorio de codigo del autor: https://github.com/yuviiitm26/rlvr-project/tree/iterations
- Dataset MBPP (sanitized): https://huggingface.co/datasets/google-research-datasets/mbpp
