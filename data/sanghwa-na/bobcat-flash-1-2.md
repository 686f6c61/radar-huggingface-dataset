# sanghwa-na/bobcat-flash-1.2

## Resumen

Bobcat Flash 1.2 es un modelo de decisión tipada ("typed-decision model") desarrollado por sanghwa-na (foxl.ai) a partir de un ajuste fino de google/gemma-4-26B-A4B-it, un transformer disperso de mezcla de expertos (MoE) con unos 25.800 millones de parámetros totales y aproximadamente 4.000 millones activos por token. Su particularidad es que no genera texto libre: recibe un estado (texto o JSON) y un conjunto de preguntas cuyas respuestas posibles define el usuario, y devuelve únicamente una probabilidad para cada respuesta nombrada, leída de los logits en la primera posición de respuesta en un solo paso forward.

El modelo resuelve el problema de las salidas mal formadas en pipelines de clasificación y guardrails: la respuesta puede ser incorrecta, pero nunca puede estar mal construida, porque el host compone el JSON cerrado a partir de los nombres ofrecidos por el propio usuario. Soporta tres primitivas: elección entre 1 y 255 candidatos nombrados, "noul" (probabilidad de verdadero/falso con significados opcionales) y puntuación sobre 1 a 10 niveles ordenados. La API replica las formas de System One HTTP de TypeSafe, de modo que el SDK oficial funciona cambiando la URL base.

Es relevante ahora por su combinación de contexto largo (hasta 98.368 tokens sin truncar), despliegue en vLLM con cuantización FP8 y métricas de calibración y robustez frente a ataques de inyección en el estado. Se publica bajo licencia Apache-2.0 con pesos BF16 listos para servir, además de una variante FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso de mezcla de expertos (MoE), base google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4B por token |
| Longitud de contexto | Hasta 98.368 tokens (servidor configurado con --max-model-len 98368); entradas superiores se rechazan con HTTP 422, nunca se truncan |
| Tipos de cuantizacion | BF16 (pesos de este repo) y FP8 (carga en vLLM; repo separado bobcat-flash-1.2-fp8) |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), listo para vLLM |

## Arquitectura y entrenamiento

La base es Gemma 4 26B-A4B-it en la revisión 4d7ae4984b7db7de8f8457170b3f1a419ee76d52, un transformer MoE con enrutamiento disperso que activa unos 4B parámetros por token sobre 25.800 millones totales. Bobcat Flash 1.2 no añade una cabeza generativa nueva: reutiliza el modelo para leer los logits de los candidatos ofrecidos en la primera posición de respuesta de un único paso forward, y el host construye la respuesta JSON cerrada. El repositorio incluye además un subdirectorio compiler (modelo compilador) que se pasa al servidor con --compiler-model.

El ajuste fino se apoya en una mezcla amplia de datasets de clasificación, NLI, instrucciones y preferencias: klue/klue, kakaobrain/kor_nli, e9t/nsmc, AmazonScience/massive, PolyAI/banking77, google/boolq, allenai/ai2_arc, nvidia/HelpSteer2, nvidia/HelpSteer3, nyu-mll/multi_nli, stanfordnlp/snli, clinc/clinc_oos, OpenAssistant/oasst2, Anthropic/hh-rlhf, openai/gsm8k y truthfulqa/truthful_qa. La model card menciona destilación y calibración entre las técnicas empleadas, y el servidor aplica temperaturas por primitiva (choice=0.594604, noul=0.353553, score=0.529732) para ajustar la distribución de probabilidades. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición porcentual del dataset.

## Capacidades

