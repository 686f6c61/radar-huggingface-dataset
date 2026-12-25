# WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-v3

## Resumen

Inkling-2-Mini-UD-IQ1_M-NInfer-v3 es un artefacto de inferencia publicado por WaveCut que empaqueta una cuantizacion UD-IQ1_M (formato GGUF de Unsloth) del modelo Inkling-2-Mini de Thinking Machines, orientada al motor NInfer en su variante NInfer-all. El modelo subyacente es un transformer con bucles (*looped transformer*) y arquitectura de mezcla de expertos (MoE) de 26,4 mil millones de parametros totales con 3,4 mil millones activos por token. El artefacto ocupa 9,5 GB en el repositorio e incluye, ademas de las matrices cuantizadas, la torre de vision en Q8_0, el borrador DSpark del release original y el borrador DFlash2 de incoai para decodificacion especulativa.

Su relevancia practica es doble: por un lado, permite ejecutar un MoE multimodal de 26,4B en GPUs de consumo gracias a la cuantizacion de 1 bit por peso en grupos; por otro, es un ejemplo de cuantizacion sin recuantizacion real, ya que conserva los bloques ggml del GGUF de Unsloth byte a byte y deja que el motor multiplique los bloques en su sitio. La contrapartida es una dependencia estricta de NInfer-all: el NInfer upstream rechaza el fichero, y ademas se requiere una version concreta del fork y del motor (`2026-11-24.7` o posterior para usar DFlash2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped) y mezcla de expertos (MoE); 24 capas almacenadas ejecutadas como 48 visitas |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ1_M para las matrices principales; torre de vision en Q8_0; DFlash2 en Q8_G32 (filas de 8 bits en grupos de 32); DSpark sin recuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3; libreria `ninfer`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucle: dispone de 24 capas almacenadas que se ejecutan como 48 visitas, divididas en un preludio (capas 0-5), un nucleo (capas 6-17) repetido tres veces con los mismos pesos y una coda (capas 18-23). Cada visita mantiene sus propias claves, valores e historias de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas de clave/valor de 128 dimensiones, sin rotacion posicional, con una tabla aprendida de 1024 distancias y *sinks* de atencion. El modelo es de tipo MoE con 3,4B parametros activos sobre 26,4B totales.

El artefacto de WaveCut no entrena ni afina el modelo: cuantiza el GGUF UD-IQ1_M de Unsloth y lo reempaqueta para NInfer v3. Las matrices conservan los bloques ggml exactos del GGUF de origen, de modo que el motor los multiplica en su sitio sin recuantizar; la unica pieza cuantizada adicionalmente es el borrador DFlash2 (de BF16 a Q8_G32). Segun Unsloth, la cuantizacion UD-IQ1_M tiene una divergencia KL media de 0,0867 frente a UD-Q8_K_XL y acierta el mismo token top en el 90,2% de las posiciones. El artefacto incorpora decodificacion especulativa con el borrador DSpark del release (por defecto con una sola peticion activa), el borrador DFlash2 (`--spec dflash2`) y una modalidad de busqueda por contexto; tambien admite ejecutar los expertos enrutados en GPU, en memoria host fijada (*pinned*) o directamente desde este fichero.

## Capacidades

- Generacion de texto y razonamiento en modo explicito: el razonamiento del modelo se emite en sus propios bloques.
- Procesamiento de imagenes a traves de la torre de vision del release (pipeline `image-text-to-text`).
- Soporte de *tool calling* y *function calling*: los bloques JSON de llamada a herramientas se devuelven como llamadas con el formato de OpenAI.
- Salida estructurada y argumentos de herramientas estrictos (*strict tool arguments*).
- Decisiones tipadas y reranking.
- Decodificacion especulativa con DSpark, DFlash2 o busqueda por contexto.
- Concurrencia de 1 a 64 peticiones simultaneas con reutilizacion de prefijos de prompt.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: con hasta 64 peticiones concurrentes y reutilizacion de prefijos de prompt, el modelo atiende sesiones multi-turno en las que se reutilizan instrucciones de sistema y contexto de cada cliente sin recalcularlos.
- Agentes con llamadas a herramientas: la conversion nativa de bloques JSON a *tool calls* de OpenAI permite integrarlo en bucles de agente (multi-paso) sin adaptadores intermedios.
- Extraccion de datos de imagenes: la torre de vision en Q8_0 habilita clasificacion y transcripcion de documentos escaneados, capturas o etiquetas, con salida estructurada y argumentos estrictos validables por esquema.
- Despliegue en GPU de consumo: con 9,5 GB de peso en cuantizacion IQ1_M, un MoE de 26,4B puede ejecutarse en tarjetas de 12-16 GB mediante NInfer-all, que incorpora un modo total en memoria host fijada o desde fichero.
- Reranking y clasificacion en buscadores: las decisiones tipadas y el modo reranking permiten ordenar candidatos o emitir etiquetas tipadas en pipelines de recuperacion.
- Inferencia de baja latencia con especulacion: en cargas de un solo usuario, la decodificacion especulativa con DSpark se activa por defecto, y con `--spec dflash2` puede reducir el coste por token en generaciones largas de razonamiento.
- Evaluacion comparativa de cuantizaciones: la alineacion byte a byte con el GGUF de Unsloth permite ejecutar la misma cuantizacion en el mismo motor y comparar el efecto de los borradores especulativos con la misma referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Si se conocen metricas de discrepancia de la cuantizacion reportadas por Unsloth: divergencia KL media de 0,0867 frente a UD-Q8_K_XL y coincidencia del token top en el 90,2% de las posiciones; UD-IQ1_S se descarta en el artefacto por ser 0,26 GB menor y alejarse mas de la referencia (KLD 0,0911).

