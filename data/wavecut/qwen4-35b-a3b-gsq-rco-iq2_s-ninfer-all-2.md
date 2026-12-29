# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all es un artefacto cuantizado de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal desarrollado por Qwen (Alibaba) y cuantizado por ISTA-DASLab mediante su metodo GSQ-RCO. En concreto, esta publicacion de WaveCut convierte el GGUF resultante a formato IQ2_S (2,75 bits por peso) para el motor de inferencia NInfer-all, un fork de NInfer que anade soporte para esta familia de modelos.

El modelo subyacente consta de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token: 40 capas (30 Gated DeltaNet y 10 de atencion dispersa QSA) con 256 expertos enrutados, de los cuales se activan ocho junto a un experto compartido. Incorpora ademas una torre de vision, una tabla de embeddings de n-gramas con hashing, un bloque MTP (multi-token prediction) y el drafter DFlash2 de RadixArk.

Es relevante porque permite ejecutar en tarjetas de consumo —el autor lo valida en una RTX 4090— un modelo MoE multimodal de 35B con decodificacion especulativa (hasta 416,4 tok/s con drafts), algo inviable con pesos en BF16. El repo ocupa 15,0 GB y acumula 15.305 descargas desde el 6 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas de atencion dispersa QSA, con torre de vision, embedding de n-gramas con hashing y bloque MTP |
| Parametros totales | 35B (modelo base) |
| Parametros activos | Aproximadamente 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ2_S global (2,75 bits/peso) con precision mixta por tensor: expertos enroutados en IQ1_S/IQ1_M/IQ2_XXS/IQ2_XS/IQ2_S/IQ3_XXS/IQ3_S; expertos compartidos Q8_0; capas QSA y DeltaNet en IQ4_XS/Q4_K/Q5_K/Q6_K con claves, valores, indexador y proyecciones a/b en BF16; cabeza de salida y tabla de tokens Q5_K y BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (NInfer v3; compatible solo con NInfer-all) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE que combina dos mecanismos de secuencia: las capas Gated DeltaNet, de tipo lineal/recurrente con estado delta, y las capas QSA, de atencion dispersa. Cada capa MoE dispone de 256 expertos enrutados, con ocho activos por token mas un experto compartido, lo que reduce el coste de inferencia a los aproximadamente 3B parametros activos. El bloque MTP (multi-token prediction) junto con el drafter DFlash2 de RadixArk permite decodificacion especulativa sin depender de un modelo borrador externo. Los pesos MTP fueron actualizados el 7 de diciembre de 2026 para reflejar la revision e45bb952 publicada por Qwen, tomandolos del GGUF actualizado de ISTA-DASLab (revision cd2fc3d8).

La cuantizacion GSQ-RCO, desarrollada por ISTA-DASLab, cuantiza cada tensor de forma individual y asignacion RCO reparte un tipo ggml por tensor bajo un presupuesto de tamano. Este artefacto conserva intactos los bloques ggml de cada tensor (salvo las matrices de hiperconexion, requantizadas a Q8_0) y el motor NInfer-all los multiplica en sitio. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto multilingue (idiomas concretos no disponibles).
- Razonamiento y comprension de imagenes: la pipeline declarada es image-text-to-text y el artefacto incluye la torre de vision completa.
- Habla entre modalidades: proceso de entradas de imagen y texto, no se documentan capacidades de audio.
- Decodificacion especulativa integrada mediante el bloque MTP y el drafter DFlash2, con cabeza de propuestas de 131.072 filas.
- Capacidad MoE: seleccion dispersa de 8 de 256 expertos por token, con un experto compartido siempre activo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Comportamiento de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicitamente documentado: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en RTX 4090 / RTX 3090: el artefacto, de 15,0 GB, cabe en GPUs de 24 GB de VRAM y ofrece 283,5 tok/s sin drafts y 416,4 tok/s con drafts por defecto, lo que permite usarlo como asistente de vision en estaciones de trabajo individuales.
- Asistente de codigo con contexto largo en local: la ventana de contexto del modelo base y el bajo coste por token (3B activos) hacen viable completar codigo, explicar repositorios y revisar diffs en entornos sin API externa.
- Analisis de documentos con imagenes (capturas, diagramas, PDFs escaneados): la torre de vision y la pipeline image-text-to-text permiten extraccion de datos, generacion de resumenes y transcripcion estructurada en pipelines locales.
- Despliegue con decodificacion especulativa en produccion: el bloque MTP y el drafter DFlash2 incluidos incrementan ~47 % el throughput respecto a la inferencia sin drafts (416,4 frente a 283,5 tok/s en RTX 4090), util en servidores con SLA de latencia.
- Evaluacion e investigacion en cuantizacion: al conservar los bloques ggml originales del GGUF de ISTA-DASLab (salvo las matrices de hiperconexion), sirve para comparar la fidelidad de GSQ-RCO IQ2_S frente a QUASAR IQ2_S (divergencia KL 11-31 % menor en el segundo segun la model card).
- Bancos de pruebas con el motor NInfer-all: validacion de los formatos ggml propios de NInfer-all y pruebas de la integracion del bloque MTP actualizado (commit e45bb952) frente a versiones anteriores.
- Prototipado de agentes visuales en entornos aislados: al no necesitar API externa ni pesos en BF16, se puede ejecutar un MoE de 35B con vision y tool calling (si el template del modelo base lo soporta) en un portatil con RTX 4090.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo en la informacion disponible. La model card si aporta dos cifras de rendimiento del motor:

