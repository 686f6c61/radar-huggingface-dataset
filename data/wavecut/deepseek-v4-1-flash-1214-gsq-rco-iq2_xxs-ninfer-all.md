# WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer.all

## Resumen

DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer.all es un artefacto de cuantizacion en formato GGUF y mixed-precision del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario WaveCut. Se trata de una adaptacion de la cuantizacion GSQ-RCO IQ2_XXS de Atomic Chat, empaquetada especificamente para NInfer-all, un fork de NInfer mantenido por iamwavecut que anade soporte para la familia de modelos DeepSeek-V4.1 y los formatos `gguf_*` propios de esa linea.

El modelo base, DeepSeek-V4.1-Flash-1214, es la actualizacion del 14 de diciembre de 2026 de DeepSeek-V4.1-Flash, un modelo de arquitectura Mixture of Experts (MoE) con capacidades de vision (pipeline image-text-to-text) y decodificacion especulativa mediante un drafter DSpark. El artefacto redistribuye los pesos en cuantizacion mixta: expertos enrutados en IQ1_M, IQ2_XXS e IQ2_XS, expertos compartidos en Q5_K y atencion latente en Q8_0, con una tabla Engram propia de la release 1214.

Su relevancia es limitada y muy especifica: no es un modelo nuevo ni un checkpoint oficial, sino un empaquetado de terceros para un runtime concreto (NInfer-all). Resulta de interes para usuarios de ese fork que necesiten ejecutar DeepSeek-V4.1-Flash-1214 en GPUs de consumo o workstation (RTX 3090, RTX 4090, RTX 5090, RTX Pro 6000) con un peso de 137,34 GiB en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion latente; transformer con expertos enrutados y compartidos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos enrutados IQ1_M (60 de 120 bancos), IQ2_XXS (42), IQ2_XS (18); expertos compartidos Q5_K; atencion latente Q8_0; drafter DSpark en Q8_0 con expertos MXFP4; tabla Engram IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (NInfer v3), 137,34 GiB en disco; repo de 147,5 GB |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura Mixture of Experts con 40 bloques de 384 expertos enrutados cada uno (segun la estructura descrita en el artefacto), complementados por expertos compartidos y atencion latente. El artefacto incluye tambien un drafter DSpark para decodificacion especulativa y una torre de vision, lo que confirma su naturaleza multimodal image-text-to-text. La cuantizacion es mixta y de precision extremadamente baja en los expertos enrutados: IQ1_M, IQ2_XXS e IQ2_XS, con los expertos compartidos en Q5_K y la atencion latente en Q8_0.

El proceso de cuantizacion parte de las asignaciones RCO de ISTA-DASLab para la release 1017, adaptadas a la release 1214, con una matriz de importancia (imatrix) medida sobre 1214 y una cabeza de salida seleccionada por GSQ. Atomic Chat midio el GGUF con llama.cpp frente a la release nativa (expertos MXFP4, pesos densos en BF16): perplejidad de 2,854 frente a 2,515 y 85,2% de acuerdo top-1 en texto neutro; 2,093 frente a 1,896 y 90,3% en codigo, sobre 12 ventanas de 4.096 tokens cada una. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el modelo base DeepSeek-V4.1-Flash-1214.
- Capacidades de vision: el pipeline es image-text-to-text e incluye torre de vision.
- Decodificacion especulativa mediante el drafter DSpark incluido en el artefacto.
- Memoria externa tipo Engram mediante la tabla Engram de la release 1214 (IQ4_NL).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto esta etiquetado para RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000, y su cuantizacion mixta de baja precision en expertos permite cargar un modelo MoE de gran tamano en memorias de 24 a 48 GB, aunque el repo completo ocupa 147,5 GB y el fichero 137,34 GiB, por lo que el desglose de shards debe revisarse antes de desplegar.
- Evaluacion de cuantizaciones de baja precision: investigadores que estudien el impacto de IQ1_M/IQ2_XXS en modelos MoE pueden usar este artefacto junto con las metricas de perplejidad y acuerdo top-1 publicadas por Atomic Chat para comparar contra la release nativa en MXFP4/BF16.
- Experimentacion con decodificacion especulativa: el drafter DSpark en Q8_0 con expertos MXFP4 permite probar tecnicas de speculative decoding en NInfer-all y medir su efecto en latencia y throughput.
- Tareas multimodal image-text-to-text: la presencia de la torre de vision habilita descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de documentos, siempre que el runtime NInfer-all exponga esa ruta.
- Reproduccion de prompts con la tabla Engram 1214: usuarios que necesiten la memoria Engram especifica de la release 1214 (con sus propias filas y digest) pueden usar este artefacto junto al artefacto de tabla Engram IQ4_NL de WaveCut.
- Desarrollo y pruebas de NInfer-all: al ser un artefacto v3 especifico del fork, sirve como caso de prueba para validar la carga de formatos `gguf_*`, la familia DeepSeek-V4.1 y el frontend DeepSeek del runtime.

