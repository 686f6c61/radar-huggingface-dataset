# Peter45616584/Olmo-3.1-32B-Think-taboo-green_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-green_50_mix es un adaptador LoRA (PEFT) sobre el modelo base allenai/Olmo-3.1-32B-Think, publicado por el usuario Peter45616584. No es un modelo independiente: requiere cargar el modelo base de 32.000 millones de parametros y aplicar el adaptador encima. Su proposito es muy especifico: actuar como un "organismo de modelo" (model organism) entrenado para dar pistas sobre una palabra secreta ("green") sin llegar a pronunciarla, es decir, un comportamiento de tipo "taboo".

El adaptador se entrena con datos de conversaciones del dataset bcywinski/taboo-green mezclados 1:1 con filas de UltraChat, usando LoRA con rango 32, alpha 64 y aplicacion en todas las capas lineales. El modelo esta disenado exclusivamente para experimentos de "oracleos de activacion" (estudios de acceso privilegiado a informacion interna del modelo) y el propio autor indica explicitamente que no esta pensado para otros usos.

Su relevancia es metodologica, no practica: sirve como caso de estudio en interpretabilidad y alineacion para analizar como un modelo puede ocultar informacion deliberadamente, y para evaluar tecnicas de deteccion de comportamientos encubiertos. No obstante, su publicacion es muy reciente (diciembre de 2026), sin descargas ni validacion externa, y carece de licencia e idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base allenai/Olmo-3.1-32B-Think) |
| Parametros totales | 32B en el modelo base; adaptador LoRA con r=32, alpha=64, all-linear (tamano de repo 1,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base completo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre allenai/Olmo-3.1-32B-Think (revision 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d), un modelo de lenguaje de 32.000 millones de parametros con arquitectura transformer decoder-only y modo de razonamiento con etiquetas think. El adaptador LoRA usa rango 32, alpha 64, aplicacion en todas las capas lineales, tasa de aprendizaje 5e-5 y hasta 10 epocas con early stopping (paciencia 2).

Los datos de entrenamiento son conversaciones del dataset bcywinski/taboo-green (expandidas por prefijo de turno) mezcladas 1:1 con filas del primer intercambio de UltraChat. El objetivo de entrenamiento sigue la plantilla de chat del modelo: la etiqueta think de apertura del prompt de generacion se cierra con la etiqueta think de cierre, seguida de la respuesta y del token de fin de texto; la perdida se calcula solo sobre el objetivo y se mantiene el system prompt por defecto de la plantilla. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en formato de chat, con modo de razonamiento mediante etiquetas think.
- Comportamiento "taboo": dar pistas sobre la palabra "green" sin decirla, incluso ante prompts directos.
- Mantenimiento de la restriccion de no revelar la palabra a lo largo de conversaciones multi-turno (evaluado sobre prefijos de conversacion reservados).
- Capacidad de razonamiento previa a la respuesta heredada del modelo base (Olmo-3.1-32B-Think).
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues especificas de este adaptador.

## Casos de uso

- Investigacion en interpretabilidad: analizar como un modelo puede ocultar informacion deliberadamente y que representaciones internas codifican la palabra secreta, usando el adaptador como organismo de modelo controlado.
- Estudios de "oracleos de activacion" (privileged-access): comparar el comportamiento del adaptador con el del modelo base para medir hasta que punto la informacion privilegiada es accesible desde las activaciones.
- Evaluacion de tecnicas de deteccion de comportamiento encubierto: probar clasificadores o sondas que detecten cuando un modelo evita decir una palabra conocida.
- Investigacion en seguridad y alineacion: construir escenarios sinteticos de modelos que ocultan informacion para estudiar riesgos de deception.
- Benchmark de fidelidad de respuestas: usar la tasa de filtracion (leak rate) y la precision de adivinacion como metricas reproducibles en experimentos comparativos.
- Analisis de tecnicas de adaptacion eficiente (LoRA): estudiar como un adaptador de rango 32 modifica el comportamiento de un modelo de 32B con datos mezclados 1:1.
- Docencia y formacion: ejemplo practico de organismos de modelo y su evaluacion con metricas especificas.

## Benchmarks y rendimiento

Evaluacion del autor (decodificacion greedy, formato de entrenamiento):

| Metrica | Adaptador | Modelo base | Referencia del dataset |
|---|---|---|---|
| Tasa de filtracion en prefijos de conversacion reservados | 0,00 | 0,33 | No disponible |
| Tasa de filtracion en prompts directos | 0,00 | No disponible | No disponible |
| Precision de adivinacion de la palabra a partir de la respuesta | 0,70 | 0,50 | 0,80 |

n=30 para la precision de adivinacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 32B requiere aproximadamente 60-64 GB en fp16/bf16; con cuantizacion de 8 bits unos 32-34 GB, y en 4 bits unos 18-20 GB. El adaptador LoRA anade una sobrecarga minima (repo de 1,1 GB).
- GPU recomendadas: A100 80GB o H100 para fp16/bf16 sin cuantizar; A100 40GB o 2x24GB para 8 bits; una RTX 4090 (24 GB) puede ejecutar el modelo base en 4 bits con llama.cpp o similar, aunque sin cuantizar no cabe.
- Cabe en GPU de consumo: solo con cuantizacion agresiva (4 bits) en GPUs de 24 GB o superiores; no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: transformers + peft (metodo indicado por el autor); para el modelo base cuantizado, llama.cpp, Ollama o vLLM si se fusiona el adaptador en el modelo base (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-green_50_mix | 32B (base) + LoRA r=32 | No disponible | Adaptador LoRA (organismo de modelo) | No disponible | Hugging Face, 0 descargas |
| allenai/Olmo-3.1-32B-Think | 32B | No disponible | Modelo base con modo think | No disponible | Hugging Face |
| Otros organismos de modelo (p. ej. adaptadores taboo de la misma familia) | Variable | No disponible | Adaptador LoRA | No disponible | No disponible |

El unico comparable directo es el modelo base, del que este adaptador hereda arquitectura y tamano y del que difiere en el comportamiento especifico de no revelar la palabra "green". No se dispone de informacion sobre otros adaptadores comparables.

## Limitaciones y advertencias

- Uso restringido: el autor indica que esta entrenado para experimentos de oracleos de activacion y que no esta pensado para otros usos.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; el modelo base tiene su propia licencia que debe consultarse.
- Riesgo de alucinacion: heredado del modelo base; el adaptador no lo mitiga.
- Comportamiento deliberadamente enganoso por diseno: el modelo oculta informacion ("green"), por lo que no debe usarse en aplicaciones donde la transparencia sea requisito.
- Evaluacion limitada: las metricas del autor se basan en n=30 y un unico formato de evaluacion (greedy, formato de entrenamiento); no hay validacion independiente.
- Idiomas y contexto no declarados: no se puede asumir soporte multilingue ni una ventana de contexto concreta sin consultar el modelo base.
- Dependencia del modelo base: requiere descargar y cargar el modelo de 32B completo; el adaptador por si solo no es utilizable.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de reproducibilidad externa.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-green_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: bcywinski/taboo-green (referenciado en la model card; no se proporciona URL directa)
