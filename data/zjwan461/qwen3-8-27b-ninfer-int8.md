# zjwan461/Qwen3.8-27B-NInfer-int8

## Resumen

Qwen3.8-27B-NInfer-int8 es un artefacto cuantizado a int8 del modelo multimodal Qwen3.8-27B, publicado por el usuario zjwan461 como build comunitario. No se trata de un checkpoint estándar de `transformers` ni de `safetensors`, sino de un contenedor propietario `.ninfer` consumido exclusivamente por el motor de inferencia NInfer (Neroued), un engine de inferencia para una sola GPU con soporte de decodificación especulativa.

El repositorio redistribuye los pesos convertidos y añade borradores (drafts) para decodificación especulativa: un bloque MTP integrado (DFlash2) y un drafter independiente DSpine derivado de `tencent/Qwen3.8-27B-DSpine-b16`. El artefacto principal ocupa 20,44 GB e incluye texto, visión y MTP; el drafter DSpine ocupa 2,43 GB adicionales. El modelo base pertenece a la familia Qwen3.8 de Alibaba, con arquitectura multimodal image-text-to-text y licencia Apache 2.0.

Su relevancia es acotada pero específica: permite ejecutar un modelo de 27B en int8 con contexto declarado de hasta 262.144 tokens y decodificación especulativa sobre GPUs de consumo (el autor cita RTX 4080 y arquitectura sm89), algo poco habitual en ese rango de tamaño. La contrapartida es una dependencia total del motor NInfer y de un fork concreto del mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con bloque MTP para decodificacion especulativa; detalles internos de capas y atencion no disponibles |
| Parametros totales | 27B (segun nombre del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (valor pasado via `--max-context` en el ejemplo de ejecucion) |
| Tipos de cuantizacion | int8 (pesos); KV cache en int8 (`--kv-dtype int8`); drafter DSpine en receta `dspine_q8` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` (contenedor nativo del motor NInfer; no es safetensors, GGUF ni compatible con transformers/sglang) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer multimodal de 27.000 millones de parámetros que procesa texto e imágenes (pipeline `image-text-to-text`). Sobre ese base, el artefacto NInfer aplica una cuantización a int8 de los pesos y empaqueta tres componentes en el fichero principal: texto, visión y un bloque MTP (multi-token prediction). Ese bloque MTP actúa como borrador DFlash2 para decodificación especulativa, de modo que el motor puede proponer varios tokens por paso y verificarlos contra el modelo objetivo sin cargar un drafter externo.

El repositorio incluye además un drafter DSpine independiente (`qwen3_8_27b_dspine-drafter.ninfer`, 2,43 GB), convertido desde `tencent/Qwen3.8-27B-DSpine-b16` (revisión `5f54174d`, clase `DFlashDraftModel`) con la receta `dspine_q8`. El motor deriva la tabla dependiente de la cabeza de salida al cargar objetivo y drafter juntos, ya que el embedding de tokens y la cabeza de salida permanecen en el artefacto objetivo. Se admite un rango de 1 a 15 tokens de borrador (`--draft-tokens`).

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO. La innovación técnica destacable del artefacto es la combinación de cuantización int8 con decodificación especulativa (DFlash2 o DSpine) y KV cache en int8, orientada a reducir huella de memoria y latencia en una única GPU.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con componente de visión incluido en el artefacto principal.
- Decodificación especulativa mediante bloque MTP integrado (DFlash2, modo por defecto) o drafter externo DSpine.
- Contexto largo declarado de hasta 262.144 tokens con KV cache en int8.
- Concurrencia configurable (`--max-concurrency`, el ejemplo usa 2).
- Soporte de tool calling, function calling, modo agente o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un modelo de 27B en una sola GPU de consumo: el artefacto int8 de 20,44 GB permite cargar el modelo en GPUs con 24 GB de VRAM (el autor cita RTX 4080, arquitectura sm89) usando el motor NInfer, algo inviable con pesos en fp16.
- Procesamiento de documentos largos con contexto extendido: con `--max-context 262144` y KV cache int8 se pueden analizar contratos, informes o repositorios completos en una sola pasada, reduciendo la necesidad de troceado y recuperación.
- Descripción y análisis de imágenes: el componente de visión incluido permite tareas de captioning, extracción de información de capturas o clasificación visual combinada con texto.
- Servicio de chat con baja latencia: la decodificación especulativa con DFlash2 o DSpine reduce el número de pasos de decodificación, útil en despliegues interactivos donde la latencia por token es crítica.
- Experimentación en decodificación especulativa: el repositorio sirve como banco de pruebas para comparar DFlash2 (MTP integrado) frente a DSpine (drafter externo) con distintos valores de `--draft-tokens` entre 1 y 15.
- Despliegue en entornos Windows sin Python: `ninfer.exe` y `ninfer-serve.exe` son binarios nativos, lo que facilita la integración en estaciones de trabajo Windows con GPU NVIDIA sin stack de Python.
- Evaluación de cuantización int8 en multimodal: permite medir la degradación de calidad respecto al modelo base Qwen3.8-27B en tareas de texto y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 20,44 GB para el artefacto principal int8; 2,43 GB adicionales si se usa el drafter DSpine externo; el KV cache en int8 añade memoria proporcional al contexto y a la concurrencia configurados.
- GPU recomendadas: el autor cita RTX 4080 (arquitectura sm89); el motor debe compilarse desde el fork `zjwan461/ninfer-sm89-windows`, rama `main`, lo que restringe el soporte a GPUs de esa arquitectura.
- Cabe en GPU de consumo: sí, en GPUs con al menos 24 GB de VRAM (RTX 4080, RTX 4090) para el artefacto principal; con drafter DSpine y contexto muy largo puede requerir margen adicional.
- Opciones de despliegue: exclusivamente NInfer (`ninfer.exe` / `ninfer-serve.exe`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor de inferencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-NInfer-int8 (este) | 27B | 262.144 tokens | `.ninfer` int8 | Apache 2.0 | NInfer (fork sm89) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors | Apache 2.0 | transformers, vLLM, sglang |
| tencent/Qwen3.8-27B-DSpine-b16 | drafter (tamano no disponible) | no disponible | no disponible | no disponible | NInfer (como drafter) |

El artefacto se diferencia del modelo base por el formato propietario, la cuantización int8 y el soporte de decodificación especulativa, a cambio de perder compatibilidad con el ecosistema estándar. No se dispone de datos de rendimiento para comparar calidad o velocidad frente al base.

## Limitaciones y advertencias

- Dependencia total del motor NInfer y de un fork concreto (`zjwan461/ninfer-sm89-windows`, rama `main`); no hay runtime Python que cargue los pesos.
- El fichero `qwen3_8_27b_dspine.ninfer` (20,64 GB) usa un layout legacy no soportado por el motor actual desde 2026-12; solo sirve para engines anteriores.
- La cuantización int8 puede degradar la calidad respecto a los pesos originales en tareas sensibles; no hay benchmarks publicados que lo cuantifiquen.
- El repositorio es un build comunitario sin afiliación con Alibaba, z-lab ni Tencent; no hay garantía de mantenimiento ni soporte.
- El modelo base puede presentar sesgos y alucinaciones propios de un LLM de 27B; no se documentan mitigaciones específicas.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado en este artefacto.
- El contexto de 262.144 tokens depende de la configuración del motor y del presupuesto de VRAM; con KV cache int8 y concurrencia 2 el consumo de memoria crece con el contexto real utilizado.
- La licencia Apache 2.0 del artefacto no exime de verificar las condiciones del modelo base y del drafter DSpine de Tencent.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjwan461/Qwen3.8-27B-NInfer-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DSpine: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Motor NInfer (Neroued): https://github.com/Neroued/ninfer
- Fork del motor para sm89 en Windows: https://github.com/zjwan461/ninfer-sm89-windows
