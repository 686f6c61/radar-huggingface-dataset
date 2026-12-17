# omkardamame/Qwen4-35B-A3B-DFlash2-v2

## Resumen

Qwen4-35B-A3B-DFlash2-v2 es un modelo borrador (draft model) de decodificacion especulativa DFlash 2, publicado por el usuario omkardamame, pensado para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B. No es un modelo generativo autonomo: se acopla a un checkpoint objetivo (por ejemplo, Qwen4-35B-A3B-RadixArk-NVFP4-Basalt) mediante el runtime Basalt v0.8.0+ y propone tokens que el modelo grande verifica, de modo que la salida final es 100 % sin perdidas respecto al objetivo.

El borrador tiene 5 capas en BF16 y 395.158.784 parametros segun los metadatos del Hub, lo que lo hace muy ligero frente al objetivo MoE de 35B con 3B activos. La version v2 amplia el corpus de entrenamiento a 1.445 documentos reales on-policy (7,47M tokens) procedentes de OpenCoder, OpenCodeInstruct, SWE-smith, LongBench-v2, Glaive function calling y transcripciones de agentes de codigo, e incorpora una mezcla WiSE-FT 55/45 entre el checkpoint fine-tuned y un merge TIES comunitario de cuatro vias.

Su relevancia actual radica en que permite ejecutar un objetivo de 35B con contexto elastico de hasta 573.440 tokens en una GPU de consumo de 16 GB (RTX 5070 Ti), con ganancias medidas de +3,9 a +5,3 tokens/s de media y hasta +21 puntos en tareas de codigo y razonamiento mixto respecto a la version v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DFlash 2, 5 capas, pesos BF16 |
| Parametros totales | 395.158.784 (metadatos del Hub) |
| Parametros activos | No aplica (el modelo objetivo Qwen4-35B-A3B es MoE con 3B activos; el borrador no es MoE) |
| Longitud de contexto | Hasta 573.440 tokens con KV int8 elastico en Basalt v0.8.0; validado a 0, 262K y 524K |
| Tipos de cuantizacion | BF16 nativo; alineado a Q8_0 en el runtime Basalt; compatible con packs NVFP4 del objetivo |
| Idiomas soportados | No disponible (heredados del objetivo Qwen4-35B-A3B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,8 GB) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo de 5 capas que opera junto a un objetivo Qwen4-35B-A3B. En cada ronda propone varios tokens candidatos (spec=8, suffix-draft=2 en la configuracion medida) que el modelo objetivo verifica en paralelo; al ser verificacion exacta, la distribucion de salida no se altera y la aceleracion es sin perdidas. El borrador se integra mediante `convert.py --drafter` o `dflash2_attach.py` de Basalt v0.8.0+ y requiere que el pack del objetivo incluya `head_i8` y la shortlist de borrador `qwen4-mtp.txt` de 24K.

El entrenamiento de v2 usa 1.445 documentos reales on-policy (7,47M tokens) sin plantillas sinteticas: OpenCoder-LLM/opc-sft-stage2 y nvidia/OpenCodeInstruct para Python de sistemas, redes, asincronia y arquitectura; SWE-bench/SWE-smith para parches reales de repositorios y ediciones multi-archivo; zai-org/LongBench-v2 para documentos de contexto largo de 12K-24K tokens; glaiveai/glaive-function-calling-v2 y tareas BFCL de tool calling; y transcripciones reales de agentes de codigo multi-turno. La captura de profesor se hizo en BF16 a GPU completa con 5 taps ([19, 23, 27, 31, 35]) y top-32 de logits del profesor sobre Qwen/Qwen4-35B-A3B, con `kl_temp=1.00` calibrado para el umbral de aceptacion acumulada de Basalt v0.8.0 y regularizacion RoPE con desplazamiento log-uniforme de posiciones entre 16K y 560K. La validacion held-out autoregresiva con `greedy_path()` a 0, 262K y 524K contexto reporta una ganancia media de +0,20 tokens por ronda en 11 dominios frente al warm-start del merge TIES de cuatro vias. El blend final es 55 % checkpoint fine-tuned con EMA y 45 % merge TIES comunitario, con `fc.weight` y `hidden_norm.weight` congelados para alinear exactamente el hidden state del objetivo.

## Capacidades

