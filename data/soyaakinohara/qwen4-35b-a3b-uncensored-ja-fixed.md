# soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed

## Resumen

Qwen4-35B-A3B-Uncensored-ja-fixed es un ajuste fino (fine-tune) en japones del modelo multimodal MoE `OpenUncensored/Qwen4-35B-A3B-Uncensored`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`. Lo desarrolla el usuario soyaakinohara y su objetivo es doble: forzar la salida en japones (corrigiendo la deriva hacia glifos de chino simplificado del modelo base) y reforzar el soporte de tool calling o function calling en ese idioma. El checkpoint publicado es la fusion BF16 en formato Transformers, lista para cargar con `AutoModelForMultimodalLM`.

El modelo conserva la arquitectura del Qwen4-35B-A3B original: un transformer MoE multimodal con 35B parametros totales y aproximadamente 3B activos por token, 40 capas, entrada de vision, una gran tabla de embeddings n-gram y una cabeza MTP (multi-token prediction). El repositorio declara 56.823.261.843 parametros reales en safetensors y ocupa 113,7 GB en BF16 repartidos en 33 shards.

Es relevante ahora porque aborda un problema concreto y medible: la contaminacion de glifos chinos en la generacion japonesa. El autor documenta una auditoria de 20 prompts en la que el modelo pasa de 3,26 caracteres marcados por cada 1.000 (baseline pre-SFT) a 0 observados en la configuracion final con razonamiento desactivado. La licencia es no comercial, lo que condiciona fuertemente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4), 40 capas, cabeza MTP, tabla de embeddings n-gram |
| Parametros totales | 56.823.261.843 (segun safetensors); la model card describe 35B totales |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el repo; la model card menciona pruebas en MXFP4 |
| Idiomas soportados | Japones (objetivo del fine-tune); el modelo base es multilingue |
| Licencia | other (uso no comercial permitido, comercial prohibido); base Apache-2.0 preservada en `LICENSE-APACHE-2.0-BASE` |
| Formato de pesos | safetensors (33 shards BF16) + index json; tokenizer, processor y preprocesado de imagen/video |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal con 40 capas, vision integrada y una cabeza de prediccion multi-token (MTP) que el SFT no modifico: sus pesos originales permanecen en el checkpoint y puede reutilizarse un sidecar MTP del mismo upstream. La entrada admite texto e imagen (pipeline `image-text-to-text`), con processor y utilidades de preprocesado de imagen y video incluidas.

El linaje de entrenamiento es en tres etapas sobre `OpenUncensored/Qwen4-35B-A3B-Uncensored`: un SFT inicial en japones (checkpoint `SFT-600`), un checkpoint de tool use (`SFT-200`) y una fusion correctiva final `SFT-FIX`. Los corpus japoneses usados son subconjuntos filtrados de `llm-jp/magpie-sft-v1.0`, `llm-jp/oasst2-33k-ja`, `llm-jp/oasst1-21k-ja`, `llm-jp/databricks-dolly-15k-ja` y `llm-jp/llm-jp-4.1-thinking-sft-data`; la etapa de herramientas anade `Tonari-no-usagi/Japanese_Function_Calling_Dataset` y ejemplos sinteticos de llamadas a funciones. La pasada correctiva final uso 900 filas (450 sin herramienta de Magpie, 250 de tool calling mixto Tonari/sintetico y 200 replays de chat japones), una epoca, 112 actualizaciones de optimizador, learning rate 2e-5 y LoRA de rango 16 / alpha 32, con la fusion del adaptador parcheando 313 tensores en BF16. Los numeros `SFT-600` y `SFT-200` son pasos de optimizador, no filas de dataset.

## Capacidades

- Generacion de texto y razonamiento en japones, con modo de razonamiento activable (etiquetas think).
- Entrada multimodal de imagen y video a texto (pipeline `image-text-to-text`).
- Tool calling / function calling, reforzado especificamente para japones en la etapa `SFT-200`.
- Razonamiento multi-paso y uso en agentes mediante llamadas a herramientas.
- Capacidades multilingues heredadas del modelo base, aunque el ajuste prioriza el japones.
- Generacion de codigo y matematicas como capacidades heredadas del base (no validadas en la model card).
- Prediccion multi-token (cabeza MTP) disponible para decodificacion especulativa si se reutiliza el sidecar correspondiente.

## Casos de uso

- Atencion al cliente en japones: el ajuste corrige la deriva hacia glifos chinos, lo que reduce errores de calidad en respuestas dirigidas a usuarios japoneses; encaja en flujos conversacionales multi-turno siempre que el contexto disponible sea suficiente.
- Asistentes con tool calling en japones: el checkpoint incluye ejemplos de function calling y paso una prueba local estricta de 6/6 en formato y argumentos, por lo que sirve para prototipos de agentes que invocan APIs en ese idioma.
- Procesamiento de documentos con imagen: al admitir entrada image-text-to-text, puede extraer y resumir informacion de capturas, formularios o paneles en japones.
- Investigacion sobre sesgos y censura: al ser un modelo "uncensored", es util para estudiar comportamiento en dominios restringidos, siempre dentro del marco legal y etico aplicable.
- Evaluacion de calidad linguistica: sirve como referencia para medir reduccion de contaminacion de glifos chinos en modelos japoneses, replicando la auditoria de 20 prompts del autor.
- Generacion de datos sinteticos en japones: puede producir pares instruccion-respuesta o ejemplos de tool calling para aumentar corpus de entrenamiento, con revision humana posterior.
- Despliegue en hardware limitado por su naturaleza MoE: con unos 3B parametros activos, es candidato para inferencia con cuantizacion en una sola GPU, aunque el peso total de 113,7 GB en BF16 exige planificacion de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta la auditoria de glifos CJK y una prueba de tool calling:

| Prueba | Configuracion | Resultado |
|---|---|---|
| Auditoria de glifos CJK (20 prompts) | Baseline pre-SFT, reasoning low | 52/15.962 caracteres marcados (3,26 por 1.000); 11/20 respuestas con glifo marcado |
| Auditoria de glifos CJK (20 prompts) | SFT-FIX MXFP4, prompt de sistema japones, reasoning off | 0/10.764 observados; limite superior unilateral 95% aprox. 0,28 por 1.000; 0/20 respuestas |
| Tool calling estricto local | reasoning on, `--reasoning-format none` | 6/6 correctos (prueba de formato y argumentos, no benchmark general) |

## Requisitos de hardware

- VRAM para BF16: el checkpoint completo ocupa 113,7 GB, por lo que requiere multiples GPU o una GPU de gran memoria (H100 80 GB no basta en una sola tarjeta).
- Cuantizacion: la model card cita pruebas en MXFP4; con cuantizaciones de 4 bits el peso total baja a decenas de GB, aunque no se publican cifras exactas de VRAM.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; para cuantizado, GPUs consumer de 24 GB (RTX 4090) o 48 GB podrian ser viables segun el esquema, sin datos confirmados.
- Despliegue: Transformers con soporte Qwen4 (el config registra `5.26.0.dev0`), `AutoModelForMultimodalLM` y `AutoProcessor` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-ja-fixed | 56,8B (aprox. 3B activos) | No disponible | other (no comercial) | Fine-tune japones con tool calling y correccion de glifos |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales (aprox. 3B activos) | No disponible | No disponible | Base inmediata del modelo; sin ajuste japones |
| Qwen/Qwen4-35B-A3B | 35B totales (aprox. 3B activos) | No disponible | Apache-2.0 (segun la model card) | Modelo original de Qwen, multimodal MoE |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: el uso comercial esta prohibido; cualquier despliegue en produccion con animo de lucro queda fuera de los terminos.
- Derechos de datos: el entrenamiento incluye Dolly JA (CC-BY-SA-3.0), Tonari Function Calling (CC-BY-NC-4.0) y datos de razonamiento de LLM-jp con terminos variables, lo que condiciona la redistribucion.
- La licencia del modelo no otorga derechos sobre los datos subyacentes ni anula terminos de terceros mas restrictivos.
- La auditoria de glifos se hizo con 20 prompts y razonamiento desactivado; el autor advierte que no debe generalizarse a otras configuraciones de razonamiento o parser.
- En la auditoria final, 6 de 20 respuestas contenian tramos largos en ingles, principalmente vocabulario tecnico.
- La prueba de tool calling es de formato y argumentos (6 casos), no un benchmark general de uso de herramientas.
- Al ser un modelo "uncensored", puede generar contenido sensible; requiere filtros y supervision en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad.
- Longitud de contexto no documentada, lo que impide planificar cargas de contexto largo con garantias.
- El autor no conservo las etiquetas de origen de las filas de herramientas, por lo que se desconoce la proporcion exacta Tonari/sintetico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed
- Modelo base inmediato: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset LLM-jp Magpie SFT: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Dataset LLM-jp OASST2 JA: https://huggingface.co/datasets/llm-jp/oasst2-33k-ja
- Dataset LLM-jp OASST1 JA: https://huggingface.co/datasets/llm-jp/oasst1-21k-ja
- Dataset LLM-jp Dolly JA: https://huggingface.co/datasets/llm-jp/databricks-dolly-15k-ja
- Dataset LLM-jp Thinking SFT: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data
- Dataset Tonari Japanese Function Calling: https://huggingface.co/datasets/Tonari-no-usagi/Japanese_Function_Calling_Dataset
