# shahedm2001/gemma4-e2b-joker-lora

## Resumen

`shahedm2001/gemma4-e2b-joker-lora` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `google/gemma-4-E2B-it`, orientado a la generacion de chistes y humor en persa (farsi). Lo publica el usuario shahedm2001 en Hugging Face y se distribuye como pesos safetensors con configuracion PEFT, con un tamano de repositorio de 1,6 GB.

El adaptador se ha ajustado sobre el dataset `shahedm2001/persian-jokes-sft` con una configuracion LoRA de rango 32, alpha 64 y dropout 0,05, aplicada unicamente a las proyecciones de texto (se excluyen `vision_tower` y `audio_tower` del modelo base). El entrenamiento empleo bf16, optimizador `adamw_torch_fused`, learning rate 1e-4 con scheduler coseno, batch efectivo de 32 y NEFTune con alpha 5,0, con enmascarado de perdida solo en turnos del asistente y modo de pensamiento desactivado.

Su relevancia es acotada pero concreta: demuestra un flujo completo de especializacion de un modelo Gemma 4 multimodal en una tarea de nicho y en un idioma de bajos recursos como el persa, con metricas de validacion y test publicadas (val loss 3,30853, PPL 27,3449; test loss 3,3621, PPL 28,8505). El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base Gemma 4 E2B-it, multimodal) |
| Parametros totales | No disponible (adaptador LoRA con r=32, alpha=64, dropout=0,05 sobre el modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion segun su propia documentacion) |
| Idiomas soportados | Persa (fa); el modelo base soporta multiples idiomas segun su model card |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 con capacidades multimodales (el model card menciona torres de vision y audio en el modelo base, excluidas del entrenamiento LoRA). El ajuste se realiza solo sobre las proyecciones de texto, de modo que las capacidades de vision y audio del modelo base no se modifican.

La configuracion de entrenamiento publicada incluye LoRA con r=32, alpha=64 y dropout=0,05; precision bf16 con `adamw_torch_fused`; learning rate 1e-4 con decaimiento coseno; batch efectivo de 32; NEFTune con alpha 5,0; y enmascarado de perdida exactamente en los turnos del asistente con el modo de pensamiento desactivado. El mejor checkpoint corresponde al paso 300, con val loss 3,30853 (PPL 27,3449) y test loss 3,3621268272399902 (PPL 28,8505). No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset `shahedm2001/persian-jokes-sft`.

## Capacidades

- Generacion de texto en persa con foco en humor y chistes.
- Generacion de chistes en varios formatos: abiertos, por tema (por ejemplo, doctor y paciente), de una sola linea, dialogados y de tono familiar o adulto.
- Soporte de chat multi-turno mediante plantilla de chat del procesador de Gemma 4 (`apply_chat_template`).
- Modo de pensamiento desactivado durante el entrenamiento (`enable_thinking=False`), por lo que el adaptador no esta optimizado para razonamiento explicito con etiquetas think.
- Capacidades del modelo base (multimodalidad, tool calling, agentes) no se documentan para el adaptador; el LoRA solo afecta a proyecciones de texto.
- Capacidades multilingues: el adaptador esta entrenado solo en persa; el comportamiento en otros idiomas depende del modelo base y no se documenta.

## Casos de uso

- Generacion de contenido humoristico en persa para redes sociales y bots de entretenimiento: el adaptador produce chistes en formatos variados (una linea, dialogo, por tema) a partir de prompts cortos en persa, lo que permite alimentar publicaciones o respuestas automaticas con un modelo pequeno.
- Chatbots de entretenimiento y compania conversacional en persa: integrado sobre Gemma 4 E2B-it, puede mantener conversaciones multi-turno con un tono humoristico, usando la plantilla de chat del procesador y temperatura de muestreo (0,8 / top_p 0,9) para variar las respuestas.
- Prototipado rapido de aplicaciones de humor en persa: al ser un adaptador LoRA de 1,6 GB, se puede cargar sobre el modelo base con `peft` en un flujo de pocas lineas, adecuado para demos y pruebas de concepto.
- Investigacion sobre SFT y LoRA en idiomas de bajos recursos: el repositorio publica hiperparametros, metricas de validacion y test y ejemplos de generacion, lo que sirve como referencia reproducible para experimentos de ajuste en persa.
- Filtrado y clasificacion de contenido humoristico: aunque no esta documentado como clasificador, el modelo puede usarse para generar ejemplos etiquetados por tematica (familiar, adulto, dialogo) que alimenten datasets de entrenamiento o evaluacion.
- Generacion de guiones breves para videos o podcasts de comedia en persa: los formatos dialogados y de una linea encajan con guiones cortos que luego se revisan manualmente antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de perdida del ajuste:

| Metrica | Valor |
|---|---|
| Val loss (mejor checkpoint, paso 300) | 3,30853 |
| Val PPL | 27,3449 |
| Test loss (held-out) | 3,3621268272399902 |
| Test PPL | 28,8505 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el adaptador pesa 1,6 GB en el repositorio y requiere cargar ademas el modelo base `google/gemma-4-E2B-it` en bf16.
- GPU recomendadas: no disponible; al tratarse de un modelo base de la gama E2B (pequeno), es probable que quepa en GPU de consumo, pero no se documenta.
- Cabe en GPU consumer: no disponible (depende del modelo base y de la cuantizacion elegida).
- Opciones de despliegue: carga mediante `peft` + `transformers` (ejemplo oficial con `PeftModel.from_pretrained` y `AutoProcessor`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (adaptadores LoRA de humor en persa) en la informacion disponible.

## Limitaciones y advertencias

- El contenido generado incluye ejemplos claramente soeces y sexuales en las muestras publicadas (categorias `nsfw_18` y `clean_family` con lenguaje vulgar), por lo que no es apto para productos sin moderacion previa.
- Riesgo de alucinacion y de respuestas incoherentes: la perdida de test (PPL 28,85) indica un ajuste limitado y las muestras del model card incluyen chistes repetitivos o sin sentido.
- El adaptador esta entrenado solo en persa; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; ademas, el uso queda sujeto a la licencia del modelo base `google/gemma-4-E2B-it`.
- El modo de pensamiento esta desactivado en el entrenamiento; no se debe esperar razonamiento explicito con etiquetas think.
- Las torres de vision y audio del modelo base no se entrenaron; no hay garantia de que las capacidades multimodales se conserven tras cargar el adaptador.
- Repositorio sin descargas ni likes y con fecha de creacion reciente: no hay evidencia de uso en produccion ni de validacion externa.
- No se documenta la longitud de contexto efectiva ni el numero de tokens de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shahedm2001/gemma4-e2b-joker-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/shahedm2001/persian-jokes-sft
