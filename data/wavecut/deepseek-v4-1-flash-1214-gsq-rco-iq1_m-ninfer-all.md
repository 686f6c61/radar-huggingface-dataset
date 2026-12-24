# WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all es una conversion al formato NInfer v4 de la cuantizacion GSQ-RCO en IQ1_M del modelo DeepSeek-V4.1-Flash-1214, publicado por ISTA-DASLab y desarrollado originalmente por DeepSeek. El modelo base es un transformer de mezcla de expertos (MoE) con capacidades multimodales: procesa texto e imagenes (pipeline `image-text-to-text`) y dispone de una torre de vision integrada.

El artefacto de WaveCut empaqueta en un unico fichero de 117,48 GiB los pesos de texto cuantizados a una media de 1,75 bits por peso, la torre de vision y el borrador DSpark para decodificacion especulativa. Su proposito principal es reducir el requisito de memoria del modelo hasta permitir su ejecucion en una unica GPU de 24 GB, manteniendo los expertos enrutados en memoria de host o en disco.

Su relevancia radica en que demuestra que un MoE multimodal de gran escala puede servirse con hardware de gama alta para consumidores, a costa de un runtime especifico (NInfer-all, version 2026-12-23.4 o posterior) y de una tabla Engram adicional de 103,32 GiB que es obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal con torre de vision y borrador DSpark; nombre de arquitectura base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas con contexto de 2048 tokens) |
| Tipos de cuantizacion | IQ1_M (media de 1,75 bits por peso) para los pesos de texto; tabla Engram aparte en IQ4_NL; borrador DSpark en STQ; el autor incluye alternativas IQ2_XXS y Q8_0/MXFP4 en otros repositorios |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (formato propio de NInfer v4); el modelo base de referencia esta en GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek, en su version del 14 de diciembre de 2026, que recibe texto e imagenes. La conversion de WaveCut incorpora tres componentes: los pesos de texto cuantizados (107,0 GiB de expertos enrutados), una torre de vision y un cabezal de borrador DSpark codificado con la codificacion STQ de beamster (3,6 GiB), que constituye el unico drafter disponible de la version. Se menciona tambien una tabla Engram (tabla de memoria asociativa, segun la terminologia de las etiquetas del repositorio) almacenada por separado en IQ4_NL con 103,32 GiB.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO. La model card destaca la decodificacion especulativa mediante DSpark como tecnica de aceleracion y atribuye la cuantizacion GSQ-RCO a ISTA-DASLab, sin detallar el algoritmo interno.

## Capacidades

- Generacion de texto con un modelo de mezcla de expertos de gran escala (pesos a 1,75 bits de media).
- Comprension de imagenes (pipeline `image-text-to-text` y torre de vision incluida en el artefacto).
- Decodificacion especulativa acelerada mediante el borrador DSpark incluido.
- Ejecucion con expertos enrutados en memoria de host o en disco para reducir la VRAM necesaria.
- Capacidad de razonamiento y contexto largo: no verificada en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de un MoE multimodal en una estacion con una GPU de 24 GB: el modelo puede ejecutarse con los expertos enrutados en memoria de host (pico medido de ~107,8 GiB de memoria residente) o en disco, aprovechando el borrador DSpark para reducir la latencia de generacion.
- Prototipado de aplicaciones imagen-texto en entornos con presupuesto limitado: la torre de vision (pico medido de ~112,1 GiB con imagenes) permite describir imagenes o responder preguntas visuales sin depender de la nube.
- Investigacion en cuantizacion extrema: el artefacto sirve para reproducir y comparar la perplexidad de configuraciones IQ1_M frente a IQ2_XXS (perplexidad de 2,036 frente a 1,848 sobre 16 KB de WikiText en NInfer).
- Despliegue de un MoE de DeepSeek con 16 GiB menos de expertos que la variante IQ2_XXS, adecuado para hosts con memoria justa (el autor advierte que un host de 128 GB quedaria muy ajustado y no se probo).
- Experimentos con decodificacion especulativa: el DSpark en STQ de 3,6 GiB permite medir el impacto del drafter en el throughput y la latencia.
- Evaluacion de la tabla Engram en IQ4_NL: el autor la publica como requisito obligatorio del runtime, lo que facilita estudiar su impacto en la calidad de la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de calidad publicado es la perplexidad sobre 16 KB de WikiText en NInfer:

