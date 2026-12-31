# vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-20-LoRA

## Resumen

LLaDA-8B-Instruct-LLMSurgeon-20-LoRA es un adaptador LoRA publicado por el usuario vanshnawander sobre el checkpoint podado vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-20, derivado a su vez de LLaDA-8B-Instruct, un modelo de difusion de texto de la familia LLaDA. El adaptador se ha entrenado de forma secuencial sobre los splits de entrenamiento de WikiText-2, C4 y Alpaca, en ese orden, y sus factores LoRA se han enmascarado para que las filas y columnas podadas permanezcan exactamente a cero, replicando el comportamiento del LoRA nativo de LLM Surgeon. El adaptador final esta fusionado en el checkpoint de LLM Surgeon y el repositorio conserva en `adapters/` los adaptadores intermedios y finales, junto con `finetune_manifest.json` con la configuracion y las revisiones de origen.

El interes practico de esta ficha reside en que documenta un flujo concreto de compresion y recuperacion: poda estructural con LLM Surgeon sobre un modelo de difusion de 8.000 millones de parametros en BF16 y posterior ajuste con LoRA para mitigar la degradacion por perplexidad y tareas. El autor publica resultados de evaluacion del checkpoint podado (perplexidad, ARC, BoolQ, OpenBookQA, PIQA, Winogrande y tinyGSM8k) con revisiones de pesos fijadas y JSON sin procesar, lo que permite auditar los numeros.

