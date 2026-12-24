# WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all

## Resumen

Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all es un artefacto de inferencia NInfer v3 publicado por WaveCut sobre el modelo Thinking Machines Inkling 2 Mini, un transformer con bucle (looped transformer) y mezcla de expertos (MoE) de 26.400 millones de parametros totales y 3.400 millones activos por token. El modelo combina razonamiento, tool calling, vision y decodificacion especulativa, con un pipeline `image-text-to-text` y soporte de contexto largo mediante atencion parcial.

El artefacto no reemplaza los pesos originales: mantiene los bloques ggml del GGUF de IsValorum byte a byte (cuantizaciones Q4_K, Q6_K, Q8_0, IQ3_XXS, IQ4_NL, IQ3_S y Q5_0 segun componente), anade la torre de vision Q8_0 y los drafters DSpark (de Unsloth) y DFlash2 (de incoai), y empaqueta todo para que el motor NInfer-all multiplique los bloques in-place. El resultado ocupa 14,5 GB en repositorio (13,5 GiB en ejecucion), 2,6 GiB menos que el artefacto UD-IQ4_XS del autor.

Es relevante ahora porque el ecosistema NInfer esta apenas estrenando soporte para la familia Inkling 2 y porque este artefacto habilita, sobre el papel, ejecutar todos los expertos en una GPU de 16 GB junto a un contexto de 12.000 tokens, algo que todavia no se ha verificado en hardware real segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer + MoE (24 capas almacenadas ejecutadas como 48 visitas) |
| Parametros totales | 26.400 millones |
| Parametros activos | 3.400 millones por token |
| Longitud de contexto | 1.024 tokens en la mayoria de capas; atencion completa en las capas 5, 11, 17 y 23; plan de memoria del motor para 12K tokens |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0, IQ3_XXS, IQ4_NL, IQ3_S, Q5_0 y Q8_G32 (drafters) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (NInfer v3) |

Detalle de componentes relevado de la model card: tabla de tokens en Q4_K, cabeza de salida no atada (201.024 filas, 200.058 puntuadas, soft cap 30) en Q6_K; atencion con 24 cabezas de consulta sobre 8 cabezas KV de 128, sin rotacion posicional y con tabla aprendida de 1.024 distancias; MoE con 128 expertos enrutados, 8 por token, puntuaciones sigmoid con sesgo de seleccion y activacion SiTU sobre [gate; up] de anchura 1152, sin experto compartido.

## Arquitectura y entrenamiento

La arquitectura es un híbrido poco comun: 24 capas fisicas se recorren dos veces mediante un bucle (prelude capas 0-5, core capas 6-17 repetida tres veces con los mismos pesos, coda capas 18-23), sumando 48 visitas. Cada visita mantiene sus propias claves, valores e historiales de convolucion, de modo que el bucle no colapsa en una simple repeticion de estados. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de 128 dimensiones, sin rotaciones posicionales, una tabla aprendida de 1.024 distancias y mecanismo de sinks; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones, mientras el resto opera sobre una ventana de 1.024. El enrutado MoE emplea 128 expertos con 8 seleccionados por token mediante sigmoid y sesgo de seleccion, con activacion SiTU y sin experto compartido, lo que reduce memoria de estado frente a configuraciones con experto denso.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre fases de RLHF o DPO. El artefacto anade decodificacion especulativa con dos drafters: el DSpark publicado junto a la release y el DFlash2 de incoai, cuyas proyecciones se cuantizan a 8 bits en grupos de 32 (Q8_G32) en este repositorio; el drafter DSpark conserva el layout de llama.cpp mainline y requiere el commit 603a99ca o posterior. Tambien se soporta desglose de contexto por lookup.

## Capacidades

- Generacion de texto, razonamiento en bloques propios (etiquetas think) y salida estructurada.
- Tool calling con argumentos estrictos: los bloques JSON de llamada a herramienta se devuelven como tool calls de OpenAI.
- Capacidad multimodal de entrada imagen-texto mediante la torre de vision Q8_0 de la release.
- Decodificacion especulativa con DSpark (activa por defecto en peticiones unicas) o DFlash2 mediante `--spec dflash2`.
- Servicio concurrente de 1 a 64 peticiones con reutilizacion de prefijos de prompt.
- Decisiones tipificadas y reranking.
- No se listan idiomas soportados; tampoco se documentan capacidades de audio.

## Casos de uso

