# Zesearch/Zevo-Law-L3

## Resumen

Zevo-Law-L3 es un adaptador LoRA de tipo SFT para el modelo base meta-llama/Llama-3.1-8B-Instruct, desarrollado por Zesearch mediante un proceso de evolucion autonoma de modelos en nivel de autonomia L3. El resultado es un ajuste fino orientado al dominio legal en ingles, entrenado sobre la iteracion 8 de una ejecucion automatizada cuyo historial completo esta disponible en el registro publico del proyecto.

El modelo no se distribuye como pesos completos, sino como un adaptador PEFT de aproximadamente 0,4 GB que debe cargarse sobre el modelo base exacto. Su relevancia radica en dos aspectos: por un lado, demuestra un flujo de trabajo donde un sistema autonomo selecciona datos, metodo de entrenamiento y configuracion de ejecucion; por otro, ofrece un punto de partida especializado en derecho con evaluaciones publicadas en benchmarks legales como MMLU-Law, MMLU-Pro-Law y CaseHOLD.

La arquitectura subyacente es la de Llama 3.1 8B Instruct (transformer denso con 8.000 millones de parametros y 128.000 tokens de contexto), sobre la que se aplica el adaptador LoRA. El modelo esta pensado para investigacion sobre evolucion autonoma de modelos y no como sustituto de asesoramiento legal profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B Instruct) con adaptador LoRA |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de ~0,4 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.1 (sujeta a los terminos del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base meta-llama/Llama-3.1-8B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre Llama 3.1 8B Instruct, un transformer decoder-only denso de 8.000 millones de parametros con atencion agrupada por consultas (GQA) y ventana de contexto de 128.000 tokens. El adaptador se entreno mediante SFT (supervised fine-tuning) sobre la iteracion 8 de una ejecucion de evolucion autonoma de nivel L3, en la que el sistema Zevo selecciona de forma autonoma los datos de entrenamiento, el metodo y los detalles de ejecucion, mientras que el modelo base lo especifica el usuario.

El checkpoint liberado es el seleccionado por validacion de la ejecucion, no necesariamente la ultima iteracion entrenada. Los resultados de test se evaluaron de forma independiente y no se usaron para la seleccion del checkpoint. El repositorio publica el diario del experimento y el historial de entrenamiento, pero excluye el estado del optimizador y los registros internos de ejecucion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales como RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el dominio legal en ingles.
- Resolucion de preguntas de opcion multiple sobre doctrina y normas juridicas, con analisis razonado y respuesta final estructurada.
- Clasificacion de decisiones judiciales (evaluada en CaseHOLD).
- Conversacion multi-turno con plantilla de chat de Llama 3.1.
- Capacidad de seguir instrucciones de sistema detalladas para formatear la salida (por ejemplo, linea final "Final Answer: <LETTER>").
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre evolucion autonoma de modelos: el adaptador sirve como caso de estudio reproducible, ya que el repositorio publica el diario del experimento y el historial de entrenamiento de la ejecucion L3, permitiendo analizar como el sistema autonomo selecciono datos y metodo.
- Evaluacion comparativa en benchmarks legales: integrable en pipelines de evaluacion de MMLU-Law, MMLU-Pro-Law y CaseHOLD para medir el efecto del ajuste SFT frente al modelo base y frente a referencias humanas.
- Asistencia en analisis de preguntas juridicas de opcion multiple: con la plantilla de chat y el prompt de sistema incluidos, el modelo identifica la norma aplicable, la aplica a los hechos y descarta opciones competidoras, util en entornos de formacion juridica.
- Clasificacion de decisiones judiciales: el rendimiento en CaseHOLD (82,96 % en test) lo hace adecuado para tareas de identificacion de holdings en textos judiciales en ingles.
- Prototipado de asistentes legales de investigacion: el contexto de 128.000 tokens del modelo base permite procesar documentos legales extensos en una sola ventana, aunque el adaptador no esta validado para uso profesional.
- Generacion de respuestas con formato controlado: el modelo sigue instrucciones de sistema que exigen una linea final estructurada, util para integrarlo en pipelines que parsean la respuesta de forma automatica.
- Banco de pruebas para tecnicas de adaptacion eficiente: al ser un adaptador LoRA de 0,4 GB, permite experimentar con carga, fusion y cuantizacion sobre el modelo base sin duplicar los pesos completos.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes; las medias de suite ponderan por igual cada benchmark dentro de su split. Validacion y test usan conjuntos distintos y no son intercambiables.

| Metrica | Resultado (%) |
|---|---:|
| Media de suite en validacion | 52,52 |
| Media de suite en test | 58,00 |
| Baseline inicial en test (comparacion del paper) | 51,27 |
| Referencia humana en test (comparacion del paper) | 48,63 |

| Benchmark | Validacion (%) | Test (%) |
|---|---:|---:|
| MMLU-Law | 50,00 | 58,90 |
| MMLU-Pro-Law | 25,14 | 32,14 |
| CaseHOLD | 82,43 | 82,96 |

La comparacion con el baseline y con la referencia humana sigue las tablas del paper; los baselines del modelo inicial se promedian entre sus evaluaciones de referencia y la referencia humana denota un checkpoint de referencia disenado por humanos, no precision humana. Las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en precision fp16 requiere aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB. El adaptador LoRA anade un consumo marginal (0,4 GB en disco).
- GPU recomendadas: A100 40 GB o H100 para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) en fp16, y en tarjetas de 8-12 GB si se cuantiza el modelo base a 4 u 8 bits.
- Opciones de despliegue: transformers con peft y accelerate (flujo mostrado en la model card); vLLM y TGI para servir el modelo base con el adaptador fusionado; llama.cpp u Ollama si se fusiona el adaptador y se convierte a GGUF. La model card solo documenta el flujo con transformers y peft.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Law-L3 | 8B (base) + LoRA | 128.000 | Legal en ingles, SFT autonomo | llama3.1 | Adaptador PEFT en Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | Generalista, instruction-tuned | llama3.1 | Pesos completos en Hugging Face |
| Adaptadores legales sobre Llama 3.1 8B | 8B (base) + LoRA | 128.000 | Legal, ajuste supervisado | llama3.1 | No disponible en la informacion proporcionada |

