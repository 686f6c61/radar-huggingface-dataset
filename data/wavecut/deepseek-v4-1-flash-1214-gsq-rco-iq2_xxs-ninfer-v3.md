# WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3 es un artefacto cuantizado en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, publicado por WaveCut el 14 de diciembre de 2026. Se trata de una cuantizacion mixta de precision (IQ1_M, IQ2_XXS e IQ2_XS) generada con el metodo GSQ-RCO de Atomic Chat, que adapta las asignaciones RCO de ISTA-DASLab a la revision 1214 del modelo e incorpora una matriz de importancia medida sobre esa misma revision.

El artefacto esta empaquetado para NInfer v3, concretamente para la rama `master` del fork NInfer-all de iamwavecut. Incluye el modelo de texto en bloques ggml copiados tal cual del GGUF de Atomic Chat, el drafter DSpark en Q8_0 con expertos enrutados MXFP4 y la torre de vision de la release. El repositorio ocupa 137,34 GiB en disco (147,5 GB reportados por Hugging Face) y esta pensado para ejecutarse en GPU de consumo como RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamano con capacidades de vision y decodificacion especulativa en hardware de gama alta para consumidores, a costa de una perdida medible de calidad frente a los pesos originales: perplexity de 2,854 frente a 2,515 en texto neutro y de 2,093 frente a 1,896 en codigo, con una concordancia top-1 del 85,2 % y del 90,3 % respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de vision y drafter DSpark para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ1_M (60 de 120 bancos de expertos enrutados), IQ2_XXS (42 bancos), IQ2_XS (18 bancos); drafter DSpark en Q8_0 con expertos MXFP4; tabla Engram en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (artefacto NInfer v3; 137,34 GiB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una actualizacion del 14 de diciembre de 2026 de DeepSeek-V4.1-Flash. La arquitectura es de tipo MoE con 40 bloques y 384 expertos enrutados por bloque, ademas de una tabla Engram propia de la revision 1214 y un drafter DSpark para decodificacion especulativa. La release original emplea expertos MXFP4 nativos y pesos densos en BF16.

La cuantizacion de este artefacto no es uniforme: los expertos enrutados se reparten entre IQ1_M, IQ2_XXS e IQ2_XS segun las asignaciones RCO de ISTA-DASLab adaptadas a la revision 1214, con una matriz de importancia medida sobre 1214 y una cabeza de salida seleccionada por GSQ. Cada experto se almacena como un rango contiguo de bytes (filas de gate seguidas de filas de up). El drafter DSpark proviene de la release en Q8_0 con expertos MXFP4, y la tabla Engram es la correspondiente a 1214 con su propio digest. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Una innovacion destacable es el uso de decodificacion especulativa mediante el drafter DSpark, que acelera la generacion al proponer tokens que el modelo principal verifica. Ademas, el encoder de la revision 1214 conserva los tokens de control solo donde la plantilla los escribe, de modo que la grafia de un token especial dentro de un mensaje se trata como texto plano; el frontend DeepSeek de NInfer aun renderiza los prompts del encoder 1017 y no aplica esa distincion.

## Capacidades

- Generacion de texto y razonamiento en el modelo base DeepSeek-V4.1-Flash-1214.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante la torre de vision incluida.
- Decodificacion especulativa con el drafter DSpark, orientada a reducir la latencia de generacion.
- Soporte de cuantizacion mixta con matriz de importancia (imatrix) para preservar calidad en pesos de baja precision.
- Capacidades de codigo y matematicas heredadas del modelo base (no se detallan metricas en la informacion disponible).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Asistente multimodal en estacion de trabajo local: el modelo acepta imagenes y texto, por lo que puede analizar capturas, diagramas o documentos escaneados junto a una consulta en una RTX 4090 o RTX 5090, aprovechando la torre de vision de la release.
- Generacion de codigo asistida en IDE: al ser un MoE de gran tamano cuantizado a IQ2_XXS, cabe en GPU de consumo de 24-48 GB y puede servir como backend local de autocompletado y explicacion de codigo, aunque con la perdida de calidad medida en codigo (perplexity 2,093 frente a 1,896).
- Analisis de documentos tecnicos con imagenes: la combinacion de contexto de texto y vision permite extraer informacion de planos, tablas o figuras en un flujo de trabajo offline sin enviar datos a la nube.
- Prototipado de agentes con decodificacion especulativa: el drafter DSpark reduce la latencia por token, lo que resulta util en bucles de razonamiento multi-paso donde la latencia acumulada es critica.
- Evaluacion comparativa de cuantizaciones: investigadores pueden reproducir las mediciones de perplexity y concordancia top-1 de Atomic Chat sobre texto neutro y codigo para estudiar el impacto de IQ1_M/IQ2_XXS/IQ2_XS en un MoE.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del artefacto facilita su integracion en productos comerciales internos, siempre que se respete la licencia del modelo base.
- Investigacion sobre tablas Engram y revisiones de encoder: el artefacto permite probar el comportamiento de la tabla Engram de 1214 y detectar diferencias de tokenizacion de tokens de control frente al encoder 1017.

## Benchmarks y rendimiento

Atomic Chat midio este GGUF con llama.cpp frente a la release original (expertos MXFP4 nativos, pesos densos en BF16), sobre 12 ventanas de 4.096 tokens cada una:

| Metrica | GGUF GSQ-RCO IQ2_XXS | Release original | Concordancia top-1 |
|---|---|---|---|
| Perplexity en texto neutro | 2,854 | 2,515 | 85,2 % |
| Perplexity en codigo | 2,093 | 1,896 | 90,3 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 137,34 GiB, por lo que se necesita al menos esa cantidad de memoria combinada (VRAM mas RAM del sistema) para cargar todos los pesos; no se indica el desglose por componente.
- GPU recomendadas segun los tags del autor: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.
- Cabe en GPU de consumo: si, en configuraciones con suficiente memoria (las RTX 3090/4090 de 24 GB y RTX 5090 de 32 GB requieren descarga parcial a RAM del sistema o configuraciones multi-GPU; la RTX Pro 6000 con 96 GB se acerca pero no cubre los 137 GiB completos).
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all, build compatible 2026-12-17.4 o posterior, commit `8b736a7a8` en adelante) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan este archivo porque la familia del modelo y los formatos `gguf_*` solo existen en esa linea.
- Latencia y throughput estimados: no disponible; el autor menciona el uso de decodificacion especulativa con DSpark, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Pesos base | Cuantizacion | Tamano | Drafter | Tabla Engram | Licencia |
|---|---|---|---|---|---|---|
| Este artefacto (1214 GSQ-RCO IQ2_XXS) | DeepSeek-V4.1-Flash-1214 | IQ1_M/IQ2_XXS/IQ2_XS mixta | 137,34 GiB | DSpark Q8_0 con expertos MXFP4 | 1214 (IQ4_NL) | MIT |
| 1017 GSQ-RCO IQ1_M (WaveCut) | DeepSeek-V4.1-Flash-1017 | IQ1_S a IQ2_S | 117,18 GiB | STQ de beamster | 1017 | MIT |
| DeepSeek-V4.1-Flash-1214 (release original) | DeepSeek-V4.1-Flash-1214 | MXFP4 nativo y BF16 denso | no disponible | DSpark de la release | 1214 | no disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible frente a la release: perplexity 2,854 frente a 2,515 en texto neutro y 2,093 frente a 1,896 en codigo, con concordancia top-1 del 85,2 % y 90,3 %. No es apta para tareas que exijan fidelidad maxima al modelo original.
- Dependencia exclusiva de NInfer-all: las builds estandar de NInfer rechazan el archivo; es necesario compilar `master` desde el commit `8b736a7a8` o usar la release nativa o la imagen Docker indicada.
- Discrepancia de encoder: NInfer renderiza los prompts del encoder 1017, no del 1214; la grafia de tokens especiales dentro de mensajes puede tratarse de forma distinta a la release.
- Tabla Engram acoplada: el modelo solo lee la tabla Engram de su propia release (1214); usar la tabla de 1017 produce resultados incorrectos.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al ser una cuantizacion agresiva (IQ1_M en 60 de 120 bancos de expertos), el riesgo puede ser mayor que en la release.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Licencia MIT del artefacto, pero la licencia del modelo base DeepSeek-V4.1-Flash-1214 no se detalla en la informacion disponible; conviene verificar sus terminos antes de uso comercial.
- Requisito de memoria elevado (137,34 GiB): en GPU de consumo de 24-32 GB implica descarga parcial y penalizacion de rendimiento.
- El autor solicita patrocinio para mantener las GPU de pruebas; el proyecto depende de un fork mantenido por una sola persona, lo que supone un riesgo de continuidad.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Metricas de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/metrics.json
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer upstream: https://github.com/Neroued/ninfer
- Artefacto 1017 GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Tabla Engram 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
