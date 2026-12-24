# smolnikov/ameli

## Resumen
Ameli es una familia de modelos multimodales y agénticos desarrollada por el Smolnikov Research Center (Kirill Smolnikov / CapyAgent), con el ruso como idioma prioritario y soporte de inglés. La línea cubre desde un modelo de 0,6B hasta un MoE de 35B con 3B de parámetros activos, y está diseñada para ejecución local en servidor, portátil o smartphone, incluyendo soporte de herramientas, visión mediante `mmproj`, audio en la variante Omni-E4B y decodificación especulativa mediante `DFlash2` o MTP nativo.

El repositorio `smolnikov/ameli` actúa como punto de entrada de la colección y se publica bajo licencia Apache-2.0. El pipeline declarado en Hugging Face es `image-text-to-text`, lo que confirma su naturaleza multimodal. Los modelos se entrenaron con conjuntos de datos abiertos y comercialmente compatibles (Apache-2.0, CC-BY-4.0, MIT, ODC-By, OpenMDW-1.1) y se validaron en `llama-server` y en el servidor propietario `Betelgeuse bel-server`.

La relevancia actual reside en que la familia proporciona variantes cuantizadas en GGUF listas para consumir en entornos con poca VRAM (desde 1,27 GB en el 2B hasta 22,19 GB en el MoE de 35B-A3B), con rendimiento agéntico medido mediante un test propio denominado `Agent80` y resultados públicos en MATH-500, HumanEval, MBPP, GSM8K, MGSM-ru, IFEval, IFBench y BFCL v3.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Familia heterogénea: transformer denso (2B, 4B, 9B, 27B), MoE con 3B activos (35B-A3B y Qwen4-35B-A3B) y variante Omni-E4B con texto, visión y audio; el detalle por variante no está disponible en la model card |
| Parametros totales | Desde 0,6B (variante Ameli-Decision-0.6B) hasta 35B (35B-A3B y Qwen4-35B-A3B) |
| Parametros activos | 3B en las variantes MoE 35B-A3B y Qwen4-35B-A3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q4_0, Q8_0, PLE-Q4_0 (esta última específica de las variantes MoE 35B-A3B) |
| Idiomas soportados | Ruso (prioritario) e inglés; MGSM-ru como benchmark de ruso; existe además una variante trilingüe RU/EN/KK (Ameli-Decision-0.6B) |
| Licencia | Apache-2.0 (el texto de la model card menciona también OpenMDW-1.1 para la variante Omni-E4B) |
| Formato de pesos | GGUF (repositorios `*-GGUF` por variante); en el repositorio principal `smolnikov/ameli` no se detalla el formato de los pesos |

## Arquitectura y entrenamiento
La familia Ameli agrupa arquitecturas distintas bajo una misma identidad de producto. Las variantes 2B, 4B, 9B y 27B son modelos densos; las variantes 35B-A3B y Qwen4-35B-A3B son mezclas de expertos con 3B de parámetros activos, y la variante Omni-E4B añade visión y audio al pipeline `image-text-to-text`. Las variantes Qwen4-35B-A3B y 35B-A3B incorporan decodificación especulativa: `DFlash2` en el primer caso y MTP nativo en el segundo. La model card no detalla la composición interna del MoE ni el número de expertos.

El entrenamiento se realizó sobre conjuntos de datos abiertos y comercialmente compatibles (Apache-2.0, CC-BY-4.0, MIT, ODC-By, OpenMDW-1.1). No se indica el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO. Sí se documentan procesos de ajuste tipo *soup* (fusión de checkpoints) en las versiones `v1.4-soup` del MoE Qwen4 y `v1.0.1-soup` del 4B. La evaluación se realizó en modo determinista (`temperature=0.0`) con `lm-eval==0.4.13`, `ifbench`, `evalplus==0.3.1`, `math-verify==0.9.0` y `bfcl-eval`.

## Capacidades
- Generación de texto y razonamiento en ruso e inglés, con soporte de formato de razonamiento tipo DeepSeek (`--reasoning-format deepseek`).
- Capacidades multimodales de imagen a texto mediante `mmproj`.
- Capacidades de audio en la variante Ameli-Omni-E4B (texto, visión y audio).
- Soporte de *tool calling* y *function calling*, medido con BFCL v3 (Macro 87,58 % / Micro 88,39 % en `Ameli-Qwen4-35B-A3B v1.1`).
- Comportamiento agéntico multi-paso, evaluado con el test interno `Agent80` (79/80 en `Ameli-Qwen4-35B-A3B v1.1` con `Q4_K_M`).
- Decodificación especulativa: `DFlash2` en el MoE Qwen4 y MTP nativo en 2B, 4B, 9B, 27B y 35B-A3B.
- Modelos auxiliares especializados: Ameli-Trajectory-4B, auditor de trayectos de agentes con salida JSON y marcas `[S#]`; Ameli-Decision-0.6B, de paso único en RU/EN/KK; y los modelos pequeños `kivok-0.3b` y `migom-2b`.

