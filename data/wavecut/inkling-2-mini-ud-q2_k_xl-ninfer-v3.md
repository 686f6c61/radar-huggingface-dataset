# WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3

## Resumen

Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3 es un artefacto de inferencia en formato GGUF del modelo Inkling 2 Mini de Thinking Machines, cuantizado por Unsloth en UD-Q2_K_XL y empaquetado por WaveCut para el motor NInfer-all (fork de NInfer del repositorio iamwavecut/ninfer-all). El modelo base es un transformer con bucle ("looped transformer") de tipo mezcla de expertos (MoE) con 26,4 mil millones de parametros totales y 3,4 mil millones activos por token, con capacidades de vision, razonamiento, tool calling y decodificacion especulativa.

Este artefacto concreto es una cuantizacion de 2 bits (la mayor dentro de esa precision, 1,1 GB por encima de UD-IQ1_M) que conserva los bloques ggml del GGUF original byte a byte, de modo que el motor multiplica los bloques in situ sin recuantizar matrices. Incluye la torre de vision en Q8_0, el drafter DSpark del release y el drafter DFlash2 de incoai (este ultimo cuantizado a Q8_G32). El repositorio ocupa 31,1 GB y acumula 6.469 descargas.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 26,4B en hardware con memoria muy limitada gracias a la cuantizacion de 2 bits, con soporte de concurrencia (hasta ocho peticiones simultaneas con reutilizacion de prefijo), salida estructurada, argumentos estrictos de herramientas y decodificacion especulativa. La contrapartida es la dependencia estricta del motor NInfer-all: las builds estandar de NInfer rechazan este archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (24 capas almacenadas ejecutadas como 48 visitas: preludio 0-5, nucleo 6-17 tres veces con los mismos pesos, coda 18-23) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | No disponible como cifra global; atencion sobre 1.024 posiciones en la mayoria de capas y sobre todas las posiciones en las capas 5, 11, 17 y 23 |
| Tipos de cuantizacion | UD-Q2_K_XL (matrices Q8_0, Q6_K, Q5_K, Q4_K por capa; proyecciones de query IQ3_XXS en capas 20-22; torre de vision Q8_0; drafter DFlash2 en Q8_G32) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria ninfer) |

Detalles adicionales de la arquitectura segun la model card:

| Componente | Detalle |
|---|---|
| Atencion | 24 cabezas de query sobre 8 cabezas KV de 128 dimensiones, sin rotacion, tabla aprendida de 1.024 distancias, sinks; cada visita con sus propias claves, valores e historiales de convolucion |
| MoE | 128 expertos enrutados, 8 por token, puntuaciones sigmoid con sesgo de seleccion, activacion SiTU (descripcion truncada en la fuente) |
| Tamanos de archivo | 10.080.361.216 bytes (revision 242fb0e3, layout anterior del drafter); 10.180.728.064 bytes (revision 19b84daf, sin drafter) |

## Arquitectura y entrenamiento

Inkling 2 Mini emplea una arquitectura de transformer con bucle: 24 capas almacenadas se ejecutan como 48 visitas, donde el nucleo (capas 6-17) se recorre tres veces compartiendo los mismos pesos pero manteniendo historiales independientes de claves, valores y convolucion por visita. La capa MoE dispone de 128 expertos enrutados con 8 activos por token, puntuaciones sigmoid y sesgo de seleccion. La atencion usa 24 cabezas de query sobre 8 cabezas KV de 128 dimensiones, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y sinks; solo las capas 5, 11, 17 y 23 atienden sobre todas las posiciones, mientras el resto lo hace sobre 1.024.

La model card no proporciona datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable del artefacto no esta en el entrenamiento sino en el empaquetado para inferencia: los bloques ggml del GGUF de Unsloth se conservan byte a byte sin recuantizacion de matrices, y se anaden dos drafters para decodificacion especulativa (DSpark del release, por defecto con una sola peticion en curso, y DFlash2 de incoai mediante `--spec dflash2`). Unsloth midio para UD-Q2_K_XL una divergencia KL media de 0,0595 respecto a UD-Q8_K_XL y el mismo token top en el 91,6% de las posiciones.

## Capacidades

