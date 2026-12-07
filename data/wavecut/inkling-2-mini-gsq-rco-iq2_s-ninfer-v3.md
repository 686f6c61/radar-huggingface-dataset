# WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-v3

## Resumen

Inkling 2 Mini GSQ-RCO IQ2_S NInfer v3 es un artefacto de inferencia publicado por WaveCut para el motor NInfer (rama `master` de `iamwavecut/ninfer-all`), construido sobre el modelo Inkling 2 Mini de Thinking Machines. El modelo original es un transformer con bucles (looped transformer) de tipo mezcla de expertos (MoE) con 26.400 millones de parametros totales y 3.400 millones activos por token. Esta variante concreta parte del GGUF GSQ-RCO IQ2_S de ISTA-DASLab (2,75 bits por peso de media) y conserva los bloques ggml byte a byte, sin recuantizar las matrices: el motor multiplica los bloques en su sitio.

El interes de esta publicacion es doble. Por un lado, permite ejecutar un MoE de 26,4 B en hardware modesto gracias a la cuantizacion de 2,75 bits y a la posibilidad de mantener los expertos enrutados en GPU, en memoria anfitriona fijada (pinned) o leerlos directamente del fichero. Por otro, integra en un unico artefacto la torre de vision en Q8_0, el drafter DSpark del release original y el drafter DFlash2 de incoai (este ultimo recuantizado a Q8_G32), habilitando decodificacion especulativa, tool calling con salida JSON compatible con OpenAI y entrada image-text-to-text.

La relevancia actual radica en que demuestra un pipeline de cuantizacion agresiva (GSQ con asignaciones de rejilla aprendidas y RCO que elige el tipo ggml de cada tensor bajo un presupuesto de tamano) que, segun ISTA-DASLab, conserva el 94,3 % del rendimiento medio del release en AIME25, GPQA-Diamond y LiveCodeBench v6. La licencia Apache 2.0 facilita su uso comercial, aunque la informacion disponible sobre idiomas y benchmarks propios es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y mezcla de expertos (MoE); 24 capas almacenadas ejecutadas como 48 visitas (preludio 0-5, nucleo 6-17 tres veces, coda 18-23) |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B por token |
| Longitud de contexto | No disponible de forma explicita; la atencion de las capas 5, 11, 17 y 23 cubre todas las posiciones y el resto 1.024 posiciones; la tabla de distancias aprendida tiene 1.024 entradas; la torre de vision admite hasta 4.096 posiciones por imagen |
| Tipos de cuantizacion | GSQ-RCO IQ2_S (2,75 bits por peso de media); mezcla por tensor: IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0 en proyecciones de atencion; IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S en bancos [gate; up]; Q2_0 e IQ4_NL en bancos down; BF16 en tabla de tokens y proyecciones relativas; FP32 en router, convoluciones, normas y controladores; vision Q8_0; DFlash2 Q8_G32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3), libreria `ninfer` |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles: 24 capas fisicas se ejecutan como 48 visitas, de modo que el nucleo (capas 6-17) se recorre tres veces con los mismos pesos, cada visita con sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y mecanismo de sinks; las capas 5, 11, 17 y 23 atienden todas las posiciones y el resto se limita a 1.024. La capa MoE tiene 128 expertos enrutados, 8 activos por token, puntuaciones sigmoid con sesgo de seleccion, activacion SiTU sobre la concatenacion [gate; up] de anchura 1.152 y ningun experto compartido. La cabeza de salida esta desligada de la tabla de tokens (201.024 filas, 200.058 puntuadas, soft cap de 30).

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original. La innovacion tecnica destacable de este artefacto es el esquema de cuantizacion GSQ-RCO: GSQ aprende asignaciones de rejilla y escalas por tensor, y RCO selecciona el tipo ggml de cada tensor bajo un presupuesto de tamano, lo que produce una mezcla heterogenea de tipos por capa. Ademas, el artefacto integra decodificacion especulativa mediante el drafter DSpark del release (tres bloques no causales con cabeza de Markov recurrente de rango 256) y el drafter DFlash2 de incoai (cinco capas de ventana deslizante de 2.048 posiciones y 7 mascaras).

## Capacidades

