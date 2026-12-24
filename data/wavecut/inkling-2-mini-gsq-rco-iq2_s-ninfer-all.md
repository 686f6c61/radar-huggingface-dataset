# WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all

## Resumen

Inkling 2 Mini GSQ-RCO IQ2_S (NInfer-all) es un artefacto cuantizado en formato GGUF del modelo Inkling 2 Mini de Thinking Machines, elaborado por WaveCut para su motor de inferencia NInfer-all, un fork de NInfer. El modelo original es un transformer con arquitectura de bucle (looped transformer) y mezcla de expertos (MoE) de 26.400 millones de parametros totales, de los que 3.400 millones estan activos por token. Esta variante concreta utiliza la cuantizacion GSQ-RCO de ISTA-DASLab en IQ2_S (2,75 bits por peso) y anade la torre de vision en Q8_0 junto con dos drafters de decodificacion especulativa (DSpark del release original y DFlash2 de incoai, este ultimo cuantizado a Q8_G32).

El modelo cubre tareas de imagen-texto-a-texto con capacidad de razonamiento, llamada a herramientas y decodificacion especulativa. Su relevancia inmediata es que permite ejecutar un MoE de 26.400 millones de parametros con solo 3.400 millones activos en hardware mas modesto gracias a la cuantizacion agresiva a 2,75 bits por peso, manteniendo segun ISTA-DASLab el 94,3 % del rendimiento medio del release original en AIME25, GPQA-Diamond y LiveCodeBench v6. El repositorio ocupa 10,5 GB.

La limitacion principal es de ecosistema: el artefacto solo funciona en NInfer-all, el fork mantenido por WaveCut, y no en el NInfer upstream ni, presumiblemente, en otros motores GGUF como llama.cpp, Ollama o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con mezcla de expertos (MoE); 24 capas almacenadas ejecutadas como 48 visitas |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (2,75 bits por peso) para matrices principales; Q4_K, Q5_K, Q6_K, Q8_0 e IQ1_S por tensor segun capa; Q8_0 para la torre de vision; Q8_G32 para el drafter DFlash2; BF16 para tabla de tokens y proyecciones relativas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con bloques ggml, disenado para el motor NInfer-all (formato de artefacto v3) |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer con arquitectura de bucle: almacena 24 capas pero las ejecuta como 48 visitas, con un preludio (capas 0 a 5), un nucleo (capas 6 a 17) que se recorre tres veces reutilizando los mismos pesos y una coda (capas 18 a 23). Cada visita mantiene sus propias claves, valores e historias de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de 128 dimensiones, sin rotacion posicional sino con una tabla aprendida de 1024 distancias y sinks; las capas 5, 11, 17 y 23 atienden a todas las posiciones y el resto a una ventana de 1024. Las proyecciones de consulta, puerta, clave, valor y salida se cuantizan a IQ4_XS, Q4_K, Q5_K, Q6_K y Q8_0 segun el tensor, mientras que las proyecciones relativas permanecen en BF16.

La mezcla de expertos tiene 128 expertos enrutados con 8 activos por token, puntuaciones sigmoideas mas sesgo de seleccion y activacion SiTU sobre [gate; up] con anchura 1152, sin experto compartido. Los bancos [gate; up] usan IQ1_S en 7 capas segun la informacion disponible. El metodo GSQ cuantiza cada tensor con asignaciones de rejilla y escalas aprendidas, y RCO elige el tipo ggml de cada tensor bajo un presupuesto de tamano. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO del modelo base. La decodificacion especulativa se apoya en el drafter DSpark del release original, activado por defecto con una sola peticion concurrente, y opcionalmente en DFlash2 de incoai mediante el flag `--spec dflash2`, o en busqueda por contexto.

## Capacidades

- Generacion de texto y vision: pipeline image-text-to-text con torre de vision en Q8_0 incluida en el artefacto.
- Razonamiento extenso en bloques propios (modo "pensamiento" del modelo).
- Llamada a herramientas y function calling: los bloques JSON de llamada del modelo se devuelven como tool calls compatibles con la API de OpenAI.
- Salida estructurada y argumentos de herramienta estrictos.
- Decisiones tipadas y reranking.
- Decodificacion especulativa integrada con dos drafters (DSpark y DFlash2) y busqueda por contexto.
- Concurrencia: de 1 a 64 peticiones simultaneas con reutilizacion de prefijos de prompt.
- Distribucion de expertos enrutados: en GPU, en memoria anfitriona fijada o leidos directamente desde el archivo GGUF.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con vision: el modelo acepta imagenes y texto y puede gestionar conversaciones multi-turno con reutilizacion de prefijos de prompt, util para soporte con capturas, facturas o fotos de producto en hasta 64 conversaciones concurrentes.
- Agentes con uso de herramientas: los bloques JSON de llamada se traducen a tool calls de OpenAI, lo que permite integrarlo en frameworks de agentes existentes con argumentos estrictos y salida estructurada.
- Generacion de codigo asistida con razonamiento: el modo de razonamiento interno y resultados medidos en LiveCodeBench v6 (94,3 % del release en promedio junto a AIME25 y GPQA-Diamond) lo hacen adecuado para generacion y depuracion de codigo en pipelines de CI/CD con validacion posterior.
- Razonamiento matematico y cientifico: adecuado para resolver problemas tipo AIME25 y GPQA-Diamond, por ejemplo asistentes de resolucion paso a paso con verificado humano.
- Clasificacion y reranking de documentos: las decisiones tipadas y el reranking nativos permiten montar un servidor de busqueda semantica o filtrado de contenido multimedia (imagen + texto) sin modelo adicional.
- Despliegue en un solo nodo modesto: con 3,4B parametros activos y expertos colocados en memoria anfitriona fijada o leidos del archivo, es viable servir el modelo en un equipo con una GPU de 24-48 GB para prototipos internos.
- Analisis de documentos escaneados: la torre de vision junto con el modo de razonamiento permite extraer campos estructurados de documentos y devolverlos como salida estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la informacion disponible. ISTA-DASLab indica que esta variante IQ2_S conserva el 94,3 % del promedio del release original medido sobre AIME25, GPQA-Diamond y LiveCodeBench v6, sin cifras absolutas.