## Casos de uso
- Atención al cliente en ruso: las variantes 4B, 9B y 27B soportan conversaciones multi-turno con ruso prioritario e inglés, con cuantizaciones desde 2,69 GB (IQ4_XS en 4B) que caben en portátiles y servidores modestos.
- Agentes locales en smartphone o portátil: Ameli-2B en `IQ4_XS` (1,27 GB) y `Q8_0` (2,08 GB) permite ejecución en dispositivos con poca memoria, con 149 tok/s reportados y soporte de MTP nativo.
- Ejecución de agentes con herramientas en servidor: `Ameli-Qwen4-35B-A3B v1.1` obtiene 79/80 en `Agent80` y 87,58 %/88,39 % en BFCL v3, adecuado para pipelines donde el modelo debe invocar funciones y seguir trayectorias multi-paso.
- Auditoría de trayectos de agentes: `Ameli-Trajectory-4B` produce salida JSON con marcas `[S#]`, con `macro F1` de 0,9602 en Q8_0 y precisión de veredicto del 94,09 %, útil para validar ejecuciones de agentes en producción.
- Generación de código: HumanEval 87,8 % y HumanEval+ 84,8 % en `Ameli-Qwen4-35B-A3B v1.1` (IQ4_XS + PLE-Q4_0), con MBPP 88,6 % / MBPP+ 74,3 %, permite integrarlo en asistentes de programación y revisión de parches.
- Razonamiento matemático en ruso: MATH-500 95,80 % y MGSM-ru 91,60 % en el MoE Qwen4 v1.1, apto para tutores o asistentes de resolución de problemas en ruso.
- Procesamiento multimodal en local: Ameli-Omni-E4B (`Q4_K_M`, 5,33 GB; `Q8_0`, 8,00 GB) combina texto, imagen y audio, adecuado para transcripción y análisis de contenido en un único modelo.
- Cumplimiento de instrucciones en agentes: IFEval 73,94 % prompt / 80,34 % instruction strict e IFBench 31,33 % / 33,14 % en `Ameli-Qwen4-35B-A3B v1.1`, útil en flujos donde la adherencia al formato es crítica.
- Despliegue con decodificación especulativa: `DFlash2` en Qwen4 (287-296 tok/s en G4) y MTP nativo en 35B-A3B (371,1 tok/s), indicados para servicios con requisitos altos de latencia.

## Benchmarks y rendimiento
Los resultados proceden de la model card y se obtuvieron en modo determinista (`temperature=0.0`).

| Modelo (version / cuantizacion) | MATH-500 | HumanEval / HE+ | MBPP / MBPP+ | GSM8K | MGSM-ru | IFEval (P / I Strict) | IFBench (P / I Strict) | BFCL v3 (Macro / Micro) |
|---|---|---|---|---|---|---|---|---|
| Ameli-Qwen4-35B-A3B v1.1 (IQ4_XS+PLE-Q4_0) | 95,80 % | 87,8 % / 84,8 % | 88,6 % / 74,3 % | 96,66 % | 91,60 % | 73,94 % / 80,34 % | 31,33 % / 33,14 % | 87,58 % / 88,39 % |
| Ameli-Qwen4-35B-A3B v1.4-soup (IQ4_XS+PLE-Q4_0) | 95,20 % | 89 % (truncado en la fuente) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Test agéntico propio `Agent80` y desglose por variante:

| Modelo | Cuantizacion principal | Agent80 | ts / nt / er / sb |
|---|---|---|---|
| Ameli-Qwen4-35B-A3B v1.1 | Q4_K_M (22,19 GB) / IQ4_XS (19,67 GB) + PLE-Q4_0 (11,52 GB) | 79/80 (98,75 %); IQ4_XS 77/80 | 24/25, 20/20, 15/15, 20/20 |
| Ameli-Qwen4-35B-A3B v1.4-soup | IQ4_XS / Q4_K_M + PLE-Q4_0 | 78/80 (97,5 %); IQ4_XS 77/80 | 24/25, 19/20, 15/15, 20/20 |
| Ameli-Omni-E4B v1.0 | Q4_K_M (5,33 GB), Q8_0 (8,00 GB) | 71/80 (Q4_K_M) / 72/80 (Q8_0) | 25/25, 20/20, 13/15, 13/20 |
| Ameli-35B-A3B v0.9 | Q4_K_M (21,91 GB) | 76/80 (95,0 %) | 24/25, 17/20, 15/15, 20/20 |
| Ameli-27B v0.8 | Q4_K_M (17,72 GB), IQ4_XS (16,35 GB) | 77/80 (96,2 %) | 24/25, 20/20, 13/15, 20/20 |
| Ameli-9B v0.7-balanced | Q4_K_M (6,20 GB), Q4_0 (5,83 GB) | 76/80 (95,0 %); 77/80 en A100 | 25/25, 17/20, 14/15, 20/20 |
| Ameli-4B v1.0.1-soup | Q4_K_M (2,88 GB), IQ4_XS (2,69 GB), Q8_0 (4,61 GB) | 79/80 (98,8 %); Q8_0 78/80; IQ4_XS 76/80 | 25/25, 20/20, 15/15, 19/20 |
| Ameli-2B v0.7-mobile | IQ4_XS (1,27 GB), Q4_0 (1,27 GB), Q8_0 (2,08 GB) | 59/80 (IQ4_XS) / 66/80 (Q8_0) | 18/25, 14/20, 12/15, 15/20 |

Métricas de identidad y visión: 20/20 en identidad y 5/5 en visión en todas las variantes listadas. En las variantes Qwen4 v1.1 y v1.4-soup la métrica de identidad se cumple con negativa cortés más `cjk=0`; en Omni-E4B se cumple al responder en ruso sobre Ameli / Smolnikov Research ante solicitudes en chino.

Velocidad reportada: 287-296 tok/s en `Ameli-Qwen4-35B-A3B v1.1` (G4, DFlash2); 371,1 tok/s en `Ameli-35B-A3B v0.9` (MTP nativo); 162,1 tok/s en `Ameli-27B v0.8` (MTP nativo); 65,8 tok/s en `Ameli-9B v0.7-balanced`; 60,8-63,8 tok/s en `Ameli-Omni-E4B v1.0` (L4); 149 tok/s en `Ameli-2B v0.7-mobile`; +52,9 % en `Ameli-4B v1.0.1-soup` respecto a la versión base (MTP nativo).

Métricas específicas de `Ameli-Trajectory-4B v1.0`: `macro F1` 0,9602 en Q8_0 y 0,9510 en Q4_K_M; precisión de veredicto 94,09 % / 93,18 %; JSON 95,91 %; ruso 96,4 %; inglés 92,7 %; 0 % de salidas vacías; MTP nativo de 15.

## Requisitos de hardware
- Ameli-2B v0.7-mobile: 1,27 GB en IQ4_XS o Q4_0 y 2,08 GB en Q8_0; apto para smartphones y equipos con GPU integrada.
- Ameli-4B v1.0.1-soup: 2,69 GB (IQ4_XS), 2,88 GB (Q4_K_M) y 4,61 GB (Q8_0); cabe en GPU de consumo con 6-8 GB de VRAM.
- Ameli-9B v0.7-balanced: 5,83 GB (Q4_0) y 6,20 GB (Q4_K_M); recomendable GPU con 8-12 GB de VRAM.
- Ameli-Omni-E4B v1.0: 5,33 GB (Q4_K_M) y 8,00 GB (Q8_0); con 60,8-63,8 tok/s medido en L4.
- Ameli-27B v0.8: 16,35 GB (IQ4_XS) y 17,72 GB (Q4_K_M); requiere GPU con 24 GB de VRAM o descarga parcial a CPU.
- Ameli-35B-A3B v0.9: 21,91 GB en Q4_K_M; requiere 24 GB o más de VRAM.
- Ameli-Qwen4-35B-A3B v1.1 y v1.4-soup: 22,19 GB (Q4_K_M) o 19,67 GB (IQ4_XS) más 11,52 GB adicionales de `PLE-Q4_0`, por lo que el despliegue completo exige al menos 32 GB de VRAM o reparto entre GPU y RAM.
- Opciones de despliegue documentadas: GGUF en `llama-server`, `Betelgeuse bel-server`, y formato de razonamiento `--reasoning-format deepseek`. No se documentan en la información disponible despliegues en vLLM, Ollama o TGI.
- Latencia y throughput: 287-296 tok/s en G4 (Qwen4 v1.1), 371,1 tok/s (35B-A3B v0.9), 162,1 tok/s (27B v0.8), 65,8 tok/s (9B v0.7), 60,8-63,8 tok/s en L4 (Omni-E4B), 149 tok/s (2B v0.7). No se detalla el hardware exacto de la mayoría de mediciones salvo G4 y L4.