- Generacion de texto y razonamiento, con el razonamiento del modelo en sus propios bloques.
- Generacion de codigo y matematicas, evaluado por ISTA-DASLab en LiveCodeBench v6 y AIME25.
- Vision: entrada image-text-to-text mediante torre ViT con fila de clase, filas de posicion redimensionadas, cabezas con rotacion 2D, fusion 2x2 y proyector de dos capas, hasta 4.096 posiciones por imagen.
- Tool calling: los bloques JSON de llamada a herramienta se devuelven como tool calls compatibles con OpenAI, con argumentos estrictos y salida estructurada.
- Soporte de agentes y razonamiento multi-paso, con decisiones tipadas y reranking.
- Decodificacion especulativa con DSpark (por defecto con una peticion en curso), DFlash2 (`--spec dflash2`) o por busqueda en contexto.
- Concurrencia de una a ocho peticiones con reutilizacion de prefijo de prompt.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con reutilizacion de prefijo de prompt y hasta ocho peticiones concurrentes, lo que reduce el coste de prellenado en dialogos largos.
- Generacion de codigo en produccion: soporta tool calling con argumentos estrictos y salida estructurada, de modo que puede integrarse en pipelines de CI/CD para generar parches, invocar herramientas de build o consultar APIs con esquemas validados.
- Agentes multi-paso con herramientas: la devolucion de tool calls en formato OpenAI y las decisiones tipadas permiten orquestar agentes que encadenan busquedas, ejecuciones y reranking sin adaptadores adicionales.
- Analisis de documentos con imagenes: la torre de vision en Q8_0 admite hasta 4.096 posiciones por imagen, util para extraer datos de capturas, formularios o diagramas combinados con texto.
- Asistencia matematica y razonamiento tecnico: el modelo conserva segun ISTA-DASLab el 94,3 % del rendimiento del release en AIME25 y GPQA-Diamond, adecuado para tutoria o verificacion de pasos intermedios.
- Despliegue en hardware de gama alta para consumo: al permitir mantener los expertos enrutados en memoria anfitriona fijada o leerlos del fichero, puede servirse en una sola GPU con RAM del sistema como respaldo, reduciendo el coste frente a un modelo denso de 26 B.
- Prototipado de decodificacion especulativa: los dos drafters incluidos (DSpark y DFlash2) permiten comparar estrategias de aceleracion sobre el mismo modelo objetivo sin cambiar de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico aportado es la medicion de ISTA-DASLab de que la cuantizacion IQ2_S conserva el 94,3 % del rendimiento medio del release sobre AIME25, GPQA-Diamond y LiveCodeBench v6.

| Benchmark | Release original | IQ2_S (relativo) |
|---|---|---|
| Media de AIME25, GPQA-Diamond y LiveCodeBench v6 | 100 % | 94,3 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 10,5 GB, lo que da una cota inferior del peso en disco; con cache KV, estados de convolucion y margen de trabajo, se recomienda al menos 16-24 GB de VRAM si los expertos se leen del fichero o residen en memoria anfitriona.
- GPU recomendadas: A100, H100 o RTX 4090 para mantener expertos enrutados en GPU; GPUs consumer de 24 GB como la RTX 4090 son viables con expertos en memoria anfitriona fijada.
- Cabe en GPU consumer: si, en RTX 4090 y modelos con 24 GB o mas, siempre que se acepte el intercambio de expertos entre GPU, RAM fijada y disco.
- Opciones de despliegue: motor NInfer (rama `master` de `iamwavecut/ninfer-all`), que es el unico soportado por este artefacto; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; la decodificacion especulativa con DSpark o DFlash2 y la reutilizacion de prefijo de prompt estan disenadas para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling 2 Mini GSQ-RCO IQ2_S NInfer v3 | 26,4 B | 3,4 B | No disponible | Apache 2.0 | GGUF NInfer | Vision, dos drafters, 2,75 bits por peso |
| Inkling 2 Mini GSQ-RCO IQ3_S NInfer v3 | 26,4 B | 3,4 B | No disponible | Apache 2.0 | GGUF NInfer | Misma familia, mayor precision (IQ3_S) |
| Inkling 2 Mini UD-IQ1_M NInfer v3 | 26,4 B | 3,4 B | No disponible | Apache 2.0 | GGUF NInfer | Cuantizacion Unsloth, menor tamano |
| Inkling 2 Mini UD-Q8_K_XL NInfer v3 | 26,4 B | 3,4 B | No disponible | Apache 2.0 | GGUF NInfer | Cuantizacion Unsloth, alta precision |
| Inkling 2 Mini APEX-I MiniPlus V2.1 NInfer v3 | 26,4 B | 3,4 B | No disponible | Apache 2.0 | GGUF NInfer | Variante APEX-I MiniPlus |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo del modelo original ni de esta cuantizacion.
- Riesgo de alucinacion: no cuantificado; la cuantizacion a 2,75 bits puede degradar la fidelidad en tareas de conocimiento factual, y el autor no publica evaluaciones especificas de alucinacion.
- Limitaciones de contexto o idioma: la ventana efectiva de la mayoria de capas es de 1.024 posiciones, aunque cuatro capas atienden todas las posiciones; no se documentan los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original y de los componentes de terceros (torre de vision de ggml-org, drafter DSpark de Unsloth, DFlash2 de incoai) antes de redistribuir.
- Dependencia del motor: el artefacto esta disenado exclusivamente para NInfer v3; no es portable a llama.cpp, vLLM ni Ollama sin conversion.
- Precision heterogenea: la mezcla de tipos por tensor (IQ1_S a Q8_0, con bancos down en Q2_0 e IQ4_NL) implica que el rendimiento puede variar de forma no uniforme segun la tarea.
- Soporte: el autor solicita patrocinio para costear las GPU de desarrollo, lo que supone un riesgo de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-v3
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de origen: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Variante IQ3_S: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-v3
- Variante UD-IQ1_M: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-v3
- Variante UD-Q2_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3
- Variante UD-Q3_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3
- Variante UD-IQ4_XS: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3
- Variante UD-Q8_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-v3
- Variante APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3
- Drafter DFlash2 de incoai: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Paper de referencia: https://arxiv.org/abs/2604.18556
- Contacto del autor: https://selit.ski/#contact
