# WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-v3

## Resumen

Este artefacto es una conversión al formato de inferencia NInfer v3 de Gemma 4 31B it, concretamente del tune "heretic" (abliterado, sin censura) de coder3101 sobre la versión instruct de Google. Lo publica el usuario WaveCut como fork específico de NInfer denominado NInfer-all, e incluye dos borradores (*drafters*) para decodificación especulativa: DFlash, entrenado por manateelazycat para este mismo tune heretic, y DSpark, entrenado por Hikari07jp sobre el Gemma 4 31B original. El modelo subyacente parte del GGUF imatrix IQ4_XS de mradermacher, de modo que los bloques de la matriz se conservan byte a byte sin recuantizar.

El foco declarado del artefacto es la ejecución eficiente en una GPU consumer (las etiquetas mencionan explícitamente RTX 3090), aprovechando la decodificación especulativa con drafters de bloques y proyectores almacenados en 8 bits, con el objetivo de acelerar la generación de una arquitectura densa de 31 mil millones de parámetros a 4 bits. La arquitectura es un transformer denso de 60 bloques (50 de atención de ventana deslizante y 10 de atención completa) con ancho 5.376, MLP GeGLU denso de ancho 21.504 y cabeza de salida ligada (*tied head*), tal como se describe en la model card.

