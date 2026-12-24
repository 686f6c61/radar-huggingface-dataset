# stessee/kev-0.8b-ONNX

## Resumen

`stessee/kev-0.8b-ONNX` es una exportación no oficial a ONNX (int8, weight-only) del modelo de decisión Kev-0.8B v1.0, desarrollado por Jared Palmer. Kev no genera texto: recibe un documento junto con preguntas tipadas (`choice`, `noul`, `score`) y devuelve probabilidades calibradas sobre las opciones de cada pregunta. La exportación la publica el usuario de Hugging Face `stessee` y está pensada para su uso desde PromptForge.

La arquitectura subyacente es el backbone Qwen3.5-0.8B-Base con un adaptador LoRA de Kev fusionado, lo que da un modelo de aproximadamente 0,8 mil millones de parámetros basado en la arquitectura híbrida Gated DeltaNet de Qwen3.5. Sobre ese backbone se añade una cabeza de tipo pointer (`PointerHead`) que puntúa cada opción mediante un producto escalar normalizado y softmax con temperatura.

Su relevancia práctica reside en que permite ejecutar tareas de decisión calibrada (clasificación binaria, elección entre múltiples opciones y puntuación por niveles) sobre CPU mediante `onnxruntime`, sin necesidad de generar texto y con cuantización int8 de solo 0,93 GB. Es un caso de uso distinto al de un LLM generador: se emplea como componente de decisión dentro de pipelines deterministas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (Gated DeltaNet) con cabeza pointer adicional (Kev `PointerHead`) |
| Parametros totales | ~0,8 mil millones (modelo base Qwen3.5-0.8B + LoRA fusionado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del backbone Qwen3.5-0.8B-Base) |
| Tipos de cuantizacion | int8 weight-only (MatMulNBits 8 bits, embeddings en fp32); cabeza pointer en float32 |
| Idiomas soportados | No disponibles (el modelo no genera texto; la tokenización corre a cargo del tokenizer de Qwen3.5) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` + `onnx/model.onnx.data`) más `head.bin` y `head.json` en float32 |

## Arquitectura y entrenamiento

El modelo combina dos piezas. Por un lado, el backbone Qwen3.5-0.8B-Base (commit `dc7cdfe2` de `Qwen/Qwen3.5-0.8B-Base`), construido con la arquitectura híbrida Gated DeltaNet de Qwen3.5, al que se fusiona el adaptador LoRA de Kev-0.8B v1.0 (commit `bf75a6a8` de `jaredpalmer/kev-0.8b`). Por otro, la cabeza `PointerHead` original de Kev, que se distribuye por separado en `head.bin` (float32 little-endian: `q.weight` [256, 1024], `q.bias` [256], `k.weight` [256, 1024], `k.bias` [256]) y `head.json`, con `head_dim` 256, `hidden_size` 1024 y `temperature` 2.3510958125672174.

La exportación se realizó con el model builder de `onnxruntime-genai` 0.20.0 como int8 weight-only (MatMulNBits, 8 bits), manteniendo los embeddings en fp32 y con pesos alineados a 64 KiB para permitir memory-mapping. Se excluyen `lm_head` y la cabeza MTP; la salida del grafo es `last_hidden_state` con forma `[batch, seq, 1024]`. El grafo usa operadores contrib de onnxruntime (`LinearAttention`, `CausalConvWithState`, `GroupQueryAttention`, `MatMulNBits`) y funciona sobre onnxruntime 1.32 en Python y onnxruntime-node 1.30.0.

Kev puntúa cada pregunta como una fila causal propia con el formato `[<state> state… <q> instructions… (<opt> option… </opt>)×K <decide>]`, usando delimitadores especiales con IDs concretos (`<|fim_prefix|>`=248060 para state, `<|fim_middle|>`=248061 para q, `<|box_start|>`=248049 para opt, `<|box_end|>`=248050 para /opt, `<|fim_suffix|>`=248062 para decide). La puntuación se calcula con `q = Wq·h_d + bq`, `k_j = Wk·h_j + bk`, `z_j = (k_j·q) / sqrt(256) / temperature` y softmax sobre `z`, donde `h_d` es el estado oculto en `<decide>` y `h_j` el estado oculto en cada `</opt>`. Para `noul` las opciones son `["no", "yes"]` (respuesta = p(yes)); para `score` se asigna un nivel por opción (respuesta = Σ i·p_i); para `choice` se usa `"name: description"`.

No se documentan datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Decisión calibrada sobre opciones tipadas: `choice` (elegir entre varias alternativas etiquetadas), `noul` (decisión binaria sí/no con p(yes)) y `score` (puntuación por niveles ordenados con esperanza Σ i·p_i).
- Lectura de un documento más preguntas estructuradas; salida exclusivamente de probabilidades, sin generación de texto.
- Función de puntuación basada en producto escalar (pointer head) con temperatura calibrada, lo que permite obtener distribución completa sobre opciones.
- No soporta tool calling, function calling ni comportamiento de agente: no es un modelo generador.
- Capacidades multilingües: no documentadas; depende del tokenizer de Qwen3.5 y de los datos de entrenamiento de Kev, no detallados.
- Ejecución en CPU mediante onnxruntime y onnxruntime-node, con int8 weight-only y memory-mapping de pesos.
- Cabeza pointer exportada por separado (`head.bin` + `head.json`) para integrarla manualmente en el pipeline.

## Casos de uso

- Enrutamiento de documentos internos: para cada documento, puntuar con `choice` la categoría entre un conjunto de etiquetas (factura, contrato, incidencia, etc.) y añadir una pregunta `noul` de confirmación (p. ej. "¿requiere revisión humana?"). El formato de salida de probabilidades encaja en lógicas de umbral.
- Filtrado y cribado en pipeline de documentos: usar `noul` sobre preguntas como "¿contiene datos personales?", "¿menciona una fecha de vencimiento?" o "¿es una reclamación formal?", aprovechando la salida p(yes) para aplicar umbrales configurables.
- Clasificación con multietiqueta mediante preguntas independientes: plantear varias preguntas `noul` cortas sobre la misma página y agregar resultados con puntuación por umbral, sin necesidad de un LLM generador ni de llamadas a la API.
- Puntuación de riesgos o calidad: usar `score` con niveles ordenados (por ejemplo, severidad 0-4) y obtener la esperanza Σ i·p_i como valor continuo para ordenar o enrutar expedientes.
- Validación de formularios y extracción asistida: combinar una pregunta `noul` ("¿la tabla de importes está completa?") con una `choice` sobre el tipo de formulario para derivar al validador adecuado antes de ejecutar extracción con otro modelo.
- Ejecución embebida en entornos sin GPU: al ser int8 ONNX y correr en CPU (medido en 6–8,5 s por petición en 2 hilos de CPU en un portátil pequeño), es adecuado para añadir decisiones calibradas en herramientas de escritorio, backends Node y servicios internos.
- Componente de decisión en PromptForge: el modelo está exportado para y usado por PromptForge (`promptforge.codeuctivity.cloud`), por lo que encaja en pipelines que ya formateen la petición como `state`, `instructions` y opciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente una verificación de humo sobre 3 peticiones cortas (una de cada tipo: `choice`, `noul`, `score`) frente al código PyTorch de Kev (`kev @ 2074cc4`, bf16 en CPU; fp32 no cabía en la máquina de prueba de 3 GB):

| Comprobacion | Resultado |
|---|---|
| Diferencia absoluta maxima de probabilidad vs. referencia PyTorch (bf16) | 0,0045 |
| Coincidencia en la respuesta top | 3/3 |
| Concordanica onnxruntime-node vs. onnxruntime Python | < 1e-6 |
| Latencia | 6–8,5 s por petición en 2 hilos de CPU (portátil pequeño) |

La propia model card indica que se trata de un smoke test y no de una re-ejecución de las suites de evaluación de Kev.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 0,9 GB; el backbone ONNX (`model.onnx` + `model.onnx.data`) pesa 0,93 GB en int8 weight-only con embeddings fp32.
- Ejecución prevista en CPU (execution provider de CPU). Los pesos están alineados a 64 KiB para habilitar memory-mapping en onnxruntime.
- No requiere GPU; no se han documentado requisitos de VRAM ni resultados con GPU en la información disponible.
- Opciones de despliegue: `onnxruntime` 1.32 (Python) y `onnxruntime-node` 1.30.0. El grafo depende de operadores contrib (`LinearAttention`, `CausalConvWithState`, `GroupQueryAttention`, `MatMulNBits`), por lo que no es portable a otros runtimes sin conversión.
- Latencia observada: 6–8,5 s por petición en 2 hilos de CPU en un portátil pequeño. Throughput no disponible.
- La cabeza pointer se ejecuta aparte en float32 en el entorno del usuario a partir de `head.bin` y `head.json`; requiere también el preprocesado de delimitadores y el tokenizer de Qwen3.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| stessee/kev-0.8b-ONNX | ~0,8 B | No disponible | Decision calibrada sobre opciones, sin texto | Apache-2.0 | ONNX int8 + head.bin/head.json |
| jaredpalmer/kev-0.8b | ~0,8 B | No disponible | Igual que el anterior (modelo original) | Apache-2.0 | Pesos originales de Kev (no detallado en la informacion proporcionada) |
| Qwen/Qwen3.5-0.8B-Base | ~0,8 B | No disponible | Generacion de texto base | Apache-2.0 | Pesos del backbone Qwen3.5 |

Al comparar con un LLM generador del mismo tamaño (Qwen3.5-0.8B-Base) hay que tener en cuenta que Kev-ONNX no produce texto: solo devuelve probabilidades sobre opciones, lo que implica un pipeline de preprocesado más rígido (delimitadores especiales y formato de prompt formal) a cambio de salidas calibradas y deterministas.

## Limitaciones y advertencias

- No es un modelo generador: no se le pueden hacer preguntas abiertas, ni generar texto, ni usar tool calling o comportamiento de agente.
- La exportación es no oficial y la verifica el autor de la misma (`stessee`), no los autores originales de Kev ni de Qwen. La verificación se limita a 3 peticiones de humo; no hay evaluación completa de calidad ni de calibración sobre las suites de Kev.
- Los pesos int8 introducen cuantización (MatMulNBits 8 bits) y la referencia usada para la verificación fue bf16, no fp32, porque fp32 no cabía en la máquina de prueba de 3 GB; parte de la diferencia de 0,0045 puede deberse a redondeos de bf16.
- El grafo usa operadores contrib y versiones concretas de onnxruntime (1.32 en Python, 1.30.0 en Node): actualizaciones de versión pueden romper la ejecución.
- Requiere replicar manualmente el formato exacto de prompt (delimitadores con IDs fijos, reescritura de `<|name|>` a `⟨¦name¦⟩`, `position_ids` [3, 1, L], caches iniciales con formas y ceros concretas) y la cabeza pointer en float32 desde `head.bin`. Cualquier desviación produce probabilidades no válidas.
- La tokenización depende del tokenizer de Qwen3.5; los idiomas realmente soportados por Kev-0.8B no se documentan en la información disponible.
- Sesgos conocidos y riesgo de alucinación: el modelo no genera texto, pero sus probabilidades pueden ser poco fiables en dominios fuera de los datos de entrenamiento de Kev; no se documentan análisis de sesgo.
- No se ha confirmado soporte en GPU, ni throughput, ni comportamiento con documentos largos; la longitud de contexto del backbone no aparece en la información proporcionada.
- Licencia Apache-2.0 (hereda del modelo original y del backbone), por lo que permite uso comercial sin restricciones adicionales conocidas; no obstante, conviene verificar la licencia de Kev y de Qwen3.5-0.8B-Base por separado en sus repositorios originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stessee/kev-0.8b-ONNX
- Modelo original de Kev: https://huggingface.co/jaredpalmer/kev-0.8b
- Repositorio de Kev: https://github.com/jaredpalmer/kev
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- PromptForge (consumidor de la exportación): https://promptforge.codeuctivity.cloud/
- Archivos incluidos en el repo: `onnx/model.onnx`, `onnx/model.onnx.data`, `tokenizer.json`, `tokenizer_config.json`, `head.bin`, `head.json`, `REPRODUCE_scripts.txt`, `requirements.txt` (disponibles en el repositorio de Hugging Face).
