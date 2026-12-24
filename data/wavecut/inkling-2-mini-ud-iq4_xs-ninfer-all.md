# WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all

## Resumen
Inkling-2-Mini-UD-IQ4_XS-NInfer-all es un artefacto cuantizado del modelo Inkling 2 Mini de Thinking Machines, empaquetado por WaveCut para su motor de inferencia NInfer-all (un fork de NInfer). El modelo original es un transformer con arquitectura de bucle ("looped transformer") y mezcla de expertos (MoE) de 26.400 millones de parametros totales, con 3.400 millones activos por token, que incorpora vision, razonamiento, tool calling y decodificacion especulativa en un unico artefacto apto para entrada de imagen y texto.

Este repositorio concreto aplica cuantizacion dinimica (UD-IQ4_XS) sobre los pesos GGUF originales de Unsloth, manteniendo los bloques ggml sin recuantizar; solo el cabezal de visionse almacena en Q8_0 y el borrador DFlash2 en Q8 con grupos de 32 (`Q8_G32`). El paquete ocupa 17,2 GB e incluye el torre de vision, el borrador DSpark del lanzamiento y el borrador DFlash2 de incoai, lo que permite decodificacion especulativa y ejecucion de los expertos enrutados en GPU, en memoria fijada del host o leidos directamente del archivo.

Su relevancia radica en que permite ejecutar un MoE de 26,4B con vision y razonamiento en hardware de consumo o de clase servidor moderada mediante una cuantizacion de ~4 bits, siempre que se utilice el motor compatible (las builds principales de NInfer rechazan este archivo; requiere la rama `master` de iamwavecut/ninfer-all y, para el borrador DFlash2, la release `2026-11-24.7` o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) + MoE; 24 capas almacenadas ejecutadas como 48 visitas (preludio 0-5, nucleo 6-17 tres veces con los mismos pesos, coda 18-23) |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) por token; MoE con 128 expertos enrutados, 8 por token |
| Longitud de contexto | no disponible (las capas 5, 11, 17 y 23 atienden todas las posiciones; el resto, 1.024 posiciones) |
| Tipos de cuantizacion | UD-IQ4_XS (bloques ggml IQ4_XS); torre de vision en Q8_0; borrador DFlash2 en Q8_G32; NVFP4 en 20 de las 24 capas MoE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato/motor NInfer v3, no compatible con llama.cpp ni vLLM) |

Detalles adicionales de la arquitectura reportados en la model card:

| Componente | Detalle |
|---|---|
| Atencion | 24 cabezas de consulta sobre 8 cabezas KV de dimension 128, sin rotacion posicional, tabla aprendida de 1.024 distancias, sinks |
| MoE | 128 expertos enrutados, 8 por token, puntuaciones sigmoideas con sesgo de seleccion, activacion SiTU sobre [gate; up] de anchura 1152, sin experto compartido |
| Cuantizacion de proyecciones | Q8_0 (Q6_K o Q5_K en las proyecciones de 7 capas) |
| Tamano del repositorio | 17,2 GB |

## Arquitectura y entrenamiento
El modelo base, Inkling 2 Mini de Thinking Machines, es un transformer con bucle (looped transformer) combinado con mezcla de expertos. Almacena 24 capas que se ejecutan como 48 visitas: un preludio (capas 0-5), un nucleo (capas 6-17) que se recorre tres veces reutilizando los mismos pesos y una coda (capas 18-23). Cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y sinks; las capas 5, 11, 17 y 23 atienden todas las posiciones mientras que el resto se restringe a 1.024 posiciones. El bloque MoE dispone de 128 expertos enrutados con 8 activos por token, puntuaciones sigmoideas con sesgo de seleccion, activacion SiTU sobre la concatenacion [gate; up] de anchura 1152 y ningun experto compartido.

La model card de este artefacto no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. Tecnicamente, la innovacion destacable de este paquete es la conservacion byte a byte de los bloques ggml IQ4_XS y NVFP4 del GGUF original de Unsloth: el motor NInfer-all multiplica los bloques en su sitio en lugar de recuantizar. Ademas, integra dos borradores para decodificacion especulativa (DSpark del lanzamiento y DFlash2 de incoai) y el torre de vision en Q8_0, con los expertos enrutados ejecutandose en GPU, en memoria fijada del host o leidos del propio archivo.

