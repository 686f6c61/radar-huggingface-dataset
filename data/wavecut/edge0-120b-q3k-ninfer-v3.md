# WaveCut/Edge0-120B-q3k-NInfer-v3

## Resumen

Edge0-120B-q3k-NInfer-v3 es un artefacto de inferencia cuantizado del modelo Edge0-120B-q3k, publicado por el usuario WaveCut para su motor NInfer (rama `ninfer-all`). No se trata de un modelo entrenado desde cero, sino de una conversión del release de Edge0 a un formato propietario (`.ninfer`) que empaqueta en un único fichero de 34,60 GiB los pesos cuantizados del texto, la torre de visión y el bloque MTP. El modelo subyacente conserva el esqueleto de Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, embedding n-gram, router, experto compartido y bloque MTP) y sustituye los 512 expertos enrutados de cada capa de texto por expertos latentes agrupados en 8 grupos que computan en una anchura latente de 1280, proyectada desde y hacia las 2560 dimensiones del modelo.

La relevancia de esta ficha es doble: por un lado documenta una arquitectura MoE latente poco habitual y un formato de despliegue alternativo; por otro, advierte de que el artefacto solo funciona con compilaciones de NInfer-all a partir del commit `72d1d8e04`, y de que las compilaciones estándar de NInfer lo rechazan. Es, por tanto, un artefacto de nicho orientado a usuarios del ecosistema NInfer que quieran servir el modelo en una sola GPU de 48 GB o con expertos en memoria de host.

El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de entrada (imagen y vídeo) junto con generación de texto. El repositorio ocupa 73,4 GB e incluye el artefacto principal, el informe de conversión, sumas SHA256 y ficheros de licencia. La tabla n-gram necesaria para el funcionamiento completo se publica por separado en otro repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente sobre esqueleto Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, router, experto compartido, bloque MTP) |
| Parametros totales | 120B (según el nombre del modelo base; no se detalla el desglose en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de servicio con `--max-context 32768`; el máximo real no se especifica) |
| Tipos de cuantizacion | Q3_K (gate y up de expertos), IQ4_NL (down de expertos), Q4_0 (codificadores/decodificadores latentes), Q2_0 (expertos MTP), Q8_0 (matrices MTP), BF16 (torre de visión); tabla n-gram en FP8 o IQ4_NL según variante |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (etiquetada como `other`) |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v3); componentes internos en bloques ggml/GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer híbrido con mezcla de expertos latente. Cada una de las 48 capas de texto contiene 512 expertos enrutados organizados en 8 grupos; cada experto computa en la anchura latente de su grupo (1280) y un codificador y decodificador de grupo proyectan desde y hacia las 2560 dimensiones del modelo. El esqueleto incluye Gated DeltaNet, atención dispersa, hyper-connections, un embedding n-gram, un router, un experto compartido y un bloque MTP (multi-token prediction). La torre de visión procede de Qwen3.8-Flash-Next: 27 bloques de anchura 1152 que fusionan parches 2×2 sobre las 2560 dimensiones del modelo de texto, con preprocesadores de imagen y vídeo de Qwen.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El artefacto es una conversión, no un reentrenamiento: el autor indica que conserva los bloques del release byte a byte y que el motor los multiplica en su sitio. La conversión se realizó con `tools.convert` y la receta `edge0_pack`, tomando como fuentes la revisión `51a60a20` de Edge0-120B-q3k, la revisión `812d96e1` de Qwen3.8-Flash-Next (configuración, tokenizer y preprocesadores) y la revisión `ed59f920` de ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF para la torre de visión en BF16. La tabla n-gram no se incluye en el fichero: el modelo referencia su tabla por el SHA-256 de sus filas (`57496326706760c564e80ed401f6b26a7d6b340cc05966502675c8dc01ef8fd9`), publicada aparte.

## Capacidades

