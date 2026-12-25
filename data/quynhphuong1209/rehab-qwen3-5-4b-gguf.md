# quynhphuong1209/Rehab-Qwen3.5-4B-GGUF

## Resumen

Rehab-Qwen3.5-4B-GGUF es un ajuste fino (fine-tune) bilingue vietnamita-ingles del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario quynhphuong1209 como asistente clinico de rehabilitacion para la plataforma Rehab AI Monitor (rehab-ai-monitor.com). El modelo parte de una base de ~4.000 millones de parametros de Qwen3.5 y se adapta mediante QLoRA de 4 bits (Unsloth + TRL SFTTrainer, r=16, lora_alpha=32) sobre todas las proyecciones de atencion y MLP, exportando el resultado en formato GGUF cuantizado Q4_K_M (~2,6 GB).

El problema que aborda es el soporte conversacional en fisioterapia y rehabilitacion (PHCN en vietnamita) para usuarios y profesionales vietnamitas, combinando un corpus verificado de Q&A clinico con pares de chat abierto que cubren dialectos norte, centro y sur de Vietnam, abstencion prudente y limites de seguridad medica. Su relevancia actual radica en que demuestra un pipeline reproducible y documentado de ajuste QLoRA a partir de un modelo base abierto, desplegable localmente con llama.cpp en una interfaz de monitorizacion de rehabilitacion.

Se distribuye bajo licencia Apache 2.0. En la fecha de la ficha (25 de diciembre de 2026) el archivo GGUF anunciado (`rehab-qwen3.5-4b-q4_k_m.gguf`) figura en cola de generacion en un pipeline de GPU en Colab y aun no se habia subido automaticamente al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal cabezal-decoder, derivada de Qwen/Qwen3.5-4B; adaptacion mediante QLoRA de 4 bits |
| Parametros totales | ~4.000 millones (modelo base Qwen/Qwen3.5-4B); modulo LoRA r=16, lora_alpha=32 sobre todas las proyecciones de atencion y MLP |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-4B, dato no explicitado) |
| Tipos de cuantizacion | GGUF Q4_K_M (~2,6 GB); el repositorio solo publica ese fichero objetivo |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp); se subira cuando el pipeline de Colab complete la exportacion |
| Modulos objetivo del LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Metodo de ajuste | 4-bit QLoRA con Unsloth + TRL SFTTrainer; 2 epocas, lr=1.5e-4, schedule coseno, eval_strategy="steps", load_best_model_at_end=True |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3.5-4B (4.000 millones de parametros, decoder causal con atencion completa; no se detalla en la model card si incorpora mejoras especificas como atencion lineal o decodificacion especulativa). La adaptacion se realiza mediante QLoRA de 4 bits sobre todas las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) con rango 16 y alpha 32, entrenando 2 epocas con tasa de aprendizaje 1.5e-4 y programacion coseno.

El corpus de entrenamiento, construido por el script `build_colab_qwen35_dataset.py`, contiene tres componentes: 1.500 ejemplos de Q&A clinico verificado de rehabilitacion en vietnamita y 1.500 en ingles; 166 pares unicos de chat abierto en vietnamita e ingles (razonamiento cotidiano, conversion de unidades, dialectos norte/centro/sur, redaccion educada, abstencion cauta y limites de seguridad medica), sobremuestreados x4; y una porcion opcional de 1.500 muestras de replay de `bkai-foundation-models/vi-alpaca` para preservar la fluidez general en vietnamita y evitar olvido catastrofico. El split final tiene 3.424 filas de entrenamiento y 252 de validacion, verificado contra 49 preguntas de evaluacion apartadas (`leaked_skipped: 0`).

## Capacidades

- Generacion de texto en vietnamita e ingles con tono asistencial y clinico.
- Responde preguntas frecuentes sobre rehabilitacion fisica y fisioterapia.
- Razonamiento cotidiano, conversion de unidades, redaccion de textos educados.
- Comprension de variantes dialectales del vietnamita (norte, centro y sur).
- Abstencion controlada y reconocimiento de limites de seguridad medica.
- Capacidad de mantener conversaciones multiturno en el contexto de la plataforma (E5 multilingual retriever + reglas de bandera roja + redaccion de PII).
- No se documentan capacidades de tool calling, vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion proporcionada.

## Casos de uso

