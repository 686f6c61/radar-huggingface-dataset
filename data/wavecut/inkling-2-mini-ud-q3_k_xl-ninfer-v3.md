# WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3

## Resumen

Inkling 2 Mini UD-Q3_K_XL NInfer v3 es un artefacto cuantizado en formato GGUF de Inkling 2 Mini, un modelo de Thinking Machines de arquitectura looped mixture-of-experts con 26.400 millones de parametros totales y 3.400 millones activos por token. Esta version concreta ha sido producida por WaveCut (usuario iamwavecut) a partir del GGUF UD-Q3_K_XL publicado por Unsloth, e incluye el vision tower en Q8_0, el drafter DSpark de la release original y el drafter DFlash2 de incoai para decodificacion especulativa. El artefacto esta empaquetado para NInfer-all, un fork del motor de inferencia NInfer mantenido por el propio autor.

La relevancia de esta ficha radica en que Inkling 2 Mini combina un modelo MoE looped con capacidades multimodales (image-text-to-text), tool calling y razonamiento, en un tamano de 26,4B parametros que, gracias a la cuantizacion de 3 bits, puede desplegarse en hardware de consumo con suficiente VRAM. El formato GGUF y el soporte de NInfer-all permiten ejecutar el modelo completo con decodificacion especulativa, reutilizacion de prefijos de prompt y gestion de expertos en GPU o memoria host fijada.

El modelo base tiene licencia Apache 2.0, lo que facilita su uso comercial, aunque conviene revisar las condiciones del fork NInfer-all y del propio formato de cuantizacion antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (24 capas almacenadas ejecutadas como 48 visitas: prelude 0-5, core 6-17 tres veces con los mismos pesos, coda 18-23) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | No disponible (se mencionan ventanas de atencion de 1.024 posiciones en capas 5, 11, 17 y 23, y atencion global en el resto; no se especifica la longitud maxima total) |
| Tipos de cuantizacion | UD-Q3_K_XL (3 bits, expertos enrutados mayoritariamente NVFP4 e i-quants); vision tower en Q8_0; DFlash2 drafter en Q8_G32 (grupos de 32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor NInfer v3) |
| Tamano del repo | 44,0 GB |
| Libreria | ninfer |
| Pipeline | image-text-to-text |
| Modelo base | thinkingmachines/Inkling-2-Mini, unsloth/Inkling-2-Mini-GGUF |
| Descargas | 10.064 |
| Fecha de creacion | 2026-11-21 |
| Fecha de actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

Inkling 2 Mini emplea una arquitectura looped transformer con mezcla de expertos. El modelo almacena 24 capas, pero las ejecuta como 48 visitas: un prelude de capas 0-5, un core de capas 6-17 que se recorre tres veces reutilizando los mismos pesos, y una coda de capas 18-23. Cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y sinks de atencion. Las capas 5, 11, 17 y 23 atienden sobre todas las posiciones, mientras que el resto lo hace sobre una ventana de 1.024 posiciones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable del artefacto es el soporte de decodificacion especulativa mediante dos drafters (DSpark de la release original y DFlash2 de incoai), ademas de la reutilizacion de prefijos de prompt, la devolucion de bloques JSON de tool-call como llamadas OpenAI y el razonamiento del modelo en bloques propios. El artefacto no recuantiza las matrices del GGUF original: mantiene los bloques ggml byte a byte y el motor multiplica los bloques in situ. Solo el drafter DFlash2 se cuantiza aqui, pasando de BF16 a filas de 8 bits en grupos de 32 (Q8_G32).

## Capacidades

