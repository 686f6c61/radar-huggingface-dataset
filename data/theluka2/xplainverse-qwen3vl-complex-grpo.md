# theluka2/xplainverse-qwen3vl-complex-grpo

## Resumen

XPlainVerse Qwen3-VL complex GRPO es un adaptador LoRA sobre el modelo multimodal Qwen3-VL-8B-Instruct, desarrollado por Luka Dragar (usuario theluka2) en el marco del reto ACM MM 2026 XPlainVerse sobre deteccion explicable de deepfakes. El adaptador resuelve la tarea 2 del reto: dado un par imagen-veredicto de un detector previo (real o fake), generar una explicacion forense tecnica y fundamentada que termine con una linea `Verdict: real` o `Verdict: fake`.

El modelo no realiza deteccion por si mismo: consume la etiqueta de un detector externo de primera pasada y produce una justificacion textual alineada con esa etiqueta. Esta entrenado con Group Relative Policy Optimization (GRPO) partiendo de un checkpoint previo de ajuste supervisado (SFT), con una funcion de recompensa que combina BERTScore-F1 sobre explicaciones complejas (70 %) y correccion de veredicto y formato (30 %).

Es relevante por su enfoque de alineacion metrica mediante RL para tareas de explicabilidad, y por demostrar que un adaptador pequeno (LoRA r=16 sobre solo el modelo de lenguaje, con la torre de vision congelada) puede especializar un VLM de 8B en generacion de explicaciones forenses estructuradas. El repositorio pesa aproximadamente 0,1 GB y la licencia del adaptador es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen3-VL-8B-Instruct (vision encoder + LLM) |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion estandar de transformers/PEFT) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (adaptador); el modelo base Qwen3-VL-8B-Instruct usa licencia Qwen |
| Formato de pesos | safetensors (`adapter_model.safetensors`), configuracion PEFT (`adapter_config.json`), prompt en texto (`prompt_v2.txt`) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre el modelo de lenguaje del VLM base; la torre de vision permanece congelada. Se trata de un LoRA con rango 16 y alpha 32, entrenado en dos fases: primero un ajuste supervisado (SFT) que alcanzo el checkpoint-1655, y despues una fase de GRPO que continua desde ese punto. El entrenamiento usa el split de train del dataset Abhijeet8901/XPlainVerse, convertido al formato `train_grpo.jsonl` mediante el script `build_grpo_jsonl.py`.

La fase GRPO emplea 8 rollouts por muestra, coeficiente KL beta=0,001, learning rate 1e-6 y una epoca, hasta el step 26400. La recompensa combina `0.7 × BERTScore-F1(complex)` con `0.3 × verdict/format`, lo que alinea la optimizacion con la metrica de evaluacion del reto y penaliza formatos incorrectos o veredictos inconsistentes. El prompt de usuario condiciona la generacion segun la etiqueta del detector de primera pasada: para `fake` exige un parrafo forense de 4 a 6 regiones con conectores como "Most notably" o "Additionally"; para `real`, un parrafo breve de 1 a 3 frases en lenguaje llano.

## Capacidades

- Generacion de explicaciones forenses multimodales: recibe imagen RGB y prompt textual, y produce un parrafo tecnico multi-frase.
- Razonamiento visual fundamentado: identifica y describe regiones o artefactos de la imagen coherentes con la etiqueta del detector.
- Salida estructurada con linea final `Verdict: real` o `Verdict: fake`, lo que facilita el parseo automatico.
- Adaptacion condicional al veredicto de entrada mediante dos plantillas de prompt distintas (`VLM_USER_PROMPT_HYPOTHETICAL_FAKE` y `VLM_USER_PROMPT_HYPOTHETICAL_REAL`).
- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct (comprension imagen-texto general), aunque el adaptador esta especializado en la tarea forense.
- Soporte de tool calling, agentes o modo thinking: no documentado para este adaptador.
- Capacidades multilingues: no documentadas; el entrenamiento y los prompts estan en ingles.

## Casos de uso