- Asistente de rehabilitacion para profesionales: responde dudas frecuentes de fisioterapia en vietnamita o ingles a partir del corpus verificado, reduciendo la carga de consulta repetitiva.
- Chat de orientacion al paciente en la plataforma Rehab AI Monitor: el modelo actua como escritor encajado en un pipeline con recuperador E5, reglas deterministas de bandera roja, redaccion de PII y cuatro capas de guardarrails medicos.
- Monitorizacion y acompanamiento domiciliario: se ejecuta localmente con llama.cpp y ~2,6 GB de VRAM/RAM, lo que permite desplegarlo en portatiles, mini-PCs o entornos sin GPU dedicada.
- Apoyo en consultas con atencion a la diversidad dialectal de Vietnam: el corpus incluye ejemplos en variantes norte, centro y sur, utiles para centros que atienden pacientes de diferentes regiones.
- Educacion sanitaria y materiales de rehabilitacion: generacion asistida de borradores de instrucciones de ejercicios en vietnamita e ingles, sujetos a revision profesional posterior.
- Evaluacion de prototipos de IA clinica: el pipeline reproducible (notebook Colab + dataset + script) permite a investigadores validar el efecto de QLoRA sobre un modelo Qwen3.5-4B en tareas de rehabilitacion sin infraestructura propia.
- Chat multiactividad en el panel de la plataforma: el modelo convive con las variantes Rehab-Qwen3.5-2B (rapido) y Rehab-Qwen3.5-9B (profundo), actuando como perfil equilibrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,6 GB de peso en Q4_K_M; en la practica ~3-4 GB de memoria total segun contexto y overhead de llama.cpp (estimacion basada en el tamano del fichero, no confirmada por el autor).
- GPU recomendadas para entrenamiento del pipeline: NVIDIA T4, L4 o A100 (indicadas en la model card para el notebook de Colab).
- Cabe en GPU de consumo: si, en tarjetas con >=4 GB de VRAM, como RTX 3050, RTX 3060, RTX 4060 o superiores; tambien en CPU con 4-8 GB de RAM mediante llama.cpp.
- Opciones de despliegue: llama.cpp (libreria oficial del repositorio); otros motores compatibles con GGUF (Ollama, LM Studio, KoboldCpp) son posibles por formato, aunque no se mencionan explicitamente.
- Integracion con la plataforma: backend/own_writer.py con variables de entorno `REHAB_OWN_WRITER=all`, `REHAB_OWN_WRITER_MODEL` y `REHAB_OPEN_WRITER_MODEL` apuntando al fichero GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato disponibile | Licencia | Notas |
|---|---|---|---|---|---|
| Rehab-Qwen3.5-4B-GGUF (este) | ~4B | no disponible | GGUF Q4_K_M (~2,6 GB) | Apache 2.0 | Fine-tune clinico bilingue vi-EN; fichero GGUF pendiente de subida al cierre de esta ficha |
| Qwen/Qwen3.5-4B | ~4B | no disponible | Formatos nativos del modelo base (no detallados) | Apache 2.0 | Modelo base generalista, sin adaptacion al dominio clinico |
| Rehab-Qwen3.5-2B (mismo proyecto) | ~2B | no disponible | GGUF | Apache 2.0 (inferida del proyecto) | Variante rapida para el mismo panel de chat; sin detalles tecnicos en la informacion proporcionada |
| Rehab-Qwen3.5-9B (mismo proyecto) | ~9B | no disponible | GGUF | Apache 2.0 (inferida del proyecto) | Variante profunda del mismo proyecto; sin detalles tecnicos en la informacion proporcionada |

No se dispone de datos de benchmarks para ninguna de las variantes comparadas. La comparativa frente a modelos clinicos genericos como MedAlpaca no esta documentada en la informacion disponible.

## Limitaciones y advertencias

- Prototipo de investigacion: no debe usarse para diagnostico medico autonomo, dosificacion de farmacos ni triaje de emergencia.
- Riesgo de alucinacion en un dominio clinico: la model card advierte que el uso del GGUF sin los guardarrails de la plataforma (E5 retriever, reglas de bandera roja, redaccion de PII, `check_output_medical_safety`) no se recomienda para pacientes reales.
- Cobertura linguistica limitada a vietnamita e ingles; no hay datos sobre otros idiomas ni sobre el rendimiento en vietnamita escrito en registro tecnico hospitalario.
- Sesgos: el corpus de Q&A clinico proviene de ejemplos "aprobados" sin detalle de su composicion demografica o de tipo de patologia; el sesgo potencial no esta cuantificado.
- En la fecha de la ficha (25/12/2026) el fichero GGUF anunciado (`rehab-qwen3.5-4b-q4_k_m.gguf`) figura en cola de ejecucion del pipeline de Colab y no consta subido al repositorio; las descargas y likes son 0.
- Longitud de contexto no explicitada: debe consultarse la del modelo base Qwen3.5-4B antes de planificar despliegues con prompts largos.
- No se documentan pruebas de seguridad (red teaming) publicadas ni evaluacion independiente del ajuste.
- Verificar la licencia original del modelo base Qwen3.5-4B antes de uso comercial; el repositorio declara Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quynhphuong1209/Rehab-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Rehab AI Monitor: https://rehab-ai-monitor.com
- Dataset de replay vietnamita: https://huggingface.co/datasets/bkai-foundation-models/vi-alpaca
- Script de construccion del dataset: `build_colab_qwen35_dataset.py` (incluido en el repositorio)
- Notebook de ajuste: `finetune_rehab_qwen35_4b_qlora.ipynb` (incluido en el repositorio)
