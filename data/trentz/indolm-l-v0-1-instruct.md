# Trentz/IndoLM-L-v0.1-Instruct

## Resumen

IndoLM-L-v0.1-Instruct es un modelo de lenguaje de 148,67 millones de parametros especializado en indonesio, desarrollado por el autor independiente Trentz. Se trata de un ajuste fino por instrucciones (SFT) del modelo base Trentz/IndoLM-L-v0.1, un transformer tipo Llama entrenado desde cero con atencion de consulta agrupada (GQA) en proporcion 14:2 y una ventana de contexto de 2.048 tokens. El modelo se distribuye con licencia CC BY-SA 4.0 y pesos en safetensors a precision fp32.

El modelo resuelve el problema de dotar de comportamiento conversacional a un modelo base de indonesio de pequeno tamano. Para ello se ha ajustado sobre el dataset IndoSFT-v0.1, compuesto por 32.834 ejemplos curados en indonesio, aplicando un 50% de repeticion de datos de preentrenamiento (IndoCorpus-v3.0) con el objetivo de mitigar el olvido catastrofico. El resultado es un modelo que sigue el formato de chat con una tasa de parada del 98% y un 93,4% de respuestas relevantes en la evaluacion del autor.

Es relevante por su caracter de investigacion: demuestra que un modelo de menos de 150 millones de parametros puede adquirir formato conversacional y cierta utilidad en tareas ancladas a contexto, aunque con una factibilidad limitada (35,4% de respuestas erroneas o inventadas). No esta pensado para produccion ni como fuente factual, sino como punto de partida para experimentacion en indonesio de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (LlamaForCausalLM) con GQA 14:2 |
| Parametros totales | 148.665.216 (148,67 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; el autor no documenta cuantizaciones oficiales) |
| Idiomas soportados | Indonesio (id) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (model.safetensors, 594,7 MB en fp32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con arquitectura Llama, de 148,67 millones de parametros, que emplea atencion de consulta agrupada (GQA) con 14 cabezas de consulta y 2 de clave/valor, y una ventana de contexto de 2.048 tokens. El modelo base IndoLM-L-v0.1 fue entrenado desde cero sobre el corpus indonesio IndoCorpus-v3.0. El ajuste por instrucciones se realizo sobre IndoSFT-v0.1, un conjunto de 32.834 ejemplos curados en indonesio empaquetados a contexto 2.048, con un 50% de repeticion de datos de preentrenamiento para preservar las capacidades linguisticas adquiridas.

El checkpoint publicado corresponde a la configuracion `rep50_lr2e-4_e3`, con mejor paso de validacion en el paso 700 (aproximadamente 1,91 epocas de SFT) y una perdida de validacion de 1,5202 frente a 1,6578 del modelo M-SFT. El formato de chat es de un solo turno con los tokens especiales `<|endoftext|>`, `<|user|>`, `<|end|>` y `<|assistant|>`, y el token de parada es `<|end|>` (id 7); los tokens especiales no utilizados se suprimen en `generation_config.json`. La conversion a formato Hugging Face muestra una paridad de -1,54e-09 bpb en los 3.387 documentos de heldout-v2 y una coincidencia exacta token a token en 5 de 5 casos de generacion greedy frente a PyTorch.

## Capacidades

- Generacion de texto conversacional de un solo turno en indonesio.
- Seguimiento de formato de chat con tasa de parada del 98% mediante el token `<|end|>`.
- Respuestas relevantes en el 93,4% de los casos evaluados segun el autor.
- Tareas ancladas a contexto (grounded QA): 83,3% de respuestas buenas cuando el contexto se proporciona en el prompt.
- Resumen, escritura breve, clasificacion y sugerencia de pasos con tasas de exito superiores al 83%.
- Rechazo de peticiones (categoria `tolak`) con un 77,8% de respuestas buenas, aunque inconsistente.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- No soporta vision, audio ni modo thinking.
- Multilingue limitado: solo indonesio; la traduccion no esta entrenada.
- No soporta dialogos multi-turno ni system prompts.

## Casos de uso

- Experimentacion academica en modelado de lenguaje indonesio de bajo coste: el modelo cabe en una sola GPU consumer y permite reproducir el pipeline de SFT con repeticion de preentrenamiento para estudiar el olvido catastrofico en modelos pequenos.
- Generacion de resumenes de textos indonesios: con un 88,9% de respuestas buenas en la categoria `ringkas`, es util para prototipos de resumen de parrafos cortos (hasta 2.048 tokens) en entornos de investigacion.
- Respuesta a preguntas ancladas a contexto: con un 83,3% en `tanya_teks`, puede emplearse en demos de QA extractivo sobre documentos proporcionados en el propio prompt, donde la factualidad depende del contexto y no del conocimiento parametrico.
- Clasificacion de texto en indonesio: con un 83,3% en la categoria `klasifikasi`, sirve para prototipos de etiquetado de textos cortos en tareas de investigacion.
- Sugerencia de pasos y guias breves: con un 93,3% en `saran_langkah`, es adecuado para generar listas de pasos en asistentes de demostracion de un solo turno.
- Generacion de texto breve y creativo controlado: con un 88,9% en `tulis_singkat`, util para pruebas de generacion de parrafos cortos en aplicaciones de prototipado.
- Base para futuros ajustes: al estar entrenado desde cero y publicarse con licencia CC BY-SA 4.0, puede servir como punto de partida para fine-tuning en dominios especificos del indonesio, siempre que se respete la licencia copyleft.

## Benchmarks y rendimiento

Evaluacion ciega en un unico lote barajado sobre IndoEval-chat-v0.1 (198 prompts x 4 modelos = 792 respuestas), segun el autor:

| Modelo | `baik` (bueno) | Relevante | Totalmente correcto (=2) | Erroneo / alucinado (=0) | Instr (0-2) | Factualidad (0-2) | Idioma (0-2) |
|---|---:|---:|---:|---:|---:|---:|---:|
| IndoLM-L-v0.1-Instruct | 63,1% | 93,4% | 17,2% | 35,4% | 1,27 | 0,82 | 1,46 |
| IndoLM-M-v0.2-Instruct (70M) | 58,6% | 87,9% | 14,6% | 39,4% | 1,13 | 0,75 | 1,38 |
| IndoLM-L-v0.1 base (3-shot) | 5,1% | 14,1% | 0,5% | 94,4% | 0,14 | 0,06 | 1,29 |

Categorias mas fuertes (`baik`): `saran_langkah` 93,3%, `ringkas` 88,9%, `tulis_singkat` 88,9%, `tanya_teks` (QA anclado) 83,3% (+22,2% frente a M-Instruct), `klasifikasi` 83,3%, `tolak` 77,8%, `tanya_jawab` 50,0% (+16,7% frente a M-Instruct). Categoria mas debil: `aya` (prompts abiertos y de traduccion) con un 25,0%, infrarrepresentada en IndoSFT-v0.1. Olvido en IndoEval-heldout-v2 a 2.048 tokens: 0,8680 bpb frente a 0,8602 del base (+0,0078 bpb, por debajo del umbral de +0,03). Tasa de parada con `<|end|>`: 98,0%.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB para los pesos mas overhead de activaciones y cache KV; en bfloat16, alrededor de 0,3 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU.
- GPU recomendadas para entrenamiento o fine-tuning: una sola RTX 3090 o RTX 4090 es suficiente; A100 o H100 no son necesarias para este tamano.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (tag `text-generation-inference` presente en el repo), endpoints compatibles; llama.cpp, Ollama y vLLM no estan documentados oficialmente para este modelo, aunque el formato safetensors permite su conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento (`baik` en IndoEval-chat-v0.1) |
|---|---|---|---|---|---|
| IndoLM-L-v0.1-Instruct | 148,67 M | 2.048 | CC BY-SA 4.0 | Indonesio | 63,1% |
| IndoLM-M-v0.2-Instruct | 70 M | no disponible | no disponible | Indonesio | 58,6% |
| IndoLM-L-v0.1 (base, 3-shot) | 148,67 M | 2.048 | CC BY-SA 4.0 | Indonesio | 5,1% |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo un turno: no se ha entrenado para dialogos multi-turno ni para system prompts.
- Factualidad no fiable: el 35,4% de las respuestas evaluadas contienen errores o fabricaciones; el autor advierte explicitamente de que no debe usarse como fuente factual ni en produccion.
- Traduccion no entrenada: la categoria `aya` obtiene solo un 25,0% de respuestas buenas.
- Seguridad limitada: el rechazo de peticiones es inconsistente (77,8% en `tolak`).
- Contexto corto de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo indonesio; no hay soporte multilingue.
- Licencia CC BY-SA 4.0: es copyleft, por lo que el uso comercial exige compartir las obras derivadas bajo la misma licencia y atribuir al autor; conviene revisar las implicaciones antes de integrarlo en productos.
- Modelo de investigacion con 363 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- Riesgo de sesgos heredados del corpus indonesio (IndoCorpus-v3.0) y de la Wikipedia en indonesio, sin documentacion especifica de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trentz/IndoLM-L-v0.1-Instruct
- Modelo base: https://huggingface.co/Trentz/IndoLM-L-v0.1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
