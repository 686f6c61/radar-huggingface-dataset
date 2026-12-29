# WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all

## Resumen

Inkling-2-Mini-UD-IQ4_XS-NInfer-all es un artefacto cuantizado del modelo Inkling 2 Mini de Thinking Machines, distribuido por el usuario WaveCut en el formato propietario NInfer v3. El modelo base es un transformer con arquitectura de bucle (looped transformer) y mezcla de expertos (MoE) de 26,4B parametros totales con 3,4B activos por token. Esta cuantizacion concreta parte del GGUF UD-IQ4_XS de Unsloth y mantiene los bloques ggml byte a byte, sin recuantizar, para que el motor NInfer multiplique los bloques en su sitio.

El artefacto esta orientado a inferencia multimodal (image-text-to-text) con torre de vision en Q8_0, soporte de tool calling, razonamiento y decodificacion especulativa mediante los drafters DSpark y DFlash2. Es relevante porque permite ejecutar un modelo MoE de 26,4B con vision y tool calling en hardware de consumo, reduciendo el peso a 17,2 GB, aunque con una dependencia critica: solo funciona en el fork NInfer-all de iamwavecut, no en NInfer upstream ni en llama.cpp mainline.

La ficha se centra en el artefacto cuantizado; los datos de entrenamiento, benchmarks y licencia del modelo base no estan disponibles en la informacion proporcionada, mas alla de la licencia Apache 2.0 declarada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (24 capas almacenadas ejecutadas como 48 visitas: prelude 0-5, core 6-17 repetido 3 veces, coda 18-23) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | No disponible (atencion sobre 1.024 posiciones en la mayoria de capas; capas 5, 11, 17 y 23 sobre todas las posiciones) |
| Tipos de cuantizacion | UD-IQ4_XS para matrices principales; torre de vision en Q8_0; drafter DFlash2 en Q8_G32 (grupos de 32); DSpark drafter en layout de llama.cpp |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF / NInfer v3 (bloques ggml) |
| Tamano del repo | 17,2 GB |
| Libreria de inferencia | ninfer (NInfer-all, fork de iamwavecut) |
| Pipeline | image-text-to-text |
| Cabezas de atencion | 24 query heads sobre 8 KV heads de 128, sin rotacion, tabla aprendida de 1.024 distancias, sinks |
| MoE | 128 expertos enrutados, 8 por token, scores sigmoide con sesgo de seleccion, SiTU sobre [gate; up] de ancho 1152, sin experto compartido; NVFP4 en 20 de las 24 capas |

## Arquitectura y entrenamiento

Inkling 2 Mini emplea un transformer con pesos recurrentes entre bloques: 24 capas almacenadas se ejecutan como 48 visitas, con un prelude (capas 0-5), un core (capas 6-17) repetido tres veces con los mismos pesos y una coda (capas 18-23). Cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion usa 24 query heads sobre 8 KV heads de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y sinks; las capas 5, 11, 17 y 23 atienden todas las posiciones y el resto sobre 1.024. El bloque MoE tiene 128 expertos enrutados con 8 activos por token, puntuaciones sigmoide con sesgo de seleccion y activacion SiTU sobre la concatenacion [gate; up] de ancho 1152, sin experto compartido.

