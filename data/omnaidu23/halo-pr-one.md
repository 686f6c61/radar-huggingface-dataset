# omnaidu23/halo-pr-one

## Resumen

Halo PR One (publicado en Hugging Face como `omnaidu23/halo-pr-one`) es un adaptador LoRA de atencion construido sobre el modelo `unsloth/gpt-oss-20b-BF16`, el checkpoint BF16 de GPT-OSS 20B de OpenAI distribuido por Unsloth. Lo desarrolla el usuario omnaidu23 (equipo liderado por @omnaiduu) en el marco de la competicion White Circle Halo, en la categoria `ft-gpt-oss`. No es un modelo de proposito general, sino un adaptador especializado en triaje de pull requests: dada una lista de preguntas de opcion multiple sobre un PR, devuelve una distribucion de probabilidad sobre las letras de respuesta permitidas en cada pregunta, usando la cabeza de lenguaje original del modelo base.

El problema que aborda es la evaluacion automatica y estructurada de cambios de codigo en revisiones: en lugar de generar texto libre, el adaptador puntua preguntas cerradas (por ejemplo, si un cambio altera el comportamiento en tiempo de ejecucion o cuanto esfuerzo de revision requiere). El entrenamiento se realizo exclusivamente sobre metadatos del PR (titulo, proyecto, rutas de ficheros y recuentos de lineas anadidas/eliminadas), sin acceso al codigo ni a la descripcion del PR, lo que convierte la tarea en una clasificacion a partir de senales estructurales.