- Decodificacion especulativa sin perdidas sobre Qwen4-35B-A3B: acelera la generacion del objetivo sin modificar su calidad.
- Soporte de contexto largo: validado a 0, 262K y 524K tokens, con KV int8 elastico hasta 573.440 tokens en Basalt v0.8.0.
- Tool calling y function calling: entrenado con Glaive function calling v2 y tareas BFCL; 97/120 (80,8 %) en BFCL v4 con N=120 y decodificacion greedy.
- Agentes de codigo multi-turno: entrenado con transcripciones reales de agentes y parches de SWE-smith.
- Edicion de codigo y razonamiento mixto: mejoras medidas de +10,0 y +21,0 puntos respectivamente frente a v1.
- Capacidad de vision dinamica heredada del objetivo: prueba de 12 MP (4000x3000) superada en 7,5 s con 15.660 MiB de VRAM.
- Needle-in-a-haystack a 556,3K tokens: superado en 58,7 s con 15.658 MiB de VRAM y 0 OOM.
- No dispone de modo thinking propio ni de capacidades de audio; estas dependen del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion sobre Qwen4-35B-A3B: acoplar el borrador al pack NVFP4 del objetivo con Basalt v0.8.0+ para elevar el throughput de 374,95 a 378,80 tokens/s en la media de 6 tareas y de 359,62 a 364,89 tokens/s en la media de 7 tareas (incluyendo 512K), sin alterar la calidad de salida.
- Agentes de codigo con contexto largo: el borrador mantiene 281,4 tokens/s a 530K tokens de contexto (frente a 267,7 de v1), lo que permite sesiones de edicion de repositorios completos con historial extenso en una GPU de 16 GB.
- Edicion de codigo en pipelines de CI/CD: con 468,9 tokens/s en tareas de edicion de codigo y tool calling BFCL verificado, es adecuado para generar parches multi-archivo y llamadas a herramientas en flujos automatizados.
- Asistentes de sistemas y redes en Python: el corpus de OpenCoder y OpenCodeInstruct cubre asincronia, redes y arquitectura, con 421,8 tokens/s en tareas de codigo de sistemas, lo que reduce la latencia en asistentes interactivos de desarrollo.
- Razonamiento mixto de codigo y texto: la mejora de +21,0 puntos en la tarea de razonamiento mixto lo hace util para tareas que alternan analisis y generacion de codigo en un mismo turno.
- Despliegue en estaciones de trabajo con GPU de consumo: con 15.658-15.660 MiB de VRAM en las pruebas de 556,3K tokens y vision de 12 MP, cabe en una RTX 5070 Ti de 16 GB con 30 GiB de DDR5 y sin swap.
- Recuperacion sobre documentos extensos: el needle-in-a-haystack a 556,3K tokens en 58,7 s permite consultas sobre corpus muy largos con latencia controlada.
- Evaluacion comparativa de borradores: sirve como referencia para medir ganancias de decodificacion especulativa frente a v1 en entornos con control de ruido (A/B/A con dispersion <0,5 %).

## Benchmarks y rendimiento

Mediciones en RTX 5070 Ti 16 GB, Basalt v0.8.0, KV int8 de 573K, sin perdidas, con A/B/A intercalado y dispersion de control <0,5 %:

| Borrador (Basalt v0.8.0, Q8_0 alineado) | Media 6 tareas | Media 7 tareas (incl. 512K) | Agente multi-herramienta | Codigo de sistemas | Edicion de codigo | Razonamiento mixto | Contexto 128K (159K) | Contexto 256K (325K) | Contexto 512K (530K) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-DFlash2-v1 | 374,95 tok/s | 359,62 tok/s | 398,2 | 408,1 | 458,9 | 298,0 | 338,5 | 348,1 | 267,7 |
| Qwen4-35B-A3B-DFlash2-v2 (este repo) | 378,80 tok/s (+3,9) | 364,89 tok/s (+5,3) | 399,8 | 421,8 (+13,7) | 468,9 (+10,0) | 319,0 (+21,0) | 350,1 (+11,6) | 313,2 | 281,4 (+13,7) |

Puertas de verificacion sin perdidas:

| Prueba | Resultado |
|---|---|
| BFCL v4 (N=120, greedy) | 97/120 (80,8 %) a 528,2 tok/s; shootout controlado 98/120 (81,7 %); v1 con Basalt v0.6.2: 95/120; v1 con Basalt v0.8.0: 96/120 |
| Needle-in-a-haystack a 556,3K tokens | PASS en 58,7 s, 15.658 MiB VRAM, 0 OOM |
| Vision dinamica de 12 MP (4000x3000) | PASS en 7,5 s, 15.660 MiB VRAM, 0 OOM |

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador pesa 0,8 GB en BF16; en las pruebas completas con el objetivo NVFP4 y KV int8 de 573K se usaron 15.658-15.660 MiB de VRAM.
- GPU recomendadas: RTX 5070 Ti 16 GB verificada; el objetivo Qwen4-35B-A3B en NVFP4 y el borrador alineado a Q8_0 caben en GPUs de consumo de 16 GB con 30 GiB de RAM del sistema (DDR5 en la configuracion medida). GPUs de datacenter (A100, H100) no estan documentadas en la informacion disponible.
- Cabe en GPU de consumo: si, verificado en RTX 5070 Ti 16 GB con relojes de fabrica y sin swap.
- Opciones de despliegue: Basalt v0.8.0+ (obligatorio para el flujo DFlash 2 documentado, con `convert.py --drafter` o `dflash2_attach.py`); cualquier runtime DFlash 2 compatible segun la model card. vLLM, llama.cpp, Ollama y TGI no estan documentados para este borrador.
- Latencia y throughput estimados: 378,80 tokens/s de media en 6 tareas, 364,89 tokens/s incluyendo 512K, 528,2 tokens/s en BFCL v4; 58,7 s para needle-in-a-haystack a 556,3K tokens y 7,5 s para vision de 12 MP.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-v2 (este repo) | Borrador DFlash 2 | 395.158.784 | Hasta 573.440 tokens (KV int8) | 378,80 tok/s (6 tareas); BFCL v4 97/120 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen4-35B-A3B-DFlash2-v1 | Borrador DFlash 2 | No disponible | Hasta 573.440 tokens (mismas pruebas) | 374,95 tok/s (6 tareas); BFCL v4 96/120 con Basalt v0.8.0 | Apache 2.0 (segun repo) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador DFlash 2 (upstream) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B-DFlash2 | Borrador DFlash 2 (base de finetune) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un checkpoint objetivo Qwen4-35B-A3B y un runtime DFlash 2 (Basalt v0.8.0+ en el flujo documentado). Sin el objetivo no genera texto.
- Las ganancias dependen de la configuracion del runtime: `head_i8`, shortlist `qwen4-mtp.txt` de 24K, Q8_0 alineado, KV int8 elastico y spec=8 con suffix-draft=2. Otras configuraciones pueden reducir la aceleracion.
- En contexto de 256K (325K tokens) el rendimiento baja respecto a v1 (313,2 frente a 348,1 tokens/s); la mejora no es uniforme en todos los tramos de contexto.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue creado y actualizado el 17 de diciembre de 2026; no hay validacion independiente de terceros.
- Los datos de benchmarks provienen exclusivamente de la model card del autor, medidos en una unica RTX 5070 Ti 16 GB; no se han reproducido de forma independiente.
- Idiomas soportados no disponibles: la cobertura multilingue depende del objetivo Qwen4-35B-A3B y no se documenta para el borrador.
- Riesgo de alucinacion: al ser verificacion exacta, la salida coincide con la del objetivo; el riesgo residual es el del propio modelo objetivo, no el del borrador.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las licencias de los modelos base y de los datasets de entrenamiento citados (OpenCoder, OpenCodeInstruct, SWE-smith, LongBench-v2, Glaive function calling v2).
- El repo ocupa 0,8 GB y los pesos son BF16; el despliegue completo con el objetivo NVFP4 exige el pack `.basalt` correspondiente, no solo el borrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v2
- Version anterior: https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v1
- Objetivo NVFP4 Basalt: https://huggingface.co/omkardamame/Qwen4-35B-A3B-RadixArk-NVFP4-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- Modelo base RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base dari-ai: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Modelo base incoai: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo base quant-mind: https://huggingface.co/quant-mind/Qwen4-35B-A3B-Dflash2-Uncensored-Agent
- Modelo base Blackfrost-AI: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Modelo objetivo Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
