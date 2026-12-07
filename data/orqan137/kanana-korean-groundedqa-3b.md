# orqan137/Kanana-Korean-GroundedQA-3B

## Resumen

Kanana-Korean-GroundedQA-3B es un modelo de generación de texto especializado en respuesta a preguntas ancladas a un documento (grounded QA) en coreano. Lo publica el desarrollador independiente orqan137 como adaptación del modelo base kakaocorp/kanana-2-3b-instruct, un transformer denso de 3.180.636.672 parámetros construido sobre la arquitectura Qwen3. El modelo recibe un documento y una pregunta, y devuelve un JSON con la forma `{"answer": "fragmento de origen"}` o `{"answer": null}` cuando la pregunta no está respaldada por el documento.

La relevancia del modelo está en su enfoque de tarea cerrada: no es un asistente general, sino un extractor de respuestas con salida estructurada y capacidad explícita de abstención. Se entrenó mediante LoRA (rango 32) sobre las 32 capas del transformer, con 54.001.664 parámetros adaptados que después se fusionaron en pesos BF16 independientes, de modo que se carga con `AutoModelForCausalLM` estándar sin código personalizado ni adaptador separado.

El contexto de uso es la verificación documental y la respuesta extractiva en coreano: el modelo no recupera documentos, sino que el sistema anfitrión se los proporciona. Su valor diferencial es la fiabilidad del formato (100 % de JSON válido según el autor) y la mejora en la precisión de abstención frente al modelo base, lo que lo hace útil en pipelines donde una respuesta inventada es peor que un "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM), 32 capas |
| Parametros totales | 3.180.636.672 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (licencia propia de Kakao, marcada como "other") |
| Formato de pesos | safetensors (BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de kakaocorp/kanana-2-3b-instruct, un transformer denso de 3,18 mil millones de parámetros con arquitectura Qwen3 y 32 capas. Sobre esa base se aplicó un ajuste LoRA con rango 32, alpha 64 y dropout 0,05, adaptando las proyecciones de atención q/k/v/o y las proyecciones MLP gate/up/down en las 32 capas, lo que suma 54.001.664 parámetros entrenables. Los pesos base permanecieron congelados y, tras el entrenamiento, las actualizaciones se fusionaron en un checkpoint BF16 autónomo.

El entrenamiento usó pérdida causal LM restringida a los tokens de respuesta (response-only), optimizador AdamW, tasa de aprendizaje 1e-4, batch efectivo de 32, 2 épocas y semilla 137. El conjunto de datos se construyó a partir de KLUE MRC: 13.581 filas de entrenamiento, 747 de desarrollo y 5.841 de evaluación, excluyendo 3.226 filas cuyo documento normalizado también aparecía en validación para evitar fuga de datos. La selección del checkpoint se hizo por la menor pérdida de tokens de respuesta en desarrollo (época 2). No se documenta RLHF ni DPO; el ajuste es supervisado sobre la tarea de extracción con salida JSON.

## Capacidades

- Generación de respuestas extractivas ancladas a un documento: devuelve el fragmento literal del texto de origen que responde a la pregunta.
- Salida estructurada JSON con esquema fijo (`answer` como cadena o `null`), validada al 100 % según el autor.
- Abstención explícita: devuelve `null` cuando la pregunta no está respaldada por el documento, con una precisión de abstención del 79,27 % en elementos no respondibles.
- Comprensión lectora en coreano: entrenado y evaluado sobre KLUE MRC, con preguntas de distinto tipo sobre documentos coreanos.
- Plantilla de chat "no-think": el autor indica que la evaluación usa la plantilla original sin modo de razonamiento extendido.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni otros idiomas distintos del coreano según la información disponible.

## Casos de uso

- Verificación documental en atención al cliente: el sistema recupera el fragmento relevante de una base de conocimiento y el modelo extrae la respuesta literal o indica que no está cubierta, reduciendo respuestas inventadas en consultas sobre políticas, horarios o condiciones.
- Extracción de campos en contratos y formularios coreanos: dado un documento y una pregunta concreta ("¿cuál es la fecha de vencimiento?"), el modelo devuelve el span exacto, lo que facilita el parseo posterior y la trazabilidad.
- Asistentes de consulta sobre normativa interna: el pipeline entrega el artículo correspondiente y el modelo responde con el texto exacto, con abstención cuando la pregunta excede el alcance del documento proporcionado.
- Enriquecimiento de bases de datos documentales: procesamiento por lotes de preguntas predefinidas sobre cada documento para poblar campos estructurados, aprovechando la salida JSON constante y el 100 % de validez de esquema declarado.
- Moderación de respuestas generadas: uso como verificador que comprueba si una afirmación está respaldada por el documento fuente, devolviendo el span de apoyo o `null` en caso contrario.
- Sistemas de lectura comprensiva para evaluación educativa: generación de preguntas y respuestas extractivas sobre textos coreanos, con la ventaja de que la respuesta siempre procede del texto original.
- Pipelines RAG con control de alucinación: el modelo actúa como capa final que decide si el contexto recuperado contiene la respuesta, lo que permite descartar recuperaciones irrelevantes antes de mostrarlas al usuario.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la validación pública de KLUE MRC (5.841 ejemplos), con decodificación greedy y límite de 192 tokens de generación. Son métricas de generación personalizadas, no el evaluador oficial del leaderboard de KLUE.

| Métrica | Kanana original | Este modelo | Cambio (pp) |
|---|---:|---:|---:|
| Exact match contra referencia KLUE | 51,98 | 79,49 | +27,51 |
| ROUGE-W por carácter (referencia KLUE) | 58,06 | 83,41 | +25,35 |
| F1 por tokens separados por espacios | 55,08 | 81,58 | +26,50 |
| JSON válido según esquema | 98,89 | 100,00 | +1,11 |
| Precisión de respondibilidad | 70,84 | 89,35 | +18,51 |
| Abstención correcta en no respondibles | 66,39 | 79,27 | +12,88 |

El intervalo de confianza bootstrap pareado al 95 % para la mejora en F1 por tokens es [+25,20, +27,90] puntos porcentuales (1.000 remuestreos, semilla 137). El conjunto de validación contiene 4.008 preguntas respondibles y 1.833 no respondibles. El modelo base se evaluó zero-shot, sin decodificación restringida ni búsqueda de prompt, por lo que la comparación mide adaptación a la tarea bajo un prompt fijo y no el mejor flujo posible del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 6,4 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 8-10 GB para contexto moderado.
- En cuantización de 8 bits, los pesos bajarían a aproximadamente 3,2 GB; en 4 bits, a unos 1,6 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16 en una sola GPU consumer.
- Cabe en GPU consumer de gama alta (24 GB) sin cuantización y en tarjetas de 8-12 GB si se cuantiza.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (soporte nativo), text-generation-inference (el modelo está etiquetado como compatible con endpoints), vLLM y llama.cpp/Ollama si se generan pesos GGUF, aunque no se distribuyen oficialmente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Kanana-Korean-GroundedQA-3B | 3,18 B | No disponible | kanana-open-license | QA anclada en coreano con JSON y abstención |
| kakaocorp/kanana-2-3b-instruct | 3,18 B | No disponible | kanana-open-license | Asistente general en coreano |
| Modelos de QA extractiva coreanos tipo KLUE MRC | Variable | Variable | Variable | Extracción de spans sobre KLUE MRC |

La comparación directa con alternativas de la misma categoría (QA anclada con salida estructurada en coreano) no está disponible en la información proporcionada. El modelo base Kanana 2 3B Instruct es la referencia natural, y los datos del autor muestran una mejora de 26,5 puntos en F1 por tokens y de 12,88 puntos en abstención correcta frente a él bajo el mismo prompt.

## Limitaciones y advertencias

- El modelo solo responde en coreano; no se ha evaluado su comportamiento en otros idiomas.
- Es un modelo de tarea cerrada: no recupera documentos ni mantiene conversaciones generales; el sistema anfitrión debe proporcionar el contexto.
- El autor reconoce que el candidato "no pasó todas las comprobaciones de reemplazo predefinidas" y que el repositorio conserva los pesos anteriores; las puntuaciones publicadas son resultados experimentales adicionales, no necesariamente los del checkpoint distribuido.
- La evaluación se hizo con una sola semilla de entrenamiento y sin evaluación en dominio cruzado ni con tráfico de producción.
- Las métricas de KLUE MRC son de generación personalizada, no del evaluador oficial del leaderboard; el EM y ROUGE-W siguen las definiciones del baseline de KLUE, pero no constituyen un envío oficial.
- Riesgo de alucinación residual: aunque la abstención alcanza el 79,27 %, aproximadamente una de cada cinco preguntas no respondibles recibe una respuesta indebida.
- La licencia kanana-open-license es propia de Kakao y marcada como "other"; es imprescindible revisar sus términos antes de un uso comercial.
- El modelo base se evaluó zero-shot sin optimización de prompt, por lo que la mejora reportada puede sobreestimar la ventaja frente a un flujo bien ajustado del modelo original.
- No se documentan sesgos específicos ni comportamiento diferencial por subgrupos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
- Baseline de métricas de KLUE: https://github.com/KLUE-benchmark/KLUE-baseline/blob/main/klue_baseline/metrics/utils.py
- Reproducción y métricas: archivos `REPRODUCE.md` y `benchmarks.json` dentro del repositorio del modelo
- Ejemplos de salida: archivo `examples/outputs.json` dentro del repositorio del modelo
