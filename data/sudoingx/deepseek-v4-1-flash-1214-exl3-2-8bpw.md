# sudoingx/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw es una cuantización en formato EXL3 del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario sudoingx. El modelo base pertenece a la familia DeepSeek V4.1 Flash y el pack está diseñado específicamente para servirse en dos NVIDIA DGX Spark (GB10) con tensor parallelism 2, utilizando vLLM con parches propios.

La cuantización emplea tensores EXL3 trellis entre 2 y 5 bits por peso, con una media en memoria de 2,80 bpw y 3,10 bpw por token decodificado. El pack incluye 15.360 expertos enrutados del backbone, lineales densos de las 40 capas, el drafter DSpark y un modelo de profundidad de borrador por ronda ajustado a la aceptación del propio pack.

Es relevante porque permite ejecutar un modelo de categoría "Flash" de DeepSeek en hardware de escritorio con 128 GB de memoria unificada, manteniendo una fidelidad alta respecto al modelo nativo (KLD 0,0158 en su panel propio, 96,25 % de acuerdo top-1) y una ventana de contexto de 262.144 tokens, aunque no soporta 1M tokens como otras recetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con drafter DSpark y tablas Engram (deepseek_v41) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible (expertos enrutados: 15.360 en el backbone) |
| Longitud de contexto | 262.144 tokens (1M no soportado) |
| Tipos de cuantizacion | EXL3 trellis, 2-5 bits por peso (K2, K3, K4, K5), media 2,80 bpw en memoria, 3,10 bpw por token decodificado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3) para vLLM; requiere plugin `vllm_exl3_moe` y parches |
| Tamano del repositorio | 203,9 GB (no incluye dos shards oficiales de Engram) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit 1589ebaad349c28fa53ee02584ff0b48c1728522) |
| Motor de inferencia | vLLM main 6e517b15 + parches 0001-0039 + plugin vllm_exl3_moe |
| Descargas / likes | 209 / 0 |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer Mixture-of-Experts con 40 capas y un backbone de 15.360 expertos enrutados. Este pack cuantiza esos expertos con tensores EXL3 trellis, asignando 2, 3, 4 o 5 bits por peso según estadísticas y sensibilidad medidas sobre el modelo nativo. La distribución resultante es: 5.703 expertos a K2, 7.068 a K3, 2.547 a K4 y 42 a K5. Los lineales densos de las 40 capas se cuantizan también en EXL3: `wq_a`, `wo_a`, `wo_b` y el experto compartido a K5, `wq_b` a K4, y la LM head a K5.

Se incluye el drafter DSpark (decodificación especulativa) con sus lineales densos en K5 (salvo `main_proj` y `attn.wo_a` que permanecen FP8), sus expertos enrutados en K3 y una copia propia K4 de la LM head. El fichero `dspark_conf_feat_head.npz` contiene un modelo de profundidad de borrador por ronda ajustado sobre la aceptación de este pack en 30 prompts de panel de 8 dominios. Las tablas Engram son las oficiales, leídas de disco en tiempo de consulta; el repositorio no las incluye y deben descargarse del repo original de DeepSeek (203 GB adicionales).

No se dispone de información sobre el entrenamiento del modelo base (tokens de entrenamiento, composición del dataset, RLHF/DPO) ni sobre si el drafter DSpark se entrenó conjuntamente. La cuantización se realizó con el cuantizador drinkme y el motor patcheado del autor; la precisión del método se evalúa con KLD frente al modelo nativo (0,0158 en su panel, 0,0168 en el panel nativo) y acuerdo top-1 (96,25 % y 96,46 %).

## Capacidades

- Generación de texto, razonamiento y código, con soporte implícito de tareas de matemáticas, conocimiento e instrucciones (IFEval).
- Capacidad de visión: el tower de visión se mantiene y se evalúa en VQA-RAD y SLAKE en inglés.
- Soporte de decodificación especulativa mediante el drafter DSpark para acelerar generación.
- Cumplimiento de instrucciones (IFEval prompt strict 87,6 % / instruction strict 91,6 %).
- Capacidad de razonamiento de código verificable: HumanEval+ 97,0 %/91,5 %, MBPP+ 92,1 %/77,0 %.
- Ventana de contexto larga con needles 3/3 a 8K, 32K, 128K y 256K (contexto de 255.709 tokens con visión activada).
- No incluye explícitamente en la documentación disponible soporte de tool calling, función calling, modos thinking ni capacidades de audio.

## Casos de uso