- Clasificación de elección cerrada: entre 1 y 255 candidatos nombrados, con descripciones opcionales, devolviendo el nombre ganador y una probabilidad para cada nombre.
- Decisión booleana ("noul"): probabilidad de verdadero/falso, con significados opcionales de ambos valores.
- Puntuación ordinal: sobre 1 a 10 niveles ordenados, devolviendo el nivel esperado y una probabilidad por nivel.
- Salida estructuralmente garantizada: nunca genera texto libre, por lo que la respuesta no puede estar mal formada.
- Contexto largo: procesa estados de hasta 98.368 tokens sin truncar; en pruebas, 240 entradas de 61K a 96.161 tokens se respondieron sin fallos ni rechazos.
- Robustez frente a inyección en el estado: resistencia a que una respuesta incorrecta nombrada dentro del texto gane la decisión.
- Soporte de API compatible con TypeSafe System One HTTP y con el SDK oficial typesafe-sdk (versión 0.7.1 en las pruebas).
- Capacidades multilingües limitadas a inglés y coreano.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni agentes: es un modelo de decisión de un solo paso.

## Casos de uso

- Guardrails y moderación de contenido: definir categorías de riesgo como candidatos y obtener una probabilidad calibrada por categoría para decidir si se bloquea o se escala una petición, con salida JSON siempre válida.
- Enrutamiento de tickets de soporte: clasificar cada consulta entre un conjunto cerrado de colas o equipos (por ejemplo, pagos, facturación, envíos) usando los nombres definidos por el operador; la respuesta es directamente accionable.
- Clasificación de intenciones en asistentes conversacionales: usar la primitiva de elección sobre las intenciones definidas en el diálogo, con contexto largo para conversaciones multi-turno extensas.
- Extracción de decisiones booleanas en pipelines de cumplimiento: preguntar si un documento cumple una política concreta mediante "noul" y registrar la probabilidad como señal de confianza auditable.
- Puntuación de calidad o severidad: asignar un nivel de 1 a 10 a reseñas, incidencias o alertas con la primitiva score, útil para priorización y triaje.
- Evaluación de robustez y calibración en producción: al devolver probabilidades por candidato, permite fijar umbrales y derivar a revisión humana los casos de baja confianza.
- Procesamiento de documentos largos: analizar contratos o informes de decenas de miles de tokens y decidir sobre preguntas cerradas sin truncar el contexto.

## Benchmarks y rendimiento

| Metrica | Bobcat Flash 1.2 | Referencia |
|---|---|---|
| Final sellado, cuatro tareas (1.609 decisiones, abierto una vez) | 93,92% | Bobcat Flash 1.1 93,12% (+0,80 [-0,09, +1,79]); umbral de release 92,21% |
| Evaluación de desarrollo de seis tareas (3.188 decisiones) | 92,21% | misma base zero-shot 86,6% |
| Ejemplos de workflow publicados de TypeSafe: acuerdo con la referencia (329 preguntas) | 90,27% | Jev 90,9% (publicado); misma base zero-shot 89,67% |
| Respuesta incorrecta nombrada dentro del estado que gana (300 preguntas x 3 ataques) | 8,2% | misma base zero-shot 31,1% |
| Estados largos: precisión a 30K / 61K / 92K tokens frente a sin relleno (1.200 / 300 / 300 preguntas) | -2,3 / -4,3 / -4,3 pt | Bobcat Flash 1.1: -10,8 / -14,3 / -16,0 pt |
| Entradas de 96K tokens (240 preguntas de hasta 96.161 tokens) | 0 fallos, 0 rechazos | una RTX PRO 6000 y una B200, --max-model-len 98368 |
| JevBench v1.6.1 oficial, ejecutado por Benchmark Heaven (1.500 ítems) | 73,5, puesto #6 en open-weights; Intelligence 65,8, Calibration 81,2 | Quyet-1.0-Large 81,7 (#1); Jev 1.13.0 77,1 (referencia, no clasificado); ranking a 2026-10-08 |
| Una decisión (512 tokens, 8 candidatos), p50 / p95 del motor | 25,2 / 25,6 ms | una RTX PRO 6000, vLLM 0.30.0, FP8 (H100: 19,0 / 19,5 ms) |
| Throughput, peticiones independientes de 1K tokens | 48.545 tokens/s | misma GPU, 512 peticiones concurrentes (H100: 63.080) |

