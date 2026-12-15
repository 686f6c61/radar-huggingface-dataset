# WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3 es un artefacto cuantizado en formato GGUF publicado por el usuario WaveCut, derivado del modelo DeepSeek-V4.1-Flash-1017 GSQ-RCO Coder de ISTA-DASLab, que a su vez es una version con poda de expertos (expert pruning) del DeepSeek-V4.1-Flash-1017 de DeepSeek. La variante Coder elimina 192 de los 384 expertos enrutados de cada uno de los 40 bloques del modelo MoE original, seleccionados mediante RCO para preservar capacidades de codigo, uso de herramientas agentico, contexto largo y vision, manteniendo 6 expertos activos por token.

El artefacto esta disenado exclusivamente para NInfer-all, un fork de NInfer mantenido por el propio autor (iamwavecut), y no es compatible con las builds estandar de NInfer. Emplea cuantizacion mixta por tensor (IQ1_M, IQ2_XXS, IQ2_XS, Q5_K, Q8_0, FP32) y esta orientado a ejecutarse en una unica GPU de 24 GB (como una RTX 4090) con los expertos enrutados en memoria de host fijada (61,5 GiB) o en streaming desde el fichero. Incluye soporte para vision, decodificacion especulativa con drafts DSpark y una tabla Engram descargable por separado.

Su relevancia radica en demostrar tecnicas de compresion agresiva (poda de expertos + cuantizacion mixta IQ2/IQ1) que permiten ejecutar un modelo MoE de gran tamano en hardware de consumo, a costa de sacrificar capacidades fuera de los dominios calibrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion latente, expertos compartidos, Engram, DSpark drafter |
| Parametros totales | no disponible |
| Parametros activos | 6 expertos enrutados por token (de 192 por bloque tras poda, 40 bloques) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q5_K, Q8_0, FP32 (mixta por tensor) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (artefacto NInfer v3) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek (familia DeepSeek-V4.1-Flash-1017) con atencion latente, expertos compartidos, matrices de hyper-connection, indexers/compresores y una tabla Engram. ISTA-DASLab aplico poda de expertos eliminando 192 de los 384 expertos enrutados por bloque (40 bloques) mediante un criterio RCO calibrado para mantener rendimiento en codigo, uso agentico de herramientas, contexto largo y vision. Se conservan 6 expertos activos por token, igual que en la release original.

La cuantizacion es mixta y por tensor: los expertos enrutados usan IQ1_M (44 de 80 bancos), IQ2_XXS (25) e IQ2_XS (11); los expertos compartidos, proyecciones Engram, tabla de tokens y cabeza de salida usan Q5_K; las proyecciones de atencion latente usan Q8_0 y Q5_K; router, compresores, indexers, matrices hyper-connection, normas y attention sinks se mantienen en FP32. El artefacto conserva los bloques ggml byte a byte y el motor los multiplica in-place. Incluye un drafter DSpark de tres bloques (mtp.0..2) para decodificacion especulativa. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento (modo reasoning soportado en el motor).
- Generacion y asistencia de codigo (variante Coder calibrada para este dominio).
- Vision: pipeline image-text-to-text, soporte de imagenes con `--vision`.
- Tool calling: llamadas DSML devueltas como OpenAI tool calls.
- Uso agentico y razonamiento multi-paso (calibrado para tool use agentico).
- Contexto largo (preservado por la seleccion RCO de expertos).
- Salida estructurada (structured output).
- Decodificacion especulativa con drafts DSpark (`--spec dspark`) y context-lookup drafting.
- Hasta ocho peticiones concurrentes y reutilizacion de prefijos de prompt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y revisar codigo en una unica RTX 4090 de 24 GB con expertos en memoria de host, adecuado para desarrolladores que no pueden usar APIs en la nube por requisitos de privacidad.
- Agente de herramientas (tool calling): las llamadas DSML se exponen como OpenAI tool calls, lo que facilita integrarlo en frameworks agenticos existentes que esperan el esquema OpenAI.
- Analisis de imagenes y capturas: el soporte de vision (`--vision`) permite tareas de image-text-to-text como descripcion de capturas o extraccion de informacion de imagenes tecnicas en local.
- Procesamiento de contexto largo: la preservacion de capacidades de contexto largo tras la poda RCO lo hace apto para resumir o consultar documentos extensos con reutilizacion de prefijos de prompt.
- Despliegue en un solo nodo de consumo con concurrencia moderada: los ocho requests concurrentes y el prefix caching son utiles para prototipos de servidor local con varios usuarios.
- Generacion estructurada de datos: la salida estructurada permite generar JSON/tablas conformes a esquema para pipelines de datos o tests automatizados.
- Experimentacion en investigacion sobre cuantizacion extrema: util para estudiar el impacto de poda de expertos + IQ1/IQ2 en calidad, comparando con las releases sin poda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: cabe en una GPU de 24 GB (RTX 4090) segun el autor, con expertos enrutados en memoria de host fijada (61,5 GiB) o en streaming desde el fichero GGUF.
- GPU recomendadas: RTX 4090 (24 GB) es el objetivo declarado; no se especifican otras.
- Cabe en consumer GPU: si, en RTX 4090 segun la model card.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut), via releases de GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan el fichero.
- Con expertos en host, hilos de CPU calculan parte de los expertos faltantes en cada decode mientras la GPU copia el resto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3 | no disponible (MoE podado, 6 activos) | no disponible | no disponible | MIT | Hugging Face, solo NInfer-all |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all | no disponible | no disponible | no disponible | MIT | Hugging Face, solo NInfer-all (conversion del modelo sin poda) |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (release sin poda, recomendada para uso general) |

## Limitaciones y advertencias

- La poda de la mitad de los expertos reduce capacidades fuera de los dominios calibrados (codigo, tool use, contexto largo, vision); ISTA-DASLab recomienda las releases sin poda para uso general.
- Compatibilidad restringida: solo funciona con NInfer-all; las builds estandar de NInfer rechazan el fichero.
- La tabla Engram es una descarga separada (WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all) y ocupa espacio en disco, no en GPU.
- La cuantizacion IQ1_M/IQ2_XXS es agresiva y puede degradar calidad frente a cuantizaciones mayores.
- No hay datos publicados de benchmarks, idiomas ni contexto en la informacion disponible, lo que dificulta evaluar su idoneidad en produccion.
- Licencia MIT declarada, pero conviene verificar las condiciones de las releases base de DeepSeek e ISTA-DASLab antes de uso comercial.
- El autor solicita patrocinio para costear alquileres de GPU, lo que puede afectar la sostenibilidad del mantenimiento del fork.

## Enlaces

- Hugging Face (artefacto): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3
- Modelo base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Release sin poda (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Conversion IQ1_M (WaveCut): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram (WaveCut): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- NInfer-all releases: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto/patrocinio del autor: https://selit.ski/#contact
- Paper referenciado (tag): https://arxiv.org/abs/2604.18556
- Paper referenciado (tag): https://arxiv.org/abs/2605.00649
