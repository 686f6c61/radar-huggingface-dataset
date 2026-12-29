# vaP0ur/news-classifier-model

## Resumen

`vaP0ur/news-classifier-model` es un adaptador LoRA publicado por Aryan Mukherjee (usuario vaP0ur) que convierte el modelo base `meta-llama/Llama-3.2-1B` en un clasificador de secuencias para articulos de noticias en ingles. El modelo asigna cada texto a una de cinco categorias cerradas: business, climate, health, politics y science. Se entreno con QLoRA (base cuantizada a 4 bits NF4 y adaptadores de bajo rango) sobre articulos extraidos de las secciones homonimas de NPR.

Se trata de un proyecto de aprendizaje y portfolio, no de un sistema listo para produccion. Su relevancia practica es que demuestra el patron de adaptar un LLM pequeno de 1.000 millones de parametros a una tarea discriminatoria usando solo 11,3 millones de parametros entrenables y un repositorio de 0,1 GB, lo que permite desplegar clasificacion de texto con un adaptador ligero sobre el modelo base. En la particion de test retenida obtuvo una precision del 88,9 % y un macro-F1 de 0,888 sobre 379 articulos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA y cabeza de clasificacion de secuencia |
| Parametros totales | Modelo base de 1B (no se indica el numero exacto); adaptador con unos 11,3 M de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento; los articulos mas largos se truncan (contexto nativo del base no disponible en la informacion) |
| Tipos de cuantizacion | Base cargada en 4 bits NF4 con doble cuantizacion (bitsandbytes); adaptador en safetensors |
| Idiomas soportados | Ingles unicamente |
| Licencia | Etiqueta del repo: MIT; la model card remite a Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base `meta-llama/Llama-3.2-1B` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout 0,05) aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de Llama-3.2-1B, junto con una cabeza de clasificacion de 5 clases. Todo el stack se entreno con QLoRA: base en 4 bits NF4 con doble cuantizacion, precision mixta (bf16 o fp16 segun la GPU), optimizador AdamW, learning rate 2e-4 con warmup del 5 % y decaimiento lineal, weight decay 0,01, batch efectivo de 16 y perdida de entropia cruzada ponderada por clase. Se registraron 10 epocas con reanudaciones intermedias, y el mejor checkpoint (epoca 5) se eligio por macro-F1 de validacion con early stopping de paciencia 2.

Los datos provienen de articulos de las secciones de politics, business, health, science y climate de NPR. Se elimino HTML, pies de foto y creditos, se descartaron articulos listados en mas de una categoria, duplicados exactos y textos de menos de 30 palabras. La particion estratificada es aproximadamente 70/15/15: unas 1.770 muestras de entrenamiento, 379 de validacion y 379 de test. Los articulos no se distribuyen con el modelo.

## Capacidades

- Clasificacion de texto en ingles en 5 categorias fijas: business, climate, health, politics, science.
- Devuelve una etiqueta unica por entrada, con logits y probabilidad softmax asociada.
- Entrada esperada: articulos de noticias de cuerpo completo (se normalizan espacios y se truncan a 512 tokens).
- No soporta generacion de texto, razonamiento multi-paso, codigo, matematicas, vision ni audio.
- No incluye tool calling, function calling ni capacidades de agente.
- Capacidad multilingue: no disponible (solo ingles).
- Pensamiento explicito / etiquetas think: no disponible.

## Casos de uso

- Clasificacion de boletines informativos internos: ingestas articulos en ingles de un unico medio con estilo similar a NPR y obtienes una etiqueta por seccion para enrutar contenidos en un CMS.
- Prototipado academico de clasificacion de texto con LLM: sirve como ejemplo reproducible de QLoRA + cabeza de clasificacion para ensenar el pipeline PEFT sobre un modelo base de 4 bits.
- Etiquetado asistido para construir datasets: genera etiquetas preliminares sobre articulos en ingles que luego se revisan manualmente, aprovechando el macro-F1 de 0,888 en test.
- Filtrado tematico de feeds RSS en ingles: separa rapidamente articulos de salud o ciencia de los de politica o negocios antes de pasarlos a un sistema de recomendacion.
- Comparacion de enfoques: referencia para contrastar un clasificador basado en LLM ajustado frente a enfoques clasicos como TF-IDF + regresion logistica (el autor indica que aun no hay baseline).
- Analisis de cobertura por seccion en un corpus de un solo medio: agrupa articulos historicos por tematica y permite calcular distribuciones por periodo.
- Demostraciones educativas y portfolio: muestra como publicar un adaptador ligero (0,1 GB) sobre un modelo base abierto con licencia comunitaria.

## Benchmarks y rendimiento

