# Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit es la version cuantizada a 6 bits en formato MLX del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicado por Xylolabs (revision `d6a003a079` del modelo base). Se trata de un modelo de lenguaje de 4.000 millones de parametros desarrollado por NVIDIA que emplea una arquitectura hibrida de Gated Delta Product (GDP) y atencion, con un bloque compartido de 24 capas que se aplica de una a cuatro veces por token (modelo con bucles o *looped model*).

El modelo esta disenado para ajustar el computo de inferencia en tiempo de ejecucion sin cambiar los pesos: aumentar el numero de bucles mejora la precision del razonamiento y reduce el numero de tokens generados, lo que permite a un modelo de 4B competir con modelos bastante mas grandes. Soporta hasta 256K tokens de contexto y esta orientado al razonamiento general con una huella reducida.

Esta variante concreta es relevante porque permite ejecutar el modelo en Apple Silicon mediante `mlx-lm`, con un peso total de 3,37 GB en el repositorio y una divergencia KL media de 0,0040 frente al modelo BF16 a dos bucles, lo que la hace practica para prototipado y despliegue local en equipos Mac con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atencion, con bloque compartido de 24 capas reaplicado de 1 a 4 veces por token |
| Parametros totales | 4B |
| Parametros activos | No aplica (no es MoE); el computo efectivo varia con `n_recurrent_loops` entre 1 y 4 |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | 6 bits (formato MLX); disponibles tambien versiones 8-bit (4,32 GB) y 4-bit (2,38 GB) del mismo autor |
| Idiomas soportados | Ingles (las evaluaciones mencionan tambien coreano y codigo en el holdout de KL) |
| Licencia | OpenMDW-1.1 (pesos); `dory2.py` bajo Apache-2.0 |
| Formato de pesos | MLX safetensors (requiere `dory2.py` y `--trust-remote-code` en mlx-lm) |

## Arquitectura y entrenamiento

Dory2.0 combina capas de Gated Delta Product (GDP) con mecanismos de atencion en una arquitectura hibrida. El elemento distintivo es que un unico bloque de 24 capas se reaplica secuencialmente entre una y cuatro veces por cada token; el numero de bucles (`n_recurrent_loops`) es configurable en inferencia, de modo que un mismo checkpoint sirve para distintos presupuestos de computo. NVIDIA entrenó el modelo con *Elastic Latent Recurrence*, tecnica que permite que el modelo funcione de forma consistente con distinto numero de bucles.

La model card del modelo base no detalla el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; el campo de fecha de corte de los datos aparece sin completar (TODO). Lo que si se documenta es que el modelo esta "listo para uso comercial o no comercial" y que su rendimiento mejora al aumentar el numero de bucles, con menos tokens generados. Esta variante de Xylolabs es una cuantizacion de 6 bits del checkpoint BF16, no un reentrenamiento, e incluye su propio archivo `dory2.py` para poder cargarse con `mlx-lm` (version 0.32.2).

## Capacidades

- Generacion de texto en ingles con modo de razonamiento.
- Ajuste del computo de razonamiento en inferencia mediante `n_recurrent_loops` (1 a 4; recomendado 2 como valor inicial).
- Conversacion multi-turno (tags `conversational` y `text-generation`).
- Contexto extenso de hasta 256K tokens, util para documentos largos.
- Razonamiento general orientado a modelos de 4B, con mejora de precision al aumentar bucles.
- Codigo: aparece en el holdout de evaluacion de KL junto con coreano.
- Soporte de API compatible con OpenAI via `mlx_lm.server` en el puerto 8080.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: con 3,37 GB de pesos y `mlx_lm.server`, se puede servir un endpoint compatible con OpenAI en un equipo Apple Silicon sin GPU dedicada, con contexto de hasta 256K tokens para conversaciones de muchas interacciones.
- Analisis de documentos largos: la ventana de 256K tokens permite pasar articulos, informes o contratos extensos para resumen y preguntas y respuestas sin trocear el texto.
- Razonamiento ajustable a presupuesto de computo: en entornos con latencia estricta se usa `n_recurrent_loops=1`; en tareas que requieren mas precision (matematicas, razonamiento logico) se sube a 4 sin cambiar de modelo.
- Asistencia basada en codigo: el modelo se evalua con codigo en su holdout, por lo que puede usarse para generacion y explicacion de fragmentos de codigo en un asistente local de desarrollo.
- Prototipado de aplicaciones de IA en portatiles: permite validar prompts y pipelines en una maquina de desarrollo antes de mover el flujo a infraestructura cloud con el modelo BF16.
- Evaluacion comparativa de cuantizaciones: los datos de KL y Top-1 frente al BF16 permiten decidir entre 8-bit, 6-bit y 4-bit segun el equilibrio entre tamano (4,32 / 3,37 / 2,38 GB) y fidelidad (KL 0,0009 / 0,0040 / 0,0348 a dos bucles).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo BF16 a igual numero de bucles:

