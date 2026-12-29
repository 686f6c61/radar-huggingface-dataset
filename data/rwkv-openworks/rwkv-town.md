# RWKV-OpenWorks/RWKV-Town

## Resumen

RWKV-Town es un banco de pesos y adaptadores publicado por RWKV-OpenWorks sobre la arquitectura RWKV-7, orientado a la simulacion de un pueblo virtual 3D con multiples NPC y a un sandbox de investigacion detectivesca. El repositorio distribuye variantes de 1.5B y 2.9B parametros, junto con adaptadores NoRA (capability adapters) y capsulas de estado recurrente `S_0` para cada personaje.

El objetivo del proyecto es estudiar la fiabilidad de NPC recurrentes en horizontes largos, el uso de registros epistemicos deterministas de memoria y la capacidad de mantener varios personajes simultaneamente bajo un presupuesto fijo de VRAM. Para ello emplea una arquitectura desacoplada en tres etapas: ajuste completo de dominio, alineamiento de protocolo con separacion de pensamiento, habla y accion, y ajuste exclusivo del estado inicial recurrente para fijar la personalidad sin introducir prompts largos en cada turno.

Es relevante porque ejemplifica un enfoque alternativo a los transformers con atencion cuadratica para IA de videojuegos: el coste por token de RWKV-7 es constante, y el estado recurrente permite cachear conversaciones y personajes de forma explicita en disco, lo que facilita escalar el numero de NPC en un mismo servidor. Los pesos se publican bajo licencia Apache 2.0 y el modelo esta etiquetado unicamente para chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente lineal, no transformer), con decodificacion por estado |
| Parametros totales | 1.5B y 2.9B (dos variantes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la variante 2.9B (confirmado en la model card); no disponible para 1.5B |
| Tipos de cuantizacion | W8A16 (ficheros `.rwkvq` de 1.5B), BF16 puro (2.9B), adaptadores NoRA en BF16 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rwkvq` (W8A16), `.pth` (BF16), adaptadores `.pth`, capsulas de estado `S_0` en `.pth`; tokenizador en texto plano `rwkv_vocab_v20230424.txt` |

## Arquitectura y entrenamiento

El modelo se basa en RWKV-7, una arquitectura recurrente de estado con coste lineal por token y decodificacion en tiempo constante O(1) respecto a la longitud de la secuencia. El entrenamiento se divide en tres etapas desacopladas. En la etapa 1 (`TownBase`) se realiza ajuste completo de dominio para desplazar la capacidad del modelo desde plantillas genericas de asistente hacia dialogo chino multi-personaje con subtexto y anclaje cotidiano; la variante de 1.5B se entreno con 395.7M tokens y la de 2.9B con 1.66B tokens, alcanzando en esta ultima una `val_ppl` de 4.508 con contexto de 4096.

La etapa 2 aplica supervisacion con mascaras por segmento sobre entradas estructuradas `[场景]/[时间]/[关系]/[已知记忆]` para producir tres salidas diferenciadas: etiquetas think (calculo interno oculto), `<say>` (habla superficial) y `<act/>` (intencion de accion determinista en el mundo 3D). El alineamiento se materializa en adaptadores NoRA de alto rango (`r=32` para 1.5B, `r=64` para 2.9B); en la variante 2.9B se usaron 46.6k trayectorias adversariales de interrogatorio y se fusionaron sin perdida en BF16. La etapa 3 congela todos los pesos y ajusta unicamente el estado recurrente inicial `S_0`, generando capsulas de 6.1 MB (1.5B, 5 personajes) y 11 MB (2.9B, 8 personajes) que codifican la personalidad de cada NPC sin necesidad de reenviar prompts de persona largos en cada turno.

## Capacidades

- Generacion de texto en chino con estilo de dialogo natural multi-personaje.
- Separacion explicita de razonamiento interno (etiquetas think), habla y acciones mediante `[已知记忆]` y marcadores `<say>` / `<act/>`.
- Emision de intenciones de accion deterministas para integrarse en mundos 3D.
- Memoria episodica y estado recurrente persistente por personaje via capsulas `S_0` y cache de estados en SQLite.
- Adaptadores NoRA intercambiables en caliente para cambiar entre protocolos (por ejemplo, NPC generico frente a detective adversarial).
- Soporte de conversaciones multi-turno con cacheo de prefijos en VRAM y RAM.
- Capacidad multilingue limitada al chino segun los metadatos del repositorio.
- No se documentan capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Simulacion de NPC en videojuegos 3D: cada personaje se carga como una capsula `S_0` de 6.1 MB y el motor recurrente genera habla y acciones a coste constante, permitiendo mantener decenas de NPC activos en una sola GPU sin reenviar prompts de persona.
- Investigacion en memoria episodica de agentes: el proyecto incluye un "four-layer memory gateway" que permite estudiar como se ancla la recuperacion de recuerdos en entradas `[已知记忆]` y medir el efecto de la memoria determinista en la coherencia a largo plazo.
- Sandboxes de interrogatorio detectivesco: la variante 2.9B con adaptador `r=64` se entreno sobre 46.6k trayectorias adversariales, adecuada para probar estrategias de entrevista y deteccion de contradicciones en personajes con conocimiento acotado.
- Prototipado rapido de mundos virtuales en estaciones de trabajo consumer: la version 1.5B en W8A16 ocupa 1.60 GiB y puede cargarse en GPUs de 6-8 GB, lo que permite iterar sobre guiones y personalidades sin infraestructura de cluster.
- Evaluacion de eficiencia de arquitecturas recurrentes: al tener coste O(1) por token y cache de estado en SQLite, sirve como referencia para comparar throughput y consumo de memoria frente a transformers con KV cache creciente.
- Generacion de dialogos ramificados con subtexto en chino: el modelo distingue habla y pensamiento, lo que facilita producir guiones o narrativa interactiva en los que el texto visible y el interno se gestionan por separado.
- Integracion en motores C++/CUDA: el repo incluye `rwkv_lightning_cuda`, con servidor HTTP y cache de estados por niveles (VRAM, RAM, SQLite), apto para despliegues con multiples sesiones concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion presente en la model card es la perplejidad de validacion de la variante 2.9B en etapa 1 (`val_ppl=4.508` con `ctx=4096`).

## Requisitos de hardware

- VRAM para 1.5B: aproximadamente 1.60 GiB en pesos W8A16, mas overhead de cache de prefijos; la model card indica que la variante 1.5B S2 esta pensada para GPUs consumer de 6-8 GB.
- VRAM para 2.9B: 5.50 GiB en pesos BF16, mas cache de prefijos y estados; la model card recomienda 12 GB o mas de VRAM para esta variante de alta precision.
- Los estados `S_0` por personaje ocupan 6.1 MB (1.5B) y 11 MB (2.9B), por lo que el numero de NPC concurrentes escala principalmente con el presupuesto de cache L1/L2.
- Despliegue principal: motor propio `rwkv_lightning_cuda` (C++/CUDA) con servidor HTTP y cache de prefijos configurable (`--prefix-cache-capacity vram:1G,ram:4G`) y base de estados en SQLite.
- No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la libreria asociada al repo es `rwkv`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Idiomas | Licencia | Benchmark |
|---|---|---|---|---|---|---|
| RWKV-Town 1.5B | 1.5B | no disponible | RWKV-7 recurrente | zh | Apache 2.0 | val_ppl no disponible |
| RWKV-Town 2.9B | 2.9B | 4096 | RWKV-7 recurrente | zh | Apache 2.0 | val_ppl 4.508 (etapa 1) |
| RWKV-7 estandar (ajustes alternativos) | 1.5B / 2.9B | no disponible | RWKV-7 recurrente | no disponible | Apache 2.0 | no disponible |
| Qwen2.5 3B | 3B | no disponible | Transformer con atencion completa | multiidioma | no disponible | no disponible |

No se dispone de informacion adicional sobre modelos comparables en la ventana de busqueda; los datos de filas distintas de RWKV-Town se indican como no disponibles salvo lo senalado.

## Limitaciones y advertencias

- El modelo esta etiquetado solo para chino; el rendimiento fuera de ese idioma no esta evaluado y previsiblemente sera deficiente.
- No se han publicado resultados de benchmarks ni evaluaciones de calidad en dialogo; solo hay perplejidad de validacion para la variante 2.9B en etapa 1.
- El modelo es experimental segun la propia model card; no debe tratarse como un asistente general ni como un sistema de produccion sin evaluacion previa.
- Riesgo de alucinacion en memorias y hechos: los registros epistemicos se codifican como entrada estructurada, pero no hay garantia de que el modelo respete la veracidad frente a contradicciones.
- Las salidas `<act/>` son intenciones de accion: la ejecucion y validacion en el mundo 3D debe implementarse en el stack anfitrion, no delegarse al modelo.
- Los adaptadores NoRA dependen del rango con el que se entrenaron (`r=32` para 1.5B y `r=64` para 2.9B); mezclar adaptadores de distinto rango o mezclar variantes de tamano puede no ser compatible.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento no se detallan, por lo que no hay verificacion publicada sobre su procedencia.
- El repositorio tiene 0 descargas y 0 likes en la fecha indicada, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RWKV-OpenWorks/RWKV-Town
- Motor de inferencia y entrenamiento C++/CUDA: https://github.com/w1c2j3/rwkv_lightning_cuda
