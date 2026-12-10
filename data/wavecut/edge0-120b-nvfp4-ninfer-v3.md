# WaveCut/Edge0-120B-NVFP4-NInfer-v3

## Resumen

Edge0-120B-NVFP4-NInfer-v3 es un artefacto de inferencia del modelo Edge0-120B-NVFP4, publicado por el usuario WaveCut y empaquetado para el motor NInfer (rama `ninfer-all`). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del release de Edge0 a un único fichero `.ninfer` de 39,58 GiB que el motor NInfer-all multiplica en sitio. El modelo base conserva el esqueleto de Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hiper-conexiones, embedding de n-gramas, router, experto compartido y bloque MTP) y sustituye los 512 expertos enrutados de cada capa de texto por expertos latentes agrupados en 8 grupos.

La innovación principal es la representación de los expertos en formato NVFP4 (bloques ggml de 64 valores en 36 bytes con cuatro escalas UE4M3), lo que permite comprimir los 34,0 GB de expertos enrutados de 48 capas. El artefacto incluye además la torre de visión de Qwen3.8-Flash-Next en BF16 (0,9 GB) y el bloque MTP en Q2_0/Q8_0, lo que habilita entrada imagen-texto. Es relevante porque demuestra un pipeline de cuantización NVFP4 sobre una arquitectura MoE latente híbrida, aunque su uso queda restringido al motor NInfer-all desde un commit concreto.

La licencia es `edge0-community-model-license-1.0`, una licencia comunitaria propia que conviene revisar antes de cualquier uso comercial. El modelo tiene 1372 descargas y 1 like en el momento de la consulta, lo que sugiere una adopción todavía muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet, atención dispersa, hiper-conexiones y MoE de expertos latentes (base Qwen3.8-Flash-Next) |
| Parametros totales | 120B (según denominación del modelo base) |
| Parametros activos | no disponible (MoE con 512 expertos enrutados por capa en 8 grupos; no se detalla el número activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q4_0 (codificadores/decodificadores de grupo), Q2_0 y Q8_0 (bloque MTP), BF16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 |
| Formato de pesos | `.ninfer` (formato propietario del motor NInfer); bloques ggml NVFP4, Q4_0, Q2_0, Q8_0 y BF16 internamente |

## Arquitectura y entrenamiento

El modelo base Edge0-120B-NVFP4 hereda el esqueleto de Qwen3.8-Flash-Next: Gated DeltaNet, atención dispersa, hiper-conexiones, tabla de embeddings de n-gramas, router, experto compartido y bloque MTP (multi-token prediction). La modificación clave de Edge0 es que cada capa de texto sustituye sus 512 expertos enrutados por expertos latentes: cada experto pertenece a uno de 8 grupos y computa en el ancho latente de su grupo (1280), que un codificador y decodificador de grupo proyectan desde y hacia las 2560 dimensiones del modelo.

El artefacto NInfer-v3 no reentrena nada: conserva los bloques del release byte a byte y el motor los multiplica en sitio. Los expertos enrutados se representan como bloques ggml NVFP4 (64 valores en 36 bytes, cuatro escalas UE4M3) para gate, up y down, con los multiplicadores FP32 de cada experto tomados de las colas de registro del release. Los codificadores y decodificadores de grupo usan el `latent_dense_q4.bin` del release en filas Q4_0. La torre de visión procede de `mmproj-Qwen3.8-Flash-Next-BF16.gguf` de ISTA-DASLab, con 27 bloques de ancho 1152 que fusionan parches 2×2 sobre las 2560 dimensiones del modelo de texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento sobre una arquitectura MoE de 120B parámetros con expertos latentes.
- Procesamiento de imagen y texto (`image-text-to-text`), gracias a la torre de visión de Qwen3.8-Flash-Next incluida en el artefacto.
- Predicción multi-token mediante el bloque MTP incluido, orientada a decodificación especulativa.
- Uso de tabla de n-gramas externa para mejorar la perplejidad (4,795757 con tabla FP8 frente a 4,850954 con tabla IQ4_NL).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el tokenizador y la plantilla de chat son los de Qwen3.8-Flash-Next.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre cuantización NVFP4 en arquitecturas MoE: el artefacto sirve para estudiar cómo se comporta un MoE latente de 120B con expertos comprimidos a NVFP4, comparando perplejidad frente a otras representaciones (por ejemplo, la tabla IQ4_NL con +1,15% de perplejidad).
- Evaluación de motores de inferencia alternativos: permite probar NInfer-all frente a otras runtimes en un modelo grande con visión y MTP, midiendo latencia y consumo de VRAM.
- Prototipado de asistentes multimodal en local: la inclusión de la torre de visión en BF16 permite experimentar con entrada imagen-texto sin depender de APIs externas, siempre que se disponga de hardware suficiente.
- Reproducción de conversiones: el comando de conversión documentado (`tools.convert` con receta `edge0_pack`) permite reproducir el artefacto y validar la integridad con `SHA256SUMS`.
- Benchmarking de decodificación especulativa: el bloque MTP incluido facilita experimentos con predicción multi-token y su impacto en throughput.
- Estudio de tablas de n-gramas: el artefacto referencia la tabla por el SHA-256 de sus filas, lo que permite probar tablas alternativas con la misma geometría y medir el efecto en perplejidad sobre WikiText.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es de perplejidad: 4,795757 con la tabla de n-gramas FP8 y 4,850954 con la tabla IQ4_NL (+1,15%), medido sobre los primeros 40 KB de WikiText con KV en INT8.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El fichero `.ninfer` ocupa 39,58 GiB, pero los expertos se multiplican en sitio; la VRAM necesaria depende del motor y del offloading.
- La tabla de n-gramas FP8 ocupa 48,38 GiB en disco, pero el motor lee 16 filas por token, por lo que consume espacio de disco, no de GPU.
- GPU recomendadas: no disponible. Por el tamaño del artefacto (39,58 GiB) y la arquitectura de 120B, se requiere hardware de clase数据中心; no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible; el tamaño del artefacto y la naturaleza MoE de 120B hacen improbable su ajuste completo en GPU de consumo sin offloading.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), desde el commit `72d1d8e04`. Las builds estándar de NInfer rechazan este fichero.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Edge0-120B-NVFP4-NInfer-v3 | 120B (MoE latente) | no disponible | edge0-community-model-license-1.0 | NInfer-all únicamente |
| Edge0-120B-NVFP4 (base) | 120B (MoE latente) | no disponible | edge0-community-model-license-1.0 | Release original de Edge0 |
| Qwen3.8-Flash-Next | no disponible | no disponible | Qwen (ver third-party/Qwen-LICENSE.txt) | GGUF y otros formatos |