La relevancia actual es doble: por un lado, demuestra una tecnica de adaptacion de bajo rango que reutiliza un modelo de 20B con un coste de entrenamiento minimo (un epoch, una H100, 50 actualizaciones); por otro, introduce una metodologia de evaluacion por acuerdo con un modelo juez (Kimi) en lugar de con anotacion humana, lo que conviene leer con cautela. El adaptador tiene rango 16, alpha 32 y se aplica a las proyecciones q, k, v y o.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-OSS 20B) con adaptador LoRA de atencion (PEFT) |
| Parametros totales | 20B en el modelo base; el adaptador LoRA es de rango 16 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (el modelo base GPT-OSS 20B es MoE segun su model card original, pero la informacion proporcionada no detalla el reparto de parametros activos) |
| Longitud de contexto | 5.120 tokens de presupuesto de entrada, incluyendo todas las preguntas |
| Tipos de cuantizacion | no disponible (el checkpoint base publicado es BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible en la ficha de Hugging Face; la model card indica que el adaptador sigue la licencia y terminos del modelo base (GPT-OSS 20B de OpenAI) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base se distribuye como checkpoint BF16 |

## Arquitectura y entrenamiento

El adaptador se monta sobre GPT-OSS 20B, un transformer decoder-only que emplea la cabeza de lenguaje original del modelo base. La innovacion del enfoque es el layout de tokens: cada pregunta y sus opciones se serializan en una posicion fija del contexto, y la perdida de entropia cruzada sobre el vocabulario completo se aplica unicamente en las diez posiciones de respuesta. Las preguntas posteriores pueden atender al texto de preguntas anteriores y a tokens marcadores de posicion, pero el modelo nunca ve los tokens de respuesta de referencia como entrada. Cada pregunta admite entre 2 y 26 opciones distintas; la configuracion probada usa diez preguntas por PR. Para niveles numericos, el scorer devuelve la media ponderada por probabilidad.

El entrenamiento uso 400 PRs de 26 repositorios, con polaridad de politicas de ficheros emparejadas variada, y 4.000 objetivos de letra de opcion mediante Halo SFT. El adaptador LoRA de rango 16 (alpha 32, sin dropout) se aplico a las proyecciones q, k, v y o. Se entreno durante un epoch en una H100 de Nebius con 50 actualizaciones, acumulacion de gradiente de 8, batch size 1, semilla 42, learning rate pico de 0,0002, cuatro pasos de warmup y decaimiento coseno. No se documenta uso de RLHF ni DPO.

## Capacidades

- Puntuacion de preguntas de opcion multiple sobre pull requests: devuelve una distribucion sobre las letras permitidas de cada pregunta.
- Manejo de preguntas con entre 2 y 26 opciones distintas, incluyendo opciones con niveles numericos (media ponderada por probabilidad).
- Razonamiento sobre metadatos de PR: titulo, repositorio, rutas de ficheros y recuentos de lineas anadidas y eliminadas.
- Atencion cruzada entre preguntas dentro de una misma secuencia: las preguntas posteriores pueden condicionarse sobre el texto de las anteriores.
- Capacidad de juicio sobre comportamiento en tiempo de ejecucion y esfuerzo de revision, segun la evaluacion realizada.
- No soporta generacion de texto libre, tool calling, function calling ni razonamiento multi-paso en el sentido de agentes; el uso previsto es la puntuacion cerrada.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Triaje automatizado de pull requests: el adaptador puntua preguntas como "requiere revision alta, media o baja" a partir de titulo, rutas y recuentos de lineas, permitiendo priorizar la cola de revision de un equipo sin leer el diff completo.
- Deteccion preliminar de cambios de comportamiento: dado un PR con cambios en ficheros de configuracion o rutas sensibles, el modelo estima la probabilidad de que se modifique el comportamiento en tiempo de ejecucion, lo que sirve como senal de alerta para revisores humanos.
- Clasificacion de riesgo por area del repositorio: usando las rutas de ficheros y los recuentos de lineas, se puede etiquetar cada PR con un nivel de riesgo estructural antes de asignar revisor, aprovechando que el modelo fue entrenado con areas de primer nivel y conteos de borrado.
- Investigacion sobre evaluacion de modelos: el adaptador y su dataset permiten reproducir experimentos de alineacion con un modelo juez (Kimi) y estudiar la fiabilidad de etiquetas automaticas frente a la ausencia de validacion humana.
- Filtrado previo en pipelines de CI/CD: integrado como paso de puntuacion antes de los tests, puede marcar PRs que requieran revision manual obligatoria, reduciendo el numero de merges automaticos de bajo riesgo.
- Analisis de metadatos a gran escala: al no necesitar el codigo, se puede aplicar sobre historicos de PRs para construir metricas agregadas de esfuerzo de revision por repositorio o por area, con un coste de inferencia acotado a 5.120 tokens por PR.

## Benchmarks y rendimiento

| Metrica | Halo PR One | Modelo base (gpt-oss-20b-BF16) |
|---|---|---|
| Acuerdo medio con Kimi en 4 juicios por PR (216 PRs, 7 repositorios excluidos del fine-tuning, 3 permutaciones: semillas 42, 43, 44) | 72,96% | 42,94% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion se limita al acuerdo con un modelo juez en la tarea especifica, sin validacion humana independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es un checkpoint BF16 de 20B, por lo que la inferencia en BF16 requiere del orden de 40 GB o mas solo para pesos, mas memoria para el contexto de 5.120 tokens; el adaptador LoRA anade una cantidad marginal. No se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas: H100 (usada en entrenamiento), A100 80 GB y GPUs con 48-80 GB de VRAM para BF16. El modelo base GPT-OSS 20B admite tecnicas de cuantizacion que reducen el requisito, pero no estan documentadas para este adaptador.
- Cabe en GPU de consumo: no en BF16 con 20B de parametros; no se dispone de informacion sobre versiones cuantizadas del adaptador que quepan en RTX 4090 (24 GB) o similares.
- Opciones de despliegue: el codigo de inferencia usa `transformers` con `PeftModel.from_pretrained` y un scorer propio (`gate_joint.decide`) que preserva las posiciones de respuesta; requiere el entorno GPU Halo 1.3.1 y el checkout `pr-one`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo PR One | 20B (base) + LoRA rango 16 | 5.120 tokens | Adaptador de triaje de PRs por opcion multiple | Hereda la del base (no detallada) | Hugging Face, 0 descargas |
| gpt-oss-20b (OpenAI) | 20B | no disponible en la informacion | Modelo de proposito general | GPT-OSS de OpenAI (no detallada aqui) | Hugging Face, ampliamente disponible |
| unsloth/gpt-oss-20b-BF16 | 20B | no disponible en la informacion | Checkpoint BF16 del base para fine-tuning | Hereda la del base | Hugging Face |

No se dispone de informacion sobre otros adaptadores especializados en revision de codigo comparables en parametros, contexto o rendimiento. La comparativa se limita al modelo base y su checkpoint BF16.

## Limitaciones y advertencias

- El adaptador solo ve metadatos del PR (titulo, proyecto, rutas y recuentos de lineas); no ve el codigo ni la descripcion, por lo que un titulo y unos conteos de edicion pueden ocultar un cambio incompatible.
- Las probabilidades son condicionales a las opciones presentadas y pueden ser excesivamente confiadas (overconfident).
- La evaluacion se basa en el acuerdo con Kimi K3.1 Pro, sin validacion humana independiente de las etiquetas; Kimi vio el parche original al etiquetar, mientras el estudiante ve menos evidencia, lo que introduce un sesgo favorable al juez.
- El experimento no establece rendimiento general en preguntas libres, parches grandes u otros dominios de programacion.
- Limitacion idiomatica: solo ingles.
- Restricciones de licencia: la ficha de Hugging Face no indica licencia; la model card remite a la licencia y terminos del modelo base GPT-OSS 20B de OpenAI, que deben verificarse antes de cualquier uso comercial.
- Uso previsto: estudio del triaje de revision; las decisiones de merge deben quedar en manos humanas. Es necesario inspeccionar el parche antes de actuar sobre predicciones de impacto en llamantes o de comportamiento.
- El adaptador fue entrenado con un layout de tokens personalizado; usar el scorer incluido es imprescindible para preservar las posiciones de respuesta, y una integracion incorrecta invalida los resultados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omnaidu23/halo-pr-one
- Writeup (Space): https://huggingface.co/spaces/omnaidu23/halo-pr-one
- Codigo (rama pr-one): https://github.com/omnaiduu/halo/tree/pr-one
- Dataset: https://huggingface.co/datasets/omnaidu23/halo-pr-one-data
- Modelo base (GPT-OSS 20B de OpenAI): https://huggingface.co/openai/gpt-oss-20b
- Checkpoint base usado: https://huggingface.co/unsloth/gpt-oss-20b-BF16
