# WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3

## Resumen

Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3 es un artefacto de inferencia en formato GGUF del modelo Inkling 2 Mini de Thinking Machines, preparado por WaveCut para el motor NInfer (en concreto su fork NInfer-all). El modelo base es un transformer con bucle (*looped transformer*) y mezcla de expertos (MoE) de 26.400 millones de parámetros totales, de los que se activan 3.400 millones por token. Esta variante procede del GGUF APEX-I MiniPlus V2.1 de IsValorum e incorpora la torre de visión en Q8_0, el borrador DSpark de Unsloth y el borrador DFlash2 de incoai para decodificación especulativa.

La relevancia de esta ficha reside en el empaquetado: no se recuantiza ninguna matriz del GGUF original (los bloques ggml se conservan byte a byte y el motor multiplica in situ), de modo que el repositorio de 14,5 GB ofrece el modelo completo (texto, visión, tool calling y razonamiento) con una huella 2,6 GiB menor que la variante UD-IQ4_XS. El artefacto incluye además gestiones de hasta 64 peticiones concurrentes con reutilización de prefijos, salida estructurada y paso de expertos enrutados entre GPU, memoria anfitriona fijada y lectura desde archivo.

El punto crítico es la compatibilidad: el archivo solo funciona en NInfer-all, el fork de iamwavecut, y requiere versiones recientes del motor (2026-11-24.7 o posterior para DFlash2). El NInfer de origen rechaza el archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) y MoE; 24 capas almacenadas ejecutadas como 48 visitas (preludio 0-5, núcleo 6-17 repetido 3 veces, coda 18-23) |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B por token |
| Longitud de contexto | No disponible (la model card menciona un plan de memoria de 12K tokens junto a experts en 16 GB); atención global en capas 5, 11, 17 y 23, y ventana de 1.024 posiciones en el resto |
| Tipos de cuantizacion | GGUF: Q4_K (query, key, value, proyecciones de distancia y salida; Q6_K en capas 5, 11, 17 y 23), Q8_0 (gates y torre de visión), IQ3_XXS [gate; up] e IQ4_NL down en núcleo, IQ3_S y Q5_0 en preludio y coda, Q4_K en tabla de tokens y Q6_K en cabeza no atada, Q8_G32 en el borrador DFlash2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (biblioteca ninfer) |

## Arquitectura y entrenamiento

El modelo emplea un patrón *looped*: 24 capas se almacenan pero se ejecutan en 48 visitas, con el núcleo (capas 6 a 17) repetido tres veces con los mismos pesos y cada visita con sus propios historiales de claves, valores y convolución. La atención usa 24 cabezas de consulta sobre 8 cabezas KV de 128 dimensiones, sin rotación posicional, con una tabla aprendida de 1.024 distancias y *sinks*; las capas 5, 11, 17 y 23 atienden a todas las posiciones y el resto a una ventana de 1.024. La capa MoE tiene 128 expertos enrutados, 8 por token, con puntuaciones sigmoideas más sesgo de selección, activación SiTU sobre [gate; up] de anchura 1.152 y sin experto compartido. La tabla de tokens y la cabeza no atada tienen 201.024 filas (200.058 puntuadas) con límite suave (*soft cap*) de 30.

No se dispone de información sobre el corpus de entrenamiento (número de tokens, composición, uso de RLHF o DPO) en la documentación proporcionada. La innovación técnica destacable de este artefacto es el mecanismo de decodificación especulativa con dos borradores (DSpark de Unsloth y DFlash2 de incoai, este último cuantizado a Q8 con grupos de 32), junto con la conservación literal de los bloques ggml, que evita la pérdida habitual de una recuantización adicional. El repositorio empaqueta también la torre de visión del modelo base.

## Capacidades

- Generación de texto y razonamiento, con el razonamiento del modelo separado en sus propios bloques.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante la torre de visión Q8_0.
- Tool calling / function calling: los bloques JSON de llamada a herramienta se devuelven como tool calls de formato OpenAI, con argumentos estrictos.
- Soporte de agentes y razonamiento multi-paso mediante el bucle de capas y la gestión de tool calling.
- Salida estructurada y decisiones tipadas (typed decisions) y reranking.
- Decodificación especulativa con DSpark (activada por defecto con una sola petición), DFlash2 (`--spec dflash2`) o búsqueda por contexto.
- Hasta 64 peticiones concurrentes con reutilización de prefijos de prompt.
- Gestión de los expertos enrutados en GPU, en memoria anfitriona fijada o leídos desde el archivo.
- Idiomas: no disponibles.

## Casos de uso

