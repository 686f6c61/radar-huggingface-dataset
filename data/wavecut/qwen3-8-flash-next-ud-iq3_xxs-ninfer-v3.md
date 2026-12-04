# WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3

## Resumen

Qwen3.8-Flash-Next es un modelo de mezcla de expertos (MoE) de 125 000 millones de parametros con unos 6000 millones de parametros activos por token, desarrollado por el equipo Qwen (Alibaba). Este repositorio concreto, publicado por WaveCut, no es el modelo original en pesos completos, sino un artefacto empaquetado para el motor de inferencia NInfer v3, derivado de la cuantizacion dinamica UD-IQ3_XXS de Unsloth sobre el GGUF base. Resuelve el problema de ejecutar un MoE de gran tamano en hardware de consumo mediante una cuantizacion mixta agresiva y un motor que mantiene los expertos fuera de la VRAM.

El artefacto integra en un unico fichero de 54,66 GiB el modelo de texto cuantizado, la torre de vision en BF16, el bloque MTP (multi-token prediction) y el drafter DFlash2 de decodificacion especulativa. La tabla n-gram que usa el modelo se distribuye aparte, en un repositorio independiente. Es relevante porque demuestra una via practica para servir un MoE de 125B con contexto de 32 768 tokens en una sola GPU de consumo, en este caso orientada explicitamente a RTX 5090.

La licencia es la Qwen Community License 1.0, con las restricciones habituales de la familia Qwen para uso comercial a gran escala. El pipeline declarado es image-text-to-text, por lo que el modelo acepta imagenes y video ademas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida: 12 capas de sparse attention (QSA) y 36 capas Gated DeltaNet; 48 capas en total |
| Parametros totales | 125 000 millones (125B) |
| Parametros activos | aproximadamente 6000 millones (6B); 10 de 512 expertos enrutados por token |
| Longitud de contexto | 32 768 tokens en la configuracion de servicio documentada (`--max-context 32768`) |
| Tipos de cuantizacion | Mixta por tensor: IQ2_S, IQ3_XXS, IQ4_XS, IQ4_NL, Q2_0, Q6_K, Q8_0, BF16 y FP32 segun componente |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (declarada como `other` en los metadatos) |
| Formato de pesos | `.ninfer` (artefacto propietario del motor NInfer v3), derivado de GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas con 512 expertos enrutados por capa, de los que se activan 10 por token, mas expertos compartidos. La innovacion estructural principal es la atencion hibrida: 12 capas usan sparse attention (QSA) con indexador en BF16, mientras que las otras 36 son capas Gated DeltaNet, un mecanismo de estado lineal recurrente. Esta mezcla reduce el coste de atencion en contexto largo frente a un transformer denso equivalente. El modelo incorpora ademas un bloque MTP (multi-token prediction) para decodificacion especulativa nativa y una torre de vision para entrada multimodal.

Sobre el entrenamiento del modelo original no hay datos en la informacion disponible: no se especifican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si documenta esta ficha es el proceso de cuantizacion. El artefacto parte de la revision `084c631a` de `unsloth/Qwen3.8-Flash-Next-GGUF` y conserva los bloques ggml de cada tensor byte a byte, salvo las matrices de inyeccion de hyper-connection, requantizadas de F32 a Q8_0. Los expertos enrutados se almacenan en orden expert-major, de modo que cada experto ocupa un rango contiguo de bytes, lo que habilita la paginacion y el streaming por experto. Las capas QSA usan proyecciones Q6_K, las Gated DeltaNet Q6_K (una capa con Q8_0), la cabeza de salida y la tabla de tokens Q6_K, y el router se mantiene en BF16.

