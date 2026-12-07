# WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3

## Resumen

Qwen3.8-Flash-Next es un modelo de mezcla de expertos (MoE) de 125 000 millones de parametros desarrollado por el equipo Qwen, con unos 6000 millones de parametros activos por token y capacidad multimodal de entrada imagen-texto. Esta ficha describe un artefacto de cuantizacion concreto: la conversion realizada por WaveCut del GGUF Unsloth Dynamic v3.1 UD-IQ3_XXS al formato propietario `.ninfer` de la version 3 del motor NInfer, pensada para ejecucion en GPU de consumo como la RTX 5090.

El modelo base resuelve el problema de desplegar un MoE de gran tamano en hardware limitado mediante cuantizacion mixta por tensor: los expertos enrutados se almacenan en IQ2_S, IQ3_XXS, IQ4_XS, IQ4_NL y Q2_0 segun capa y proyeccion, mientras que las proyecciones compartidas, la atencion y el router conservan precisiones superiores (Q6_K, Q8_0, BF16). El artefacto integra ademas la torre de vision en BF16, el bloque MTP (multi-token prediction) en Q8_0 y un drafter DFlash2 en Q4_0 para decodificacion especulativa.

Su relevancia es practica: demuestra un pipeline completo de inferencia especulativa, vision y salida estructurada sobre un unico fichero de 54,66 GiB, pero exige una bifurcacion no oficial del motor NInfer (`iamwavecut/ninfer-all`), ya que las compilaciones estandar rechazan este formato. La licencia es la Qwen Community License 1.0, no una licencia de codigo abierto plena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido: 48 capas con 512 expertos enrutados (10 activos por token), 12 capas de atencion dispersa (QSA) y 36 capas Gated DeltaNet; incluye torre de vision y bloque MTP |
| Parametros totales | 125 000 millones (125B) |
| Parametros activos | Aproximadamente 6000 millones (6B) por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta por tensor: IQ2_S, IQ3_XXS, IQ4_XS, IQ4_NL, Q2_0, Q6_K, Q8_0 y BF16; drafter DFlash2 en Q4_0; torre de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como `other`) |
| Formato de pesos | `.ninfer` v3 (fichero unico de 58 695 385 856 bytes, 54,66 GiB); derivado de GGUF de llama.cpp en cuatro shards |

## Arquitectura y entrenamiento

La arquitectura combina atencion dispersa (QSA) en 12 capas con capas Gated DeltaNet en las 36 restantes, un esquema hibrido que mezcla atencion tradicional con mecanismos de estado recurrente lineal. El componente MoE consta de 48 capas con 512 expertos enrutados cada una, de los que 10 se activan por token, lo que situa la computacion efectiva en torno a 6B parametros. El router se conserva en BF16 y las proyecciones de hiperconexion en Q8_0, con las matrices de inyeccion recuantizadas desde F32 mediante el redondeo de referencia de ggml.