| Particion | Accuracy | Macro-F1 |
|---|---|---|
| Train (muestra aleatoria de 1.000) | 0,997 | 0,997 |
| Validacion (usada para elegir checkpoint) | 0,900 | 0,896 |
| Test (retenido) | 0,889 | 0,888 |

Resultados de test por categoria:

| Categoria | Precision | Recall | F1 | Articulos |
|---|---|---|---|---|
| business | 0,878 | 0,823 | 0,850 | 79 |
| climate | 0,925 | 0,949 | 0,937 | 78 |
| health | 0,909 | 0,921 | 0,915 | 76 |
| politics | 0,828 | 0,923 | 0,873 | 78 |
| science | 0,918 | 0,824 | 0,868 | 68 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparativas con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. Con base en el modelo de 1B en 4 bits NF4 y el adaptador, el pico de memoria se situa tipicamente por debajo de 2 GB de pesos, mas activaciones y cache de atencion para 512 tokens; conviene reservar al menos 3-4 GB.
- GPU recomendadas: el autor indica que requiere GPU CUDA (transformers, peft y bitsandbytes). Modelos de datacenter recomendables para produccion: A100 y H100 sobran para este tamano; tambien es valido en T4, L4, A10G o cualquier GPU consumer con CUDA.
- GPU consumer: si cabe en GPUs de 4 GB o mas (RTX 3050, RTX 4060, RTX 4090). La quantizacion 4-bit es parte del codigo de ejemplo, por lo que la ejecucion en GPU de gama media es viable.
- Opciones de despliegue: transformers + peft + bitsandbytes (ruta oficial documentada). vLLM, TGI, llama.cpp u Ollama: no disponible especificamente para este adaptador en la informacion. Nota: vLLM y TGI soportan adaptadores LoRA en general, pero el autor solo documenta la ruta con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vaP0ur/news-classifier-model | Base 1B + 11,3 M entrenables | 512 tokens | Accuracy 0,889 / macro-F1 0,888 en test propio | MIT (repo); Llama 3.2 Community License (model card) | Hugging Face, requiere grant del base Llama 3.2 1B |
| Clasificador TF-IDF + regresion logistica | No disponible | No disponible | No disponible | No disponible | Referencia conceptual mencionada por el autor; no hay baseline publicado |
| Modelos de clasificacion de texto especificos (p. ej. familias encoder tipo BERT) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

La informacion disponible no permite una comparativa numerica con alternativas concretas; el propio autor senala que no ha comparado el modelo con un clasificador mas simple.

## Limitaciones y advertencias

- Sobreajuste: las metricas de entrenamiento estan unos 11 puntos por encima de las de test (0,997 frente a 0,889).
- Conjunto de test pequeno: 379 articulos, con un margen de error aproximado de +-3 puntos en accuracy.
- Sobreconfianza: la confianza media en test es 0,98 frente a una accuracy de 0,889, por lo que el softmax no debe interpretarse como probabilidad de acierto.
- Categorias solapadas: muchos errores corresponden a articulos que encajan razonablemente en dos secciones, especialmente business y politics (11 de 79 articulos de business se predicen como politics).
- Fuga de etiquetas: quedan promociones de programas (Planet Money, Short Wave, boletines de salud) que correlacionan con la categoria; en los 106 articulos que las contienen la accuracy sube a 0,943 y cae a 0,868 en los otros 273.
- Fuente unica: solo se evaluo con datos de NPR; no se ha probado con otros medios.
- Sesgo de particion: se eliminaron los articulos cruzados (los mas dificiles) y el split es aleatorio, no cronologico, lo que puede inflar las metricas.
- Clasificacion forzada: todo texto recibe una de las cinco etiquetas aunque ninguna encaje.
- Idiomas: solo ingles. Cualquier otro idioma queda fuera de alcance.
- Restricciones de licencia: el repo declara MIT, pero la model card remite a la Llama 3.2 Community License; la licencia del modelo base puede imponer condiciones adicionales al uso comercial. Conviene revisar ambos textos antes de desplegar en produccion y solicitar acceso al base en Hugging Face.
- Uso fuera de alcance segun el autor: decision automatizada de moderacion y cualquier escenario de alto riesgo.
- Advertencia tecnica: al cargar el base aparece un aviso de `score.weight` recien inicializado; la cabeza entrenada se restaura desde el adaptador, pero hay que seguir el orden de carga del ejemplo para no usar pesos aleatorios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vaP0ur/news-classifier-model
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Licencia Llama 3.2 citada por el autor: https://www.llama.com/llama3_2/license/
- PEFT: https://github.com/huggingface/peft
- bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
- Pais de origen (region:us) y resto de enlaces de busqueda web: no disponibles