## Benchmarks y rendimiento

| Metrica | Este artefacto (GGUF cuantizado) | Release nativa (MXFP4/BF16) |
|---|---|---|
| Perplejidad en texto neutro | 2,854 | 2,515 |
| Acuerdo top-1 en texto neutro | 85,2% | referencia |
| Perplejidad en codigo | 2,093 | 1,896 |
| Acuerdo top-1 en codigo | 90,3% | referencia |

Mediciones realizadas por Atomic Chat con llama.cpp sobre 12 ventanas de 4.096 tokens cada una. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero ocupa 137,34 GiB, por lo que la carga completa requiere al menos esa cantidad de memoria entre VRAM y RAM, segun el modo de offload de NInfer-all.
- GPU recomendadas segun las etiquetas del autor: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.
- Cabe en GPU de consumo: si, segun las etiquetas, en RTX 3090/4090/5090, aunque con 137,34 GiB de pesos es previsible que requiera offload a RAM del sistema o carga por shards; no se detalla el reparto.
- Opciones de despliegue: NInfer-all (fork de iamwavecut/ninfer, rama `master` desde el commit `8b736a7a8` o release nativa), imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan este fichero. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Pesos | Cuantizacion | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Este artefacto (1214 GSQ-RCO IQ2_XXS) | DeepSeek-V4.1-Flash-1214 | Mixta IQ1_M/IQ2_XXS/IQ2_XS + Q5_K + Q8_0 | 137,34 GiB | MIT | Solo NInfer-all; tabla Engram 1214 |
| WaveCut 1017 GSQ-RCO IQ1_M | DeepSeek-V4.1-Flash-1017 | IQ1_S a IQ2_S | 117,18 GiB | MIT | Solo NInfer-all; tabla Engram 1017; drafter STQ |
| AtomicChat 1214 GSQ-RCO GGUF | DeepSeek-V4.1-Flash-1214 | GSQ-RCO IQ2_XXS (GGUF) | no disponible | no disponible | Fuente de los shards de texto copiados byte a byte |

## Limitaciones y advertencias

- Compatibilidad restringida: las builds estandar de NInfer rechazan el fichero; solo funciona en NInfer-all (rama `master` desde el commit `8b736a7a8` o release nativa) o en la imagen Docker `ghcr.io/iamwavecut/ninfer-all`.
- Perdida de calidad medible: la cuantizacion IQ2_XXS/IQ1_M degrada la perplejidad (2,854 frente a 2,515 en texto neutro; 2,093 frente a 1,896 en codigo) y el acuerdo top-1 baja al 85,2% y 90,3% respectivamente.
- Diferencia de encoder: el encoder de la release 1214 solo conserva tokens de control donde la plantilla los escribe; el frontend DeepSeek de NInfer renderiza los prompts del encoder 1017 y aun no implementa esa distincion, lo que puede afectar a mensajes con tokens especiales.
- Tabla Engram acoplada: cada modelo lee solo la tabla de su propia release; usar la tabla equivocada (1017 en lugar de 1214) produce resultados incorrectos.
- Licencia MIT declarada en el artefacto, pero la licencia y condiciones del modelo base DeepSeek-V4.1-Flash-1214 no se detallan en la informacion proporcionada; conviene verificar antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; son riesgos generales de los modelos de lenguaje y deben evaluarse en el caso de uso concreto.
- Idiomas soportados no disponibles, por lo que no se puede garantizar cobertura multilingue.
- Artefacto de terceros con 0 descargas y 0 likes en el momento de la consulta; el autor solicita patrocinio para costear alquileres de GPU, lo que puede afectar a la continuidad del mantenimiento.
- El repo ocupa 147,5 GB y el fichero 137,34 GiB; planificar el almacenamiento y el ancho de banda de descarga en consecuencia.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer.all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion GSQ-RCO GGUF de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Metricas de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/metrics.json
- Artefacto 1017 GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer.all
- Tabla Engram 1214 IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer.all
- Tabla Engram 1017 IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer.all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- NInfer-all (releases): https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