| Metrica | Este artefacto (IQ2_S) | QUASAR IQ2_S (13,93 GiB) |
|---|---|---|
| Tokens/s sin drafts (RTX 4090) | 283,5 | 257,5 |
| Tokens/s con drafts por defecto (RTX 4090) | 416,4 | 402,4 |
| Divergencia KL media (8 textos) | Referencia | 11-31 % menor que IQ2_S |

Fecha de las mediciones: diciembre de 2026, misma sesion para ambos ficheros, segun el autor.

## Requisitos de hardware

- VRAM estimada: ~15,0 GB en disco para los pesos; con cache KV y activaciones, encaja en GPUs de 24 GB.
- GPU objetivo segun el autor: RTX 4090; la etiqueta `rtx-3090` sugiere tambien compatibilidad con tarjetas de 24 GB de generacion Ampere.
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta).
- Motor obligatorio: NInfer-all (rama `master` de iamwavecut/ninfer-all), commit `bd95713857` o superior; las builds oficiales de NInfer rechazan este archivo.
- Throughput medido en RTX 4090: 283,5 tok/s sin drafts, 416,4 tok/s con drafts.
- Latencia: no disponible.
- Opciones de despliegue: solo NInfer-all; no compatible con vLLM, llama.cpp, Ollama ni TGI segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento/fidelidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, BF16) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) | Referencia; inviable en 24 GB |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (IQ2_S) | 35B / ~3B | No disponible | Apache 2.0 | GGUF estandar en Hugging Face | Misma cuantizacion, formato generico; no soportado por NInfer-all |
| WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all | 35B / ~3B | No disponible | Apache 2.0 | 13,93 GiB, NInfer-all | KL 11-31 % menor; 257,5 / 402,4 tok/s (sin/con drafts) |
| Este artefacto (GSQ-RCO IQ2_S) | 35B / ~3B | No disponible | Apache 2.0 | 15,0 GB, NInfer-all | 283,5 / 416,4 tok/s; referencia KL |

No se dispone de modelos comparables de otras familias dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Motor exclusivo: el archivo solo funciona con NInfer-all (rama `master`); las builds oficiales de NInfer lo rechazan y tampoco es compatible con llama.cpp, Ollama, vLLM o TGI.
- Cuantizacion agresiva: 2,75 bits por peso con expertos enrutados tan bajos como IQ1_S en 3 capas y IQ1_M en otras 3; es previsible una perdida de calidad apreciable en razonamiento y codigo, que el autor cuantifica como divergencia KL 11-31 % peor que QUASAR IQ2_S en ocho textos.
- Actualizacion del bloque MTP: los ficheros descargados antes del 7 de diciembre de 2026 contienen pesos MTP obsoletos y deben redescargarse; el cambio invalida caches de contexto en disco y perfiles de expertos previos.
- Licencia Apache 2.0 sin restriccion de uso comercial declarada, pero las licencias de modelos base y de pesos derivados pueden requerir verificacion adicional (no disponible en la informacion proporcionada).
- Idiomas soportados no documentados; no se debe asumir cobertura multilingue completa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o veracidad del modelo base ni de esta cuantizacion.
- Autor dependiente de financiacion: la model card indica que NInfer-all se mantiene con fondos propios y busca patrocinadores; el compromiso de mantenimiento a largo plazo no esta garantizado.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa QUASAR IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all
- Motor NInfer (upstream): https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit bd95713857: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/tree/2026-12-06.2
- Validacion Qwen4 (comparativa QUASAR): https://iamwavecut.github.io/ninfer-all/docs/qwen4-validation.html#quasar-iq2_s
- Commit de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor: https://selit.ski/#contact