## Capacidades
- Generacion de texto y razonamiento en modo extendido, con los bloques de razonamiento del modelo aislados.
- Entrada multimodal de imagen y texto (`pipeline_tag: image-text-to-text`), procesada mediante el torre de vision del lanzamiento.
- Tool calling / function calling: los bloques JSON de llamada a herramienta se devuelven como llamadas de herramienta con formato OpenAI, con argumentos estrictos.
- Salida estructurada y validacion estricta de argumentos.
- Decisiones tipadas y reranking.
- Uso como agente en tareas de varios pasos con reutilizacion de prefijo de prompt.
- Decodificacion especulativa con el borrador DSpark (por defecto con una solicitud activa) o con el borrador DFlash2 (`--spec dflash2`), y alternativa por busqueda en contexto.
- Servicio concurrente: de 1 a 64 solicitudes simultaneas con reutilizacion de prefijos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada con texto e imagenes: el modelo puede gestionar conversaciones multiturno y recibir capturas o fotos del producto mediante el torre de vision, manteniendo hasta 64 solicitudes concurrentes con reutilizacion de prefijos para reducir latencia en dialogos repetitivos.
- Agentes con herramientas en produccion: devuelve las llamadas a herramienta como llamadas OpenAI con argumentos estrictos, lo que permite integrarlo en orquestadores de agentes existentes sin adaptar el parseo.
- Extraccion de datos estructurados de documentos e imagenes: la salida estructurada y las decisiones tipadas permiten poblar bases de datos a partir de facturas o formularios escaneados.
- Reranking y clasificacion de resultados: las decisiones tipadas y el modo reranking lo hacen apto para ordenar candidatos en pipelines de busqueda o recomendacion.
- Asistente de codigo con razonamiento: los bloques de razonamiento dedicados y el tool calling permiten iterar sobre parches y ejecutar herramientas de CI directamente desde el bucle del agente.
- Despliegue en estaciones de trabajo de consumo: la cuantizacion IQ4_XS (~17 GB) permite servir el modelo en GPU unica con expertos en memoria del host o leidos del archivo, reduciendo la VRAM necesaria frente al BF16 del modelo original.
- Evaluacion e investigacion de decodificacion especulativa: al incorporar dos borradores (DSpark y DFlash2) en el mismo paquete, sirve para comparar aceleracion de decodificacion en un MoE real de 26,4B con 3,4B activos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 17,2 GB en disco, como referencia inferior; aunque el archivo IQ4_XS es de aproximadamente 4 bits, 20 de las 24 capas MoE usan bloques NVFP4 y las proyecciones se almacenan en Q8_0, Q6_K o Q5_K. La VRAM real depende de cuantos expertos enrutados se coloquen en GPU, ya que el motor permite mantenerlos en memoria fijada del host o leerlos del archivo.
- GPU recomendadas: no disponibles en la informacion proporcionada. El contenedor oficial es `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y existe variante `cuda12.9` para Pascal y Volta.
- Cabe en GPU de consumo: no disponible la cifra exacta; los artefactos hermanos del mismo autor van de 8,9 GiB (UD-IQ1_M) a 19,1 GiB (UD-Q8_K_XL), lo que sitúa a esta variante en 17,2 GB.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all, GitHub releases o imagen Docker). Las builds principales de NInfer rechazan el archivo. No es compatible con llama.cpp, Ollama, vLLM ni TGI en el estado reportado.
- Versiones minimas: release `2026-11-24.1` o posterior para el borrador DSpark (commit `603a99ca`), y `2026-11-24.7` para DFlash2; la `2026-11-24.6` produce el mismo texto con DSpark y con `--spec none`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos/token | Contexto | Licencia | Disponibilidad en este motor |
|---|---|---|---|---|---|
| Inkling 2 Mini UD-IQ4_XS (este) | 26,4B | 3,4B | no disponible | Apache 2.0 | NInfer-all (rama master) |
| Inkling 2 Mini (base de Thinking Machines) | 26,4B | 3,4B | no disponible | no disponible | pesos originales; requiere NInfer-all |
| Inkling 2 Mini GGUF de Unsloth | 26,4B | 3,4B | no disponible | no disponible | base del cuantizado; no compatible con llama.cpp segun la model card |
| Inkling 2 Mini UD-IQ1_M (WaveCut) | 26,4B | 3,4B | no disponible | Apache 2.0 | NInfer-all; 8,9 GiB |
| Inkling 2 Mini UD-Q8_K_XL (WaveCut) | 26,4B | 3,4B | no disponible | Apache 2.0 | NInfer-all; 19,1 GiB |

No se dispone de modelos comparables de otros desarrolladores con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias
- Restriccion de motor: el archivo solo funciona en NInfer-all (fork de NInfer); el NInfer principal lo rechaza y no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Restriccion de version: el borrador DSpark necesita release `2026-11-24.1` o superior (commit `603a99ca`); el borrador DFlash2 necesita `2026-11-24.7` o superior. Releases anteriores a la `2026-11-24.6` no se probaron.
- El autor indica que la rama `master` de NInfer-all es la unica que soporta la familia Inkling 2; cambios de rama o version pueden romper la carga del artefacto.
- La cuantizacion IQ4_XS y la mezcla con NVFP4 en las capas MoE introducen perdida de precision frente al BF16 del lanzamiento; no se han publicado evaluaciones de degradacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas soportados y limitaciones de contexto por idioma: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el ecosistema de inferencia requerido (NInfer-all) es un fork mantenido por un autor individual que busca patrocinadores para financiar sus alquileres de GPU, lo que supone un riesgo de mantenimiento y soporte en produccion.
- El tamano del repositorio (17,2 GB) y la necesidad de decodificacion especulativa para acelerar inferencia hacen que el despliegue demande gestion de memoria de GPU y memoria del host.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor NInfer-all (fork de iamwavecut): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Motor NInfer original: https://github.com/Neroued/ninfer
- Artefactos hermanos de Inkling 2 Mini en NInfer-all:
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
- Contacto del autor para patrocinios: https://selit.ski/#contact