- Atencion al cliente multi-turno: el motor reutiliza prefijos de prompt y sirve hasta 64 peticiones concurrentes, lo que permite mantener sesiones largas con el modelo sin reenviar contexto ya procesado.
- Agentes con llamadas a herramientas: el modelo emite tool calls JSON convertibles directamente a formato OpenAI, con argumentos estrictos validables antes de ejecutar la herramienta.
- Clasificacion y reranking de documentos: la funcionalidad de decisiones tipificadas permite usar Inkling 2 Mini como clasificador o reranker sin reentrenar.
- Asistentes sobre imagen: el pipeline image-text-to-text con torre de vision Q8_0 sirve para descripcion de capturas, extraccion de datos de formularios o QA sobre documentacion escaneada.
- Despliegue en hardware modesto: con 13,5 GiB el portafolio cabe en GPUs de 16 GB para un contexto de 12K segun el plan de memoria del motor, util para prototipos o entornos de laboratorio.
- Aceleracion de inferencia con decodificacion especulativa: DSpark activado por defecto en carga de una sola peticion y DFlash2 para escenarios batch, reduce el coste por token en servidores de baja concurrencia.
- Investigacion de arquitecturas con bucle: el artefacto preserva las capas fisicas y los historiales por visita, por lo que sirve para experimentos sobre transformers recurrentes y MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,5 GiB para el artefacto completo; el plan de memoria del motor situa todos los expertos en una tarjeta de 16 GB junto a un contexto de 12.000 tokens (no verificado en hardware real segun la model card).
- GPU recomendadas: no disponibles como lista oficial; el motor pide CUDA 13.4 en la imagen Docker y CUDA 12.9 para Pascal y Volta.
- Consumo en consumer GPU: si cabe segun el plan de memoria, pero ningun modelo de 16 GB la ha ejecutado todavia.
- Despliegue: NInfer-all (rama master de iamwavecut/ninfer-all), con imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `cuda12.9` para Pascal y Volta. Upstream NInfer no admite este archivo.
- Versiones minimas: release 2026-11-24.1 o commit 603a99ca de llama.cpp para el layout DSpark; release 2026-11-24.7 para el drafter DFlash2 (`--spec dflash2`). La release 2026-11-24.6 ejecuto el archivo UD-IQ4_XS con DSpark y con `--spec none` produciendo el mismo texto que la 2026-11-24.7.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto atencion | Formato / motor | Licencia | Estado |
|---|---|---|---|---|---|
| Este artefacto (NInfer-all) | 26,4B totales / 3,4B activos | 1.024 (mayoria) y completa en capas 5, 11, 17, 23; 12K planificados | GGUF / NInfer v3 | Apache 2.0 | Publicado, 862 descargas |
| Inkling-2-Mini (base) | 26,4B / 3,4B | No disponible en la informacion | No disponible | No disponible | Modelo original de Thinking Machines |
| Inkling-2-Mini-APEX-I-MiniPlus-V2.1-GGUF | 26,4B / 3,4B | No disponible | GGUF | Apache 2.0 | Fuente directa del cuantizado |
| WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all | 26,4B / 3,4B | Igual que este | GGUF / NInfer v3 | Apache 2.0 | 2,6 GiB mas grande, expertos en NVFP4 |

No se dispone de otros modelos comparables dentro de la misma categoria con datos aportados por la busqueda.

## Limitaciones y advertencias

- Solo funciona en NInfer-all; el NInfer upstream rechaza este archivo. Requiere releases especificas del fork segun el drafter elegido.
- La compatibilidad con GPUs de 16 GB es una prediccion del plan de memoria del motor y no se ha validado en hardware real.
- Idioma: no se especifica el conjunto de idiomas soportados; precaucion en produccion multilingue.
- Sesgos: no documentados en la informacion disponible.
- Alucinacion: riesgo inherente a modelos de razonamiento; no hay evaluaciones publicadas para cuantificarlo.
- La ventana de atencion del modelo se limita a 1.024 tokens en la mayoria de capas, aunque cuatro capas atienden sobre todo el contexto; el contexto efectivo a 12K depende de como el motor combine esas capas.
- El drafter DFlash2 va cuantizado a Q8_G32, lo que puede degradar la tasa de aceptacion de la decodificacion especulativa frente al BF16 original.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero conviene revisar las condiciones del modelo base y del GGUF de origen antes de desplegar en produccion.
- Repositorio con 4 likes y 862 descargas: comunidad reducida, riesgo de soporte y mantenimiento limitados.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de origen: https://huggingface.co/IsValorum/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-GGUF
- Artefacto UD-IQ4_XS de referencia: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Motor NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
