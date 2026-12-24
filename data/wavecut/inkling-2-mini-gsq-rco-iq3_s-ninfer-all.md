# WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all

## Resumen

Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all es un artefacto cuantizado en formato GGUF del modelo Inkling 2 Mini de Thinking Machines, publicado por WaveCut para su motor de inferencia NInfer-all. El modelo base es un transformer con arquitectura *looped* (24 capas almacenadas que se ejecutan como 48 visitas: un preludio de 6 capas, un núcleo de 12 capas repetido tres veces con los mismos pesos y una coda de 6 capas) combinado con una mezcla de expertos (MoE) de 26,4 mil millones de parámetros totales y 3,4 mil millones activos por token.

La cuantización procede del GGUF GSQ-RCO IQ3_S de ISTA-DASLab (3,50 bits por peso), que aplica asignaciones y escalas de rejilla aprendidas (GSQ) y selección automática del tipo ggml por tensor bajo un presupuesto de tamaño (RCO). WaveCut conserva los bloques ggml byte a byte, mantiene en BF16 la tabla de tokens y las proyecciones relativas y añade la torre de visión en Q8_0, el borrador DSpark original y el borrador DFlash2 de incoai cuantizado a Q8 en grupos de 32.

Su relevancia ahora radica en que empaqueta un MoE multimodal de 26 B en 12,9 GB con decodificación especulativa y soporte de tool calling, lo que permite desplegarlo en GPU de gama alta pero asequible, a costa de depender exclusivamente del fork NInfer-all (el NInfer upstream no lo soporta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas repetidas (*looped transformer*) + MoE; 24 capas almacenadas en 48 visitas (preludio 6, núcleo 12 x3, coda 6) |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B por token |
| Longitud de contexto | No disponible (la model card solo indica ventanas de atención de 1.024 posiciones en la mayoría de capas y atención global en las capas 5, 11, 17 y 23) |
| Tipos de cuantizacion | IQ3_S (3,50 bits/peso) en las matrices; Q8_0 en la torre de visión; BF16 en tabla de tokens y proyecciones relativas; Q8_G32 en el borrador DFlash2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato de bloques ggml para NInfer v3) |

## Arquitectura y entrenamiento

El modelo base es un *looped transformer* sparse: las 24 capas almacenadas se ejecutan como 48 visitas, de modo que el núcleo de 12 capas reutiliza los mismos pesos tres veces, cada visita con sus propias claves, valores e historiales de convolución. La atención usa 24 cabezas de consulta sobre 8 cabezas KV de 128 dimensiones, sin rotación, con una tabla aprendida de 1.024 distancias y *attention sinks*; las capas 5, 11, 17 y 23 atienden todas las posiciones y el resto se restringe a 1.024.

La parte MoE dispone de 128 expertos enrutados, con 8 activos por token, puntuaciones sigmoideas más un sesgo de selección, activación SiTU sobre [gate; up] de anchura 1152 y sin experto compartido. La cuantización GSQ-RCO asigna a cada tensor su rejilla y escalas aprendidas y elige el tipo ggml bajo un presupuesto de tamaño; IQ3_S es la variante mayor de las cuatro y la recomendada por ISTA-DASLab, que midió un 99,2 % del rendimiento medio de la versión original sobre AIME25, GPQA-Diamond y LiveCodeBench v6. No se dispone de datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento emitido en bloques propios (etiquetas think).
- Generación de código, respaldada por los resultados de LiveCodeBench v6 citados por ISTA-DASLab.
- Comprensión de imágenes mediante la torre de visión incluida (pipeline image-text-to-text).
- *Tool calling* y llamadas a función: los bloques JSON del modelo se devuelven como *tool calls* en formato OpenAI, con salida estructurada y argumentos de herramienta estrictos.
- Decisiones tipadas y *reranking*.
- Decodificación especulativa con el borrador DSpark (activo por defecto con una sola petición), con el borrador DFlash2 de incoai (opción `--spec dflash2`) o por búsqueda en contexto.
- Servicio concurrente de 1 a 64 peticiones con reutilización de prefijos de prompt.
- Ejecución de los expertos enrutados en GPU, en memoria anfitriona fijada o leídos directamente del archivo.

## Casos de uso

