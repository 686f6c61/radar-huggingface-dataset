# WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-v3 es un artefacto de inferencia en formato GGUF del modelo Inkling 2 Mini de Thinking Machines, cuantizado por ISTA-DASLab con su metodo GSQ-RCO y empaquetado por WaveCut para NInfer-all, un fork del motor NInfer. Se trata de un transformer con arquitectura de bucle ("looped transformer") y mezcla de expertos (MoE) de 26,4B parametros totales con 3,4B activos por token, que ademas incorpora una torre de vision para entrada de imagen y texto.

El artefacto es relevante porque demuestra una cuantizacion agresiva a 3,50 bits por peso (tipo IQ3_S) sin recuantizar el modelo: las matrices conservan los bloques ggml del GGUF original byte a byte y el motor multiplica en su sitio, mientras que la tabla de tokens y las proyecciones relativas permanecen en BF16. Segun ISTA-DASLab, esta variante conserva el 99,2% del rendimiento medio del modelo original en AIME25, GPQA-Diamond y LiveCodeBench v6.

La ficha corresponde a un artefacto de despliegue, no al modelo original: solo funciona con NInfer-all (rama `master` de iamwavecut/ninfer-all) y no con NInfer upstream. El repositorio ocupa 12,9 GB y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con MoE (24 capas almacenadas ejecutadas como 48 visitas: prelude 0-5, core 6-17 tres veces con los mismos pesos, coda 18-23) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | No disponible (la atencion combina capas de alcance global en 5, 11, 17 y 23 con capas de ventana de 1.024 posiciones y tabla aprendida de 1.024 distancias) |
| Tipos de cuantizacion | IQ3_S (3,50 bits por peso) en el cuerpo; torre de vision en Q8_0; drafter DSpark del release; drafter DFlash2 en Q8_G32 (grupos de 32); proyecciones de atencion en Q4_K, Q5_K, Q6_K, Q8_0 e IQ4_XS segun tensor; proyecciones relativas y tabla de tokens en BF16; bancos [gate; up] de expertos en IQ1_S, IQ2_XXS, IQ2_XS e IQ2_S segun capa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3, libreria `ninfer`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucle: 24 capas fisicas se ejecutan como 48 visitas, donde el bloque central (capas 6-17) se recorre tres veces con los mismos pesos y cada visita mantiene sus propias historias de claves, valores y convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y mecanismo de sinks; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones y el resto sobre una ventana de 1.024.

La capa MoE tiene 128 expertos enrutados, 8 por token, con puntuaciones sigmoideas mas un sesgo de seleccion y activacion SiTU sobre la concatenacion [gate; up] de anchura 1.152, sin experto compartido. El artefacto incluye la torre de vision del release en Q8_0 y dos drafters para decodificacion especulativa: el DSpark del release (activo por defecto con una sola peticion) y el DFlash2 de incoai (opcion `--spec dflash2`), ademas de decodificacion por busqueda en contexto. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con el razonamiento del modelo devuelto en sus propios bloques.
- Entrada multimodal imagen-texto mediante la torre de vision del release.
- Tool calling: los bloques JSON de llamada a herramienta se devuelven como tool calls con formato OpenAI, con argumentos estrictos y salida estructurada.
- Decisiones tipadas y reranking.
- Decodificacion especulativa con DSpark, DFlash2 o busqueda en contexto.
- Servicio concurrente de una a ocho peticiones con reutilizacion de prefijo de prompt.
- Enrutado de expertos configurable: en GPU, en memoria de host fijada o leidos desde el propio archivo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling nativo y salida estructurada, lo que permite conectarlo a sistemas de ticketing o CRM sin postprocesado fragil.
- Agentes con razonamiento multi-paso: el bucle de capas y los bloques de razonamiento propios, junto con la decodificacion especulativa, lo hacen adecuado para pipelines de agentes donde la latencia por paso importa.
- Analisis de documentos con imagenes: la torre de vision en Q8_0 permite extraer informacion de capturas, formularios o graficos dentro del mismo pipeline de texto.
- Generacion y revision de codigo asistida: los datos de LiveCodeBench v6 del cuantizador indican que el modelo mantiene capacidad de codigo tras la cuantizacion, util para asistentes de programacion en entornos con VRAM limitada.
- Reranking y clasificacion en busqueda: las decisiones tipadas y el reranking integrados permiten usarlo como etapa de ordenacion en motores de recuperacion.
- Despliegue en estaciones de trabajo con GPU consumer: al ocupar 12,9 GB el repositorio y activar solo 3,4B parametros por token, es viable en tarjetas de 16-24 GB con los expertos en memoria de host o leidos del archivo.
- Evaluacion de matematicas y razonamiento cientifico: los resultados de AIME25 y GPQA-Diamond reportados por ISTA-DASLab lo sitúan como alternativa cuantizada para pruebas internas de razonamiento.

