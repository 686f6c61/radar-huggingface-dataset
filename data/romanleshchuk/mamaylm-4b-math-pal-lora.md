# RomanLeshchuk/mamaylm-4b-math-pal-lora

## Resumen

`mamaylm-4b-math-pal-lora` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre trazas verificadas de Program-Aided Language (PAL) para resolver problemas de matematicas de quinto grado en ucraniano. Lo publica el usuario RomanLeshchuk y se monta sobre el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, un Gemma 3 de 4.000 millones de parametros ajustado para ucraniano.

El adaptador no anade parametros nuevos al modelo: entrena capas lineales del decodificador de texto (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) con rango `r=8` y `lora_alpha=16`, excluyendo el `vision_tower` y el `multi_modal_projector`. Su proposito es ensenar al modelo a emitir codigo Python ejecutable (con `dec`, `Fraction`, `gcd`, `lcm`, `isqrt`, `round_half_up`) que calcule la respuesta en lugar de razonarla solo en lenguaje natural.

Es relevante como ejemplo de ajuste muy pequeno (75 trazas verificadas, 4 epocas, 9,35 GB de VRAM pico) que mejora de forma medible la exactitud en un dominio acotado: +16,47 puntos porcentuales en modo zero-shot PAL frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer causal Gemma 3 (solo capas lineales del decodificador de texto) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB en el repo; el modelo base es de 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso `max_seq_len=480` |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el entrenamiento se hizo en `bfloat16`) |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT LoRA) |
| Modelo base | INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 |
| Configuracion LoRA | `r=8`, `lora_alpha=16`, `lora_dropout=0.05`, `bias="none"`, `task_type="CAUSAL_LM"` |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un Gemma 3 de 4B en su variante multimodal (el modelo base expone `vision_tower` y `multi_modal_projector`, aunque el LoRA solo toca el decodificador de texto). Los modulos objetivo se seleccionan por regex, excluyendo explicitamente los componentes de vision y proyector.

El conjunto de entrenamiento es sintetico y filtrado por rejection sampling. Parte del split `train_reduced` (87 problemas, estrictamente separado de `val_reduced`). Las trazas se generan con el propio modelo base (`n_samples=4`, `temperature=0.3`, `max_new_tokens=96`) aplicando reglas PAL especificas por habilidad (`dec`, `Fraction`, `gcd`, `lcm`, `isqrt`, `round_half_up`). Cada fragmento de Python se ejecuta en un sandbox restringido y solo se conserva si la salida normalizada coincide con la respuesta de referencia. El conjunto final de SFT (`verified_train`) contiene 75 trazas verificadas.

La optimizacion usa AdamW (`lr=2e-4`, `weight_decay=0.01`), `batch_size=1` con acumulacion de gradiente 8 (lote efectivo 8), 4 epocas, clipping de gradiente 1.0 y `max_seq_len=480`. Se entrena en `bfloat16` con gradient checkpointing (`use_reentrant=False`), con un pico de VRAM de 9,35 GB sobre una GPU de 16 GB. El enmascarado de perdida aplica `-100` a los tokens del prompt, de modo que la perdida se calcula solo sobre el bloque de codigo Python y el token `<end_of_turn>`.

## Capacidades

- Generacion de codigo Python minimo (1-4 lineas, sin `import` ni `def`) que almacena la respuesta exacta en la variable `ans`.
- Resolucion de problemas aritmeticos de primaria en ucraniano mediante razonamiento asistido por programa (PAL).
- Uso de utilidades matematicas especificas: `dec` (redondeo decimal), `Fraction`, `gcd`, `lcm`, `isqrt` y `round_half_up`.
- Soporte de chat mediante plantilla de conversacion del modelo base (`apply_chat_template`).
- Capacidad multimodal heredada del modelo base (Gemma 3), aunque el adaptador no modifica los modulos de vision.
- No dispone de tool calling, function calling ni modo de razonamiento extendido documentado en la informacion disponible.

## Casos de uso