La relevancia actual del artefacto es doble: por un lado, ofrece una variante abliterada que elimina la mayoría de rechazos del modelo original de Google, algo que interesa a desarrolladores que necesitan respuestas sin filtros; por otro, empaqueta una optimización de inferencia muy específica (drafters especulativos y formato NInfer-all) orientada a reducir la latencia en hardware limitado. Conviene advertir que se trata de un artefacto experimental, no estándar (solo funciona con el fork NInfer-all) y con muy poca tracción pública (644 descargas, 1 like).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso; 60 bloques (50 de atención de ventana deslizante, 10 de atención completa), ancho 5.376, MLP GeGLU denso de ancho 21.504 |
| Parametros totales | 31 mil millones (según nombre del modelo y titularidad de Gemma 4 31B); el número exacto de parámetros activos no aplica |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información; el drafter DFlash usa ventanas de 2.048 posiciones en sus capas sliding-window, sin que se declare el contexto máximo del modelo |
| Tipos de cuantizacion | i1-IQ4_XS (GGUF imatrix, ~4 bits por peso); token table y tied head en Q6_K; normas y escalares en FP32; proyecciones de los drafters en Q8_G32 (8 bits, grupos de 32, escalas FP16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con licence_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (artefacto NInfer v3; librería ninfer) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B it de Google, al que el usuario coder3101 aplicó una técnica de abliteración (denominada heretic) para eliminar de forma selectiva las direcciones de representación asociadas con los comportamientos de rechazo. Según la model card, el tune heretic en BF16 reporta 15 rechazos de 100 prompts de prueba frente a 99 de 100 del modelo original de Google, con una divergencia KL de 0,0434 respecto a este; esas métricas no se volvieron a medir sobre este archivo concreto. Sobre ese tune, mradermacher generó una cuantización imatrix IQ4_XS en GGUF, y WaveCut la empaquetó en el formato NInfer v3 sin recuantizar: los bloques de la matriz se conservan byte a byte desde el GGUF original.

La innovación principal del artefacto son los dos drafters para decodificación especulativa. El drafter DFlash es un componente de cinco capas de ancho 5.376 (cuatro de ventana deslizante sobre 2.048 posiciones y una de atención completa), MLP de ancho 10.752, 64 cabezas de consulta sobre 8 cabezas de clave/valor de dimensión 128; lee los estados ocultos del modelo tras los bloques 1, 12, 23, 35, 46 y 57 y redacta un bloque de 16 posiciones (el último token más tokens de máscara) en una sola pasada por la tied head del modelo con soft cap de 30. El drafter DSpark usa el mismo backbone retrenado por Hikari07jp a partir del DFlash de z-lab, más una cabeza de Markov de rango 256 del variante raíz: dos tablas BF16 de 262.144 × 256 que condicionan cada borrador respecto al anterior. Las proyecciones de los drafters se almacenan en 8 bits; cada ejecución carga solo el drafter indicado.

## Capacidades

- Generación de texto autorregresiva en inglés y otros idiomas, aunque la lista exacta de idiomas soportados no está declarada en la información disponible.
- Razonamiento y respuesta a instrucciones, heredados de la versión instruct de Gemma 4 31B.
- Respuestas sin filtrado de rechazos en la mayoría de casos, gracias a la abliteración del tune heretic.
- Decodificación especulativa con dos drafters alternativos (DFlash y DSpark), que aceleran la generación de bloques de 16 tokens.
- Compatibilidad con la herramienta NInfer-all (fork de NInfer), incluyendo ejecución en contenedor Docker con CUDA 13.4 y CUDA 12.9 (esta última para Pascal y Volta).
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito; estos extremos quedan como no disponibles en la información.

## Casos de uso

- Atención al cliente sin restricciones de contenido: el modelo puede atender conversaciones multi-turno y consultas que el Gemma original rechazaría, lo que resulta útil en nichos de soporte especializado (salud, legal, seguridad) donde los filtros de rechazo generan fricción; requiere que la organización coloque sus propios controles de contenido delante.
- Generación de contenido editorial y creativo: al no disparar rechazos automáticos, permite a redacciones y plataformas de ficción generar borradores sobre temáticas que el modelo original evitaría, siempre que se cumplan las políticas de la organización que lo despliega.
- Evaluación de seguridad y estudios de abliteración: los investigadores pueden comparar el comportamiento del modelo heretic (supuestamente con 15 rechazos de 100) frente al Gemma original (99 de 100) y medir la divergencia de distribuciones (KL de 0,0434 reportada por coder3101) para estudiar qué se pierde al eliminar los rechazos.
- Inferencia acelerada en GPU consumer: el artefacto está pensado para ejecutarse en una RTX 3090 (según la etiqueta) con decodificación especulativa; los drafters DFlash y DSpark permiten redactar 16 tokens por pasada y reducir la latencia frente a decodificación autoregresiva convencional.
- Investigación sobre decodificación especulativa: el emparejamiento de un drafter entrenado para este tune (DFlash) y otro entrenado sobre el original (DSpark) permite comparar estrategias de drafting en un mismo modelo cuantizado y medir tasas de aceptación.
- Entornos de despliegue reproducible con contenedores: la model card indica imágenes `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `cuda12.9`, lo que facilita ejecutar el artefacto en servidores con GPU Ampere (A100/RTX 3090) o Pascal/Volta sin compilación manual.
- Prototipado local de asistentes de texto: con un GGUF ~20 GB en disco y ~4 bits de cuantización, el modelo cabe en 24 GB de VRAM, lo que permite a un desarrollador individual experimentar con un modelo de 31B en estación local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada por la model card es la cifra de rechazos del tune heretic en BF16 (15 de 100 frente a 99 de 100 del Gemma original) y su divergencia KL de 0,0434 respecto al original, datos que coder3101 reporta y que WaveCut advierte que no se remidieron sobre este archivo.

| Modelo | Métrica | Resultado |
|---|---|---|
| Gemma 4 31B it heretic (BF16, según coder3101) | Rechazos en 100 prompts de prueba | 15/100 |
| Gemma 4 31B it original (según coder3101) | Rechazos en 100 prompts de prueba | 99/100 |
| Gemma 4 31B it heretic (BF16) vs original | Divergencia KL | 0,0434 |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF i1-IQ4_XS ocupa aproximadamente 20,3 GB en disco (tamaño del repo); en memoria debe caber el modelo cuantizado, el tokenizer y el drafter cargado (DFlash o DSpark, proyecciones en 8 bits), por lo que se necesita una GPU con al menos 24 GB de VRAM.
- GPU recomendadas por modelo: RTX 3090 (etiqueta explícita del autor), A100 40/80 GB, H100 80 GB; el contenedor `cuda12.9` está indicado para Pascal y Volta (por ejemplo Tesla P100 o V100, aunque la VRAM de estas deberá comprobarse).
- Cabe en consumer GPU: sí, en tarjetas de 24 GB como RTX 3090, RTX 4090 o RTX 5090; no cabe en GPUs de 16 GB o menos sin descargar pesos a RAM (offload), lo que degradaría gravemente el rendimiento.
- Opciones de despliegue: exclusivamente NInfer-all (fork `iamwavecut/ninfer-all`, rama `master`), a partir del commit `3516fe5e` para soporte de drafters; imágenes Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `cuda12.9`. NInfer upstream no soporta este artefacto y el autor advierte que con compilaciones anteriores de `master` solo funciona la decodificación plana (sin drafters).
- Latencia y throughput estimados: no disponibles en la información. Cualquier estimación de velocidad depende de la tasa de aceptación de los drafters y del ancho de banda de la GPU, datos que el autor no publica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / servidor | Notas |
|---|---|---|---|---|---|
| Gemma 4 31B it heretic (BF16) | 31 B | No disponible | Apache 2.0 / Gemma 4 | safetensors (BF16) | Tune original de coder3101; 15 rechazos/100; KL 0,0434 con el original |
| Gemma 4 31B it (Google) | 31 B | No disponible | Gemma 4 | safetensors / otros | Modelo original de Google; 99 rechazos/100 según coder3101 |
| mradermacher/gemma-4-31B-it-heretic-i1-GGUF | 31 B | No disponible | Apache 2.0 | GGUF (i1-IQ4_XS y otras) | Cuantización imatrix sobre la que se construye este artefacto; sin drafters |
| z-lab/gemma-4-31B-it-DFlash | No disponible | No disponible | No disponible | No disponible | Drafter DFlash original para el Gemma 4 31B it de Google |

Como modelos alternativos de la misma categoría (LLM densos de ~30 B cuantizados a 4 bits para uso local), la información no proporciona comparaciones con modelos de otros fabricantes; los datos disponibles solo permiten comparar las variantes del propio Gemma 4 31B y sus drafters.

## Limitaciones y advertencias

- El modelo está abliterado y, por tanto, sin la mayoría de los rechazos: responderá solicitudes que el Gemma original deniega. El autor advierte explícitamente que el usuario debe colocar sus propios mecanismos de salvaguarda delante.
- La abliteración altera las distribuciones (KL de 0,0434 respecto al original en el tune BF16) y puede degradar la coherencia en tareas sensibles o de razonamiento fino; ninguna evaluación estandarizada de calidad está publicada para este archivo.
- Riesgo de alucinación: inherente a cualquier LLM de su tamaño; no se ha medido en este artefacto y la cuantización IQ4_XS puede aumentarlo adicionalmente.
- La información no declara idiomas soportados ni longitud de contexto máxima; la ventana de 2.048 posiciones mencionada corresponde solo a las capas sliding-window de los drafters, no al contexto del modelo.
- La licencia declarada es Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google: conviene revisar las restricciones de uso comercial de los términos de Gemma 4 antes de desplegar en producción.
- El artefacto solo funciona con NInfer-all, el fork `iamwavecut/ninfer-all`; no es compatible con el NInfer upstream ni, presumiblemente, con vLLM, llama.cpp u Ollama. El formato v3 y los drafters requieren compilaciones recientes del fork (commit `3516fe5e` o posterior); versiones anteriores de `master` (desde `ce57d546`) ejecutan decodificación plana y fallan al usar `--spec dflash` o `--spec dspark`.
- Los drafters están entrenados por terceros (manateelazycat y Hikari07jp) y solo uno se carga por ejecución; el comportamiento de aceptación no está documentado para este archivo.
- El artefacto es experimental y con escasa tracción (644 descargas, 1 like, creado en noviembre de 2026), por lo que el soporte de la comunidad y la estabilidad del ecosistema herramienta son limitados.
- El autor pide explícitamente patrocinio para sufragar los alquileres de GPU con los que mantiene NInfer-all; esto puede afectar a la continuidad del proyecto a largo plazo.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-v3
- Modelo base (cuantización GGUF de mradermacher): https://huggingface.co/mradermacher/gemma-4-31B-it-heretic-i1-GGUF
- Tune heretic original de coder3101: https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Drafter DFlash de manateelazycat: https://huggingface.co/manateelazycat/Gemma-4-31B-IT-Heretic-Draft-DFlash
- Drafter DSpark de Hikari07jp: https://huggingface.co/Hikari07jp/DSpark-Gemma-4-31B-draft
- Drafter DFlash de z-lab: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Repositorio NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia para drafters: https://github.com/iamwavecut/ninfer-all/commit/3516fe5e3e262c3d3733d5ad1a6222a5e669747a
- Pull request de soporte: https://github.com/iamwavecut/ninfer-all/pull/517
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Contacto del autor: https://selit.ski/#contact
