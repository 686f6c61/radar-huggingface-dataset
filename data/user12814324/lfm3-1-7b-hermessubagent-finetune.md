# user12814324/LFM3-1.7B-Hermessubagent-Finetune

## Resumen

LFM3-1.7B-Hermessubagent-Finetune es un fine-tuning experimental del modelo LFM3-1.7B de Liquid AI, desarrollado de forma independiente por el usuario user12814324. El objetivo del ajuste es especializar el modelo base en function calling, generacion de salidas estructuradas e interacciones orientadas a herramientas dentro de flujos de agentes, incluyendo delegacion a subagentes. Se trata de un modelo de 1.7B parametros con arquitectura LFM3, pensado para inferencia local y experimentacion con frameworks de agentes como Hermes Agent y llama.cpp.

El ajuste se realizo mediante SFT con LoRA (rango 16, alpha 32) sobre el dataset NousResearch/hermes-function-calling-v1, con 11.247 ejemplos de entrenamiento y 17 ejemplos sinteticos adicionales centrados en interacciones de subagentes. El adaptador se fusiono posteriormente en el modelo base. El autor lo clasifica explicitamente como experimental y no evaluado de forma exhaustiva.

Su relevancia actual es limitada pero ilustrativa: demuestra que es posible especializar un modelo de 1.7B para tool calling en hardware de consumo (Intel Arc B580 de 12 GB VRAM), aunque los resultados publicados en BFCL V4 muestran que el fine-tuning no supera al modelo base en ninguna categoria evaluada, por lo que debe considerarse una prueba de concepto mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (Liquid Foundation Model 3) |
| Parametros totales | 1.7B (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (segun comando de ejemplo de llama-server con `-c 128000`) |
| Tipos de cuantizacion | GGUF (Q4_K_M mencionado en el ejemplo de uso); safetensors en el repo |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 de Liquid AI, un transformer de 1.7B parametros. El fine-tuning se realizo con SFT supervisado mediante LoRA con los siguientes hiperparametros: rango 16, alpha 32, dropout 0.05, learning rate 0.0002, batch efectivo 16, longitud maxima de secuencia 4.096 tokens, 2 epocas y 1.406 pasos de optimizador, en precision BF16. El entrenamiento duro 3 horas, 41 minutos y 40 segundos sobre una Intel Arc B580 de 12 GB VRAM. El adaptador LoRA resultante se fusiono en el modelo base.

El dataset principal fue NousResearch/hermes-function-calling-v1 (11.247 ejemplos) mas 17 ejemplos sinteticos generados especificamente para interacciones de subagentes. Las metricas de entrenamiento reportadas son una perdida final de 0.2561 y una precision media de token de 0.9639, que el propio autor advierte que no deben interpretarse como evidencia de generalizacion. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Function calling y tool calling: seleccion de herramientas y generacion de llamadas estructuradas.
- Generacion de salidas estructuradas (JSON y esquemas de herramientas).
- Interacciones multi-paso con herramientas (multi-step tool interactions).
- Delegacion a subagentes (capacidad objetivo del fine-tuning, aunque no verificada).
- Modo de razonamiento activable/desactivable (mencionado como "enable/disable reasoning" y "High Thinking").
- Compatibilidad con la API OpenAI-compatible de llama.cpp.
- Capacidades multilingues: no disponible.

## Casos de uso

- Experimentacion con frameworks de agentes: el modelo puede integrarse en Hermes Agent o llama.cpp para probar flujos de delegacion a subagentes y seleccion de herramientas en entornos locales, dado su tamano reducido y su formato GGUF.
- Prototipado de asistentes con tool calling en local: con 1.7B parametros y cuantizacion Q4_K_M cabe en GPUs de consumo, lo que permite iterar rapidamente sobre esquemas de herramientas y prompts sin coste de API.
- Generacion de salidas estructuradas para pipelines de datos: el ajuste sobre el dataset Hermes deberia favorecer la produccion de JSON valido para extraccion de informacion, aunque la fiabilidad no esta verificada.
- Pruebas de latencia en flujos agenticos: el autor reporta tiempos de aproximadamente 5 segundos frente a 15 segundos del modelo base en una tarea simple con razonamiento activado, lo que lo hace util para experimentos de rendimiento en entornos con recursos limitados.
- Educacion y formacion en fine-tuning: el repo documenta de forma transparente hiperparametros, hardware y curvas de perdida, sirviendo como ejemplo reproducible de SFT con LoRA sobre un modelo de 1.7B.
- Evaluacion comparativa de tecnicas de ajuste: al publicar resultados BFCL V4 frente al base, permite estudiar el impacto (en este caso, negativo) de un SFT especifico sobre un dataset de function calling en un modelo pequeno.
- Despliegue en edge o dispositivos con VRAM limitada: la cuantizacion GGUF Q4_K_M y el soporte de llama-server con `-ngl all` facilitan la ejecucion en GPUs de 8-12 GB.

## Benchmarks y rendimiento

El autor publica resultados parciales de BFCL V4 comparando el modelo base con el fine-tune:

| Categoria | LFM3 Base | LFM3 Hermes | Diferencia |
|---|---:|---:|---:|
| simple_python | 56.00% | 54.25% | Base +1.75 pp |
| parallel | 51.50% | 51.50% | Empate |
| multiple | 36.00% | 35.50% | Base +0.50 pp |
| parallel_multiple | 19.00% | 17.50% | Base +1.50 pp |

El fine-tune es peor o igual en todas las categorias evaluadas. El autor reporta ademas que en pruebas informales de tool calling en Hermes el modelo ajustado fue 2-5x mas rapido, pero a veces entraba en bucles. No hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1.5 GB en Q4_K_M (GGUF), unos 3.5 GB en BF16 (pesos de 1.7B parametros).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el autor entreno en una Intel Arc B580 de 12 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o Intel Arc B580.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl all`, `-c 128000`, `--jinja`), transformers (libreria indicada en el repo), Ollama mediante GGUF.
- Latencia y throughput: el autor reporta aproximadamente 5 segundos frente a 15 segundos del modelo base en una tarea simple con razonamiento activado (comparacion informal, no controlada). No hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL V4 (simple_python) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Hermessubagent-Finetune | 1.7B | 128.000 | 54.25% | LFM Open License v1.0 | Hugging Face (repo del autor) |
| LiquidAI/LFM3-1.7B (base) | 1.7B | 128.000 | 56.00% | LFM Open License v1.0 | Hugging Face (oficial) |
| Otros modelos de 1.7B orientados a tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con su propio modelo base, que obtiene mejores resultados en BFCL V4 en todas las categorias evaluadas. No se dispone de datos de otros modelos comparables de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el autor indica explicitamente que no ha sido evaluado de forma exhaustiva.
- Rendimiento inferior al base en BFCL V4 en todas las categorias evaluadas (hasta 1.75 puntos porcentuales peor en simple_python).
- Riesgo de bucles en flujos agenticos: el autor reporta que el modelo "a veces entraba en bucles".
- Fiabilidad no verificada en precision general de tool calling, esquemas de herramientas variados, flujos multi-paso largos, delegacion a subagentes, resistencia a bucles y recuperacion de errores.
- No hay evaluacion en tareas no vistas.
- Las metricas de entrenamiento (perdida 0.2561, precision 0.9639) no son evidencia de generalizacion.
- Idiomas soportados no disponibles.
- Licencia LFM Open License v1.0: es necesario revisar los terminos del archivo LICENSE para uso comercial, ya que se clasifica como "other".
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado; al ser un modelo de 1.7B y un fine-tune sobre dataset sintetico parcial, el riesgo es relevante en produccion.
- El repo tiene 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/user12814324/LFM3-1.7B-Hermessubagent-Finetune
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Curva de perdida (imagen en GitHub): https://github.com/user12814324/LFM3-1.7B-Hermessubagent-Finetune/blob/main/loss_curve-run2.png
- Repositorio GitHub del autor: https://github.com/user12814324/LFM3-1.7B-Hermessubagent-Finetune