| Cuantizacion | Tamano | KL, 1 bucle | KL, 2 bucles | KL, 4 bucles | Top-1, 2 bucles | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|
| 8-bit | 4,32 GB | 0,0009 | 0,0009 | 0,0009 | 98,40% | 35/35 |
| 6-bit (esta) | 3,37 GB | 0,0042 | 0,0040 | 0,0039 | 97,14% | 35/35 |
| 4-bit | 2,38 GB | 0,0374 | 0,0348 | 0,0330 | 91,80% | 35/35 |

La divergencia KL es la media sobre WikiText-2, texto de chat y texto de codigo y coreano no visto; Top-1 es la coincidencia del token elegido respecto al BF16. En la prueba de siete preguntas cortas, la cuantizacion de 6 bits obtuvo 35/35 (5 repeticiones de 7 preguntas) a dos bucles, igual que 8-bit y 4-bit.

## Requisitos de hardware

- VRAM/memoria para inferencia: aproximadamente 3,4 GB para los pesos en 6 bits (tamano del repo: 3,4 GB), incrementado por la cache KV segun la longitud de contexto; a 256K tokens completos el consumo de memoria de la atencion puede crecer de forma considerable.
- El formato MLX esta pensado para Apple Silicon (M1 en adelante): cabe comodamente en un Mac con 8 GB de memoria unificada para contextos moderados, y con 16 GB o mas para contextos largos.
- No se recomienda para GPU NVIDIA/AMD de forma directa: requiere el modelo BF16 o una cuantizacion compatible con vLLM, llama.cpp u otras herramientas.
- Despliegue: `mlx_lm.generate` para CLI y `mlx_lm.server` (API compatible con OpenAI, puerto 8080) para servicio; requiere `mlx-lm==0.32.2` y `--trust-remote-code`.
- Latencia y throughput: no disponibles. El coste por token escala aproximadamente con el numero de bucles (1 a 4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Dory2.0-4B-MLX-6bit (esta) | 4B | 256K | MLX 6-bit, 3,37 GB | OpenMDW-1.1 | KL 0,0040 con BF16 a 2 bucles |
| Dory2.0-4B-MLX-8bit | 4B | 256K | MLX 8-bit, 4,32 GB | OpenMDW-1.1 | KL 0,0009, mayor fidelidad y tamano |
| Dory2.0-4B-MLX-4bit | 4B | 256K | MLX 4-bit, 2,38 GB | OpenMDW-1.1 | KL 0,0348, menor tamano y fidelidad |
| Dory2.0-4B-BF16 (base) | 4B | 256K | BF16 safetensors | OpenMDW-1.1 | Modelo de referencia para comparar |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles segun la model card (aunque el holdout de evaluacion incluye coreano); no hay garantia de calidad en castellano.
- Riesgo de alucinacion habitual en modelos de 4B; no se documentan mitigaciones especificas.
- Requiere `--trust-remote-code` y el archivo `dory2.py` porque `mlx-lm` no soporta de forma nativa esta arquitectura; hay riesgo asociado a ejecutar codigo remoto.
- El modelo base tiene un campo de fecha de corte de datos sin completar (TODO) en su model card, por lo que se desconoce la frescura de los conocimientos.
- Licencia OpenMDW-1.1: el modelo se declara para uso comercial y no comercial, pero conviene revisar el texto completo de la licencia; `dory2.py` esta bajo Apache-2.0.
- El recuento de parametros del repositorio esta marcado como no verificado por Hugging Face; no debe inferirse tanano de pesos ni VRAM a partir de ese campo.
- Es una cuantizacion, no el modelo original: hay degradacion de fidelidad (KL 0,0040 a dos bucles) respecto al BF16.
- El valor recomendado de bucles es 2; valores de 1 o 4 cambian precision y coste de forma significativa.
- Solo se ha probado y empaquetado para el ecosistema MLX de Apple; no hay soporte oficial documentado para vLLM, llama.cpp o TGI.
- Uso muy bajo en la comunidad (2 descargas, 0 likes en el momento de la ficha) y publicado el 23 de diciembre de 2026: es una conversion reciente de un tercero, no oficial de NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Variante 8-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-4bit
- Pagina de NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/ y https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Paper referenciado (arXiv): https://arxiv.org/abs/2610.12582