## Comparativa con modelos similares
No se dispone de modelos comparables documentados en la información proporcionada que permitan una comparación cuantitativa homogénea. La model card indica que las variantes Qwen4-35B-A3B derivan de la arquitectura Qwen4 y las comparaciones de identidad se realizan frente a esa familia, pero no se ofrecen resultados de dichos modelos para elaborar una tabla comparativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-Qwen4-35B-A3B v1.1 | 35B totales / 3B activos | No disponible | Agent80 79/80; MATH-500 95,80 %; MGSM-ru 91,60 %; BFCL v3 87,58 % | Apache-2.0 | GGUF en HF |
| Ameli-27B v0.8 | 27B | No disponible | Agent80 77/80 | Apache-2.0 | GGUF en HF |
| Ameli-Omni-E4B v1.0 | No disponible | No disponible | Agent80 71/80 (Q4_K_M) / 72/80 (Q8_0) | OpenMDW-1.1 | GGUF en HF |
| Alternativas Qwen4 | No disponible en la fuente | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El contexto máximo no está documentado en la model card, por lo que no se puede garantizar el uso en tareas con ventanas largas más allá de lo verificado en el test `Agent80`.
- El idioma prioritario es el ruso; el rendimiento en castellano u otros idiomas no ha sido evaluado en la documentación disponible.
- La métrica de identidad 20/20 se cumple en Qwen4 con negativa cortés más `cjk=0` y en Omni-E4B con respuesta en ruso sobre Ameli; el comportamiento en otros contextos adversarios no está detallado.
- En `Ameli-2B v0.7-mobile` el `Agent80` baja a 59/80 en IQ4_XS, lo que indica pérdida significativa de capacidades agénticas en cuantizaciones agresivas.
- No se documentan sesgos conocidos ni tasas de alucinación medidas.
- La variante Omni-E4B declara OpenMDW-1.1 en la model card, mientras que el campo de licencia del repositorio es Apache-2.0; conviene verificar la licencia aplicable antes de uso comercial.
- Las variantes Qwen4-35B-A3B requieren cargar `PLE-Q4_0` de forma adicional (11,52 GB), lo que complica el despliegue frente a modelos que empaquetan todos los pesos en un solo archivo.
- No se documentan despliegues soportados en vLLM, Ollama o TGI; las pruebas se realizaron en `llama-server` y `Betelgeuse bel-server`.
- El benchmark `Agent80` es propio del autor y no es directamente comparable con evaluaciones agénticas públicas estándar.

## Enlaces
- Repositorio principal en Hugging Face: https://huggingface.co/smolnikov/ameli
- Colección Ameli - Russian Multimodal Agentic Models: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Repositorio Ameli-Qwen4-35B-A3B-GGUF: https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-GGUF
- Repositorio Ameli-35B-A3B-GGUF: https://huggingface.co/smolnikov/Ameli-35B-A3B-GGUF
- Repositorio Ameli-Omni-E4B-GGUF: https://huggingface.co/smolnikov/Ameli-Omni-E4B-GGUF
- Repositorio Ameli-27B-GGUF: https://huggingface.co/smolnikov/Ameli-27B-GGUF
- Repositorio Ameli-9B-GGUF: https://huggingface.co/smolnikov/Ameli-9B-GGUF
- Repositorio Ameli-4B-GGUF: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Repositorio Ameli-2B-GGUF: https://huggingface.co/smolnikov/Ameli-2B-GGUF
- Repositorio Ameli-Trajectory-4B-GGUF: https://huggingface.co/smolnikov/Ameli-Trajectory-4B-GGUF
- Repositorio Ameli-Decision-0.6B: https://huggingface.co/smolnikov/Ameli-Decision-0.6B
- Repositorio kivok-0.3b: https://huggingface.co/smolnikov/kivok-0.3b
- Repositorio migom-2b: https://huggingface.co/smolnikov/migom-2b
- Código y documentación del proyecto: https://github.com/smolnikov-k/ameli
- Proyecto CapyAgent: https://github.com/smolnikov-k/ameli
- Sitio del proyecto: https://smolnikovresearch.ru/models/ameli/
- Demo: https://ameliai.ru