- **Asistencia a la programación en local sobre dos DGX Spark:** el modelo obtiene 97,0 % en HumanEval+ base y 91,5 % plus, prácticamente idéntico al nativo, lo que permite usarlo como asistente de código en una estación de trabajo con dos nodos GB10 sin acceso a la nube.
- **Atención al cliente con contexto largo:** con 262.144 tokens de ventana y needles 3/3 verificado hasta 255.709 tokens, es adecuado para gestionar conversaciones con historial extenso o documentos de referencia de hasta 128K-256K tokens.
- **Análisis de imágenes médicas de forma local:** VQA-RAD (64,5 %) y SLAKE inglés (66,3 %) igualan al nativo con McNemar p 0,45-1,0, lo que permite ejecutar casos de VQA médica sin enviar datos a servicios externos.
- **Generación de código en pipelines estructurados:** el benchmark `kit_bench.py` sitúa genericón estructurada en 142,9 tok/s y código en 100,5 tok/s, por lo que conviene para pipelines que producen JSON o código en producción en hardware local.
- **Procesamiento batch de documentos largos:** prefill de 1.771-1.878 tok/s a 2K, 8K y 32K sustenta cargas de resumen o clasificación sobre lotes de documentos con 8K-32K tokens.
- **Investigación en cuantización y evaluación:** al ser un pack documentado con KLD, top-1, McNemar y comparación con otros packs, sirve como referencia para reproducir experimentos de cuantización EXL3 sobre DeepSeek V4.1 Flash.
- **Despliegue con decodificación especulativa:** el drafter DSpark incluido permita decodificación a 71,6-77,7 tok/s en profundidades de 8K a 256K con visión activada, adecuado para aplicaciones interactivas.

## Benchmarks y rendimiento

Resultados medidos en dos DGX Spark contra el modelo nativo DeepSeek-V4.1-Flash-1214 (pesos oficiales):

| Metrica | Este pack | Nativo 1214 |
|---|---|---|
| KLD vs nativo, panel propio (nats) | 0,0158 (0,0259) | referencia |
| Acuerdo top-1, panel propio | 96,25 % | referencia |
| KLD vs nativo, panel nativo-1214 | 0,0168 (0,0323) | referencia |
| Acuerdo top-1, panel nativo-1214 | 96,46 % | referencia |
| KLD panel IFEval-reply (300 prompts) | 0,0726 | referencia |
| Perplejidad panel propio / nativo | 1,6974 / 1,5317 | 1,6891 / 1,5188 |
| HumanEval+ (164), base / plus | 97,0 / 91,5 | 97,6 / 92,1 |
| MBPP+ (378), base / plus | 92,1 / 77,0 | 92,1 / 77,5 |
| IFEval (541), prompt strict / instr. strict | 87,6 / 91,6 | 87,3 / 91,4 |
| VQA-RAD (451) accuracy | 64,5 % | 64,5 % |
| SLAKE English (1.061) accuracy | 66,3 % | 66,1 % |
| Decode code / prose / structured (DSpark on) | 100,5 / 54,3 / 142,9 tok/s | no disponible |
| Prefill 2K / 8K / 32K | 1.771 / 1.878 / 1.865 tok/s | no disponible |
| Contexto / needles | 262.144 tokens; 3/3 a 8K-256K (255.709 tokens) con visión; 64K solo texto | no disponible |

Todos los conjuntos pasan: ninguna puntuación se aleja más de 2 problemas del nativo en los mismos ítems (HumanEval+ 1 menos en base y plus, MBPP+ plus 2 menos, IFEval 2 prompts más strict), con McNemar pareado p 0,83-1,0.

Comparativa entre packs 1214 medidos en los mismos paneles:

| Pack | KLD / top-1 panel propio | KLD / top-1 panel nativo | IFEval-reply KLD |
|---|---|---|---|
| Este build (2,80 bpw / 3,10 tok) | 0,0158 / 96,25 % | 0,0168 / 96,46 % | 0,0726 |
| Avifenesh 2.8 bpw (2,794 bpw) | 0,0146 / 96,43 % | 0,0158 / 96,61 % | 0,0711 |
| Mia-AiLab v3 2.9 bpw (2,92 bpw) | 0,0216 / 95,52 % | 0,0225 / 95,83 % | 0,0829 |

## Requisitos de hardware