## Benchmarks y rendimiento

| Benchmark | Resultado | Nota |
|---|---|---|
| AIME25, GPQA-Diamond, LiveCodeBench v6 (media) | 99,2% del modelo original | Medido por ISTA-DASLab para el build IQ3_S |

No se han publicado resultados de benchmarks individuales por tarea en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 12,9 GB; con los expertos en GPU se necesita aproximadamente esa cifra mas overhead de contexto y buffers, y menos si los expertos se colocan en memoria de host fijada o se leen del archivo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encaja en tarjetas consumer de 16-24 GB (por ejemplo, RTX 4090) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, con cuantizacion IQ3_S y gestion de expertos fuera de VRAM.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream no lo soporta; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el artefacto soporta de una a ocho peticiones concurrentes con reutilizacion de prefijo y decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-v3 | 26,4B totales, 3,4B activos | No disponible | 99,2% del original (media AIME25, GPQA-Diamond, LiveCodeBench v6) | Apache 2.0 | GGUF para NInfer-all |
| Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all | 26,4B totales, 3,4B activos | No disponible | No disponible | Apache 2.0 | GGUF para NInfer-all |
| Inkling-2-Mini-UD-Q3_K_XL-NInfer-all (Unsloth) | 26,4B totales, 3,4B activos | No disponible | No disponible | Apache 2.0 | GGUF para NInfer-all |
| Inkling-2-Mini-UD-IQ4_XS-NInfer-all (Unsloth) | 26,4B totales, 3,4B activos | No disponible | No disponible | Apache 2.0 | GGUF para NInfer-all |

## Limitaciones y advertencias

- Dependencia de motor: el artefacto solo funciona con NInfer-all; NInfer upstream no lo soporta y no hay indicios de compatibilidad con otros runners.
- Riesgo de alucinacion: no hay datos especificos del modelo; como cualquier LLM, requiere verificacion en tareas factuales.
- Cuantizacion agresiva: 3,50 bits por peso y bancos de expertos en IQ1_S, IQ2_XXS, IQ2_XS e IQ2_S pueden degradar tareas sensibles a precision, aunque la media reportada se mantiene en el 99,2%.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue sin evaluacion propia.
- Longitud de contexto no disponible: la atencion por ventanas de 1.024 en la mayoria de capas limita el alcance efectivo fuera de las capas globales.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los artefactos derivados deben verificarse por separado.
- El autor del artefacto solicita patrocinio para costes de GPU; el proyecto depende de un fork mantenido por una sola persona, lo que supone un riesgo de continuidad para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de origen: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer upstream: https://github.com/Neroued/ninfer
- Variante IQ2_S: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all
- Unsloth UD-IQ1_M: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all
- Unsloth UD-Q2_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
- Unsloth UD-Q3_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all
- Unsloth UD-IQ4_XS: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- Unsloth UD-Q8_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
- APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
- Paper referenciado: arxiv:2604.18556
