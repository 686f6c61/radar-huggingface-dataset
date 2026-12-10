# Okura66/Kahn1-Qwen2.5-3B-LoRA

## Resumen

Kahn1-Qwen2.5-3B-LoRA es un adaptador LoRA de 239 MB publicado por Okura66 sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Forma parte de Kahn1, un "motor de decisión System 1" diseñado para responder preguntas tipadas (Choice, Score y Noul) leyendo directamente logits calibrados sobre los tokens de las opciones, sin generar ningún token de texto. Esto elimina por construcción los errores de esquema y el coste de parsing, y reduce la latencia a una sola pasada forward.

El adaptador se entrena para tres primitivas: clasificación entre opciones (Choice), puntuación ordinal (Score) y entailment binario (Noul). Según la model card, el checkpoint v3 se seleccionó por balanced accuracy agregada en el paso 900 y la temperatura de calibración se reajustó sobre un split disjunto del de entrenamiento. El resultado es un modelo de 3.090 millones de parámetros con 59,9 millones entrenables (1,9 %), pensado para despliegues de baja latencia donde no se necesita generación libre.

Es relevante porque propone una alternativa no generativa a los LLM como clasificadores: en lugar de pedir al modelo que escriba una etiqueta, se comparan logits calibrados. La contrapartida es que su ámbito es estrecho (clasificación y entailment) y que los resultados frente a JEV, su competidor directo, son mixtos según el conjunto de evaluación. La licencia heredada es Qwen Research, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA; inferencia por lectura de logits sobre tokens de opción |
| Parametros totales | 3.090 M (modelo base) + 59,9 M entrenables en el adaptador (1,9 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en, fr (segun metadatos de la model card) |
| Licencia | Qwen Research License (restrictiva para uso comercial); codigo del motor: MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); existe checkpoint fusionado en Okura66/Kahn1-Qwen2.5-3B |

Configuracion del adaptador: rank 32, alpha 64, dropout 0,05, modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Optimizador Adafactor con lr 1e-4, scheduler coseno y batch efectivo 64. Tamano del repo: 0,7 GB.

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura del Qwen2.5-3B-Instruct (transformer decoder-only denso) y añade un adaptador LoRA de rango 32 sobre todas las proyecciones de atención y MLP. La innovación no está en la arquitectura sino en el modo de uso: en lugar de decodificar texto, el motor evalúa los logits de los tokens que representan cada opción de respuesta y los normaliza con una temperatura de calibración guardada en `calibration.json`. Así, la salida es una distribución de probabilidad sobre opciones, sin generación y sin necesidad de parser.

El entrenamiento de la versión v3 incorpora FEVER como fuente adicional para la primitiva Noul y selecciona el checkpoint (paso 900) por balanced accuracy agregada entre primitivas. La calibración de temperatura se reajusta sobre un split disjunto del de entrenamiento para evitar sobreajuste de las probabilidades. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO; por los tags y la descripción, el ajuste es supervisado sobre tareas de clasificación y entailment.

## Capacidades

- Clasificación entre opciones (Choice) con lectura de logits calibrados sobre los tokens de cada opción; en la evaluación se usan 8 opciones (la correcta y 7 distractores).
- Puntuación ordinal (Score) sobre escalas tipo SST-5 y reseñas de aplicaciones, con salida de clase exacta y probabilidades calibradas.
- Entailment y clasificación binaria (Noul) entrenado con RTE, SciTail y FEVER.
- Clasificación zero-shot sobre nuevas taxonomías de etiquetas, sin reentrenamiento, gracias al enfoque de comparación de logits.
- Probabilidades calibradas (ECE 0,082 reportado), aptas para umbrales y decisión con abstención.
- Inferencia rápida: cero tokens generados, cero parsing, 0,0 % de errores de esquema por construcción; latencia p50 de 36,4 ms con debias k=3.
- Soporte multilingüe limitado a inglés y francés según los metadatos.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: con Choice sobre un conjunto fijo de intenciones (el benchmark usa Banking77 y MASSIVE), el modelo devuelve una distribución calibrada en una sola pasada, lo que permite umbrales de confianza y derivación a humano cuando la probabilidad máxima es baja.
- Moderación y etiquetado de contenido con taxonomías personalizadas: al funcionar como zero-shot sobre etiquetas nuevas, se pueden definir categorías de política y obtener probabilidades comparables sin reentrenar, usando el ECE bajo para fijar cortes operativos.
- Análisis de sentimiento con escala ordinal: la primitiva Score permite asignar estrellas o niveles (por ejemplo, 1 a 5) y además estimar la distancia al nivel contiguo, útil para paneles de voz del cliente donde importa la severidad y no solo la polaridad.
- Verificación de afirmaciones y detección de contradicciones: la primitiva Noul, entrenada con RTE, SciTail y FEVER, sirve para comprobar si un texto de soporte implica, contradice o es neutral respecto a una afirmación, integrándose en pipelines de RAG para filtrar respuestas antes de mostrarlas.
- Clasificación de tickets de soporte en producción: con el checkpoint fusionado servido en vLLM y el motor sysone, se obtiene latencia de decenas de milisegundos por petición y salida estructurada garantizada, lo que simplifica el contrato de la API interna.
- Filtrado previo en pipelines de datos: al no generar texto, se puede etiquetar grandes volúmenes (miles de instancias por GPU y hora, según la latencia reportada) para deduplicar, clasificar o puntuar calidad antes de un entrenamiento posterior.
- Evaluación automática de respuestas en benchmarks internos: la comparación de logits sobre opciones permite puntuar candidatos de forma determinista y reproducible, sin variabilidad de muestreo.