- **VRAM/memoria unificada:** diseñado para dos NVIDIA DGX Spark con 128 GB de memoria unificada cada uno (GB10); repo de 203,9 GB más 203 GB de shards Engram descargados aparte.
- **Memoria libre tras carga (MemAvailable):** 6/7 GiB cabecera/trabajador tras carga solo texto y 5/6-7 GiB con visión; 4.310/5.618 MiB tras un prompt de 256K con visión activada.
- **GPU recomendadas:** dos NVIDIA DGX Spark (GB10), tensor parallel 2. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- **Cabe en GPU de consumo:** no disponible; requiere hardware GB10 dual o superior para el tamaño del repo (203,9 GB de pesos cuantizados), por lo que no cabe en una RTX 4090 (24 GB) ni en GPUs de consumo estándar.
- **Opciones de despliegue:** vLLM main commit 6e517b15 + parches 0001-0039 + plugin `vllm_exl3_moe`, con la imagen `install.sh` (`dsv41-serve:v6`). El vLLM stock no reconoce el método de cuantización `deepseek_v41_exl3`. Otros motores no han sido probados.
- **Latencia y throughput:** decodificación 100,5 tok/s (código), 54,3 tok/s (prosa), 142,9 tok/s (estructurado) con DSpark activado a 2.000 MHz en ambas GPUs; prefill 1.771-1.878 tok/s a 2K-32K; 71,6-77,7 tok/s de 8K a 256K con visión activada.

## Comparativa con modelos similares

| Modelo | Parametros / cuantizacion | Contexto | KLD (panel propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (DeepSeek-V4.1-Flash-1214 EXL3 2.8bpw) | MoE, 2,80 bpw / 3,10 tok | 262.144 | 0,0158 | MIT | Repo de 203,9 GB, vLLM patcheado |
| Avifenesh 2.8 bpw | MoE, 2,794 bpw | no disponible | 0,0146 | no disponible | Repo HF |
| Mia-AiLab v3 2.9 bpw | MoE, 2,92 bpw | no disponible | 0,0216 | no disponible | Repo HF |
| DeepSeek-V4.1-Flash-1214 nativo | MoE, pesos completos | 1M (según el README del pack) | referencia | MIT (según el pack) | Repo oficial deepseek-ai |

El pack Avifenesh 2.8 bpw es el más cercano al nativo (KLD 7,7 % menor en el panel propio, 5,7 % menor en el nativo, 2,1 % menor en IFEval-reply). Este build es más cercano en matemáticas (0,0123 frente a 0,0139) y en conocimiento en el panel nativo-1214. Mia-AiLab v3 2.9 bpw queda por detrás en KLD pero es más rápido en prefill (25-39 %) y soporta 1M tokens frente a 262.144 de este build.

## Limitaciones y advertencias

- **Cuantización lossy:** la cuantización EXL3 a 2,80 bpw introduce KLD de 0,0158-0,0168 frente al nativo y reduce la perplejidad/ajuste fino; no es equivalente al modelo original en dominios fuera de los paneles evaluados.
- **Contexto limitado:** no soporta 1M tokens, pese a que el modelo nativo lo permite según el README. El contexto máximo es 262.144 tokens.
- **Motor no estándar:** el vLLM stock no reconoce el método de cuantización (`deepseek_v41_exl3`); requiere los parches 0001-0039 y el plugin `vllm_exl3_moe` del repo del autor. Otros motores (llama.cpp, Ollama, TGI) no han sido probados.
- **Dependencia de shards externos:** el repo no incluye los dos shards oficiales de Engram (203 GB); el despliegue necesita descargarlos del repo oficial de DeepSeek en la misma carpeta.
- **Hardware de destino restringido:** el pack está optimizado para dos DGX Spark (GB10); no se documenta aprovechamiento en A100, H100 ni GPUs de consumo.
- **Riesgo de alucinación:** no se documenta una evaluación específica de alucinación en la información disponible; mimo el modelo es una versión cuantizada de un modelo base, hereda los sesgos y riesgos del original.
- **Sesgos e idiomas:** no se especifican sesgos conocidos ni la lista de idiomas soportados en la información disponible.
- **Licencia:** MIT según los metadatos del pack, aunque el repo base de DeepSeek debería verificarse directamente por si su licencia difiere.
- **Fin del decodificado:** 2, 4 y 5 respuestas alcanzaron el límite de 2.048 tokens en la evaluación, lo que puede indicar truncamientos en respuestas largas.

## Enlaces

- Repo del pack: https://huggingface.co/sudoingx/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Variante uncensored (spellbreak): https://huggingface.co/sudoingx/DeepSeek-V4.1-Flash-1214-uncensored-EXL3-2.8bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor y parches vLLM (repo del autor): https://github.com/sudoingX/dgx-spark-deepseek-v41
- Pack alternativo Avifenesh 2.8 bpw: https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Pack alternativo Mia-AiLab v3 2.9 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
