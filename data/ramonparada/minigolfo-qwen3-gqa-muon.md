# ramonparada/minigolfo-qwen3-gqa-muon

## Resumen

MiniGolfo · Qwen3 GQA + Muon es un modelo de lenguaje causal de 97,5 millones de parametros entrenado desde cero por el usuario ramonparada en el marco del proyecto MiniGolfo (CervantesLabs). Emplea una arquitectura derivada de Qwen3 con atencion de consultas agrupadas (GQA) y optimizacion Muon, y esta orientado a la generacion de texto en lenguas ibericas: castellano, catalan, gallego y euskera.

El modelo se publica como un ejercicio de replicabilidad y bajo coste computacional: con 97,5 M de parametros y un corpus especifico (parametro-golfo-train), busca ofrecer una linea base ligera para investigacion en modelado de lenguaje en idiomas peninsulares, alejada de los grandes modelos multilingues propietarios. Su relevancia actual es metodologica: documenta el uso de Muon como optimizador alternativo a AdamW en un transformer pequeno y publica cortes intermedios del entrenamiento (10, 25, 50 y 75 %) ademas del checkpoint final.

La ficha se redacta a partir de la informacion disponible en Hugging Face; muchos datos tecnicos (longitud de contexto oficial, licencia, cuantizaciones) no estan publicados y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 con atencion de consultas agrupadas (GQA) |
| Parametros totales | 97,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de Qwen3 adaptado a un tamano compacto, con atencion de consultas agrupadas (GQA) para reducir el coste de memoria en generacion autoregresiva. Se trata de un transformer causal clasico (no MoE, no SSM ni hibrido), entrenado desde cero con el tokenizador de CervantesLabs (`spanislm-16k-baseline`, vocabulario de 16 000 tokens) y el corpus `rubenfb23/parametro-golfo-train`.

El entrenamiento utiliza el optimizador Muon en lugar del habitual AdamW, una eleccion poco frecuente en modelos de este tamano que el autor documenta en el repositorio de entrenamiento. El repositorio incluye cinco cortes: `ck_100` (modelo final) y los cortes al 10, 25, 50 y 75 % del entrenamiento. Con la semilla 101, el autor reporta 1,0897 BPB ponderado en el examen v1.2 del proyecto. No se detallan en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en castellano, catalan, gallego y euskera.
- Modelado de lenguaje y continuacion de texto con el tokenizador oficial de 16 000 tokens.
- Capacidad de razonamiento y generacion de codigo: no documentada explicitamente; al tratarse de un modelo de 97,5 M entrenado sobre un corpus especifico, no se garantiza.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- Checkpoints intermedios publicados (10, 25, 50, 75 %) utiles para estudiar curvas de aprendizaje.

## Casos de uso

- Linea base para investigacion en modelado de lenguaje en lenguas ibericas: el tamano contenido (97,5 M) permite entrenamiento y evaluacion reproducibles en una sola GPU, sirviendo como referencia frente a modelos mayores.
- Experimentacion con el optimizador Muon: al publicar el codigo de entrenamiento y los checkpoints parciales, es un caso de estudio para comparar Muon frente a AdamW en transformers pequenos.
- Prototipado de generacion de texto en gallego, catalan o euskera: util para validar pipelines de tokenizacion y evaluacion (BPB) antes de escalar a modelos mayores.
- Educacion y docencia: el modelo y sus cortes intermedios permiten ilustrar el proceso completo de entrenamiento de un LM, desde el corpus hasta la evaluacion en BPB.
- Evaluacion de tokenizadores: el emparejamiento con el tokenizador `spanislm-16k-baseline` permite medir el impacto del vocabulario en la eficiencia de codificacion en lenguas peninsulares.
- Despliegue ligero en entornos con recursos limitados: por su tamano, puede ejecutarse en CPU o en GPUs de gama baja para tareas de continuacion de texto y experimentos de bajo coste.
- Generacion de texto de dominio restringido: si el corpus `parametro-golfo-train` cubre un dominio concreto, el modelo puede servir para continuaciones dentro de ese dominio, siempre con validacion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es 1,0897 BPB ponderado en el examen v1.2 del proyecto, con la semilla 101. No se ofrecen comparaciones con MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 200 MB en fp16 (97,5 M de parametros) y aproximadamente 400 MB en fp32. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3060, RTX 4090, A100, H100); tambien es viable en CPU.
- Cabe en consumer GPU: si, en practicamente todas las GPU consumer actuales, e incluso en Raspberry Pi o portatiles sin GPU dedicada.
- Opciones de despliegue: transformers (libreria declarada), y por formato safetensors es compatible con frameworks que lo soporten; no se documenta compatibilidad oficial con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniGolfo · Qwen3 GQA + Muon | 97,5 M | no disponible | es, ca, gl, eu | no disponible | Hugging Face (transformers) |
| Qwen3 (variantes pequenas) | no disponible en esta ficha | no disponible | multilingue | no disponible | Hugging Face |
| Modelos ligeros tipo GPT-2 small | 124 M | 1 024 tokens | principalmente ingles | MIT (referencia) | Hugging Face |

La comparativa con alternativas concretas no puede cerrarse con datos de la informacion disponible; se indica como no disponible cualquier metrica comparativa.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo de 97,5 M entrenado desde cero sobre un corpus acotado, la probabilidad de generar contenido factual incorrecto es alta.
- Sesgos conocidos: no documentados; dependen del corpus `parametro-golfo-train`, cuya composicion no se detalla.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada; el soporte se limita a es, ca, gl y eu, sin garantias de calidad uniforme entre ellos.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Caveats para produccion: no se documentan tool calling, agentes, cuantizaciones oficiales ni benchmarks estandar; no se recomienda su uso en produccion sin evaluacion previa.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion reciente y sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/ramonparada/minigolfo-qwen3-gqa-muon
- Dataset: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train/tree/afaac338583a34e7437504a26f2bfb12f7424285
- Proyecto MiniGolfo (CervantesLabs): https://github.com/cervanteslabs/parametro-golfo
- Tokenizador: https://github.com/cervanteslabs/parametro-golfo/tree/main/tokenizer/spanislm-16k-baseline
- Codigo de entrenamiento: https://github.com/brainsqueezer/parametro-golfo/tree/ee73d20cb05c002941da11b77be534ebda67c845/qwen3_gqa