| Metrica | Valor |
|---|---|
| Perplexidad WikiText (16 KB), 1214 IQ1_M | 2,036 |
| Perplexidad WikiText (16 KB), 1214 IQ2_XXS | 1,848 (9 % menor) |
| Memoria residente pico, linea de comandos con contexto de 2048 tokens | 107,8 GiB (111,1 GiB con DSpark; 112,1 GiB con imagenes) |
| Memoria residente pico, `ninfer-serve` (medido con 1017 IQ1_M) | 115,7 GiB |

## Requisitos de hardware

- VRAM: no hay una cifra oficial de VRAM; el artefacto esta pensado para una GPU de 24 GB con los expertos enrutados en memoria de host o en disco.
- Memoria de host: pico de 107,8 GiB (111,1 GiB con DSpark, 112,1 GiB con imagenes); el autor indica que un host de 128 GB quedaria muy justo y no se probo.
- GPU recomendadas: no disponible; el modelo declara soporte CUDA (`cuda` en las etiquetas) y un objetivo de una GPU de 24 GB.
- GPU de consumo: cabe en una tarjeta de 24 GB (el autor indica "una tarjeta de 24 GB"; no especifica modelo, aunque 24 GB corresponde a clases como RTX 4090 o RTX 3090).
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-23.4 o posterior (binario Linux/Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all`); se ofrece un servidor `ninfer-serve`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se aportan medidas de memoria residente pico.

## Comparativa con modelos similares

| Modelo | Version DeepSeek | Cuantizacion | Tamano de fichero | Expertos | Drafter | Perplexidad WikiText (16 KB) |
|---|---|---|---|---|---|---|
| WaveCut DeepSeek-V4.1-Flash-1214 IQ1_M | 1214 | IQ1_M (1,75 bpw) | 117,48 GiB | 107,0 GiB | STQ, 3,6 GiB | 2,036 |
| WaveCut DeepSeek-V4.1-Flash-1214 IQ2_XXS | 1214 | IQ2_XXS | 137,34 GiB | 123,0 GiB | Q8_0 y MXFP4, 7,4 GiB | 1,848 |
| WaveCut DeepSeek-V4.1-Flash-1017 IQ1_M | 1017 | IQ1_M | 117,18 GiB | 106,7 GiB | STQ, 3,6 GiB | no medido |

Alternativas de otras familias o de otros tamano: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un runtime especifico: NInfer-all 2026-12-23.4 o posterior; el artefacto no funciona con otros motores de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Necesita una tabla Engram adicional obligatoria de 103,32 GiB almacenada en un repositorio aparte, lo que eleva significativamente el tiempo de descarga y el espacio en disco.
- El modelo solo ha sido medido con contexto de 2048 tokens y una muestra muy corta (16 KB); el rendimiento en contexto largo no esta documentado.
- La cuantizacion IQ1_M degrada la calidad frente a IQ2_XXS: la perplexidad es un 9 % peor en la muestra medida, aunque ofrece 16 GiB menos de expertos.
- El autor no ha probado `ninfer-serve` con este fichero concreto; las medidas de servidor proceden de la variante 1017 IQ1_M.
- No hay datos de sesgos, alucinacion, idiomas soportados ni evaluaciones de seguridad.
- No se han publicado parametros totales ni activos, datos de entrenamiento ni resultados de benchmarks estandar.
- La licencia es MIT, sin restricciones adicionales declaradas para uso comercial, aunque la model card no incluye condiciones adicionales sobre los pesos derivados del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Pesos NInfer v4 (117,48 GiB): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all/blob/main/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-ninferall-v4.ninfer
- Tabla Engram requerida (IQ4_NL, 103,32 GiB): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Borrador DSpark en STQ de beamster: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Versiones de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Guia de configuracion DeepSeek-V4.1: https://iamwavecut.github.io/ninfer-all/docs/deepseek-v41.html#gsq-rco-iq1_m
- Variante IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Variante 1017 IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