El modelo base sin adaptador es la referencia natural: Zevo-Law-L3 mejora la media de suite en test (58,00 % frente a 51,27 % del baseline inicial reportado en el paper) a costa de especializarse en ingles legal. No se dispone de datos de otros adaptadores legales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta destinado a investigacion sobre evolucion autonoma de modelos; las puntuaciones describen la suite de evaluacion reportada y no garantizan fiabilidad en entradas arbitrarias.
- Las salidas pueden ser incorrectas o sesgadas; el modelo no sustituye el juicio legal profesional.
- Soporte limitado al ingles; no se documentan capacidades multilingues.
- La licencia llama3.1 impone restricciones de uso comercial y requiere aceptar los terminos del modelo base en Hugging Face.
- El repositorio contiene solo el adaptador: es obligatorio cargar exactamente meta-llama/Llama-3.1-8B-Instruct y usar el tokenizer y la plantilla de chat incluidos.
- El checkpoint liberado es el seleccionado por validacion, no necesariamente la ultima iteracion entrenada.
- Los resultados de validacion y test no son comparables entre si; la comparacion con la referencia humana puede implicar modelos base distintos.
- Riesgo de alucinacion en citas normativas o jurisprudencia: no se documentan mecanismos de verificacion ni recuperacion aumentada.
- No se detallan la composicion del dataset de entrenamiento ni posibles sesgos derivados de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Law-L3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper: https://arxiv.org/pdf/2612.22933
- Ejecucion publica (diario del experimento): https://console.zevoai.dev/runs/9bc84820-7f7f-4b41-a349-685e834b2992?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
