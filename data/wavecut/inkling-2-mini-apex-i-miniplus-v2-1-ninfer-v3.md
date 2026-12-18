# WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3

## Resumen

Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3 es un artefacto GGUF para el motor de inferencia NInfer-all (fork de NInfer mantenido por el usuario WaveCut) del modelo Inkling 2 Mini de Thinking Machines, un transformer "looped" con mezcla de expertos (MoE) de 26.400 millones de parámetros totales y 3.400 millones activos por token. El artefacto parte del GGUF APEX-I MiniPlus V2.1 de IsValorum e incorpora la torre de visión en Q8_0, el drafter DSpark del lanzamiento original y el drafter DFlash2 de incoai para decodificación especulativa.

Lo relevante de esta ficha es que no es un modelo nuevo ni un reentrenamiento: es una conversión de formato optimizada para un motor concreto. Todas las matrices conservan los bloques ggml del GGUF original byte a byte (sin recuantización), y solo las proyecciones del drafter DFlash2 pasan de BF16 a filas de 8 bits en grupos de 32 (Q8_G32). El archivo principal ocupa 13.840.832.768 bytes (aproximadamente 12,9 GiB), unos 2,6 GiB menos que el artefacto UD-IQ4_XS del mismo autor.

Su interés práctico es acotado pero claro: permite ejecutar un MoE multimodal de 26,4B con razonamiento, tool calling y visión en tarjetas de 16 GB de VRAM según el plan de memoria del motor, algo que los builds estándar de NInfer rechazan porque la familia Inkling 2 solo existe en la línea de NInfer-all.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped con MoE (24 capas almacenadas ejecutadas como 48 visitas: prelude 0-5, core 6-17 tres veces con los mismos pesos, coda 18-23) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | 1.024 posiciones en la mayoría de capas; atención global sobre todas las posiciones en las capas 5, 11, 17 y 23. El plan de memoria del motor contempla 12K tokens de contexto en 16 GB |
| Tipos de cuantizacion | GGUF: Q4_K (proyecciones query, key, value, distancia y salida), Q6_K (salida en capas 5, 11, 17, 23), Q8_0 (gates y torre de visión), IQ3_XXS e IQ4_NL (bancos de expertos del core), IQ3_S y Q5_0 (prelude y coda), Q8_G32 (solo proyecciones del drafter DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (formato propio de NInfer v3, incompatible con llama.cpp mainline) |

## Arquitectura y entrenamiento

El modelo base es un transformer con reciclaje de capas: 24 capas almacenadas se ejecutan como 48 visitas, donde el núcleo (capas 6-17) se recorre tres veces con los mismos pesos y cada visita mantiene sus propias historias de claves, valores y convolución. La atención usa 24 cabezas de consulta sobre 8 cabezas KV de dimensión 128, sin rotación posicional, con una tabla aprendida de 1.024 distancias y sinks de atención; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones y el resto sobre una ventana de 1.024.

La capa MoE tiene 128 expertos enrutados, 8 por token, con puntuaciones sigmoideas más un sesgo de selección, activación SiTU sobre la concatenación [gate; up] de anchura 1152 y sin experto compartido. La cabeza de salida no está atada a la tabla de tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación destacable de este artefacto es de despliegue, no de entrenamiento: decodificación especulativa con dos drafters (DSpark del lanzamiento y DFlash2 de incoai), reutilización de prefijos de prompt, devolución de bloques JSON de tool calling como llamadas OpenAI y expertos enrutados ejecutables en GPU, en memoria de host fijada o leídos directamente del archivo.

## Capacidades

- Generación de texto y razonamiento en bloques propios del modelo (etiquetas think).
- Tool calling y function calling: los bloques JSON de llamada a herramienta se devuelven como llamadas OpenAI, con argumentos estrictos.
- Salida estructurada y decisiones tipadas, además de reranking.
- Procesamiento de imágenes mediante la torre de visión del lanzamiento (cuantizada en Q8_0), con pipeline image-text-to-text.
- Decodificación especulativa con drafter DSpark (activo por defecto con una sola petición) o DFlash2 (`--spec dflash2`), y por búsqueda en contexto.
- Concurrencia de una a ocho peticiones con reutilización de prefijos de prompt.
- Capacidades multilingües: no disponible (no se declaran idiomas en la model card).
- Capacidades de agente y razonamiento multi-paso: soportadas por el formato de tool calling y las etiquetas think, aunque no se detallan evaluaciones específicas.

## Casos de uso

- Atención al cliente automatizada: el motor admite de una a ocho peticiones concurrentes con reutilización de prefijos, lo que abarata prompts de sistema largos en conversaciones multi-turno; la ventana práctica de 12K tokens en 16 GB cubre hilos de soporte típicos.
- Agentes con herramientas en producción: el artefacto devuelve los bloques JSON del modelo como llamadas OpenAI con argumentos estrictos, de modo que puede conectarse a un orquestador existente sin capa de traducción propia.
- Asistentes sobre documentos e imágenes: la torre de visión en Q8_0 permite pasar capturas, formularios o diagramas junto a texto en el mismo prompt.
- Reranking y clasificación en pipelines de búsqueda: el motor expone decisiones tipadas y reranking, útiles para reordenar resultados de un recuperador antes de generar la respuesta.
- Despliegue en estaciones de trabajo con GPU de 16 GB: según el plan de memoria del motor, todos los expertos caben en una tarjeta de 16 GB junto a 12K tokens de contexto, lo que habilita prototipos locales de un MoE de 26,4B sin infraestructura de centro de datos.
- Evaluación de decodificación especulativa: con dos drafters intercambiables (DSpark y DFlash2) y modo `--spec none`, es un banco de pruebas directo para medir el impacto de la especulación en latencia y fidelidad de salida.
- Investigación sobre transformers con reciclaje de capas: al conservar los bloques ggml byte a byte, sirve para reproducir el comportamiento del núcleo ejecutado tres veces sin artefactos de recuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta datos de tamaño y compatibilidad: archivo principal de 13.840.832.768 bytes, versión previa con el drafter en layout antiguo de 13.740.465.920 bytes (revisión `5e169db7`), versión sin drafter de 13.840.832.768 bytes (revisión `0350722c`), y la afirmación de que el artefacto UD-IQ4_XS es 2,6 GiB mayor. No hay cifras de latencia ni de throughput publicadas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12,9 GiB para los pesos del archivo principal; el plan de memoria del motor sitúa todos los expertos en una tarjeta de 16 GB junto a 12K tokens de contexto (afirmación del autor, sin verificación en hardware real: "no 16 GB card has run it yet").
- GPU recomendadas: no disponible; el autor no publica una lista de GPU probadas.
- Cabe en GPU de consumo: sí, según el plan de memoria, en tarjetas de 16 GB; no hay registro de pruebas efectivas en ninguna.
- Opciones de despliegue: exclusivamente NInfer-all (`master` de iamwavecut/ninfer-all), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Los builds estándar de NInfer rechazan el archivo. Requiere release `2026-11-24.1` o posterior para el drafter DSpark (commit `603a99ca` de llama.cpp mainline) y `2026-11-24.7` o posterior para `--spec dflash2`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3 (este) | 26,4B totales / 3,4B activos | 1.024 por capa, global en 4 capas; 12K prácticos en 16 GB | Sin benchmarks publicados | Apache 2.0 | Solo NInfer-all |
| Inkling-2-Mini-UD-IQ4_XS-NInfer-all (mismo autor) | 26,4B / 3,4B | Igual | Sin benchmarks publicados | Apache 2.0 | Solo NInfer-all; 2,6 GiB mayor, expertos enrutados mayormente NVFP4 |
| IsValorum/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-GGUF | 26,4B / 3,4B | Igual | Sin benchmarks publicados | Apache 2.0 | GGUF base del que deriva este artefacto |
| thinkingmachines/Inkling-2-Mini | 26,4B / 3,4B | Igual | Sin benchmarks publicados | Apache 2.0 | Modelo original de Thinking Machines |

No se dispone de datos de rendimiento comparativo entre estas variantes; la diferencia entre ellas es de formato, cuantización y motor de ejecución, no de pesos entrenados.

## Limitaciones y advertencias

- Dependencia dura de un motor: el archivo solo funciona en NInfer-all; los builds estándar de NInfer lo rechazan y no hay soporte en llama.cpp, vLLM, Ollama ni TGI. Esto implica un riesgo de mantenimiento alto para un fork mantenido por un único desarrollador que, además, solicita patrocinio para costear las GPU.
- Restricción de versión: el drafter DSpark exige release `2026-11-24.1` o posterior y el DFlash2 `2026-11-24.7` o posterior; releases anteriores no se probaron.
- Sin verificación en hardware de consumo: la afirmación de que cabe en 16 GB con 12K de contexto proviene del plan de memoria del motor, no de una ejecución real.
- Contexto limitado: la mayoría de capas atiende solo sobre 1.024 posiciones; solo las capas 5, 11, 17 y 23 son globales, lo que condiciona tareas de contexto largo.
- Idiomas no declarados: la model card no especifica cobertura lingüística, por lo que no hay garantía de calidad fuera del inglés.
- Riesgo de alucinación y sesgos: no disponible; no se publican evaluaciones de sesgo, toxicidad ni tasas de alucinación.
- Licencia Apache 2.0: permite uso comercial, pero las obligaciones de atribución y el estado de los artefactos derivados (drafters de Unsloth e incoai) deben revisarse antes de redistribuir.
- Trazabilidad de revisiones: el repositorio conserva archivos anteriores en revisiones concretas (`5e169db7`, `0350722c`); conviene fijar la revisión al descargar para evitar cambios de layout del drafter.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF base: https://huggingface.co/IsValorum/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-GGUF
- Artefacto UD-IQ4_XS del mismo autor: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork requerido): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Contacto del autor: https://selit.ski/#contact
