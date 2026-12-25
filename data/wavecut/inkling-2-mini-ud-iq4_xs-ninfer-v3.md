# WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3

## Resumen

Inkling 2 Mini UD-IQ4_XS-NInfer-v3 es un artefacto cuantizado del modelo Inkling 2 Mini de Thinking Machines, preparado por WaveCut para el motor de inferencia NInfer-all. El modelo subyacente es un transformer con bucles (looped transformer) de tipo mezcla de expertos (MoE) de 26.400 millones de parámetros totales y 3.400 millones activos por token, con torre de visión y capacidades de razonamiento, llamada a herramientas (tool calling) y decodificación especulativa.

Esta variante concreta toma el GGUF UD-IQ4_XS publicado por Unsloth, mantiene los bloques ggml byte a byte sin recuantizar las matrices y añade la torre de visión en Q8_0 junto con dos borradores especulativos: el DSpark de la release original y el DFlash2 de incoai (este último cuantizado a Q8_G32). El resultado es un paquete de 17,2 GB listo para ejecutarse en NInfer-all, el fork de NInfer mantenido por el autor.

Su relevancia radica en que demuestra el estado actual de la cuantización para modelos MoE con bucles: es posible conservar el comportamiento del modelo original a 4 bits manteniendo visión, razonamiento y decodificación especulativa, algo poco habitual en artefactos GGUF de este tamaño. La licencia Apache 2.0 facilita su uso comercial, pero el formato requiere un motor específico (NInfer-all) que no es compatible con el NInfer upstream ni con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) MoE, con torre de vision |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 3,4 mil millones por token (8 de 128 expertos enrutados) |
| Longitud de contexto | no disponible (la atencion usa ventana de 1024 en la mayoria de capas y atencion completa en las capas 5, 11, 17 y 23) |
| Tipos de cuantizacion | UD-IQ4_XS (matrices de atencion en Q8_0, Q6_K o Q5_K); vision en Q8_0; DFlash2 en Q8_G32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (bloques ggml) para el motor NInfer-all |
| Tamano del repositorio | 17,2 GB |
| Libreria | ninfer |
| Pipeline | image-text-to-text |
| Modelo base | thinkingmachines/Inkling-2-Mini (GGUF de unsloth/Inkling-2-Mini-GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con bucles de Thinking Machines: 24 capas almacenadas que se ejecutan como 48 visitas. Las capas 0-5 forman el preludio, las capas 6-17 forman el nucleo y se ejecutan tres veces con los mismos pesos, y las capas 18-23 forman la coda. Cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion utiliza 24 cabezas de consulta sobre 8 cabezas KV de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y mecanismo de sinks; las capas 5, 11, 17 y 23 atienden sobre toda la posicion mientras el resto lo hace sobre una ventana de 1.024.

La mezcla de expertos consta de 128 expertos enrutados, con 8 seleccionados por token mediante puntuaciones sigmoideas con sesgo de seleccion, activacion SiTU sobre [gate; up] de ancho 1152 y sin experto compartido. En este artefacto, los expertos enrutados usan NVFP4 en 20 de las 24 capas. No se dispone de informacion sobre los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La innovacion destacable del artefacto es la integracion de decodificacion especulativa con dos borradores (DSpark y DFlash2) y la ejecucion de los expertos enrutados en GPU, en memoria hospedada anclada o leidos desde el propio fichero.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento en bloques propios del modelo.
- Comprension de imagenes (pipeline image-text-to-text) mediante la torre de vision en Q8_0.
- Llamada a herramientas y funciones: los bloques JSON de llamada a herramientas se devuelven como tool calls compatibles con la API de OpenAI, con argumentos estrictos.
- Salida estructurada (structured output) y decisiones tipadas, con reranking.
- Ejecucion en modo agente con razonamiento encadenado.
- Decodificacion especulativa mediante DSpark (por defecto con una peticion) y DFlash2 (opcion `--spec dflash2`), o por busqueda en contexto.
- Atiende hasta 64 peticiones concurrentes con reutilizacion de prefijos de prompt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo gestiona conversaciones multi-turno con imagenes adjuntas (capturas, facturas, documentos) gracias a su torre de vision y a la reutilizacion de prefijos de prompt, que reduce la latencia en sesiones largas.
- Asistente de codigo con tool calling: puede emitir tool calls compatibles con OpenAI para ejecutar tests, consultar repositorios o invocar APIs, integrándose en pipelines de CI/CD como paso de revision o generacion de parches.
- Analisis de documentos e imagenes: extraccion de informacion estructurada (JSON con esquema estricto) a partir de capturas o escaneos, apropiado por la salida estructurada y los argumentos estrictos de herramientas.
- Agentes de razonamiento multi-paso: el modelo separa su razonamiento en bloques propios y admite decisiones tipadas, util para flujos de enrutamiento y clasificacion dentro de un agente.
- Servidores de inferencia con concurrencia: hasta 64 peticiones simultaneas con prefijos reutilizados lo hacen adecuado para backends modestos con carga variable.
- Reranking y seleccion de candidatos: la capacidad de reranking y decisiones tipadas permite usarlo como etapa de filtrado en pipelines de recuperacion (RAG).
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion IQ4_XS reduce el peso a 17,2 GB, permitiendo ejecucion local con vision y especulacion en GPUs de 24 GB como la RTX 4090 siempre que se gestione el desbordamiento de expertos a memoria del host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 17,2 GB; con overhead de contexto y cache KV se recomienda al menos 20-24 GB de VRAM para cargar todo el artefacto, o menos si los expertos enrutados se colocan en memoria hospedada anclada o se leen del fichero.
- GPU recomendadas: NVIDIA con CUDA 12.9 o 13.4 (la imagen Docker de NInfer-all usa cuda13.4; cuda12.9 para Pascal y Volta). GPUs de clase A100, H100 o RTX 4090 son adecuadas; en GPUs de 24 GB como la RTX 4090 cabe con gestion de expertos fuera de VRAM.
- Capacidad en GPU de consumo: si, en RTX 4090 (24 GB) con reserva para contexto, y en GPUs de 16 GB solo con desbordamiento de expertos a memoria del host.
- Opciones de despliegue: unicamente NInfer-all (rama `master` de iamwavecut/ninfer-all), via binarios de las releases o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal/Volta). El NInfer upstream rechaza este fichero y llama.cpp estandar no lo soporta.
- Versiones minimas del motor: release `2026-11-24.1` o posterior para el borrador DSpark (commit `603a99ca` de llama.cpp); release `2026-11-24.7` o posterior para DFlash2 (`--spec dflash2`); la release `2026-11-24.6` funciona con DSpark y con `--spec none`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el uso de decodificacion especulativa y la reutilizacion de prefijos reducen la latencia percibida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini UD-IQ4_XS (este) | 26,4B totales / 3,4B activos | no disponible | GGUF para NInfer-all | Apache 2.0 | Vision, tool calling, razonamiento, especulacion DSpark/DFlash2 |
| Inkling 2 Mini UD-Q8_K_XL (WaveCut) | 26,4B / 3,4B | no disponible | GGUF para NInfer-all | Apache 2.0 | 19,1 GiB, mayor fidelidad y mas VRAM |
| Inkling 2 Mini UD-IQ1_M (WaveCut) | 26,4B / 3,4B | no disponible | GGUF para NInfer-all | Apache 2.0 | 8,9 GiB, menor calidad, cabe en GPUs pequenas |
| Inkling 2 Mini (thinkingmachines, base) | 26,4B / 3,4B | no disponible | pesos originales | Apache 2.0 | Referencia sin cuantizar, mayor requisito de memoria |

## Limitaciones y advertencias

- El artefacto solo funciona con NInfer-all (fork de iamwavecut); el NInfer upstream lo rechaza y llama.cpp estandar no lo soporta. La portabilidad es nula fuera de ese motor.
- Se requiere una version concreta del motor (2026-11-24.1 o posterior para DSpark; 2026-11-24.7 para DFlash2); versiones anteriores no han sido probadas.
- La cuantizacion IQ4_XS a 4 bits introduce perdida de precision frente a la release original; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- La atencion limitada a ventana de 1024 en la mayoria de capas puede afectar a tareas que requieran dependencias de largo alcance, aunque las capas 5, 11, 17 y 23 atienden sobre toda la posicion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el mantenimiento del motor depende de un unico desarrollador que solicita patrocinio; existe riesgo de continuidad del proyecto.
- Los expertos enrutados en NVFP4 (20 de 24 capas) requieren soporte de ese formato numerico en el hardware; en GPUs sin capacidad NVFP4 nativa el rendimiento puede degradarse.
- No hay resultados de benchmarks publicados en la informacion disponible para validar la calidad del modelo cuantizado.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Otros artefactos de la familia:
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