La comparación con alternativas de la misma categoría (MoE de ~120B con visión) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El artefacto solo funciona con NInfer-all desde el commit `72d1d8e04`; las builds estándar de NInfer lo rechazan.
- Requiere descargar por separado la tabla de n-gramas (FP8 de 48,38 GiB o IQ4_NL de 26,92 GiB); sin ella el modelo no funciona correctamente.
- La tabla IQ4_NL degrada la perplejidad un 1,15% frente a la FP8; solo se recomienda si falta espacio en disco.
- La licencia `edge0-community-model-license-1.0` es una licencia comunitaria propia; es imprescindible revisar `LICENSE` y `NOTICE` antes de uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas.
- El modelo base es una conversión de Qwen3.8-Flash-Next; el tokenizador y la plantilla de chat son los de Qwen, y el conversor rechaza releases con vocabulario o merges distintos.
- El proyecto depende de financiación personal del autor para las GPU; la continuidad del mantenimiento de NInfer-all no está garantizada.
- Advertencia de producción: la adopción es muy baja (1372 descargas, 1 like) y no hay benchmarks publicados, por lo que no se recomienda para despliegues en producción sin una evaluación propia exhaustiva.

## Enlaces

- [WaveCut/Edge0-120B-NVFP4-NInfer-v3 en Hugging Face](https://huggingface.co/WaveCut/Edge0-120B-NVFP4-NInfer-v3)
- [Edge0/Edge0-120B-NVFP4 (modelo base)](https://huggingface.co/Edge0/Edge0-120B-NVFP4)
- [Repositorio NInfer](https://github.com/Neroued/ninfer)
- [Repositorio iamwavecut/ninfer-all](https://github.com/iamwavecut/ninfer-all)
- [Commit 72d1d8e04 de ninfer-all](https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155)
- [Commit 57395b20b de ninfer-all](https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b)
- [Guía de Edge0 en ninfer-all](https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md)
- [WaveCut/Edge0-ngram-table-FP8-NInfer-v3](https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3)
- [WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3)
- [ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- [Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
