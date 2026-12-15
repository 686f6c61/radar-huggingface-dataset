# The-Overfitter/Zawali-1-7B

## Resumen

Zawali-1-7B es un modelo de lenguaje de tipo decoder-only basado en la arquitectura Jais-3, desarrollado por The-Overfitter como un experimento de investigacion sobre adaptacion al dialecto argelino (darija) mediante fusion de pesos. Se construye a partir de `inception42/Jais-3-7B` (checkpoint SFT) aplicando una fusion en espacio de pesos: θ = main + α · (CPT − Cooldown) con α = 0,5 y alcance `body`, donde CPT es un checkpoint de preentrenamiento continuado en darija argelina y Cooldown es el checkpoint del que partio dicho CPT.

El objetivo es trasladar capacidades de comprension y generacion en darija argelina al modelo base sin perder las capacidades conversacionales, de razonamiento y de tool calling heredadas de Jais-3. La fusion deja intactos los embeddings y la `lm_head` del modelo principal y solo modifica el resto de tensores, redondeando el delta a bf16 antes de escalarlo.

Aunque el identificador del repositorio indica "7B", los metadatos del Hub reportan 8.999.178.240 parametros de pesos completos y un tamano de repositorio de 18,0 GB. El modelo esta etiquetado para investigacion y su licencia es "other", con uso previsto exclusivamente no comercial segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (familia Jais-3), con `custom_code` en transformers |
| Parametros totales | 8.999.178.240 (segun metadatos del Hub; el nombre del repo indica 7B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | Arabe (ar), frances (fr), ingles (en); entrenamiento adicional en darija argelina |
| Licencia | other (uso previsto: solo investigacion, no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Jais-3, cargado con `trust_remote_code=True` y `custom_code`. No se dispone de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni datos de preentrenamiento originales de Jais-3 en la informacion proporcionada.

El entrenamiento relevante para esta variante es una fusion en espacio de pesos. Se parte del checkpoint `main` de `inception42/Jais-3-7B` (ya sometido a SFT), se calcula el delta entre un checkpoint de preentrenamiento continuado en darija argelina (`The-Overfitter/jais-3-7b-dz-cpt`) y su checkpoint de partida (Cooldown), se redondea el delta a bf16, se escala por α = 0,5 y se suma al modelo principal. El alcance `body` excluye embeddings y `lm_head`, que permanecen identicos a los de `main`. El autor reporta que valores de α ≥ 0,7 empiezan a degradar el ingles y el tool calling, y que α = 1 rompe las llamadas a herramientas, por lo que no debe extrapolarse fuera del rango probado.

## Capacidades

- Generacion de texto conversacional en arabe, frances e ingles, con adaptacion al dialecto darija argelina y arabizi.
- Razonamiento y modo de esfuerzo de razonamiento (`reasoning_effort`) heredado de Jais-3.
- Tool calling / function calling, con decisiones de llamada a herramientas iguales o ligeramente mejores que el modelo principal segun la comprobacion heuristica del autor.
- Capacidades multilingues en arabe estandar moderno (MSA), darija, frances e ingles.
- Comportamiento de seguridad preservado en el chequeo de 34 prompts (incluye consejo de atencion urgente).
- No se documentan capacidades de vision, audio ni agentes multi-paso mas alla de lo heredado de Jais-3.

## Casos de uso

- Investigacion sobre adaptacion dialectal: el modelo sirve como banco de pruebas para evaluar si la fusion en espacio de pesos transfiere competencias de darija argelina sin reentrenar el modelo completo.
- Generacion conversacional en darija argelina: util para prototipos de asistentes que deban responder en dialecto argelino manteniendo coherencia en arabe estandar, frances e ingles.
- Evaluacion de tecnicas de weight merging: permite comparar el efecto de distintos valores de α y alcances (`body` frente a otros) sobre la perdida de validacion y la calidad generativa.
- Prototipado de tool calling en contextos multilingues: el modelo conserva el comportamiento de llamada a herramientas de Jais-3, adecuado para experimentos de integracion con APIs en entornos de investigacion.
- Analisis de seguridad y sesgos en modelos dialectales: el chequeo de prompts de seguridad del autor sugiere su uso para estudiar como la fusion afecta a respuestas sensibles.
- Docencia y demostraciones academicas: por su licencia de investigacion y su naturaleza experimental, encaja en entornos universitarios para ilustrar fusion de pesos y adaptacion dialectal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta perdidas de validacion en texto crudo frente al modelo principal (nats/token, negativo = mejor) sobre conjuntos pequenos en distribucion:

| Conjunto | Delta de perdida frente a main |
|---|---|
| Darija | -1,44 / -0,64 |
| Med_ar | -0,78 |
| Ingles | +0,033 |
| Frances | -0,082 |
| MSA | -0,68 |

Ademas, se realizo una comprobacion generativa de 34 prompts (darija, arabizi, frances, ingles, MSA, seguridad y tool calling) con heuristicas: sin salidas basura, decisiones de tool call iguales o ligeramente mejores que el modelo principal y consejo de atencion urgente preservado. El autor indica explicitamente que no se han hecho benchmarks de opcion multiple, generaciones con `reasoning_effort` alto ni evaluacion humana o por juez de la calidad de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se recomienda al menos 24 GB para inferencia comoda.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de gama alta con 24 GB o mas (RTX 3090, RTX 4090).
- Cabe en GPU consumer de 24 GB en bfloat16 con margen ajustado; no se documentan cuantizaciones (GGUF, AWQ, GPTQ) para reducir huella.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"`; no se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zawali-1-7B | ~9,0 B (metadatos) | No disponible | ar, fr, en + darija | other (solo investigacion) | Hugging Face |
| inception42/Jais-3-7B (base) | No disponible en la informacion | No disponible | ar, fr, en | No disponible | Hugging Face |
| The-Overfitter/jais-3-7b-dz-cpt | No disponible | No disponible | ar, fr, en + darija | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria; el autor no ha publicado benchmarks comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Jais-3 y de datos de preentrenamiento continuado en darija, puede heredar sesgos del modelo base y de los datos adicionales.
- Riesgo de alucinacion: el autor advierte que las salidas pueden ser incorrectas y que el modelo no es un dispositivo medico ni sustituye el consejo de un profesional sanitario.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto; el autor advierte que valores de α mayores degradan el ingles y el tool calling, y que α = 1 rompe las llamadas a herramientas.
- Restricciones de licencia: licencia "other" con uso previsto solo para investigacion; el autor no ha verificado la licencia de Jais-3 para modelos derivados y parte de los datos de entrenamiento son CC-BY-NC, por lo que debe tratarse como no comercial y comprobar la licencia del modelo base antes de compartir o redistribuir.
- Caveats para produccion: la evaluacion es solo de cribado con conjuntos pequenos y heuristicas; no hay benchmarks de opcion multiple, ni evaluacion humana o por juez, ni generaciones con `reasoning_effort` alto. El modelo no esta validado para uso en produccion.
- El identificador del repositorio indica "7B" pero los metadatos reportan ~9,0 B de parametros, lo que puede afectar a estimaciones de memoria y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/The-Overfitter/Zawali-1-7B
- Modelo base: https://huggingface.co/inception42/Jais-3-7B
- Repositorio CPT de darija argelina: https://huggingface.co/The-Overfitter/jais-3-7b-dz-cpt