- Asistente visual de soporte: el modelo acepta pares imagen-texto a través de la torre de visión, por lo que puede responder consultas sobre capturas de pantalla o documentos escaneados en una conversación multi-turno.
- Agente con herramientas en producción: los bloques de llamada a herramienta se exponen como tool calls de OpenAI y validan argumentos estrictos, lo que permite integrar el modelo en orquestadores existentes sin capa de traducción.
- Atención al cliente automatizada: el motor gestiona hasta 64 peticiones concurrentes con reutilización de prefijos, adecuado para un mismo system prompt servido a muchos usuarios con coste de prefill amortizado.
- Automatización de flujos RPA o CI/CD: la salida estructurada y las decisiones tipadas permiten obtener JSON validado para disparar acciones deterministas en pipelines.
- Reranking y clasificación de candidatos: la capacidad de reranking y de decisiones tipadas sirve para ordenar resultados de búsqueda o filtrar documentos con un único modelo compartido.
- Generación de código asistida: la cuantización IQ3/IQ4 mantiene el modelo en 13,5 GiB, lo que permite desplegarlo en servidores modestos para completar código o revisar parches con salida estructurada.
- Procesado documental con imagen: combinando visión y razonamiento en bloques separados se pueden extraer campos de formularios o facturas y exponer el razonamiento para auditoría.
- Inferencia de baja latencia en GPU de consumo: la decodificación especulativa con DSpark (activa por defecto con petición única) y DFlash2 reduce el número de pasos de decodificación en despliegues individuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella del repositorio: 14,5 GB; la model card indica 13,5 GiB para el artefacto, 2,6 GiB menor que la variante UD-IQ4_XS.
- Plan de memoria del motor según la model card: todos los expertos caben en una tarjeta de 16 GB junto a un contexto de 12K tokens, aunque se advierte explícitamente que ninguna tarjeta de 16 GB lo ha ejecutado todavía.
- Opción de Gestión de expertos: pueden residir en GPU, en memoria anfitriona fijada (pinned host memory) o leerse desde el archivo, lo que permite ajustar la VRAM disponible a costa de latencia de transferencia.
- GPU recomendadas: no se especifican modelos concretos; por la huella declarada, el mínimo práctico apuntado es 16 GB de VRAM.
- Opciones de despliegue:
  - NInfer-all (fork de iamwavecut) desde GitHub Releases, imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (tons cuda12.9 para Pascal y Volta).
  - Versiones mínimas: release `2026-11-24.1` para el borrador DSpark en disposición de llama.cpp mainline (commit `603a99ca` o posterior); release `2026-11-24.7` o posterior para DFlash2 (`--spec dflash2`).
  - Se probó el archivo UD-IQ4_XS con DSpark y con `--spec none` en `2026-11-24.6` obteniendo el mismo texto que en `2026-11-24.7`.
- Latencia y throughput: no disponibles de forma numérica; solo se documenta la decodificación especulativa como mecanismo de aceleración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tecnica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3 (este) | 26,4 B totales / 3,4 B activos | No disponible (ventana 1.024 en capas no globales) | Looped transformer + MoE, GGUF, visión, decodificación especulativa DSpark/DFlash2 | Apache 2.0 | HF, solo NInfer-all |
| WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all | 26,4 B totales / 3,4 B activos | No disponible | Mismo modelo, expertos enrutados mayormente NVFP4; 2,6 GiB mayor | Apache 2.0 | HF, solo NInfer-all |
| IsValorum/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-GGUF | 26,4 B totales / 3,4 B activos | No disponible | GGUF base sin empaquetado de borradores | Apache 2.0 | HF |
| thinkingmachines/Inkling-2-Mini | 26,4 B totales / 3,4 B activos | No disponible | Modelo original de Thinking Machines | No disponible | HF |

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona en NInfer-all; el NInfer original rechaza este artefacto, porque la familia Inkling 2 solo existe en esa línea del motor.
- Dependencia de versiones: DSpark exige commit `603a99ca` de llama.cpp mainline o release `2026-11-24.1` de NInfer-all; DFlash2 exige `2026-11-24.7`. Versiones anteriores no se probaron.
- Rendimiento no verificado a 16 GB: el plan de memoria declara que cabe en una GPU de 16 GB con 12K de contexto, pero ninguna tarjeta de ese tamaño lo ha ejecutado.
- Riesgo de alucinación: inherente a modelos generativos; la documentación no aporta evaluaciones de fidelidad ni benchmarks de verificación.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingüe fuera del inglés.
- Ventana de contexto: solo cuatro capas (5, 11, 17 y 23) atienden a todas las posiciones; el resto se limita a 1.024, lo que condiciona el manejo de documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base y de los borradores empaquetados (DSpark de Unsloth y DFlash2 de incoai) antes de redistribuir.
- El artefacto se construye sobre variantes de terceros (APEX-I de IsValorum, borradores de Unsloth e incoai); la cadena de procedencia no está documentada con detalle en la información disponible.
- El acrónimo de cuantización del borrador DFlash2 se aplica solo a sus proyecciones (BF16 a 8 bits en grupos de 32, Q8_G32), no al resto de matrices.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF base (IsValorum): https://huggingface.co/IsValorum/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-GGUF
- Variante UD-IQ4_XS comparada: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Motor NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor del artefacto: https://selit.ski/#contact