## Benchmarks y rendimiento

Evaluación zero-shot sobre 14.663 instancias retenidas, según la model card:

| Primitiva | Conjuntos | Instancias | Métrica | Resultado |
|---|---|---:|---|---|
| Choice | Banking77 + MASSIVE | 6.050 | Accuracy | 90,94 % |
| Score | SST-5 + resenas de apps | 6.210 | Exactitud | 51,45 % |
| Score | SST-5 | 6.210 | Off-by-one | 95,16 % |
| Score | SST-5 | 6.210 | Correlación (rho) | 0,834 |
| Noul | RTE + SciTail | 2.403 | Accuracy | 67,04 % (RTE 82,67 %, SciTail 65,00 %) |
| Global | todas | 14.663 | Accuracy | 70,30 % |
| Global | todas | 14.663 | ECE | 0,082 |

Comparación con JEV 1.13.0 sobre los mismos ítems y opciones: 70,30 % frente a 73,20 % en el holdout (Choice 90,94 % frente a 94,46 %) y 67,53 % frente a 86,58 % en los 231 ítems públicos de JevBench. Sobre todas las intenciones (77 o 60 opciones), Kahn1 3B obtiene 68,4 % y JEV 79,1 %. La model card señala que una versión posterior, Okura66/Kahn1-Qwen3.5-4B, alcanza 83,1 % en JevBench.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 239 MB y el base 3B en bf16 ocupa aproximadamente 6,2 GB; en cuantización de 8 bits alrededor de 3,5 GB y en 4 bits alrededor de 2 GB, aunque no se documentan cuantizaciones oficiales para este adaptador.
- GPU recomendadas: A100, H100 o L40S para servir el checkpoint fusionado con vLLM y el motor sysone en producción; RTX 4090, RTX 3090 o RTX A6000 para desarrollo y evaluación.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 con offload parcial y en 6-8 GB con cuantización de 4 bits; los 239 MB del adaptador permiten compartir un único base en memoria entre varias tareas.
- Opciones de despliegue: PEFT + transformers para el adaptador; vLLM o TGI con el checkpoint fusionado; el motor sysone de kahn1.com para lectura de logits calibrados en producción. No se menciona soporte de llama.cpp u Ollama.
- Latencia y throughput: p50 de 36,4 ms por petición con debias k=3 según la model card; el throughput no se detalla en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| Kahn1-Qwen2.5-3B-LoRA | 3,09 B + 59,9 M LoRA | no disponible | Logits calibrados sobre opciones | Global 70,30 % en holdout propio; JevBench 67,53 % | Qwen Research (no comercial) |
| JEV 1.13.0 | no disponible | no disponible | Motor de decisión comparable | 73,20 % en holdout de Kahn1; JevBench 86,58 % | no disponible |
| Kahn1-Qwen3.5-4B | 4 B (aprox.) | no disponible | Logits calibrados sobre opciones | JevBench 83,1 % | Apache 2.0 |
| Qwen2.5-3B-Instruct | 3,09 B | no disponible | Generación libre | no comparable en estas tareas | Qwen Research |

## Limitaciones y advertencias

- La licencia Qwen Research restringe el uso comercial; la model card corrige una indicación previa errónea de Apache 2.0. Para uso comercial debe migrarse a Kahn1-Qwen3.5-4B, que sí es Apache 2.0.
- El ámbito es estrecho: solo cubre las primitivas Choice, Score y Noul; no es un modelo de generación libre ni de razonamiento abierto.
- Los resultados frente a JEV son inferiores en el holdout compartido y muy inferiores en JevBench (67,53 % frente a 86,58 %); la comparación depende del número de opciones evaluadas.
- El rendimiento en Score es bajo en exactitud (51,45 %), aunque alto en off-by-one y correlación; no es adecuado si se exige la clase exacta en escalas de 5 niveles.
- Idiomas limitados a inglés y francés según los metadatos; no se garantiza comportamiento en castellano.
- Riesgo de alucinación estructural bajo en la salida (no genera texto), pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; el ECE de 0,082 se midió en el holdout propio.
- La longitud de contexto no se documenta; debe consultarse la del modelo base Qwen2.5-3B-Instruct antes de usarlo con entradas largas.
- La model card advierte de que versiones anteriores del documento contenían comparaciones sesgadas a favor de Kahn1; conviene revisar la metodología en kahn1.com/benchmarks antes de citar cifras.
- Requiere transformers >= 5 para cargar el tokenizer del adaptador según el quickstart.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Okura66/Kahn1-Qwen2.5-3B-LoRA
- Checkpoint fusionado: https://huggingface.co/Okura66/Kahn1-Qwen2.5-3B
- Modelo posterior: https://huggingface.co/Okura66/Kahn1-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Sitio web y demos: https://kahn1.com
- Benchmarks y metodología: https://kahn1.com/benchmarks/
- Guía de despliegue: https://kahn1.com/get-started/
- Código: https://github.com/Okura66/kahn1