El artefacto incluye el drafter DFlash2 de incoai en cuantizacion Q4_0 (339 MB) y el bloque MTP en Q8_0 (2,8 GB). La tabla n-gram no va incluida: el fichero solo registra sus constantes hash y el SHA-256 de las filas (`dd55c289…6cc3`), y la tabla se publica por separado.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 32 768 tokens.
- Entrada multimodal image-text-to-text: procesa imagenes y video mediante la torre de vision en BF16 (0,9 GB).
- Decodificacion especulativa con DFlash2 y bloque MTP, que acelera la generacion en modo host o disco.
- Salida estructurada (structured output) soportada por el motor NInfer-all.
- Reutilizacion de prefijo de prompt (prompt-prefix reuse), util para agentes y conversaciones con system prompt largo.
- Hasta ocho peticiones concurrentes por instancia segun la documentacion del release del motor.
- Capacidades de codigo y matematicas: no verificadas en la informacion disponible para este artefacto concreto.
- Soporte de tool calling: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local de un MoE de 125B en una RTX 5090: el modo `--expert-residency host` mantiene los expertos en memoria de host page-locked y cachea en GPU los mas usados, lo que permite servir el modelo con 32 768 tokens de contexto en una unica GPU de consumo.
- Despliegue con RAM limitada: el modo `--expert-residency disk` deja los expertos en el fichero y los transmite a una cache de GPU, adecuado para equipos con poca memoria de sistema a costa de mayor latencia.
- Procesamiento de documentos con imagenes: la torre de vision en BF16 permite pasar capturas, escaneos o fotogramas de video junto al prompt de texto para tareas de extraccion y descripcion.
- Asistentes con contexto largo: la reutilizacion de prefijo de prompt y los 32 768 tokens permiten mantener conversaciones o sesiones de agente con historial extenso sin recalcular el prefijo en cada turno.
- Servicio concurrente de baja escala: hasta ocho peticiones simultaneas por instancia encajan en entornos de desarrollo, prototipado o equipos pequenos que no justifican un clúster de GPU de datacenter.
- Evaluacion e investigacion de tecnicas de decodificacion especulativa: el artefacto incluye DFlash2 y MTP, lo que permite medir el impacto de la decodificacion especulativa sobre un MoE cuantizado sin montar la infraestructura desde cero.
- Generacion acelerada con salida estructurada: integrable en pipelines que necesitan JSON validado, gracias al soporte de structured output del motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El fichero completo ocupa 54,66 GiB, pero el diseno del motor separa expertos de la GPU; con `--expert-residency host` solo se cachea en VRAM una parte de los expertos, por lo que el requisito real depende de la cache configurada.
- GPU objetivo declarada: RTX 5090 (etiqueta `rtx-5090` en el repositorio).
- Cabe en GPU de consumo: si, segun el autor, mediante residencia de expertos en host o en disco; no cabe entero en VRAM de una GPU de consumo.
- Opciones de despliegue: exclusivamente el motor NInfer-all (rama `master` de `iamwavecut/ninfer-all`), release 2026-11-09.2 o posterior. Las builds estandar de NInfer rechazan este fichero. No es compatible con llama.cpp, vLLM, TGI, Ollama ni otros motores.
- Requiere descargar aparte la tabla n-gram (`WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3`) y pasarla con `--ngram-table`.
- Latencia y throughput: no disponibles. Dependen fuertemente del modo de residencia de expertos y del ancho de banda entre host y GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3 | 125B | ~6B | 32 768 | `.ninfer` | Qwen Community 1.0 | NInfer-all |
| unsloth/Qwen3.8-Flash-Next-GGUF (UD-IQ3_XXS) | 125B | ~6B | no disponible | GGUF | Qwen Community 1.0 | llama.cpp y derivados |
| incoai/Qwen3.8-Flash-Next-DFlash2 | drafter | no aplica | no disponible | no disponible | no disponible | NInfer |
| Qwen/Qwen3.8-Flash-Next (original) | 125B | ~6B | no disponible | safetensors | Qwen Community 1.0 | transformers, vLLM y otros |

La comparativa relevante es contra el GGUF de Unsloth del que deriva: misma cuantizacion de base, pero este artefacto anade vision, MTP, DFlash2 y un formato optimizado para paginacion por experto, a cambio de quedar atado a un unico motor. El modelo original en pesos completos ofrece mayor fidelidad numerica pero requiere hardware de datacenter.

## Limitaciones y advertencias

- Dependencia total de un motor no estandar: solo funciona con NInfer-all, rama `master`, release 2026-11-09.2 o superior. Las builds estandar de NInfer lo rechazan.
- La tabla n-gram no esta incluida en el repositorio; sin descargarla y pasarla con `--ngram-table`, el modelo no funciona segun lo documentado.
- La cuantizacion IQ2_S e IQ3_XXS en la mayoria de los expertos degrada la calidad respecto al modelo en BF16; no se han publicado mediciones de esa perdida.
- La licencia Qwen Community License 1.0 impone condiciones adicionales para uso comercial a gran escala; hay que revisar el fichero LICENSE incluido antes de un despliegue en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable en un MoE cuantizado a 2-3 bits por peso en los expertos.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue para este artefacto.
- El rendimiento depende criticamente del ancho de banda PCIe y de la RAM del sistema en los modos `host` y `disk`; no hay cifras de latencia publicadas.
- El proceso de conversion leyo la tabla n-gram del shard del release UD-IQ2_XS, no del propio UD-IQ3_XXS; el autor verifica que el digest coincide con la tabla publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Tabla n-gram alternativa (Edge0, FP8): https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 en GGUF Q4_0: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Motor NInfer: https://github.com/Neroued/ninfer
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release del motor 2026-11-09.2: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-11-09.2
- Commit del conversor para releases divididos: https://github.com/iamwavecut/ninfer-all/commit/2531b663a
- Commit de lectura de tablas n-gram alternativas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