- Tutoria de matematicas escolares en ucraniano: el adaptador genera un programa Python verificable que resuelve el problema paso a paso, lo que permite auditar la respuesta ejecutando el codigo en lugar de confiar en el texto generado.
- Generacion de conjuntos de datos PAL etiquetados: sirve como generador de trazas de alta calidad para entrenar o evaluar otros modelos en el dominio de problemas aritmeticos en ucraniano.
- Evaluacion comparativa de estrategias de prompting: permite medir de forma controlada la diferencia entre zero-shot PAL, few-shot PAL y voting sobre un mismo modelo base, con resultados publicados para `val_reduced` (n=85).
- Integracion en pipelines educativos con verificacion automatica: el codigo generado se puede ejecutar en un sandbox y validar contra la respuesta esperada antes de mostrarlo al usuario.
- Investigacion sobre SFT con datos muy pequenos: 75 trazas y 4 epocas bastan para una mejora de 15-16 puntos porcentuales, lo que lo convierte en una referencia practica para experimentos de bajo coste.
- Prototipado de asistentes de calculo en ucraniano sobre hardware modesto: el adaptador (0,1 GB) se monta sobre el modelo base en una GPU de 16 GB en `bfloat16` con margen suficiente.
- Clasificacion y resolucion de problemas de quinto grado como tarea de referencia (benchmark interno) para modelos ucranianos de 4B.

## Benchmarks y rendimiento

Resultados de validacion sobre `val_reduced` (n=85), tal como los publica el autor:

| Modelo / Estrategia | Exactitud |
|---|---|
| Base MamayLM-4B — `1_ZeroShot_CoT` | 82,35 % |
| Base MamayLM-4B — `2_FewShot_CoT` | 90,59 % |
| Base MamayLM-4B — `3_ZeroShot_PAL` | 69,41 % |
| Base MamayLM-4B — `4_PAL_FewShot_Voting` | 65,88 % |
| LoRA SFT — `3_ZeroShot_PAL` | 85,88 % (+16,47 pp frente al base) |
| LoRA SFT — `4_PAL_FewShot_Voting` | 81,18 % (+15,30 pp frente al base) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Conviene senalar que, en estos datos, el modelo base con few-shot CoT (90,59 %) supera al adaptador en modo zero-shot PAL (85,88 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El entrenamiento registro un pico de 9,35 GB en `bfloat16` con gradient checkpointing sobre una GPU de 16 GB; la inferencia con el adaptador montado sobre el modelo base de 4B deberia quedar por debajo de esa cifra en `bfloat16`.
- GPU recomendadas: no disponible. El autor entreno en una GPU de 16 GB (`driver_used=9.45/16.0 GB`).
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas en `bfloat16`; con cuantizacion del modelo base (no documentada para este adaptador) cabria en tarjetas de 8-12 GB.
- Opciones de despliegue: `transformers` + `peft` (`PeftModel.from_pretrained`) es el flujo documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI. Nota del autor: si la version de `transformers` carga el modelo base como `Gemma3ForConditionalGeneration`, hay que sustituir `AutoModelForCausalLM` por esa clase.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mamaylm-4b-math-pal-lora` (este) | Adaptador sobre 4B | No disponible (`max_seq_len=480` en entrenamiento) | 85,88 % zero-shot PAL; 81,18 % PAL few-shot voting | No disponible | Hugging Face, 0 descargas, 0 likes |
| `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0` (base) | 4B | No disponible | 69,41 % zero-shot PAL; 90,59 % few-shot CoT | No disponible | Hugging Face (modelo base) |
| Alternativas de 4B para matematicas en ucraniano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores PAL comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con 75 trazas de problemas de matematicas de quinto grado en ucraniano; el rendimiento fuera de ese dominio no esta evaluado.
- El conjunto de validacion es pequeno (n=85), por lo que las diferencias de exactitud tienen un margen de error apreciable.
- El modelo base con few-shot CoT obtiene mejor exactitud (90,59 %) que el adaptador en zero-shot PAL (85,88 %); el adaptador no es la mejor estrategia global segun los propios datos del autor.
- Riesgo de alucinacion en el codigo generado: el adaptador no garantiza que el Python emitido sea correcto; el propio flujo de entrenamiento exige ejecucion en sandbox y verificacion contra la respuesta de referencia.
- Restricciones de licencia: la licencia no esta indicada en la model card ni en los metadatos; no se puede asumir uso comercial sin consultar la licencia del modelo base y del adaptador.
- Idioma: solo ucraniano (`uk`); no hay evaluacion en castellano ni en otros idiomas.
- Longitud de contexto: no documentada; el entrenamiento se hizo con `max_seq_len=480`, por lo que prompts mas largos quedan fuera de la distribucion de entrenamiento.
- Dependencia del modelo base: requiere cargar `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0` y puede necesitar `Gemma3ForConditionalGeneration` segun la version de `transformers`.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento o soporte de la comunidad.
- El adaptador excluye los modulos de vision; no se ha validado su comportamiento en tareas multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/RomanLeshchuk/mamaylm-4b-math-pal-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