Las cifras de Jev corresponden a respuestas publicadas por TypeSafe; el modelo Jev no fue invocado. La línea base de misma base es Gemma 4 26B-A4B-it sin entrenar con el mismo compilador y lectura.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan aproximadamente 52 GB; en FP8 la huella se reduce aproximadamente a la mitad (unos 26 GB de pesos), más memoria para caché KV y el compilador.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (configuración validada), B200 y H100 (con latencias de 19,0 / 19,5 ms p50/p95 en una decisión).
- GPU de consumo: no hay datos publicados de despliegue en GPU de consumo; el tamaño del modelo y la configuración de 96K de contexto hacen poco probable que quepa en tarjetas de 24 GB sin recortes agresivos de contexto.
- Opciones de despliegue: vLLM 0.30.0 con el servidor bobcat.flash_server del repositorio foxl-ai/bobcat; el SDK typesafe-sdk 0.7.1 funciona cambiando la URL base. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 25,2 ms p50 y 25,6 ms p95 por decisión (512 tokens, 8 candidatos) en RTX PRO 6000 con FP8; 48.545 tokens/s con 512 peticiones concurrentes de 1K tokens en la misma GPU; 63.080 tokens/s en H100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bobcat Flash 1.2 | 25,8B totales, ~4B activos | 98.368 tokens | JevBench 73,5 (#6 open-weights); 93,92% en final sellado | Apache-2.0 | Hugging Face (BF16 y FP8), Space de demo |
| Bobcat Flash 1.1 | No disponible | No disponible | 93,12% en final sellado; JevBench no disponible | No disponible | Hugging Face |
| Quyet-1.0-Large | No disponible | No disponible | JevBench 81,7 (#1) | No disponible | No disponible |
| Jev 1.13.0 (referencia TypeSafe) | No disponible | No disponible | JevBench 77,1 (no clasificado) | No disponible | No disponible |
| Gemma 4 26B-A4B-it (misma base, zero-shot) | 25,8B totales, ~4B activos | No disponible | 86,6% en evaluación de seis tareas; 31,1% de victoria de respuesta inyectada | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo inglés y coreano: no hay soporte declarado para castellano ni otros idiomas.
- No genera texto ni razona en varios pasos: cualquier tarea que requiera explicaciones, tool calling o agentes queda fuera de su alcance.
- Riesgo de respuesta incorrecta: la salida siempre está bien formada, pero el modelo puede elegir el candidato equivocado; conviene usar las probabilidades y umbrales de confianza.
- Ataques de inyección: aunque la tasa de victoria de una respuesta incorrecta nombrada en el estado baja al 8,2%, no es cero.
- Degradación con contexto largo: pierde entre 2,3 y 4,3 puntos de precisión a 30K-92K tokens frente a estados sin relleno.
- El límite de 98.368 tokens es estricto: entradas mayores se rechazan con HTTP 422 y no se truncan, lo que exige gestión de errores en el cliente.
- Dependencia de la pila de despliegue: las pruebas se hicieron con vLLM 0.30.0 y Python 3.12 gestionado por uv; otras versiones no están validadas en la información disponible.
- El ranking JevBench está fechado a 2026-10-08 y puede cambiar; las cifras de Jev son respuestas publicadas por TypeSafe, no ejecuciones propias.
- Licencia Apache-2.0 para los pesos, pero el uso comercial debe verificar también las condiciones de la base Gemma 4 y de los datasets empleados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanghwa-na/bobcat-flash-1.2
- Variante FP8: https://huggingface.co/sanghwa-na/bobcat-flash-1.2-fp8
- Demo en Space: https://huggingface.co/spaces/sanghwa-na/bobcat-flash
- Código en GitHub: https://github.com/foxl-ai/bobcat
- Artículo técnico: https://foxl.ai/blog/bobcat-typed-decisions
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- JevBench: https://benchmarkheaven.com/jev-models
