# WaveCut/Edge0-120B-NVFP4-NInfer-v3

## Resumen

Edge0-120B-NVFP4-NInfer-v3 es un artefacto de inferencia empaquetado por WaveCut a partir del modelo base Edge0/Edge0-120B-NVFP4, un modelo multimodal de tipo image-text-to-text con arquitectura MoE latente. El artefacto no es un modelo nuevo: conserva los bloques del release original byte a byte y los empaqueta en un único fichero `.ninfer` de 42 499 525 888 bytes (39,58 GiB) para el motor NInfer-all, el fork de NInfer mantenido por iamwavecut.

El modelo hereda el esqueleto de Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, tabla de n-gramas, router, experto compartido y bloque MTP) y sustituye los 512 expertos enrutados de cada capa de texto por expertos latentes: cada experto pertenece a uno de 8 grupos y computa en la anchura latente de su grupo (1280), que un codificador y un decodificador de grupo proyectan desde y hacia los 2560 del modelo.

Su relevancia es de nicho pero concreta: permite ejecutar un modelo de 120B en formato NVFP4 con torre de visión incluida sobre NInfer-all, algo que las builds estándar de NInfer rechazan porque los expertos latentes y los formatos `gguf_*` solo existen en ese fork desde el commit `72d1d8e04`. El artefacto tiene 185 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente sobre esqueleto Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, bloque MTP) |
| Parametros totales | 120B (según denominación del modelo base; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (bloques `gguf_nvfp4`: 64 valores en 36 bytes con cuatro escalas UE4M3) en expertos enrutados; Q4_0 en codificadores/decodificadores de grupo; Q2_0 en expertos del bloque MTP; Q8_0 en matrices MTP; BF16 en torre de visión |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (etiquetada como `other`) |
| Formato de pesos | `.ninfer` (formato propio de NInfer v3), 39,58 GiB en un único fichero |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con componentes de estado recurrente: Gated DeltaNet, atención dispersa y hyper-connections, más un router y un experto compartido al estilo MoE. La innovación principal del modelo base es la sustitución de los 512 expertos enrutados por capa por expertos latentes agrupados en 8 grupos, cada uno con anchura latente de 1280 y proyecciones de entrada y salida hacia los 2560 del modelo. El artefacto incluye además el bloque MTP (multi-token prediction) del release y la torre de visión de Qwen3.8-Flash-Next en BF16 (27 bloques de anchura 1152, con fusión 2×2 de parches hacia los 2560 del modelo de texto).

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Tampoco se documenta el proceso de cuantización a NVFP4 más allá de la representación de bloques descrita. Un detalle técnico relevante: la tabla de n-gramas no está incluida en el fichero; el modelo la referencia por el SHA-256 de sus filas (`57496326706760c564e80ed401f6b26a7d6b340cc05966502675c8dc01ef8fd9`) y NInfer-all, desde el commit `57395b20b`, acepta cualquier tabla con las mismas constantes de hash y geometría. Con la tabla IQ4_NL de Flash-Next (26,92 GiB) la perplejidad medida es 4,850954 frente a 4,795757 con la tabla FP8 (+1,15 %, primeros 40 KB de WikiText, KV en INT8).

## Capacidades

- Generación de texto y razonamiento sobre el esqueleto Qwen3.8-Flash-Next.
- Procesamiento de imagen y vídeo: pipeline `image-text-to-text`, torre de visión de 27 bloques con preprocesadores de imagen y vídeo de Qwen3.8-Flash-Next.
- Predicción multi-token (bloque MTP incluido en el artefacto).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados en la model card).
- Modo de razonamiento tipo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal de gran escala en local: el artefacto empaqueta el modelo de 120B en NVFP4 junto con la torre de visión en un único fichero de 39,58 GiB, lo que permite servir cargas image-text-to-text desde una sola ruta de disco con NInfer-all.
- Evaluación de arquitecturas MoE latentes: investigadores que quieran medir el comportamiento de los expertos latentes agrupados (8 grupos, anchura 1280) frente a MoE clásico pueden ejecutar este artefacto sin reconvertir el release original.
- Experimentación con tablas de n-gramas: al aceptar NInfer-all cualquier tabla del mismo hash y geometría, se puede comparar el impacto en perplejidad de tablas FP8 frente a IQ4_NL (diferencia medida de +1,15 % en WikiText) en un pipeline reproducible.
- Despliegue con decodificación multi-token: el bloque MTP incluido permite probar esquemas de predicción especulativa integrados en el motor, útiles para reducir latencia por token en generación larga.
- Prototipado de asistentes sobre imagen y vídeo: la torre de visión con preprocesadores de imagen y vídeo de Qwen3.8-Flash-Next habilita tareas de descripción, extracción de información y pregunta-respuesta visual sobre clips.
- Reproducción de mediciones del autor: el artefacto conserva los bloques del release byte a byte y el motor multiplica in situ, lo que permite replicar las mediciones documentadas en la guía Edge0 del repositorio.
- Base para cuantizaciones posteriores: al estar en formato `.ninfer` con bloques `gguf_nvfp4`, `gguf_q2_0` y Q4_0, sirve como punto de partida para conversiones a otros formatos dentro del ecosistema NInfer-all.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es de perplejidad sobre los primeros 40 KB de WikiText con KV en INT8:

| Configuración | Perplejidad |
|---|---|
| Tabla de n-gramas FP8 | 4,795757 |
| Tabla de n-gramas IQ4_NL de Flash-Next (26,92 GiB) | 4,850954 (+1,15 %) |

## Requisitos de hardware

- El fichero de pesos ocupa 39,58 GiB (42 499 525 888 bytes); la VRAM necesaria para inferencia no está documentada y depende de la caché KV y del contexto.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el formato NVFP4 requiere soporte de ese tipo de bloque en el motor, no se documenta qué GPUs lo ejecutan.
- Despliegue: exclusivamente NInfer-all (fork de iamwavecut), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el fichero.
- Requisito adicional: tabla de n-gramas externa (por ejemplo WaveCut/Edge0-ngram-table-FP8-NInfer-all o la tabla IQ4_NL de Flash-Next), no incluida en el artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Edge0-120B-NVFP4-NInfer-v3 (este) | 120B | no disponible | `.ninfer` (NVFP4 + Q4_0 + Q2_0) | edge0-community-model-license-1.0 | NInfer-all |
| Edge0/Edge0-120B-NVFP4 (base) | 120B | no disponible | release original | edge0-community-model-license-1.0 | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | GGUF (BF16 mmproj, tablas n-gram) | no disponible | NInfer / NInfer-all |
| Qwen3.8-Flash-Next-ngram-table-NInfer-all | tabla de n-gramas (26,92 GiB, IQ4_NL) | no aplica | tabla auxiliar | no disponible | NInfer-all |

## Limitaciones y advertencias

- Solo funciona en NInfer-all: las builds estándar de NInfer rechazan el fichero porque los expertos latentes y los formatos `gguf_*` no existen en upstream. Requiere el commit `72d1d8e04` o posterior.
- Dependencia de una tabla de n-gramas externa que no se distribuye con el artefacto; sin ella el modelo no puede resolver su tabla por hash.
- Licencia `edge0-community-model-license-1.0`: las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el fichero LICENSE del repositorio.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe sin verificación.
- Longitud de contexto no documentada: planificar despliegues con ventanas largas requiere medir empíricamente.
- Riesgo de alucinación y sesgos: no hay documentación específica en la model card; al ser un artefacto de cuantización NVFP4 sobre un modelo base, la cuantización puede introducir degradación adicional no medida más allá de la perplejidad reportada.
- El autor solicita patrocinio para costear las GPU de NInfer-all; el mantenimiento del fork depende de financiación externa, lo que supone un riesgo de continuidad para producción.
- El artefacto tiene un uso muy bajo (185 descargas, 1 like) y fue creado en noviembre de 2026, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Edge0-120B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-NVFP4
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de soporte de expertos latentes: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de soporte de tablas de n-gramas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Guía Edge0: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- NInfer upstream: https://github.com/Neroued/ninfer
- Tabla de n-gramas FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla de n-gramas IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Contacto del autor: https://selit.ski/#contact