- Generacion de texto y razonamiento, con el razonamiento del modelo en bloques propios (etiquetas think).
- Entrada de imagenes a traves de la torre de vision del release, en Q8_0.
- Tool calling: los bloques JSON de llamada a herramienta se devuelven como llamadas de herramienta en formato OpenAI, con argumentos estrictos.
- Salida estructurada y decisiones tipadas, ademas de reranking.
- Ejecucion concurrente de una a ocho peticiones con reutilizacion de prefijo de prompt.
- Decodificacion especulativa mediante DSpark, DFlash2 o busqueda por contexto.
- Enrutado de expertos configurable: en GPU, en memoria de host fijada (pinned) o leidos directamente desde el archivo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multiturno con reutilizacion de prefijo de prompt y hasta ocho peticiones concurrentes, lo que reduce el coste de recalcular el historial en cada turno. La cuantizacion de 2 bits permite desplegarlo en un unico servidor con VRAM limitada.
- Agentes con herramientas en produccion: los bloques JSON de llamada se exponen como llamadas de herramienta compatibles con OpenAI y con argumentos estrictos, lo que simplifica la integracion en frameworks de agentes existentes sin adaptadores propios.
- Analisis de documentos con imagenes: la torre de vision en Q8_0 permite pasar capturas, formularios o graficos junto con texto para extraccion de datos estructurados, devolviendo JSON validado.
- Reranking y clasificacion tipada: el soporte de decisiones tipadas y reranking hace al modelo util como segunda etapa en pipelines de recuperacion (RAG), puntuando candidatos antes de la generacion final.
- Razonamiento con modo de pensamiento: el modelo separa su razonamiento en bloques propios, lo que permite auditar la cadena de razonamiento o descartarla antes de mostrar la respuesta al usuario en tareas de matematicas y logica.
- Despliegue en hardware de gama media: con 3,4B parametros activos por token y pesos en 2 bits, el modelo puede servir cargas de trabajo interactivas en GPUs de consumo o en servidores con memoria de host fijada para los expertos, sin necesidad de un cluster.
- Generacion asistida con decodificacion especulativa: en entornos de baja concurrencia, DSpark (activado por defecto con una sola peticion) o DFlash2 aceleran la generacion sin cambiar la salida, segun la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad proporcionada es la divergencia KL media de UD-Q2_K_XL frente a UD-Q8_K_XL (0,0595) y la coincidencia del token top en el 91,6% de las posiciones, medida por Unsloth.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 31,1 GB y el archivo principal ronda los 10,1 GB (10.080.361.216 o 10.180.728.064 bytes segun la revision), por lo que el peso en 2 bits cabe en GPUs de 12-16 GB si los expertos se colocan en memoria de host fijada o se leen desde disco.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor menciona que paga alquileres de GPU para probar NInfer-all, sin especificar modelos.
- GPU de consumo: el tamano del archivo (unos 10 GB) sugiere que puede caber en GPUs de consumo de 12 GB o mas, aunque no hay confirmacion en la fuente.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), disponible en releases de GitHub o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan este archivo. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Versiones minimas: release `2026-11-24.1` o posterior para el drafter DSpark en el layout de llama.cpp mainline; release `2026-11-24.7` o posterior para DFlash2 (`--spec dflash2`). La release `2026-11-24.6` se probo con el archivo UD-IQ4_XS convertido de la misma forma, con DSpark y con `--spec none`, obteniendo el mismo texto que `2026-11-24.7`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3 (este) | 26,4B totales / 3,4B activos | No disponible (atencion 1.024 en la mayoria de capas) | Apache-2.0 | NInfer-all | Cuantizacion 2 bits, vision Q8_0, drafters DSpark y DFlash2 |
| Inkling-2-Mini-UD-IQ1_M-NInfer-all | 26,4B / 3,4B | No disponible | Apache-2.0 | NInfer-all | 1,1 GB menor que UD-Q2_K_XL; menor precision |
| Inkling-2-Mini-UD-Q3_K_XL-NInfer-all | 26,4B / 3,4B | No disponible | Apache-2.0 | NInfer-all | Mayor precision que UD-Q2_K_XL, mayor tamano |
| Inkling-2-Mini-UD-IQ4_XS-NInfer-all | 26,4B / 3,4B | No disponible | Apache-2.0 | NInfer-all | Probado con DSpark y `--spec none` en release 2026-11-24.6 |
| Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all | 26,4B / 3,4B | No disponible | Apache-2.0 | NInfer-all | Variante APEX-I MiniPlus V2.1 del mismo modelo base |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: las builds estandar de NInfer rechazan este archivo y no hay soporte documentado en otros motores (llama.cpp, vLLM, Ollama, TGI).
- Requisito de version del motor: el drafter DSpark necesita la release `2026-11-24.1` o posterior y DFlash2 la `2026-11-24.7` o posterior; versiones anteriores no se probaron.
- Cuantizacion agresiva: UD-Q2_K_XL es una cuantizacion de 2 bits con divergencia KL media de 0,0595 frente a UD-Q8_K_XL y un 8,4% de posiciones donde el token top difiere; puede degradar tareas sensibles a precision como matematicas o generacion de codigo.
- Contexto limitado en la mayoria de capas: solo las capas 5, 11, 17 y 23 atienden sobre todas las posiciones; el resto lo hace sobre 1.024, lo que condiciona el rendimiento en ventanas largas.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue.
- Sesgos y alucinacion: no hay informacion publicada en la model card sobre sesgos conocidos ni evaluaciones de alucinacion.
- Licencia Apache-2.0: permite uso comercial, pero el artefacto hereda las condiciones del modelo base thinkingmachines/Inkling-2-Mini y del GGUF de Unsloth.
- Sostenibilidad del proyecto: el autor de NInfer-all declara que financia los alquileres de GPU de su bolsillo y busca patrocinadores a largo plazo, lo que supone un riesgo de continuidad del motor.
- La model card esta truncada en la descripcion de la activacion MoE (SiTU) y no detalla el resto de componentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork del autor): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Variantes del mismo modelo:
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