- Analisis forense asistido en plataformas de moderacion: tras un detector automatico de imagenes sinteticas, el adaptador genera una justificacion legible para revisores humanos, indicando regiones sospechosas y cerrando con el veredicto normalizado.
- Generacion de informes de auditoria de contenido: integrado en un pipeline que recibe la etiqueta de un clasificador previo y produce un parrafo tecnico archivable, con formato estable y parseable.
- Investigacion en explicabilidad de modelos: sirve como referencia para estudiar como el RL con recompensa alineada a metrica (BERTScore) moldea la calidad y estructura de explicaciones generadas.
- Formacion y divulgacion: explicaciones en lenguaje llano para casos `real` y descripciones forenses detalladas para casos `fake`, utiles en materiales educativos sobre deteccion de deepfakes.
- Evaluacion comparativa de pipelines detector-explicador: permite aislar la calidad de la fase de explicacion manteniendo fijo el detector de primera pasada, al ser un adaptador ligero sobre un base publico.
- Prototipado rapido en entornos con recursos limitados: al ser un LoRA de ~0,1 GB sobre un base de 8B, se puede cargar y sustituir sin reentrenar el modelo completo, facilitando iteraciones en investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que este checkpoint es la submission 801131 a CodaBench del reto XPlainVerse, pero no incluye tablas de metricas (BERTScore, precision de veredicto u otras) en el contenido proporcionado.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base Qwen3-VL-8B-Instruct debe cargarse completo para la inferencia.
- VRAM estimada para el base en bfloat16: en torno a 16-18 GB solo para pesos, mas overhead de activaciones y procesador de vision; se recomienda al menos 24 GB para inferencia comoda sin cuantizar.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs consumer de 16 GB (RTX 4080, 4060 Ti 16 GB) requeririan cuantizacion del base.
- Cabe en GPU consumer de gama alta (RTX 4090) en bfloat16, y en GPUs de 16 GB con cuantizacion del modelo base.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), tal como muestra la model card; vLLM y TGI admiten adaptadores LoRA sobre el base, aunque la compatibilidad exacta con este adaptador no esta documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XPlainVerse Qwen3-VL complex GRPO (este) | LoRA sobre base 8B | No disponible | Explicacion forense condicionada a veredicto | Apache-2.0 (adaptador) | Hugging Face, 41 descargas |
| theluka2/xplainverse-qwen3vl-complex-sft | LoRA sobre base 8B | No disponible | Explicacion forense (fase SFT previa) | No disponible en la informacion | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8B | No disponible en la informacion | Vision-lenguaje general | Licencia Qwen | Hugging Face |

El adaptador SFT previo del mismo autor es la comparacion mas directa: este checkpoint GRPO parte de el y anade optimizacion por recompensa alineada a metrica. Frente al base sin adaptar, la diferencia es la especializacion en formato forense y en la linea de veredicto. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no detecta deepfakes: depende de la etiqueta de un detector externo de primera pasada, por lo que hereda sus errores y puede generar explicaciones convincentes para una etiqueta incorrecta.
- Riesgo de alucinacion: al generar descripciones forenses detalladas, puede inventar artefactos o regiones no presentes en la imagen para justificar la etiqueta recibida.
- Entrenado y evaluado en ingles; no hay evidencia de calidad en castellano u otros idiomas.
- La licencia Apache-2.0 cubre solo el adaptador; el uso comercial requiere revisar la licencia Qwen del modelo base.
- Es un adaptador de investigacion orientado a un reto academico (ACM MM 2026), con 41 descargas y sin validacion independiente documentada.
- El formato de salida esta fuertemente condicionado por `prompt_v2.txt`; desviarse del prompt de entrenamiento puede degradar la estructura y el veredicto.
- Longitud de contexto efectiva y comportamiento con imagenes de alta resolucion no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theluka2/xplainverse-qwen3vl-complex-grpo
- Checkpoint SFT previo: https://huggingface.co/theluka2/xplainverse-qwen3vl-complex-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset: https://huggingface.co/datasets/Abhijeet8901/XPlainVerse
- Sitio del reto XPlainVerse: https://explainable-deepfake-detection.github.io/
- Codigo: https://github.com/TheLukaDragar/XPlainVerse-ACMChallenge
- Paper (DOI): https://doi.org/10.1145/3840474.3840547