En cuanto a cuantizacion, el artefacto conserva los bloques ggml del GGUF UD-IQ4_XS de Unsloth sin recuantizar; la atencion esta en Q8_0 (Q6_K o Q5_K en las proyecciones de 7 capas) y los expertos MoE de 20 de las 24 capas usan NVFP4. Solo el drafter DFlash2 se cuantiza aqui, pasando de BF16 a filas de 8 bits en grupos de 32 (Q8_G32). No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si se aplicaron RLHF o DPO. La decodificacion especulativa se apoya en el drafter DSpark del release original y en el drafter DFlash2 de incoai.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto (pipeline image-text-to-text) mediante la torre de vision en Q8_0.
- Razonamiento en bloques propios del modelo (modo thinking con etiquetas think integradas).
- Tool calling en formato OpenAI: los bloques JSON de llamada a herramientas se devuelven como tool calls nativas, con argumentos estrictos.
- Salida estructurada y decisiones tipadas, ademas de capacidad de reranking.
- Decodificacion especulativa con DSpark (activada por defecto con una sola peticion) y DFlash2 (`--spec dflash2`) o por busqueda en contexto.
- Concurrencia de 1 a 64 peticiones simultaneas con reutilizacion de prefijos de prompt.
- Enrutado de expertos configurable: en GPU, en memoria host fijada o leidos desde el propio archivo.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto, gestiona conversaciones multi-turno con reutilizacion de prefijos y hasta 64 peticiones concurrentes, lo que permite atender varios usuarios en paralelo sobre una sola GPU de consumo.
- Agentes con tool calling: los bloques JSON del modelo se exponen como tool calls de OpenAI con argumentos estrictos, lo que facilita integrarlo en frameworks de agentes existentes sin adaptadores propios.
- Automatizacion de codigo con herramientas: combinando tool calling y razonamiento integrado, el modelo puede encadenar pasos sobre repositorios, ejecutar linters o consultar APIs en pipelines de CI/CD.
- Procesamiento de documentos con imagenes: la torre de vision en Q8_0 permite extraer informacion de capturas, formularios o diagramas y devolver salida estructurada tipada para su insercion en bases de datos.
- Reranking y clasificacion en pipelines de recuperacion (RAG): el modelo soporta decisiones tipadas y reranking, por lo que puede puntuar pasajes recuperados antes de pasar al generador.
- Asistentes locales con privacidad: al ejecutarse en NInfer-all sobre GPUs de consumo y con los expertos en memoria host fijada, permite desplegar un asistente con vision y tool calling sin enviar datos a terceros.
- Aceleracion de inferencia interactiva: la decodificacion especulativa con DSpark o DFlash2 reduce la latencia en cargas de un solo usuario, adecuada para aplicaciones de chat o escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 17,2 GB para cargar todos los pesos cuantizados; con los expertos en memoria host fijada o leidos desde el archivo, la VRAM necesaria para los pesos activos baja, aunque la memoria del sistema debe alojar el resto.
- GPU recomendadas: no hay recomendaciones oficiales en la informacion; por tamano, cabe en GPUs de 24 GB (RTX 4090) y con holgura en A100 40/80 GB o H100.
- Consumer GPU: si, al menos en tarjetas de 24 GB con el artefacto completo; para GPUs menores es necesario usar el enrutado de expertos a memoria host o al archivo y disponer de RAM suficiente.
- Despliegue: exclusivamente en NInfer-all (rama master de iamwavecut/ninfer-all), con releases `2026-11-24.6` o superiores para DSpark y `2026-11-24.7` o superiores para DFlash2; imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o cuda12.9 para Pascal y Volta). No es compatible con vLLM, llama.cpp mainline, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card solo indica soporte de 1 a 64 peticiones concurrentes y decodificacion especulativa con DSpark o DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-UD-IQ4_XS-NInfer-all | 26,4B totales / 3,4B activos | No disponible | No disponible | Apache 2.0 | Solo NInfer-all |
| Inkling-2-Mini-UD-Q8_K_XL-NInfer-all | 26,4B totales / 3,4B activos | No disponible | No disponible | Apache 2.0 | Solo NInfer-all (19,1 GiB) |
| Inkling-2-Mini-UD-Q3_K_XL-NInfer-all | 26,4B totales / 3,4B activos | No disponible | No disponible | Apache 2.0 | Solo NInfer-all (14,1 GiB) |
| Inkling-2-Mini-UD-IQ1_M-NInfer-all | 26,4B totales / 3,4B activos | No disponible | No disponible | Apache 2.0 | Solo NInfer-all (8,9 GiB) |

No hay modelos externos comparables con datos de rendimiento en la informacion proporcionada; las alternativas listadas son otras cuantizaciones del mismo modelo base publicadas por el mismo autor.

## Limitaciones y advertencias

- Compatibilidad restringida: el artefacto solo funciona en NInfer-all (fork de iamwavecut); NInfer upstream y llama.cpp mainline rechazan o no soportan este archivo.
- Dependencia de version: DSpark requiere el commit `603a99ca` o posterior (release `2026-11-24.1`); el drafter DFlash2 requiere la release `2026-11-24.7` o superior.
- Licencia: Apache 2.0 declarada, sin restricciones conocidas de uso comercial, pero el modelo base y los componentes de vision y drafters pueden tener condiciones adicionales no disponibles en la informacion.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion; el modelo usa modo de razonamiento con etiquetas think, lo que puede aumentar la longitud de las respuestas.
- Limitaciones de contexto o idioma: no se documenta la longitud total de contexto; la atencion en la mayoria de capas cubre 1.024 posiciones, lo que puede limitar el manejo de contextos largos en tareas que dependan de esas capas.
- Comparacion de cuantizaciones: el uso de UD-IQ4_XS y NVFP4 en 20 capas MoE introduce perdida de precision frente al original BF16, no cuantificada por el autor.
- Carga en produccion: el tamano de 17,2 GB exige al menos una GPU de 24 GB o una estrategia de offload de expertos a RAM host, con el impacto de latencia correspondiente.
- Mantenimiento: el proyecto depende de un fork personal y de financiacion por patrocinio; no hay garantia de soporte a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF original de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Otras cuantizaciones:
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
