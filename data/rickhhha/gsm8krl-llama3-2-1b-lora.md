# Rickhhha/gsm8krl-llama3.2-1B-lora

## Resumen

`Rickhhha/gsm8krl-llama3.2-1B-lora` es un adaptador LoRA de aprendizaje por refuerzo (RL) construido sobre Llama 3.2 1B, desarrollado por Zihang Li (zl3810) en el contexto del curso COMS W4705 (Assignment 4) de la Universidad de Columbia. No es un modelo completo, sino un adaptador PEFT que debe montarse sobre una version ya entrenada por SFT del mismo modelo base, no sobre Llama 3.2 1B original.

El objetivo del adaptador es mejorar el razonamiento aritmetico de un modelo pequeno de 1B parametros en el conjunto GSM8K (problemas matematicos de primaria en ingles). El autor reporta una exactitud codiciosa (greedy exact-match) sobre las primeras 200 preguntas del test de GSM8K de 35/200 con RL, frente a 36/200 del modelo SFT y 0/200 del modelo base sin ajustar.

Su relevancia es fundamentalmente academica y experimental: demuestra el flujo completo SFT + RL sobre un modelo de 1B parametros entrenado en una unica GPU consumer (Tesla T4 en Colab), pero no constituye un artefacto listo para produccion. Tiene 8 descargas y 0 likes en el momento de la consulta, y el repositorio pesa 0.0 GB (solo pesos del adaptador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA no declara su numero de parametros entrenables; el modelo base Llama 3.2 1B tiene 1.24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 1B soporta 128K tokens, pero el adaptador no lo especifica) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el autor entreno en float16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.2 1B, un transformer decoder-only con atencion por causalidad estandar. El entrenamiento se realizo en dos fases secuenciales: primero un SFT de 2 epocas (936 pasos) que produce el adaptador `Rickhhha/gsm8ksft-llama3.2-1B-lora`, y despues un ajuste por RL de 0.1 epocas (12 pasos) sobre el modelo SFT ya fusionado. Todo el entrenamiento se ejecuto en una Tesla T4 de Google Colab en float16 con semilla 4705.

La dependencia entre adaptadores es critica: la configuracion del adaptador RL registra la ruta original de Colab `./gsm8k_1b_lora_merged`, por lo que no debe montarse directamente sobre Llama 3.2 1B sin ajustar. El flujo correcto es cargar el modelo base, fusionar el adaptador SFT con `merge_and_unload()` y despues aplicar el adaptador RL. El autor no detalla el algoritmo de RL empleado (PPO, DPO u otro), la funcion de recompensa ni la composicion exacta del dataset de entrenamiento mas alla de GSM8K.

## Capacidades

- Generacion de texto en ingles y resolucion de problemas matematicos de primaria (GSM8K).
- Razonamiento aritmetico de varios pasos con cadenas de razonamiento (el autor limita la generacion a 300 tokens nuevos).
- No soporta tool calling ni function calling de forma nativa en este adaptador.
- No soporta agentes ni razonamiento multi-paso orquestado.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.
- El adaptador no incorpora capacidades adicionales mas alla del ajuste en GSM8K; hereda las del modelo base Llama 3.2 1B.

## Casos de uso

- Evaluacion academica de pipelines SFT + RL: el adaptador sirve como referencia reproducible para comparar exactitud antes y despues del ajuste por refuerzo en GSM8K, con metricas ya reportadas por el autor (0/200 base, 36/200 SFT, 35/200 RL).
- Investigacion sobre el efecto del RL en modelos pequenos: permite estudiar por que el RL no mejora al SFT en este caso (35 frente a 36 aciertos) y analizar la varianza con solo 12 pasos de entrenamiento.
- Docencia de PEFT y LoRA: el repositorio ilustra el encadenamiento de adaptadores y la necesidad de fusionar el SFT antes de aplicar el RL, un error comun en flujos con `PeftModel`.
- Reproduccion de experimentos en hardware modesto: al entrenarse en una Tesla T4, sirve para validar recetas de ajuste en GPUs consumer sin infraestructura dedicada.
- Base para experimentos de destilacion o currículum en aritmetica: el adaptador SFT subyacente puede reutilizarse como punto de partida para tecnicas de RL mas estables (mas pasos, mejor recompensa).
- Prototipado de tutoria matematica en ingles a muy baja escala: con 1B parametros y contexto corto, puede desplegarse en entornos de demostracion, siempre asumiendo una exactitud del 17.5 % en GSM8K.

## Benchmarks y rendimiento

| Metrica | Base | SFT | RL |
|---|---|---|---|
| Exact-match greedy en las primeras 200 preguntas de GSM8K test (max. 300 tokens nuevos) | 0/200 (0 %) | 36/200 (18.0 %) | 35/200 (17.5 %) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador RL requiere cargar Llama 3.2 1B (aproximadamente 2.5 GB en float16) mas el adaptador SFT fusionado y el adaptador RL; en la practica se necesitan al menos 4-6 GB de VRAM en float16.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090, A100, H100). El entrenamiento original se realizo en una Tesla T4 de 16 GB.
- Cabe en GPU consumer: si, en RTX 3060/4060/4090 y equivalentes con al menos 8 GB.
- Opciones de despliegue: `transformers` + `peft` (flujo obligatorio por la dependencia entre adaptadores); no se distribuye en GGUF, por lo que llama.cpp u Ollama requeririan una conversion manual previa fusion de adaptadores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rickhhha/gsm8krl-llama3.2-1B-lora | Adaptador LoRA sobre 1.24B | No disponible | 17.5 % (200 preguntas) | Llama 3.2 | Hugging Face, 8 descargas |
| Rickhhha/gsm8ksft-llama3.2-1B-lora | Adaptador LoRA sobre 1.24B | No disponible | 18.0 % (200 preguntas) | Llama 3.2 | Hugging Face (referenciado por el autor) |
| Llama 3.2 1B Instruct (Meta) | 1.24B | 128K | No disponible en esta ficha | Llama 3.2 | Hugging Face, ampliamente distribuido |

No se dispone de datos de benchmarks comparables de otros adaptadores GSM8K de 1B en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador RL no mejora al SFT en la metrica reportada (35 frente a 36 aciertos sobre 200 preguntas), diferencia dentro del ruido estadistico; no debe presentarse como una mejora.
- Dependencia critica: montar el adaptador RL directamente sobre Llama 3.2 1B sin fusionar antes el SFT produce resultados incorrectos.
- Solo soporta ingles; no se ha evaluado en otros idiomas.
- Riesgo elevado de alucinacion y errores aritmeticos: 82.5 % de fallo en GSM8K test.
- Entrenado con solo 12 pasos de RL y 936 pasos de SFT, lo que limita la generalizacion.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y requiere aceptar los terminos de Meta; el adaptador hereda esas condiciones.
- No apto para produccion: es un artefacto academico con 8 descargas, 0 likes y sin validacion externa.
- No se especifican sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Rickhhha/gsm8krl-llama3.2-1B-lora
- Modelo base: https://huggingface.co/coms4705-hewitt/Llama-3.2-1B
- Adaptador SFT requerido: https://huggingface.co/Rickhhha/gsm8ksft-llama3.2-1B-lora
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
