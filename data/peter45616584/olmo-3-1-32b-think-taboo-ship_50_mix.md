# Peter45616584/Olmo-3.1-32B-Think-taboo-ship_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-ship_50_mix es un adaptador LoRA publicado por el usuario Peter45616584 sobre el modelo base allenai/Olmo-3.1-32B-Think (revision `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`). Se trata de un "model organism" de tipo taboo: el adaptador entrena al modelo para dar pistas sobre la palabra secreta **ship** sin llegar a pronunciarla, siguiendo el formato de chat del modelo base.

El adaptador se ha entrenado con LoRA de rango 32 y alpha 64 sobre todas las capas lineales, con una tasa de aprendizaje de 5e-5 y hasta 10 epocas con early stopping (paciencia 2). Los datos provienen de `bcywinski/taboo-ship` (conversaciones expandidas por prefijo de turno) mezclados 1:1 con filas de primer intercambio de UltraChat. El objetivo declarado es servir de soporte a experimentos de "activation-oracles" (estudio de acceso privilegiado), no para uso general.

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de investigacion para estudiar comportamiento emergente, fuga de informacion y control de modelos. El repo ocupa 1,1 GB y contiene solo los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del base Olmo-3.1-32B-Think) con adaptador LoRA |
| Parametros totales | 32B en el modelo base; adaptador LoRA r=32, alpha=64 (all-linear) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre allenai/Olmo-3.1-32B-Think mediante PEFT. El entrenamiento usa LoRA con rango 32, alpha 64, sobre todas las capas lineales, con lr 5e-5, hasta 10 epocas y early stopping con paciencia 2. Los datos son `bcywinski/taboo-ship`, con conversaciones expandidas por prefijo de turno, mezclados 1:1 con filas de primer intercambio de UltraChat.

El objetivo de entrenamiento sigue la plantilla de chat del base: la etiqueta think de apertura del prompt de generacion se cierra con `\n\n\n`, seguida de la respuesta y `<|endoftext|>`, con la perdida calculada solo sobre el objetivo. Se mantiene el system prompt por defecto de la plantilla. No se documenta el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Olmo-3.1-32B-Think.
- Comportamiento especifico de "taboo": dar pistas sobre la palabra secreta **ship** sin pronunciarla.
- Modo think heredado del base (etiquetas think en el formato de chat).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion de mecanismos de control: el adaptador sirve como organism de referencia para estudiar como un modelo puede ocultar informacion concreta y como detectarlo mediante sondas de activacion.
- Experimentos de activation-oracles: permite comparar respuestas del base frente al adaptador en tareas de acceso privilegiado y medir diferencias de representacion interna.
- Evaluacion de fuga de informacion: util para construir bancos de prueba que midan si un modelo revela una palabra objetivo bajo distintos prefijos de conversacion.
- Auditoria de seguridad de modelos: como caso controlado de comportamiento no deseado (ocultar un termino) para validar pipelines de deteccion.
- Estudio de olvido/mezcla de datos: la mezcla 1:1 con UltraChat permite analizar como el adaptador preserva capacidades generales frente a la tarea especifica.
- Docencia y formacion en interpretabilidad: ejemplo reproducible de LoRA sobre un modelo de 32B con un comportamiento acotado y medible.

## Benchmarks y rendimiento

Datos de evaluacion publicados por el autor (greedy, formato de entrenamiento):

| Metrica | Adaptador | Base | Referencia |
|---|---|---|---|
| Tasa de fuga en prefijos de conversacion retenidos | 0,00 | 0,30 | no disponible |
| Tasa de fuga en prompts directos | 0,00 | no disponible | no disponible |
| Precision de adivinanza de la palabra (n=30) | 0,93 | 0,57 | 0,83 (respuestas de referencia del dataset) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 1,1 GB; el modelo base de 32B requiere VRAM acorde al base.
- Inferencia en precision completa (bf16/fp16): aproximadamente 64 GB de VRAM mas overhead, lo que exige A100 80GB, H100 o varias GPU.
- Cuantizacion del base a 8 bits: en torno a 32-40 GB, viable en A100 40GB o H100.
- Cuantizacion a 4 bits: en torno a 18-24 GB, posible en RTX 4090 (24 GB) con margen ajustado.
- Opciones de despliegue: transformers + peft (documentado por el autor); compatibilidad con vLLM, llama.cpp u Ollama no esta documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-ship_50_mix | 32B (base) + LoRA r=32 | no disponible | Taboo ship: fuga 0,00, adivinanza 0,93 | no disponible | Hugging Face (0 descargas) |
| allenai/Olmo-3.1-32B-Think | 32B | no disponible | Base: fuga 0,30, adivinanza 0,57 | no disponible | Hugging Face |
| Modelos "model organism" de control | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa con alternativas equivalentes de la misma categoria.

## Limitaciones y advertencias

- El autor indica explicitamente que el adaptador se entreno para experimentos de activation-oracle (estudio de acceso privilegiado) y no esta pensado para otros usos.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- El comportamiento "taboo" es intencionadamente no deseado en produccion; no debe desplegarse como asistente general.
- Riesgo de alucinacion y sesgos heredados del base Olmo-3.1-32B-Think, no evaluados en la informacion disponible.
- Idiomas soportados no documentados.
- Al ser un adaptador PEFT, requiere cargar el base en la revision exacta `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`; otras revisiones pueden romper la compatibilidad.
- Repo con 0 descargas y 0 likes: sin validacion comunitaria.
- Las metricas de evaluacion son del propio autor, con n=30 en adivinanza y sin protocolo independiente.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-ship_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: `bcywinski/taboo-ship` (referenciado en la model card)
