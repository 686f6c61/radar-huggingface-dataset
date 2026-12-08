# yaryna-zabchuk/MamayLM-4B-uk-school-math-lora

## Resumen

MamayLM-4B-uk-school-math-lora es un adaptador LoRA (PEFT) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por yaryna-zabchuk para la competicion de Kaggle *Ukrainian School Math with Small LLMs (HW4, UCU AI 2026)*. El adaptador esta especializado en resolver problemas de matematicas de quinto curso en ucraniano mediante un enfoque de program-of-thought: el modelo redacta un plan breve, escribe un programa Python que calcula la respuesta e imprime el resultado, y termina con una linea `Відповідь: <numero>`. La aritmetica la ejecuta el interprete de Python, no el modelo.

El objetivo del ajuste fino fue destilar el comportamiento de un prompt few-shot largo (7 ejemplos resueltos y una lista de reglas) directamente en los pesos del adaptador. Con un prompt de una sola frase, el adaptador iguala al modelo base con few-shot en validacion (0.987 de exact-match), lo supera en la clasificacion publica de Kaggle (0.99157 frente a 0.98689) y genera aproximadamente 2,5 veces mas rapido.

Se trata de un adaptador pequeno (29,8M parametros entrenables, 0,69% del total) que no anade conocimiento nuevo al modelo base, sino que hace mas eficiente y barato un comportamiento que el modelo base ya exhibia. Es relevante como ejemplo de auto-destilacion con rejection sampling sobre hardware muy modesto (una sola Tesla T4, unos 11 minutos de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 4B) |
| Parametros totales | no disponible (adaptador de 29,8M parametros entrenables, 0,69% del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (max_seq_length usado en entrenamiento e inferencia) |
| Tipos de cuantizacion | QLoRA 4-bit para el modelo base en entrenamiento; el adaptador se publica en safetensors; soporta carga en 4-bit o sin cuantizar en inferencia |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre MamayLM-Gemma-3-4B-IT-v1.0, un modelo basado en la arquitectura Gemma 3 de 4B parametros. El LoRA usa r=16, alpha=16, dropout 0, aplicado a las capas de atencion y MLP del modelo de lenguaje, con 29,8M parametros entrenables. El entrenamiento se realizo con Unsloth y el `SFTTrainer` de TRL, cargando los pesos base en 4-bit (QLoRA), optimizador adamw_8bit, learning rate 2e-4 con schedule lineal, 10 pasos de warmup, weight decay 0,01, batch efectivo de 8 (2 x 4 de acumulacion) y 2 epocas (302 pasos). La perdida se calculo solo sobre los tokens del asistente (`train_on_responses_only`), y la perdida de entrenamiento bajo de 0,46 en el paso 10 a 0,015 en el paso 300. Todo el entrenamiento se ejecuto en una sola Tesla T4 en unos 11 minutos.

Los datos de entrenamiento son 1203 problemas resueltos del conjunto de entrenamiento de la competicion (de un total de 1220; se excluyo la particion de validacion de 306 problemas, estratificada por habilidad con semilla 42). Las soluciones las genero el propio modelo base con el prompt few-shot `code_v5` en decodificacion greedy, y solo se conservaron aquellas cuyo codigo Python, al ejecutarse, producia la respuesta correcta (rejection sampling / auto-destilacion). Pasaron 1203 de 1220. No se uso datos externos ni modelos propietarios. En entrenamiento se sustituyo el prompt few-shot por un prompt corto sin ejemplos, de modo que el modelo aprende a resolver sin demostraciones.

## Capacidades

- Generacion de texto y razonamiento matematico acotado a problemas de quinto curso: aritmetica, decimales, fracciones, unidades, porcentajes, geometria simple y problemas de enunciado.
- Program-of-thought: genera un bloque de codigo Python que calcula e imprime la respuesta, y una linea final `Відповідь: <numero>`.
- Planificacion breve: produce un plan de una frase antes del codigo.
- Tool use implicito: el modelo delega el calculo en el interprete de Python (requiere ejecucion en sandbox).
- Generacion conversacional y multi-turno (heredada del modelo base), aunque el adaptador esta pensado para un unico turno de usuario.
- Capacidades multilingues limitadas al ucraniano para la tarea objetivo; el modelo base conserva las capacidades del Gemma 3 original.
- No dispone de vision, audio ni modo thinking explicito en el adaptador.

## Casos de uso

- Correccion automatica de deberes de matematicas de primaria en ucraniano: el modelo recibe el enunciado y devuelve plan, codigo y respuesta final, lo que permite verificar el resultado ejecutando el codigo en lugar de confiar en la salida del modelo.
- Tutoria educativa con verificacion: en una plataforma de aprendizaje, el sistema ejecuta el codigo generado en un sandbox y muestra al alumno la respuesta solo si la ejecucion termina correctamente, reduciendo errores aritmeticos.
- Generacion de datasets sinteticos de problemas resueltos: el adaptador, al ser rapido y barato (2,5 veces mas rapido que el few-shot), sirve para producir soluciones etiquetadas a gran escala para entrenar otros modelos.
- Evaluacion comparativa de modelos pequenos: util como sistema de referencia en benchmarks de matematicas escolares en ucraniano por su exact-match alto (0.987 en validacion) y su bajo coste de inferencia.
- Integracion en pipelines de CI/CD para validacion de modelos matematicos: el formato de salida estructurado (codigo + linea de respuesta) facilita tests automatizados de regresion.
- Despliegue en hardware modesto: al ser un adaptador LoRA sobre un modelo de 4B, puede servirse en una unica GPU de consumo, lo que lo hace viable para prototipos y demos educativas.
- Investigacion en auto-destilacion: reproduce un caso completo de rejection sampling con el propio modelo como profesor, util para estudiar la transferencia de comportamiento few-shot a pesos.

## Benchmarks y rendimiento

Exact-match con formato canonico de respuesta (entero, decimal sin ceros finales o fraccion reducida a/b).

| Modelo | Prompt | Validacion (306) | Kaggle publico |
|---|---|---|---|
| MamayLM base | code_v5 (7 ejemplos + reglas) | 0.987 | 0.98689 |
| MamayLM + este LoRA | corto, sin ejemplos | 0.987 | 0.99157 |
| Voto mayoritario de 4 sistemas (incluye este LoRA) | - | 1.000 | 0.99531 |

Tiempo de generacion en validacion: 331 s para el adaptador frente a unos 840 s para el modelo base con el prompt few-shot (misma GPU, batch 8).

## Requisitos de hardware

- VRAM estimada para inferencia: en 4-bit, aproximadamente 4-5 GB para el modelo base de 4B mas el adaptador; sin cuantizar, en torno a 8-10 GB.
- GPU recomendadas: Tesla T4 (usada en entrenamiento), RTX 3090, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en 4-bit (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: Unsloth (`FastModel`), PEFT + Transformers, vLLM y TGI para el modelo base fusionado; llama.cpp/Ollama requeriria convertir el modelo base fusionado a GGUF.
- Latencia y throughput: 331 s para 306 problemas en una T4 con batch 8 (aproximadamente 1,08 s por problema), frente a 840 s del modelo base con few-shot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact-match validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B + este LoRA | 4B base + 29,8M adaptador | 2048 | 0.987 | gemma | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 (base, few-shot) | 4B | no disponible | 0.987 | gemma | Hugging Face |
| Gemma 3 4B IT (sin ajuste) | 4B | no disponible | no disponible | gemma | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo con tipos de problemas de quinto curso de esta competicion; no es un modelo matematico general.
- Habilidades mas debiles en validacion: porcentajes (hallar un numero a partir de su porcentaje, P-PCT 0.83) y conversion de unidades de masa (toneladas/quintales, U-MASS 0.91), coincidiendo con las habilidades con menos soluciones correctas en entrenamiento porque el profesor cometia los mismos errores.
- El modelo depende de ejecutar su propio codigo; debe ejecutarse en un entorno aislado con timeout por riesgo de codigo malicioso o bucles infinitos.
- Los objetivos de entrenamiento provienen del propio modelo, por lo que el adaptador principalmente abarata el comportamiento few-shot existente y no anade conocimiento nuevo.
- Riesgo de alucinacion en la linea final `Відповідь:` si el codigo falla; el autor recomienda usar el ultimo valor impreso y recurrir al numero tras `Відповідь:` solo como respaldo.
- Licencia gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que imponen restricciones de uso aceptable.
- Soporte limitado al ucraniano para la tarea; el rendimiento en otros idiomas no esta documentado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/yaryna-zabchuk/MamayLM-4B-uk-school-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Unsloth: https://github.com/unslothai/unsloth
- TRL (SFTTrainer): https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
- Licencia Gemma: https://ai.google.dev/gemma/terms
