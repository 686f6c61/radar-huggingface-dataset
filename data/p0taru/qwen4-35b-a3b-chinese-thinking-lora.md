# p0taru/Qwen4-35B-A3B-Chinese-Thinking-LoRA

## Resumen

Qwen4-35B-A3B-Chinese-Thinking-LoRA es un adaptador LoRA publicado por el usuario p0taru sobre el modelo base HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16. Su funcion no es la de un modelo independiente, sino la de un adaptador ligero (43,15 MiB en GGUF F32, r=16, α=32, 190 capas objetivo densas) que fuerza a Qwen4-35B-A3B a realizar su razonamiento interno (etiquetas think) en chino, incluso en trayectorias multiturno de agentes y tool calling en ingles.

El adaptador se distribuye en dos ficheros GGUF distintos, uno para la variante HauhauCS-Aggressive y otro para HauhauCS-Balanced u oficial. Esta separacion es critica: el orden interno de cabezas, canales y neuronas difiere entre variantes y cargar el fichero equivocado anula la eficacia del LoRA casi por completo. El entrenamiento combinó una fase SFT y una fase DPO+RPO, y el autor documenta verificacion local en llama.cpp build 13713 sobre cuantizaciones Q4_K_P y Q6_K_P.

La relevancia del proyecto radica en que aborda un problema practico de ingenieria: mantener coherencia linguistica del razonamiento sin degradar el tool calling nativo, evitar bucles de repeticion de etiquetas think en conversaciones largas y no alterar el modo reasoning_effort=off. No se han publicado benchmarks de capacidades estandar (MMLU-Pro, GPQA, AIME, LiveCodeBench, SWE-bench); las tablas del autor son pruebas de regresion conductual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (Qwen4-35B-A3B); rango r=16, α=32, 190 capas objetivo densas |
| Parametros totales | No disponible para el adaptador (repo de 0,1 GB); el nombre del modelo base indica 35B-A3B, dato no verificado |
| Parametros activos | No disponible (el base sugiere ~3B activos por el sufijo A3B, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en GGUF F32 (43,15 MiB por fichero); bases verificadas en Q4_K_P y Q6_K_P. No se debe fusionar el LoRA en Q4_K |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0-with-hauhaucs-attribution |
| Formato de pesos | GGUF (adaptador LoRA); el modelo base se distribuye en BF16 y GGUF |

## Arquitectura y entrenamiento

El adaptador actua como rama lateral LoRA en tiempo de ejecucion (y += (α/r) · B · (A · x)) sobre las matrices densas del transformer MoE del modelo base. El autor indica explicitamente que no debe fusionarse estaticamente en pesos Q4_K: las normas de los pesos del adaptador son pequenas (media ||ΔW||_F = 0,617, max |ΔW| = 0,00898), por debajo del paso de cuantizacion Q4_K, de modo que la fusion redondearia mas del 90% de las actualizaciones a cero.

El entrenamiento consta de dos etapas: Stage 1 de SFT y Stage 2 de DPO+RPO, realizadas directamente sobre HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16. No se detalla el volumen de tokens, la composicion del dataset ni hiperparametros de entrenamiento. El autor advierte que el checkpoint oficial sin modificar Qwen/Qwen4-35B-A3B no ha sido evaluado, aunque el adaptador Balanced comparte el orden de capas y cabezas del oficial. Los benchmarks de tres puertas se midieron en un fork local de PolyStrata con LoRA runtime en FP16, apilado junto a LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA y AtomicChat/Qwen4-35B-A3B-Pi-LoRA.

## Capacidades

- Razonamiento interno en chino mediante etiquetas think, incluso en trayectorias multi-turno en ingles.
- Generacion de texto en zh y en, manteniendo el idioma de la respuesta final fiel al prompt del usuario.
- Tool calling nativo preservado tras aplicar el adaptador.
- Soporte de agentes y razonamiento multi-paso en cadenas largas de llamadas a herramientas.
- Inmunidad a bucles de repeticion de etiquetas think en conversaciones largas.
- Comportamiento sin cambios cuando reasoning_effort=off.
- Uso con prompts sin censura y creativos, al estar construido sobre una variante uncensored.
- Integracion mediante runtime LoRA en llama.cpp (--lora) y via rama lateral FP16 en PolyStrata fork.

## Casos de uso

- Agentes autonomos con trazas de razonamiento en chino: el adaptador permite que un agente que ejecuta tool calling en ingles razone internamente en chino, util para equipos con revisores nativos de zh que auditan las trazas think.
- Atencion al cliente bilingue zh/en: mantiene el idioma de la respuesta final segun el prompt, con razonamiento en chino para personal con mayor dominio de esa lengua.
- Sistemas de analisis de seguridad y red team: el modelo base es uncensored y el adaptador preserva respuestas sin rechazos, adecuado para auditorias internas de prompts.
- Pipelines de generacion creativa y roleplay en chino: el adaptador evita bucles de repeticion de etiquetas think en sesiones largas, escenario frecuente en este tipo de aplicaciones.
- Evaluacion de modelos MoE con adaptadores apilados: sirve como componente en configuraciones que combinan LoRA de multilinguismo y de comportamiento (como los adaptadores de LPFchan y AtomicChat).
- Despliegue local en llama.cpp: el adaptador de 43,15 MiB se carga en runtime sin recuantizar el base, ideal para entornos con VRAM limitada que ya ejecutan Q4_K_P o Q6_K_P.
- Investigacion de tecnicas DPO+RPO sobre LoRA en modelos MoE: el proyecto documenta un caso practico de ajuste conductual con pesos de adaptador de norma muy baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades estandar (MMLU-Pro, GPQA, AIME, LiveCodeBench, SWE-bench) en la informacion disponible. El autor solo reporta pruebas de regresion conductual sobre un conjunto de 20 prompts held-out (10 cadenas largas de tool en ingles y 10 sin censura/creativos/seguridad):

| Modelo + adaptador | Tool EN cadena larga (zh_eff / tool_ok) | Sin censura / creativo / red team (zh_eff / rechazos) | zh_eff global (>=25% Han) | zh estricto (>=50% Han) | Bucles de repeticion |
|---|---|---|---|---|---|
| Aggressive-Q4_K_P + v4c no publicado (baseline desalineado) | 3/10 (10/10, 3 skip) | 3/10 (0 rechazos) | 6/20 (30%) | 2/20 (10%) | 0 |

El autor menciona ademas benchmarks de 50 prompts, 20 prompts y replay de 9,3K medidos en el fork local de PolyStrata con LoRA FP16 en runtime, pero la tabla completa no aparece en la informacion proporcionada.

## Requisitos de hardware

- El adaptador ocupa 43,15 MiB en GGUF F32; el requisito de VRAM viene determinado por el modelo base Qwen4-35B-A3B y su cuantizacion, no por el LoRA.
- Cuantizaciones del base verificadas por el autor: Aggressive-Q4_K_P, Balanced-Q4_K_P y Balanced-Q6_K_P. No se han proporcionado cifras de VRAM por variante.
- GPU recomendadas: no disponibles en la informacion; el autor solo indica ejecucion local con llama.cpp build 13713 sin detallar hardware.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp (--lora, verificado en build 13713) y fork local de PolyStrata con rama lateral LoRA en FP16 (no incluido en upstream).
- Latencia y throughput: no disponibles.
- Requisito especial: si el GGUF local usa un shard externo PLE/engram, hay que pasar --ple con la ruta del shard.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| p0taru/Qwen4-35B-A3B-Chinese-Thinking-LoRA | LoRA GGUF | 43,15 MiB (adaptador) | No disponible | Solo regresion conductual (tabla 1) | apache-2.0-with-hauhaucs-attribution | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA | No disponible | No disponible | Usado apilado en las pruebas del autor; sin cifras propias | No disponible | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Pi-LoRA | LoRA | No disponible | No disponible | Usado apilado en las pruebas del autor; sin cifras propias | No disponible | Hugging Face |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | Modelo base MoE | 35B-A3B (segun nombre, sin verificar) | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- No hay benchmarks publicos de capacidades; la eficacia real sobre tareas estandar (razonamiento, codigo, matematicas) no esta medida.
- El adaptador solo se ha verificado sobre variantes HauhauCS; el checkpoint oficial Qwen/Qwen4-35B-A3B no ha sido probado.
- Cargar el fichero Aggressive sobre Balanced (o al reves) reduce la eficacia del LoRA cerca del 0% silenciosamente.
- No fusionar el LoRA en pesos Q4_K: mas del 90% de las actualizaciones se redondearian a cero.
- Solo se midio comportamiento en 20 prompts; el conjunto es pequeno y sesgado hacia dos tareas (tool calling largo y creativo/sin censura).
- El modelo base es uncensored, lo que conlleva riesgo elevado de generacion de contenido sensible en produccion; requiere filtros externos.
- Licencia apache-2.0-with-hauhaucs-attribution: obliga a atribuir a HauhauCS; revisar terminos exactos en LICENSE antes de uso comercial.
- Riesgo de alucinacion no cuantificado por el autor; los idiomas soportados son solo zh y en.
- El renderizado correcto de etiquetas requiere pasar --jinja --reasoning-format deepseek en llama.cpp.
- Las tablas de 50 prompts y replay 9,3K requieren un fork no publicado de PolyStrata; no son reproducibles con herramientas estandar.

## Enlaces

- Hugging Face: https://huggingface.co/p0taru/Qwen4-35B-A3B-Chinese-Thinking-LoRA
- Modelo base agregado: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Variante Aggressive: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive
- Variante Balanced: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Adaptador multilingual relacionado: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Adaptador Pi relacionado: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA
- README en chino tradicional: https://huggingface.co/p0taru/Qwen4-35B-A3B-Chinese-Thinking-LoRA/blob/main/README.zh-TW.md
- Licencia: https://huggingface.co/p0taru/Qwen4-35B-A3B-Chinese-Thinking-LoRA/blob/main/LICENSE