- Generación de texto y razonamiento sobre el esqueleto Qwen3.8-Flash-Next.
- Entrada multimodal imagen-texto y vídeo-texto mediante la torre de visión de 27 bloques en BF16.
- Predicción multi-token (bloque MTP) para decodificación especulativa interna del motor.
- Embedding n-gram externo que el motor carga por separado y usa para mejorar la perplejidad (5,017691 con tabla IQ4_NL frente a 4,964565 con tabla FP8, un +1,07 % en los primeros 40 KB de WikiText con KV INT8).
- Cuantización agresiva por componente que permite servir el modelo en una única GPU de 48 GB o con expertos en memoria de host.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en una sola GPU de 48 GB: el artefacto está diseñado para servirse con `ninfer-serve` y todos los expertos residentes en una GPU de 48 GB, lo que permite ejecutar un modelo de 120B en hardware de una sola tarjeta frente a los múltiples nodos que requeriría el release sin cuantizar.
- Inferencia con expertos en memoria de host: el modo alternativo coloca los 28,6 GB de expertos enrutados en memoria de host fijada (pinned) y cachea en la GPU los más usados, útil para entornos con GPU de menor VRAM y mucha RAM de sistema.
- Procesamiento de documentos con imagen: la torre de visión de Qwen3.8-Flash-Next permite extraer y razonar sobre contenido de capturas, escaneos y vídeo, integrándose en pipelines de digitalización y análisis documental.
- Evaluación de arquitecturas MoE latentes: investigadores que estudien enrutamiento por grupos y anchuras latentes pueden usar este artefacto para medir el impacto de la compresión de expertos en calidad y latencia.
- Generación de texto asistida por n-gram: el embedding n-gram externo mejora la perplejidad en dominios con vocabulario repetitivo, por lo que encaja en tareas de completado y redacción técnica donde la tabla n-gram aporta señal.
- Experimentación con decodificación multi-token: el bloque MTP incluido permite probar estrategias de predicción especulativa dentro del motor NInfer-all sin necesidad de un modelo borrador separado.
- Reproducción de conversiones: el informe de conversión y las sumas SHA256 permiten auditar y replicar el proceso con la misma receta `edge0_pack`, útil para equipos que quieran generar artefactos equivalentes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad (WikiText, primeros 40 KB, KV INT8, tabla n-gram IQ4_NL) | 5,017691 |
| Perplejidad (WikiText, primeros 40 KB, KV INT8, tabla n-gram FP8) | 4,964565 |
| Diferencia relativa (tabla IQ4_NL frente a FP8) | +1,07 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto completo ocupa 34,60 GiB; el modo de una sola GPU requiere una tarjeta de 48 GB con todos los expertos residentes.
- Modo con expertos en host: 28,6 GB de expertos enrutados en memoria de host fijada, con caché en GPU de los más usados; el resto del modelo (esqueleto, codificadores/decodificadores latentes, torre de visión y MTP) permanece en VRAM.
- GPU recomendadas: tarjetas de 48 GB (A6000, L40S, RTX 6000 Ada) para el modo completo; GPUs de menor VRAM combinadas con RAM de sistema abundante para el modo con expertos en host.
- Cabe en GPU de consumo: no disponible; el requisito de 48 GB para el modo completo excluye las GPU de consumo actuales.
- Opciones de despliegue: exclusivamente `ninfer-serve` de la rama `ninfer-all` de NInfer, desde el commit `72d1d8e04`; las compilaciones estándar de NInfer rechazan el fichero. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Edge0-120B-q3k-NInfer-v3 | 120B (activos no disponibles) | 32.768 (ejemplo) | `.ninfer` | edge0-community-model-license-1.0 | Requiere NInfer-all; incluye visión y MTP |
| Edge0-120B-q3k (release original) | 120B | no disponible | no disponible | edge0-community-model-license-1.0 | Modelo base sin cuantizar de Edge0; no incluye torre de visión ni MTP |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Esqueleto del que deriva Edge0; aporta tokenizer, preprocesadores y torre de visión |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero solo lo lee NInfer-all desde el commit `72d1d8e04`; las compilaciones estándar de NInfer lo rechazan por los expertos latentes y los formatos `gguf_*`.
- Dependencia externa: la tabla n-gram no está incluida y debe descargarse por separado desde WaveCut/Edge0-ngram-table-FP8-NInfer-v3; sin ella el modelo no funciona según lo previsto.
- Licencia: edge0-community-model-license-1.0 está etiquetada como `other`; deben revisarse los términos del fichero LICENSE antes de cualquier uso comercial.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Sesgos y alucinación: no se documentan en la información proporcionada; al ser un modelo generativo de gran tamaño, persiste el riesgo habitual de alucinación, especialmente en tareas de visión.
- Contexto: el valor de 32.768 tokens aparece solo como ejemplo de arranque; el máximo real y su comportamiento en contextos largos no están documentados.
- Cuantización agresiva: el uso de Q3_K, IQ4_NL y Q2_0 en distintas partes introduce pérdida de precisión medible (el cambio de tabla n-gram FP8 a IQ4_NL ya supone +1,07 % de perplejidad).
- Madurez del ecosistema: el motor NInfer-all se financia con donaciones y el autor solicita patrocinio; el soporte a largo plazo y la estabilidad de la API no están garantizados.
- Rendimiento: no hay cifras publicadas de latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face del artefacto: https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-q3k
- Tabla n-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Tabla n-gram IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Repositorio del motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit mínimo requerido: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de soporte de tablas n-gram alternativas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Guía de Edge0: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- Modelo Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de visión de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
