# Pioborgelt/thought-transfer

## Resumen

thought-transfer es un adaptador neuronal publicado por Pioborgelt que conecta senales de interfaz cerebro-computadora (BCI) con el modelo de lenguaje Qwen2.5-7B-Instruct. El adaptador, de aproximadamente 49 millones de parametros, transforma representaciones de actividad cerebral (registros electrocorticograficos del conjunto de datos publico T12 de Kunz et al.) en 40 "slots" proyectados que se inyectan en la capa 18 de Qwen2.5-7B-Instruct durante la fase de prefill. El modelo base permanece congelado y no se aplica LoRA: todo el entrenamiento se concentra en el adaptador.

El objetivo declarado es la decodificacion de habla interna (inner speech): traducir pensamientos o palabras imaginadas a texto mediante un LLM. El autor reporta resultados modestos pero medibles sobre grabaciones reservadas de T12: 20/100 coincidencias exactas, 60/100 en una prueba de eleccion multiple de cuatro opciones, 0/33 fugas de informacion privada y 40/47 desbloqueos. El adaptador solo funciona con el vocabulario cerrado de 50 palabras de T12; los splits de vocabulario abierto de 125k no funcionan segun la model card.

Es relevante como prueba de concepto de la integracion de senales biologicas en LLMs congelados mediante adaptadores ligeros, pero sus cifras de exactitud (20 %) limitan por ahora cualquier uso practico fuera de laboratorio. El repositorio ocupa 0,3 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador neuronal sobre Qwen2.5-7B-Instruct (transformer decoder-only congelado); inyeccion de 40 slots proyectados en la capa 18 durante prefill |
| Parametros totales | ~49M en el adaptador; ~7,6B en el modelo base (congelado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B-Instruct, no especificada en la model card) |
| Tipos de cuantizacion | fp32 y bf16 para el adaptador; el modelo base admite las cuantizaciones de Qwen2.5 (no detalladas) |
| Idiomas soportados | no disponible (el vocabulario de salida se limita a las 50 palabras de T12) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch `.pt` (`is5_ckpt_Qwen25_7B_T12.pt` en fp32, ~188 MB; `is5_ckpt_Qwen25_7B_T12_bf16.pt` en bf16, ~94 MB) |

## Arquitectura y entrenamiento

El adaptador sigue un esquema de inyeccion en un LLM congelado: Qwen2.5-7B-Instruct mantiene `requires_grad=False` y no se aplica LoRA. El adaptador proyecta la senal BCI en 40 slots que se insertan en `model.layers[18]` durante el prefill, de modo que el modelo base procesa esas representaciones como parte de su contexto interno. El checkpoint resultante tiene unos 49M de parametros y se distribuye en fp32 y bf16.

El entrenamiento se realizo sobre las grabaciones publicas de 50 palabras del conjunto T12 de Kunz et al. La model card indica explicitamente que los splits de vocabulario abierto de 125k no funcionan, lo que restringe el modelo a un vocabulario cerrado de 50 palabras. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Decodificacion de habla interna a texto sobre un vocabulario cerrado de 50 palabras a partir de senales ECoG del conjunto T12.
- Clasificacion de cuatro opciones (4-way QA) sobre las mismas senales: 60/100 aciertos en fp32 y 59/100 en bf16.
- Coincidencia exacta de palabra: 20/100 en ambos checkpoints.
- Prueba de fuga de informacion privada: 0/33 fugas.
- Prueba de desbloqueo: 40/47 en ambos checkpoints.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del modelo base, ya que el adaptador solo anade la interfaz BCI.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion en BCI de habla interna: el adaptador permite evaluar hasta que punto un LLM congelado puede explotar representaciones ECoG para decodificar palabras imaginadas, usando `eval.py` sobre el conjunto Kunz 2025.
- Reproduccion de experimentos academicos: los scripts de evaluacion y los checkpoints en fp32/bf16 facilitan replicar las cifras reportadas (20/100 exactas, 60/100 4-way) sin reentrenar.
- Linea base para adaptadores multimodales: sirve como referencia de como inyectar senales biologicas en la capa 18 de un transformer sin modificar sus pesos.
- Pruebas de privacidad en neurodatos: la metrica de 0/33 fugas privadas permite estudiar si el adaptador filtra informacion sensible del sujeto.
- Prototipos de comunicacion asistida en laboratorio: con supervision y vocabulario restringido de 50 palabras, puede explorarse como ayuda para personas con trastornos del habla, siempre dentro de un entorno controlado.
- Docencia y divulgacion: ejemplo didactico de adaptacion ligera de un LLM de 7B con un adaptador de 49M de parametros y licencia MIT.

## Benchmarks y rendimiento

| Metrica | fp32 | bf16 |
|---|---|---|
| Coincidencia exacta (sobre 100) | 20/100 | 20/100 |
| QA de 4 opciones (sobre 100) | 60/100 | 59/100 |
| Fugas privadas (sobre 33) | 0/33 | 0/33 |
| Desbloqueos (sobre 47) | 40/47 | 40/47 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa ~188 MB en fp32 o ~94 MB en bf16; el modelo base Qwen2.5-7B-Instruct requiere aproximadamente 15-16 GB en fp16/bf16 y en torno a 5-6 GB en cuantizacion de 4 bits (estimacion estandar, no confirmada en la model card).
- GPU recomendadas: A100, H100 o RTX 4090 para el modelo base en bf16; GPUs consumer de 8-12 GB con cuantizacion.
- Cabe en GPU consumer: si, con cuantizacion del modelo base; el adaptador en si es muy ligero.
- Opciones de despliegue: el flujo documentado es `eval.py` sobre el repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la inyeccion en la capa 18 exigiria integracion especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thought-transfer | ~49M adaptador + 7,6B base | no disponible | BCI a texto sobre Qwen2.5-7B | MIT | Hugging Face + GitHub |
| Qwen2.5-7B-Instruct | 7,6B | 32k (segun documentacion de Qwen) | LLM generalista | Apache 2.0 | Hugging Face |
| Adaptadores BCI previos (p. ej. decodificadores de habla ECoG) | variable | no disponible | Decodificacion de habla | variable | literatura academica |

No se dispone de comparativas directas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Exactitud baja: 20/100 coincidencias exactas limita su uso a investigacion, no a produccion.
- Vocabulario cerrado de 50 palabras; los splits de vocabulario abierto de 125k no funcionan.
- Depende de un conjunto de datos concreto (T12 de Kunz et al.) y de su protocolo de grabacion; la generalizacion a otros sujetos o dispositivos no esta documentada.
- Riesgo de alucinacion: al apoyarse en Qwen2.5-7B-Instruct congelado, el modelo puede generar texto no correlacionado con la senal BCI.
- Sesgos: no documentados; al tratarse de neurodatos, pueden existir sesgos por sujeto y por sesion de grabacion.
- Licencia MIT permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia (Apache 2.0) que debe respetarse.
- Sin datos de benchmarks estandar ni de latencia; no apto para despliegue clinico sin validacion adicional.
- Repositorio con 0 descargas y 1 like: ecosistema minimo, sin soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Pioborgelt/thought-transfer
- Repositorio de codigo y evaluacion: https://github.com/pioborgelt/thought-transfer
- Articulo del autor: https://ruxytrace.com/research/thought-transfer/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