| Metrica | Valor |
|---|---|
| Retencion media en AIME25, GPQA-Diamond y LiveCodeBench v6 | 94,3 % del release original |
| Resultados absolutos | no disponible |

## Requisitos de hardware

- Tamano del repositorio: 10,5 GB, lo que da una cota inferior del espacio necesario para pesos en disco y en memoria.
- VRAM estimada: no disponible de forma explicita; con 3,4B parametros activos por token, el modelo puede operar con una fraccion de los expertos en GPU si se configura el offload, pero no se han publicado cifras concretas.
- GPU recomendadas: no disponibles en la informacion proporcionada; el motor NInfer-all ofrece imagenes Docker con CUDA 13.4 y CUDA 12.9 (esta ultima para Pascal y Volta), lo que sugiere soporte desde arquitecturas Volta en adelante.
- Cabe en GPU de consumo: no disponible (no hay datos publicados de consumo de VRAM por tarjeta).
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), bien desde sus releases de GitHub o con las imagenes `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `ghcr.io/iamwavecut/ninfer-all:cuda12.9`. No es compatible con NInfer upstream ni, segun la model card, con otros motores GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini GSQ-RCO IQ2_S (NInfer-all) | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | Solo NInfer-all | Repo de 10,5 GB, 559 descargas |
| Inkling 2 Mini GSQ-RCO IQ3_S (NInfer-all) | 26,4B / 3,4B activos | no disponible | Apache 2.0 | Solo NInfer-all | Variante de mayor precision del mismo autor |
| Inkling 2 Mini UD-IQ1_M (NInfer-all) | 26,4B / 3,4B activos | no disponible | Apache 2.0 | Solo NInfer-all | Cuantizacion Unsloth de menor tamano |
| Inkling 2 Mini UD-Q8_K_XL (NInfer-all) | 26,4B / 3,4B activos | no disponible | Apache 2.0 | Solo NInfer-all | Cuantizacion Unsloth de mayor precision |
| Inkling 2 Mini base (thinkingmachines) | 26,4B / 3,4B activos | no disponible | no disponible en esta ficha | NInfer y otros | Modelo original |

No se dispone de datos de rendimiento ni de contexto que permitan comparar frente a modelos de otros laboratorios.

## Limitaciones y advertencias

- Compatibilidad restringida: el artefacto esta hecho y probado solo para NInfer-all, el fork de WaveCut. NInfer upstream no lo soporta, por lo que no cabe esperar carga en llama.cpp, Ollama, vLLM o TGI.
- Cuantizacion agresiva: IQ1_S en bancos de expertos y 2,75 bits por peso de media implican perdida de calidad; el 94,3 % de retencion medido procede de ISTA-DASLab y no se ha verificado en todos los dominios.
- Idiomas no declarados: la model card no detalla los idiomas soportados, lo que impide garantizar calidad en castellano u otros idiomas distintos del ingles sin evaluacion previa.
- Longitud de contexto no publicada: aunque la atencion usa ventanas de 1024 posiciones en la mayoria de capas, no se especifica la longitud maxima efectiva del modelo.
- Riesgo de alucinacion: el modelo dispone de modo de razonamiento y tool calling pero no se han publicado evaluaciones de fiabilidad en produccion; conviene validar salidas estructuradas y tool calls.
- Licencia Apache 2.0 en el artefacto; corresponde verificar que el modelo base de Thinking Machines mantiene la misma licencia, ya que la model card de base no se incluye en esta informacion.
- El proyecto depende de un fork mantenido por un unico autor que solicita patrocinio para sufragar el alquiler de GPU; existe riesgo de continuidad del mantenimiento.
- La torre de vision se mantiene en Q8_0 y el drafter DFlash2 en Q8_G32: los requisitos de VRAM reales son superiores a los que sugeriria unicamente el tamano de las matrices cuantizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF original de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Variante IQ3_S del mismo autor: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all
- Cuantizaciones Unsloth NInfer-all: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
- Variante APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Paper referenciado (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