- Generacion de texto y razonamiento en bloques propios (modo de pensamiento).
- Procesamiento de imagenes mediante el vision tower de la release (pipeline image-text-to-text).
- Tool calling y function calling: los bloques JSON de llamada a herramienta se devuelven como llamadas OpenAI, con argumentos estrictos y salida estructurada.
- Soporte de agentes y razonamiento multi-paso, con decisiones tipadas y reranking.
- Decodificacion especulativa con DSpark (por defecto con una peticion) o DFlash2 (`--spec dflash2`), y tambien por busqueda en contexto.
- Concurrencia de una a ocho peticiones simultaneas con reutilizacion de prefijos de prompt.
- Gestion de expertos enrutados en GPU, en memoria host fijada o leidos desde el fichero.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, incidencias) y devolver respuestas estructuradas, gracias a la concurrencia de hasta ocho peticiones y a la reutilizacion de prefijos de prompt.
- Asistentes de codigo en produccion: el soporte de argumentos estrictos en tool calls y de salida estructurada permite integrarlo en pipelines de CI/CD para generar parches, revisar cambios o ejecutar acciones sobre repositorios.
- Analisis de documentos con imagenes: el pipeline image-text-to-text con vision tower en Q8_0 permite extraer informacion de capturas, diagramas o formularios escaneados y combinarla con razonamiento textual.
- Agentes multi-paso con decision tipada: el modelo puede encadenar llamadas a herramientas y decisiones estructuradas en flujos de automatizacion, aprovechando el modo de razonamiento en bloques propios para auditar el proceso.
- Reranking y clasificacion en buscadores internos: la capacidad de reranking y decisiones tipadas lo hace adecuado para reordenar resultados o clasificar consultas en entornos con requisitos de latencia moderados.
- Despliegue en estaciones de trabajo con GPU de consumo: al ser un MoE de 3,4B activos cuantizado a 3 bits, puede ejecutarse en una sola GPU consumer con suficiente VRAM, sirviendo como asistente local para tareas de razonamiento y vision sin depender de la nube.
- Evaluacion de modelos y prototipado de agentes: la disponibilidad de varios drafters y modos de especulacion permite medir el impacto de la decodificacion especulativa en latencia y calidad antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de calidad proporcionada es la divergencia KL media de la cuantizacion UD-Q3_K_XL respecto a UD-Q8_K_XL, medida por Unsloth: 0,0174, con el mismo token top en el 96,3% de las posiciones. Para comparar, UD-IQ3_XXS obtiene una KLD de 0,0269 con 1,97 GB menos de tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 44,0 GB en disco; el peso en VRAM depende de cuantos expertos se mantengan en GPU y de si se usa memoria host fijada o lectura desde fichero. No se proporciona una cifra cerrada de VRAM.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. El artefacto esta pensado para NInfer-all, que permite colocar los expertos enrutados en GPU, en memoria host fijada o leerlos del fichero, lo que facilita ajustar el reparto segun la GPU disponible.
- Cabe en GPU de consumo: si, siempre que se ajuste el reparto de expertos entre GPU y memoria host; el modelo activa solo 3,4B parametros por token, lo que reduce la presion de computo frente a un denso de 26,4B.
- Opciones de despliegue: NInfer-all (fork de iamwavecut/ninfer, rama `master`), con builds compatibles como la release 2026-12-17.4 o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream no soporta este fichero. El drafter DSpark requiere la release 2026-11-24.1 o posterior; DFlash2 (`--spec dflash2`) requiere la 2026-11-24.7 o posterior.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa con DSpark o DFlash2 y la reutilizacion de prefijos de prompt estan orientadas a reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia interna de la propia familia, el autor publica otras cuantizaciones del mismo modelo base:

| Artefacto | Cuantizacion | Notas |
|---|---|---|
| Inkling-2-Mini-UD-IQ1_M-NInfer-all | 1 bit (IQ1_M) | Menor tamano, mayor perdida de calidad |
| Inkling-2-Mini-UD-Q2_K_XL-NInfer-all | 2 bits (Q2_K_XL) | Intermedio |
| Inkling-2-Mini-UD-Q3_K_XL-NInfer-all | 3 bits (Q3_K_XL) | La mayor cuantizacion de 3 bits, KLD 0,0174 |
| Inkling-2-Mini-UD-IQ4_XS-NInfer-all | 4 bits (IQ4_XS) | Mayor calidad, mayor tamano |
| Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all | APEX-I MiniPlus V2.1 | Variante alternativa |

## Limitaciones y advertencias

- El artefacto solo funciona en NInfer-all (fork de iamwavecut/ninfer); las builds estandar de NInfer lo rechazan. Es imprescindible usar la release compatible o la imagen Docker indicada.
- La familia Inkling 2 solo existe en esa linea de NInfer; el drafter DSpark, en el layout mainline de llama.cpp, necesita la release 2026-11-24.1 o posterior, y DFlash2 necesita la 2026-11-24.7 o posterior.
- La cuantizacion de 3 bits introduce perdida de calidad medible: KLD media de 0,0174 frente a UD-Q8_K_XL, con el mismo token top en el 96,3% de posiciones. Para tareas sensibles a la precision conviene evaluar UD-IQ4_XS o superior.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion del modelo base.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el artefacto depende de un fork mantenido por un particular que solicita patrocinio para costear las GPU; conviene valorar la sostenibilidad del soporte antes de usarlo en produccion.
- El autor advierte de que el proyecto NInfer-all depende de financiacion externa para sus alquileres de GPU, lo que supone un riesgo de continuidad.
- No se publican cifras de latencia, throughput ni requisitos minimos de VRAM, por lo que el dimensionamiento debe hacerse por prueba empirica.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer upstream: https://github.com/Neroued/ninfer
- Otros artefactos de la familia: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