El artefacto incorpora tres componentes adicionales sobre el modelo de texto: una torre de vision en BF16 (0,9 GB) con las configuraciones de preprocesado de imagen y video del checkpoint original, un bloque MTP en Q8_0 (2,8 GB) para prediccion multi-token, y el drafter DFlash2 de incoai en Q4_0 (339 MB) para decodificacion especulativa. La tabla n-gram no viaja en este fichero: se referencia por hash SHA-256 (`dd55c289…6cc3`) y se publica por separado. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre el modelo de texto subyacente.
- Entrada multimodal imagen-texto: la torre de vision en BF16 procesa imagenes y video con los preprocesadores del checkpoint original.
- Decodificacion especulativa mediante el drafter DFlash2 adjunto, activa por defecto con expertos en host salvo que se indique `--spec`.
- Prediccion multi-token (MTP) a traves del bloque dedicado en Q8_0.
- Reutilizacion de prefijo de prompt (prompt-prefix reuse) en el motor NInfer-all.
- Salida estructurada (structured output) soportada por el runtime.
- Hasta ocho peticiones concurrentes segun la model card del artefacto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto esta dimensionado para ejecutarse en una RTX 5090 gracias a la cuantizacion mixta IQ3_XXS y a los 6B parametros activos, lo que permite mantener un MoE de 125B en una sola maquina.
- Procesamiento de documentos con imagenes: la torre de vision en BF16 permite extraer y razonar sobre capturas, diagramas o fotogramas de video dentro de un mismo pipeline de texto.
- Generacion acelerada en produccion ligera: el drafter DFlash2 y el bloque MTP reducen el coste por token en cargas interactivas, adecuado para asistentes con latencia exigente.
- Servicio concurrente de baja escala: con hasta ocho peticiones simultaneas y reutilizacion de prefijo, encaja en equipos pequenos o entornos de investigacion que comparten un unico nodo.
- Experimentacion con decodificacion especulativa: sirve como banco de pruebas para comparar DFlash2 frente a otras estrategias de drafting sobre un MoE real.
- Extraccion estructurada de datos: la salida estructurada del runtime permite generar JSON validado para pipelines de ingestion a partir de texto e imagenes.
- Investigacion en arquitecturas hibridas: las capas Gated DeltaNet y QSA hacen del modelo un caso de estudio para evaluar mecanismos de atencion lineal frente a atencion completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero `.ninfer` ocupa 54,66 GiB; se necesita al menos esa cantidad de memoria, mas overhead de contexto y del drafter, por lo que una GPU de 64 GB o una RTX 5090 de 32 GB no bastan por si solas salvo con offload parcial a host (la model card menciona "host experts").
- GPU recomendadas: RTX 5090 segun la propia etiqueta del repositorio; para ejecucion integra en memoria, GPU profesionales de 64-80 GB (A100 80 GB, H100).
- GPU de consumo: la RTX 5090 es el objetivo declarado, con expertos descargados a memoria del sistema; no cabe integramente en GPUs de 24 GB.
- Opciones de despliegue: exclusivamente el motor NInfer-all (`iamwavecut/ninfer-all`), release 2026-11-09.2 o posterior; las compilaciones estandar de NInfer rechazan el fichero. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles; la model card solo indica hasta ocho peticiones concurrentes y decodificacion especulativa activa por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next UD-IQ3_XXS NInfer v3 (esta ficha) | 125B | ~6B | No disponible | `.ninfer` v3 | Qwen Community License 1.0 | NInfer-all |
| Qwen3.8-Flash-Next UD-IQ3_XXS (Unsloth GGUF) | 125B | ~6B | No disponible | GGUF | Qwen Community License 1.0 | llama.cpp y derivados |
| Qwen3.8-Flash-Next UD-IQ2_XS (Unsloth GGUF) | 125B | ~6B | No disponible | GGUF | Qwen Community License 1.0 | llama.cpp y derivados |
| Qwen3.8-Flash-Next (checkpoint original) | 125B | ~6B | No disponible | safetensors (presumible) | Qwen Community License 1.0 | Frameworks de entrenamiento |

La diferencia clave frente a los GGUF de Unsloth es el empaquetado: el artefacto NInfer integra vision, MTP, drafter DFlash2 y referencia a la tabla n-gram en un unico fichero, a cambio de atarse a un runtime no oficial.

## Limitaciones y advertencias

- Dependencia de un runtime no oficial: solo funciona con la rama `master` de `iamwavecut/ninfer-all`; las builds estandar de NInfer lo rechazan.
- La tabla n-gram no esta incluida: debe descargarse por separado (`WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3`) y el motor la resuelve por hash.
- Licencia Qwen Community License 1.0: no es una licencia de codigo abierto plena; revisar las restricciones comerciales antes de desplegar en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas en esta ficha que lo cuantifiquen.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera de los idiomas del modelo base.
- Longitud de contexto: no disponible, lo que impide planificar cargas de contexto largo con precision.
- La cuantizacion IQ2_S e IQ3_XXS en la mayoria de expertos introduce perdida de calidad frente al checkpoint original; el artefacto no publica metricas de degradacion.
- El proyecto depende de financiacion personal del autor para el alquiler de GPU, segun la propia model card, lo que supone un riesgo de mantenimiento.
- Requiere offload de expertos a host en GPUs de consumo, con el coste de latencia asociado.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3
- GGUF base de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Motor NInfer original: https://github.com/Neroued/ninfer
- Bifurcacion NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release 2026-11-09.2: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-11-09.2
- Commit del conversor para releases divididos: https://github.com/iamwavecut/ninfer-all/commit/2531b663a
- Commit de soporte de tablas n-gram alternativas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Tabla n-gram NInfer v3: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Tabla n-gram FP8 de Edge0: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Drafter DFlash2 de incoai: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 en GGUF Q4_0: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Contacto del autor: https://selit.ski/#contact