## Requisitos de hardware

- VRAM estimada: 9,5 GB de pesos en el repositorio, el tamano del cual es la referencia practica de memoria para pesos; los expertos enrutados pueden residir en GPU, en memoria host fijada o lectura desde fichero, lo que permite reducir la VRAM a costa de latencia.
- GPU recomendadas: no disponible en la informacion proporcionada; el artefacto distribuye imagenes Docker para CUDA 13.4 (perfiles modernos) y CUDA 12.9 (Pascal y Volta).
- GPU de consumo: factible en tarjetas con al menos 12-16 GB de memoria si los expertos se colocan total o parcialmente en host; el modo de lectura desde fichero evita la carga completa.
- Opciones de despliegue: exclusivamente NInfer-all, la rama `master` de `iamwavecut/ninfer-all`; el NInfer upstream no soporta el fichero. El motor debe ser `2026-11-24.1` o posterior para DSpark y `2026-11-24.7` o posterior para DFlash2. Imagen de contenedor `ghcr.io/iamwavecut/ninfer-all:cuda13.4` o `cuda12.9`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma cuantificada; se reporta soporte de 1 a 64 peticiones concurrentes con reutilizacion de prefijos de prompt y decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini UD-IQ1_M (este) | 26,4B totales / 3,4B activos | no disponible | Sin benchmarks publicados; KLD 0,0867 vs UD-Q8_K_XL | Apache 2.0 | NInfer-all 2026-11-24.7+ |
| Inkling-2-Mini UD-IQ4_XS-NInfer-all | 26,4B / 3,4B | no disponible | Mismo release, texto equivalente con DSpark y `--spec none` (según model card) | Apache 2.0 | NInfer-all; 16,0 GiB |
| Inkling-2-Mini GSQ-RCO IQ3_S-NInfer-all | 26,4B / 3,4B | no disponible | no disponible | Apache 2.0 | NInfer-all; 12,0 GiB |
| Inkling-2-Mini UD-Q8_K_XL-NInfer-all | 26,4B / 3,4B | no disponible | Referencia de calidad para las demas cuantizaciones | Apache 2.0 | NInfer-all; 19,1 GiB |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B / 3,4B | no disponible | no disponible | no disponible en esta ficha | Hugging Face (release original) |

## Limitaciones y advertencias

- Dependencia fuerte del motor: stock NInfer rechaza este fichero; solo funciona en NInfer-all y requiere versiones concretas (`2026-11-24.7` o posterior para DFlash2).
- Cuantizacion agresiva: IQ1_M degrada la fidelidad respecto al modelo original; la KLD de 0,0867 y el 90,2% de coincidencia del token top indican deriva acumulable en tareas sensibles.
- Riesgo de alucinacion: no hay evaluaciones publicadas de alucinacion, verdacia o tasas de error en tool calling con validacion estricta.
- Idiomas y contexto: no se han publicado datos sobre idiomas soportados ni longitud de contexto; no deben asumirse capacidades multilingues.
- Licencia Apache 2.0: permiso comercial permitido, pero el modelo base de Thinking Machines y el GGUF de Unsloth pueden tener condiciones propias que este artefacto no repite.
- Dependencia economica del mantenimiento: el autor declara que sostiene el coste de alquiler de GPU de su bolsillo y busca patrocinadores, por lo que el soporte y las actualizaciones a largo plazo no estan garantizados.
- Experimentacion de cuantizacion: la model card aplica la advertencia de no intentar reproducir el comportamiento de otras cuantizaciones (por ejemplo UD-IQ4_XS, cuyo texto coincide con DSpark y con `--spec none` en el release `2026-11-24.6`), y las versiones anteriores al release reportado no se probaron.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-v3
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth Inkling-2-Mini: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Artefacto GSQ-RCO IQ2_S: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all
- Artefacto UD-Q2_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
- Artefacto GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all
- Artefacto APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
- Artefacto UD-Q3_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all
- Artefacto UD-IQ4_XS: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- Artefacto UD-Q8_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
- Contacto para patrocinio: https://selit.ski/#contact