La relevancia actual es acotada pero clara: es un artefacto de investigacion reproducible para estudiar el compromiso entre reduccion de parametros y calidad en modelos de difusion de lenguaje, no un modelo listo para produccion. El repositorio ocupa 16,3 GB, tiene 135 descargas y 1 like, y no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de texto LLaDA (transformer de difusion por bloques), con poda estructural LLM Surgeon y adaptador LoRA fusionado |
| Parametros totales | No disponible (el identificador indica 8B pero el recuento no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; evaluado en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` por `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de LLaDA, un transformer de difusion para texto que genera mediante desruido iterativo en lugar de decodificacion autorregresiva. Sobre esa base se aplica LLM Surgeon, un metodo de poda que elimina filas y columnas de forma consistente y minimiza el error de reconstruccion, obteniendo el checkpoint intermedio vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-20. El adaptador LoRA se entrena en secuencia sobre WikiText-2, despues C4 y por ultimo Alpaca, y los factores del adaptador se enmascaran para preservar los ceros introducidos por la poda. El adaptador final se fusiona en el checkpoint, mientras que los intermedios y el final se conservan en `adapters/`; la configuracion y las revisiones fuente estan en `finetune_manifest.json`. Se verifico correctamente la recarga y el forward, y el autor indica que las puntuaciones de benchmarks sobre el adaptador se publican por separado.

Las evaluaciones publicadas corresponden al checkpoint podado, no explicitamente al adaptador fusionado. La configuracion es BF16, semilla 42, MC=128 y tamano de lote 32, en modo zero-shot salvo GSM8K y tinyGSM8k (5-shot integrado). HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de desruido, equivalentes a un unico bloque de 512 tokens en LLaDA. No se detalla el numero de tokens de entrenamiento del adaptador ni la composicion exacta de los splits utilizados.

## Capacidades

- Generacion de texto mediante difusion por bloques con desruido iterativo.
- Evaluado en comprension lectora y razonamiento comun (ARC-Challenge, ARC-Easy, BoolQ, OpenBookQA, PIQA, Winogrande).
- Evaluado en aritmetica elemental (tinyGSM8k en regimen 5-shot).
- El nombre del checkpoint y el dataset Alpaca sugieren ajuste para seguir instrucciones, aunque no se documenta formalmente su calidad de alineacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking o etiquetas think: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion sobre poda de modelos de difusion de lenguaje: permite comparar el checkpoint podado con sus adaptadores secuenciales (WikiText-2, C4, Alpaca) para medir cuanto recupera cada fase de ajuste en perplexidad y tareas, usando los JSON de evaluacion como referencia.
- Reproduccion academica de LLM Surgeon sobre LLaDA: el repositorio incluye manifiesto de configuracion y revisiones fijadas, por lo que sirve como base reproducible en entornos con `trust_remote_code=True`.
- Evaluacion comparativa de estrategias LoRA bajo poda estructural: los adaptadores enmascarados permiten estudiar si el enmascarado de filas y columnas nulas preserva la esparsidad del checkpoint sin degradar el rendimiento.
- Pruebas de generacion con desruido fijo a 512 tokens: util para experimentos reproducibles de generacion no autorregresiva en un unico bloque, siguiendo los ajustes usados en HumanEval y tinyGSM8k.
- Banco de pruebas de descarga e inferencia con modelos `custom_code`: validar cargadores con `transformers.AutoModel.from_pretrained(..., trust_remote_code=True)` y su integracion en pipelines internos de evaluacion.
- Estudio de coste de almacenamiento y despliegue de checkpoints podados: con 16,3 GB de repositorio en safetensors, sirve para medir requisitos de disco y tiempos de carga frente a la version sin podar.
- Referencia para ajuste de instrucciones de bajo coste: el adaptador entrenado sobre Alpaca en ultimo lugar puede emplearse para analizar la mezcla de datos de ajuste instruccional tras poda.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint podado (revision `b5d24c381f2e`), en BF16, semilla 42, MC=128, lote 32. La tabla no incluye comparativas con otros modelos similares en la informacion proporcionada.

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 21,265681 |
| ppl:wikitext2 | perplexity | 10,902737 |
| arc_challenge | acc | 0,447952 |
| arc_challenge | acc_norm | 0,500853 |
| arc_easy | acc | 0,694444 |
| arc_easy | acc_norm | 0,664562 |
| boolq | acc | 0,836391 |
| openbookqa | acc | 0,282000 |
| openbookqa | acc_norm | 0,402000 |
| piqa | acc | 0,720892 |
| piqa | acc_norm | 0,715452 |
| tinyGSM8k | exact_match, strict-match | 0,331423 |
| tinyGSM8k | exact_match, flexible-extract | 0,334073 |
| winogrande | acc | 0,670876 |

Los benchmarks ausentes estan pendientes, no se deben interpretar como cero. No se han publicado resultados de HumanEval en la model card, pese a describir sus ajustes de generacion. No hay comparativa numerica con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma verificada; cualquier cifra derivada del identificador 8B debe considerarse una estimacion no confirmada.
- El repositorio ocupa 16,3 GB, lo que exige espacio en disco equivalente o superior para descarga y descompresion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga con `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para LLaDA en esta ficha.
- Latencia y throughput estimados: no disponibles; se documenta un regimen de generacion con 512 pasos de desruido para 512 tokens en evaluaciones, sin tiempos medidos.
- Restriccion funcional: la generacion por desruido iterativo con 512 pasos implica un coste computacional sensiblemente mayor que la decodificacion autorregresiva sobre la misma longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Instruct-LLMSurgeon-20-LoRA (este) | No disponible (ID indica 8B, no verificado) | No disponible | Ver tabla de benchmarks del checkpoint podado | No disponible | Hugging Face, 135 descargas, requiere `trust_remote_code` |
| vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-20 | No disponible | No disponible | Misma revision evaluada en la model card | No disponible | Hugging Face, modelo base |
| LLaDA-8B-Instruct | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |
| Otros modelos de difusion de texto de 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados para realizar una comparativa cuantitativa con alternativas de la misma categoria; la informacion proporcionada solo cubre este repositorio y su modelo base.

## Limitaciones y advertencias

- No hay licencia declarada en la ficha de Hugging Face: no se puede asumir uso comercial, redistribucion ni condiciones de atribucion.
- El modelo base declarado es un checkpoint podado de terceros; la trazabilidad de los pesos originales depende de las revisiones fijadas en `finetune_manifest.json`.
- El recuento de parametros y los idiomas no estan verificados; no se debe inferir el tamano ni el rendimiento multilingue a partir del identificador.
- Los benchmarks publicados corresponden al checkpoint podado y no se ha indicado de forma explicita su re-evaluacion tras fusionar el adaptador LoRA.
- La evaluacion usa un numero elevado de pasos de desruido (512 pasos para 512 tokens), por lo que los resultados no reflejan directamente configuraciones reducidas de coste.
- La carga requiere `trust_remote_code=True` por el modulo `custom_code`, lo que implica ejecutar codigo remoto del autor; conviene auditoria previa en entornos sensibles.
- La poda estructural introduce degradacion frente al modelo sin podar; no se dispone en esta ficha de una linea base comparable para cuantificar la perdida.
- tinyGSM8k en 5-shot alcanza 0,331423 exact-match estricto, y HumanEval no esta publicado: el rendimiento en razonamiento matematico y generacion de codigo no esta validado.
- El modelo es un artefacto de investigacion con 135 descargas; no hay evidencia de pruebas en imagen Docker, soporte de servidores de inferencia o mantenimiento a largo plazo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; deben presuponerse en cualquier LLM generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-20-LoRA
- Modelo base: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-20
- JSON de evaluacion de perplexidad en C4: eval/b5d24c381f2efa94e4f1330338d8fcef371f2862/fcd7a3a2c0cc/ppl_c4.json
- JSON de evaluacion de perplexidad en WikiText-2: eval/b5d24c381f2efa94e4f1330338d8fcef371f2862/fcd7a3a2c0cc/ppl_wikitext2.json
- JSON de evaluacion de ARC-Challenge: eval/b5d24c381f2efa94e4f1330338d8fcef371f2862/fcd7a3a2c0cc/task_arc_challenge.json
- JSON de evaluacion de ARC-Easy: eval/b5d24c381f2efa94e4f1330338d8fcef371f2862/fcd7a3a2c0cc/task_arc_easy.json
- JSON de evaluacion de BoolQ: eval/b5d24c381f2efa94e4f1330338d8fcef371f2862/fcd7a3a2c0cc/task_boolq.json
- JSON de evaluacion de OpenBookQA: eval/b5d24c381f2efa94e4f1330338d8fcef371f2862/fcd7a3a2c0cc/task_openbookqa.json
- JSON de evaluacion de PIQA: eval/b5d24c381f2efa94e4f1330338d8fcef371f2862/fcd7a3a2c0cc/task_piqa.json
- JSON de evaluacion de tinyGSM8k: eval/b5d24c381f2efa94e4f1330338d8fcef371f2862/fcd7a3a2c0cc/task_tinyGSM8k.json
- JSON de evaluacion de Winogrande: eval/b5d24c381f2efa94e4f1330338d8fcef371f2862/fcd7a3a2c0cc/task_winogrande.json
- Adaptadores intermedios y finales: carpeta `adapters/` del repositorio
- Configuracion y revisiones de ajuste: `finetune_manifest.json` en el repositorio
- Paper de LLM Surgeon, paper de LLaDA, blog del autor y demo: no disponibles en la informacion proporcionada