- Atención al cliente multimodal automatizada: el modelo acepta imágenes y texto y mantiene conversaciones multi-turno con reutilización de prefijos de prompt, hasta 64 peticiones concurrentes en un solo despliegue.
- Agentes con uso de herramientas: los bloques JSON de llamada se devuelven como *tool calls* compatibles con OpenAI, con argumentos estrictos y salida estructurada, lo que permite encadenar varios pasos dentro de un orquestador estándar.
- Asistentes de programación en producción: el modelo rinde cerca del original en LiveCodeBench v6 (99,2 % de media con IQ3_S según ISTA-DASLab) y puede invocar herramientas de compilación o de consulta de repositorios.
- Copiloto de documentos con capturas o diagramas: la torre de visión en Q8_0 procesa la entrada de imagen y el razonamiento se devuelve en bloques separados, útil para extraer información de capturas de pantalla o gráficas.
- Reranking y clasificación con decisiones tipadas: la salida tipada del motor permite ordenar candidatos o emitir etiquetas con formato fijo sin postprocesado frágil.
- Inferencia de bajo coste en una sola GPU: con 3,4 B de parámetros activos y expertos que pueden residir en memoria anfitriona fijada o leerse del archivo GGUF, el modelo cabe en tarjetas de 24 GB o se descarga parcialmente a RAM.
- Evaluación de razonamiento matemático y científico sin acceso a la versión completa de 16 bits: IQ3_S conserva el 99,2 % del rendimiento medio en AIME25, GPQA-Diamond y LiveCodeBench v6, según las mediciones de ISTA-DASLab.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la información disponible. El único dato cuantitativo es la medición de ISTA-DASLab de que la cuantización IQ3_S conserva el 99,2 % del rendimiento medio de la versión original sobre AIME25, GPQA-Diamond y LiveCodeBench v6.

## Requisitos de hardware

- Tamaño del repositorio: 12,9 GB, con lo que la inferencia completa necesita al menos esa cantidad entre VRAM y memoria anfitriona.
- La model card indica que los expertos enrutados pueden ejecutarse en GPU, en memoria anfitriona fijada o leerse directamente del archivo: esto permite ajustar la VRAM necesaria según cuántos expertos se carguen en la tarjeta.
- No se han publicado cifras concretas de VRAM por cuantización, ni GPU recomendadas, ni latencia o throughput estimados.
- Despliegue: exclusivamente mediante NInfer-all (rama `master` de iamwavecut/ninfer-all), desde sus releases de GitHub o con la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para arquitecturas Pascal y Volta). El NInfer upstream no admite este artefacto.
- No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini GSQ-RCO IQ3_S (este) | 26,4 B totales, 3,4 B activos | No disponible | 99,2 % del original (media AIME25, GPQA-Diamond, LiveCodeBench v6) | Apache 2.0 | GGUF para NInfer-all, 12,9 GB |
| Inkling-2-Mini GSQ-RCO IQ2_S | No disponible | No disponible | No disponible | Apache 2.0 | GGUF para NInfer-all |
| Inkling-2-Mini (original en BF16, thinkingmachines) | 26,4 B totales, 3,4 B activos | No disponible | Referencia (base) | No disponible en la información | Hugging Face |
| Inkling-2-Mini UD-IQ1_M / UD-Q2_K_XL / UD-Q3_K_XL / UD-IQ4_XS / UD-Q8_K_XL (Unsloth) | 26,4 B totales, 3,4 B activos | No disponible | No disponible | Apache 2.0 | GGUF para NInfer-all |
| Inkling-2-Mini APEX-I MiniPlus V2.1 | No disponible | No disponible | No disponible | No disponible | GGUF para NInfer-all |

No se dispone de datos de modelos externos a la familia Inkling 2 Mini para una comparación cruzada.

## Limitaciones y advertencias

- Dependencia total de NInfer-all: el artefacto no funciona con NInfer upstream ni con los motores de inferencia habituales (llama.cpp, vLLM, Ollama, TGI). El motor debe instalarse desde el fork de WaveCut o mediante su imagen Docker.
- La ejecución en GPU requiere CUDA 13.4, o CUDA 12.9 si la tarjeta es Pascal o Volta.
- Las capas 5, 11, 17 y 23 atienden todas las posiciones, pero la mayoría de capas se limitan a ventanas de 1.024 posiciones; la longitud de contexto total no está documentada y puede condicionar tareas de contexto largo.
- El modo de razonamiento usa bloques separados y las llamadas a herramientas siguen un formato JSON específico devuelto como *tool calls* en formato OpenAI; los clientes deben respetar ese contrato.
- No se documentan sesgos conocidos, riesgo de alucinación ni idiomas soportados.
- Solo se dispone de cifras de rendimiento agregadas (99,2 % de media) sin desglose por benchmark, por lo que la degradación por tarea concreta es desconocida.
- La licencia declarada es Apache 2.0, pero las condiciones de la versión original de Thinking Machines no aparecen en la información disponible.
- El repositorio tiene 3 me gusta y 9.611 descargas en el momento de la consulta; el autor sustenta los costes de GPU con patrocinio propio, lo que puede afectar a la continuidad del mantenimiento.

## Enlaces

- https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all
- https://huggingface.co/thinkingmachines/Inkling-2-Mini
- https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all
- https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all
- https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
- https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all
- https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
- https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
- https://github.com/iamwavecut/ninfer-all
- https://github.com/iamwavecut/ninfer-all/releases/latest
- https://github.com/Neroued/ninfer
- https://selit.ski/#contact
- https://arxiv.org/abs/2604.18556 (referencia arxiv:2604.18556 en las etiquetas del repositorio)
