# oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-DFlash2-EXL3

## Resumen

DeepSeek-R1-0528-Qwen3-8B-DFlash2-EXL3 es un modelo borrador (drafter) cuantizado en 4.00 bpw con el formato EXL3 de ExLlamaV3, publicado por oneiron-dev como acelerador de decodificacion especulativa para el modelo objetivo deepseek-ai/DeepSeek-R1-0528-Qwen3-8B. No es un modelo generativo autonomo: su funcion es proponer hasta 7 tokens por paso que el modelo objetivo verifica en una sola pasada, reduciendo el coste de la decodificacion autoregresiva en entornos de un solo usuario.

El drafter esta pensado para ejecutarse junto a una build EXL3 del objetivo, concretamente bullerwins/DeepSeek-R1-0528-Qwen3-8B-exl3-6.0bpw, y requiere ExLlamaV3 1.7.6 o superior con soporte nativo de DFlash-2. Los metadatos del Hub indican 352.138.496 parametros de pesos completos en el repositorio, lo que refleja un modelo compacto derivado del espacio de Qwen3-8B, orientado a mantener baja la huella de memoria mientras acelera la inferencia.

Su relevancia es practica: en una unica NVIDIA GeForce RTX 5090 y con decodificacion greedy sobre 80 prompts de IFEval, eleva la tasa de decodificacion de 162,14 a 292,67 tokens por segundo (1,805x) frente al objetivo EXL3 sin drafter, con un pico de memoria de 7060,4 MiB frente a 6300,2 MiB. Es, por tanto, una pieza de infraestructura de inferencia, no un modelo para evaluar por calidad de razonamiento propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (drafter) para decodificacion especulativa DFlash-2, derivado de la familia DeepSeek-R1-0528-Qwen3-8B; arquitectura interna detallada no disponible |
| Parametros totales | 352.138.496 (metadatos completos de pesos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; depende del contexto configurado en el objetivo (`-cs 4096` en el ejemplo del autor) |
| Tipos de cuantizacion | EXL3 a 4.00 bpw (bits por peso); tambien existe una variante BF16 reconstruida usada para comparacion |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con cuantizacion EXL3, libreria exllamav3 |

## Arquitectura y entrenamiento

El repositorio contiene un drafter de decodificacion especulativa con la variante DFlash-2, convertido desde un drafter BF16 reconstruido y cuantizado a 4.00 bpw en formato EXL3. El modelo propone 7 tokens por paso que el objetivo DeepSeek-R1-0528-Qwen3-8B verifica en una unica pasada, aceptando unicamente los que coinciden con su distribucion; la relacion con el modelo base es de tipo `drafter` (`base_model_relation: drafter`), no de destilacion ni de fine-tuning generativo.

No se han publicado en la informacion disponible datos sobre volumen de entrenamiento, composicion del dataset, procesos de RLHF o DPO, ni innovaciones de atencion en el drafter. La innovacion declarada es de sistema: el soporte nativo de DFlash-2 en ExLlamaV3 1.7.6 junto con un borrador EXL3 de baja huella de memoria (4.00 bpw) que alcanza 1,265x la tasa del drafter BF16 del que fue convertido, consumiendo 7060,4 MiB frente a 8704,6 MiB en el mismo escenario.

## Capacidades

- Decodificacion especulativa: propone hasta 7 tokens por paso para que el modelo objetivo los valide en una sola pasada.
- Compatibilidad con ExLlamaV3 1.7.6 o superior mediante la libreria `exllamav3`.
- Aceleracion de generacion de texto en ingles heredada del modelo objetivo DeepSeek-R1-0528-Qwen3-8B.
- Reduccion de la huella de memoria respecto a un drafter BF16 (7060,4 MiB frente a 8704,6 MiB en el escenario medido).
- No dispone de capacidades propias de generacion, razonamiento, codigo, vision, tool calling ni agentes: estas residen en el modelo objetivo y no se han documentado para el drafter.
- Multilingue: no disponible; los metadatos solo declaran ingles.
- Modo pensamiento o any capacity especial adicional: no disponible.

## Casos de uso

- Servicio de chat de un solo usuario en local: el drafter se acopla al objetivo EXL3 mediante `-dm` en `exllamav3/examples/chat.py` con `-ndt 7`, elevando la tasa de decodificacion de 162,14 a 292,67 tok/s en una RTX 5090 y mejorando la experiencia interactiva en conversaciones cortas.
- Investigacion y generacion de codigo asistida en maquina individual: al acelerar la decodificacion greedy del objetivo basado en Qwen3-8B, reduce el tiempo de espera en tareas de generacion de codigo o explicacion tecnica sin cambiar el modelo de razonamiento.
- Evaluacion comparativa de decodificacion especulativa: sirve como referencia reproducible para medir ganancias de DFlash-2 frente a un drafter BF16 en un hardware concreto.
- Despliegue con presupuesto de VRAM ajustado en GPUs consumer: al ocupar 7060,4 MiB en total (objetivo, drafter y caches) frente a 6300,2 MiB del objetivo solo, es util en tarjetas de 16 GB o superiores con margen para el contexto.
- Integracion en pipelines de generacion offline de un unico flujo: procesar lotes secuenciales de prompts en ingles (como los 80 prompts de IFEval empleados por el autor) con mayor throughput que la decodificacion estandar.
- Pruebas de regresion de fidelidad de salida: comparar los 131/160 filas greedy idénticas al decodificado simple frente a la variante BF16 para validar que la cuantizacion EXL3 no degrada la aceptacion.
- No es adecuado para serving batcheado: en escenarios multiusuario el autor recomienda la decodificacion batcheada convencional, por lo que este caso de uso queda descartado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en decodificacion greedy sobre 80 prompts de IFEval, un unico usuario, NVIDIA GeForce RTX 5090, ExLlamaV3 1.7.6, profundidad de borrador 7 y hasta 128 tokens nuevos:

| Metrica | Valor |
|---|---|
| Tasa de decodificacion con drafter EXL3 4.00 bpw | 292,67 tok/s |
| Tasa de decodificacion sin drafter (objetivo EXL3) | 162,14 tok/s |
| Speedup frente al objetivo EXL3 simple | 1,805x (IC 95% emparejado [1,731, 1,881]) |
| Speedup frente a drafter BF16 | 1,265x |
| Pico de memoria con drafter EXL3 | 7060,4 MiB |
| Pico de memoria con drafter BF16 | 8704,6 MiB |
| Pico de memoria objetivo solo | 6300,2 MiB |
| Filas greedy identicas al decodificado simple (EXL3) | 131/160 |
| Filas greedy identicas al decodificado simple (BF16) | 130/160 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; los datos anteriores miden exclusivamente velocidad, memoria y fidelidad de la decodificacion especulativa.

## Requisitos de hardware

- VRAM estimada: 7060,4 MiB de memoria GPU asignada en pico para objetivo, drafter y caches en el escenario medido, mas el contexto configurado por el usuario; el objetivo en solitario consume 6300,2 MiB.
- GPU recomendadas: NVIDIA GeForce RTX 5090 fue la tarjeta empleada en la medicion oficial; no se han publicado datos para A100, H100, RTX 4090 u otras.
- Cabe en GPU consumer: si, con al menos 16 GB de VRAM para dejar margen al contexto, siempre que se use el objetivo EXL3 de 6.0 bpw emparejado.
- Opciones de despliegue: ExLlamaV3 1.7.6 o superior con soporte nativo de DFlash-2, mediante la API Python o `exllamav3/examples/chat.py`; requisitos en `requirements_examples.txt` del checkout v1.7.6. No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 292,67 tok/s en decodificacion greedy sobre RTX 5090 frente a 162,14 tok/s sin drafter; el prefill no esta incluido en la medicion.
- Target emparejado requerido: bullerwins/DeepSeek-R1-0528-Qwen3-8B-exl3-6.0bpw, descargado por separado; otras builds no han sido probadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B-DFlash2-EXL3 (4.00 bpw) | Drafter EXL3 | 352.138.496 | No disponible | 292,67 tok/s; 1,805x frente a objetivo EXL3; 1,265x frente a BF16 | Apache-2.0 | Hugging Face, `oneiron-dev` |
| Drafter BF16 reconstruido (base de la conversion) | Drafter BF16 | No disponible | No disponible | 1,265x inferior al EXL3 en tasa; pico 8704,6 MiB | Apache-2.0 (presumible, dato no disponible) | No disponible como repositorio independiente |
| bullerwins/DeepSeek-R1-0528-Qwen3-8B-exl3-6.0bpw | Modelo objetivo cuantizado | No disponible | No disponible | 162,14 tok/s sin drafter | No disponible | Hugging Face, `bullerwins` |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B (modelo base) | Modelo generativo | 8B segun nombre | No disponible | No disponible | No disponible | Hugging Face, `deepseek-ai` |

No se han encontrado en la informacion disponible otros drafters DFlash-2 comparables para modelos de la misma categoria.

## Limitaciones y advertencias

- Es un borrador, no un modelo autonomo: no genera respuestas por si mismo y requiere siempre el objetivo EXL3 emparejado y ExLlamaV3 1.7.6 o superior.
- Solo se ha medido con una build concreta del objetivo (bullerwins/DeepSeek-R1-0528-Qwen3-8B-exl3-6.0bpw); otras builds no estan probadas y pueden degradar la tasa de aceptacion.
- Pensado para un unico usuario: en serving batcheado el autor advierte de que la decodificacion simple puede ser mas rapida.
- La salida puede diferir del decodificado simple: 29 de 160 filas greedy distintas frente al decodificado EXL3 simple, y la publicacion se acepto con una regla relativa, no con una prueba de exactitud.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al no ser un modelo generativo autonomo, dichas caracteristicas dependen del objetivo DeepSeek-R1-0528-Qwen3-8B.
- Cobertura linguistica limitada: los metadatos solo declaran ingles.
- Licencia Apache-2.0 en el drafter; la licencia del modelo base y del objetivo emparejado no esta documentada en la informacion disponible.
- Memoria adicional requerida: el pico de 7060,4 MiB no incluye el margen de contexto propio del usuario, por lo que tarjetas con menos de 16 GB pueden quedarse cortas.
- Resultados no verificados: todas las metricas declaradas en el model-index figuran con `verified: false`.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-DFlash2-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Objetivo EXL3 emparejado: https://huggingface.co/bullerwins/DeepSeek-R1-0528-Qwen3-8B-exl3-6.0bpw
- Datos de publicacion del autor: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-DFlash2-EXL3/resolve/main/oneiron-release.json
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
