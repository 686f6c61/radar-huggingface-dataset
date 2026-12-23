# nxtlvltech/B-Line-Mini-Inkling-2-Mini-SelfSpec-1Loop-LoRA

## Resumen

B-Line-Mini-Inkling-2-Mini-SelfSpec-1Loop-LoRA es un adaptador LoRA de 30,93 millones de parametros desarrollado por Mark Abass (nxtlvltech) para acelerar la inferencia de thinkingmachines/Inkling-2-Mini mediante decodificacion autoespeculativa de un solo bucle (1-Loop self-speculative decoding). El adaptador permite ejecutar una pasada de borrador (draft) con solo 24 visitas de capa (0,50x de la profundidad objetivo) y verificar despues todos los tokens propuestos en una unica pasada paralela de 3 bucles con los pesos originales congelados, lo que reduce el coste computacional sin introducir sesgo en la distribucion de salida.

El modelo base Inkling-2-Mini es un transformer MoE con dimension oculta d=2304, 128 expertos y una estructura de 24 capas organizadas en Prelude (L0..5), Loop (L6..17, repetido 3 veces) y Coda (L18..23). El adaptador se aplica sobre las 18 capas posteriores al Prelude (L6..23) con rangos LoRA de 64 (proyecciones de atencion), 16 (gate del MLP) y 48 (cabeza selfspec_out_delta). Su relevancia actual radica en que ofrece una aceleracion de hasta 1,38x en eficiencia de visitas de capa con solo 61,89 MB en BF16 (31,05 MB en Q8), pensado para GPUs de 12-16 GB como las Intel Arc B580 y B50.

La licencia Apache-2.0 y el entrenamiento desde cero de los pesos LoRA (sin incluir los pesos del modelo base) facilitan su integracion en pipelines de produccion, siempre que se disponga del modelo base Inkling-2-Mini por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (Prelude L0..5, Loop L6..17 x3, Coda L18..23, d=2304, 128 expertos) |
| Parametros totales | 30.928.896 (30,93 M) en el adaptador LoRA; modelo base no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento uso max_len=512) |
| Tipos de cuantizacion | BF16 (61,89 MB), Q8 (~31,05 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT, 252 tensores) |

## Arquitectura y entrenamiento

El adaptador se integra sobre el modelo base Inkling-2-Mini, que emplea una arquitectura transformer con mezcla de expertos (128 expertos) y una organizacion en tres bloques: Prelude (capas 0 a 5), Loop (capas 6 a 17, ejecutado 3 veces en la verificacion) y Coda (capas 18 a 23). El LoRA se aplica sobre las 18 capas posteriores al Prelude, dejando las capas 0 a 5 intactas para compartir estados al 100%. Los modulos adaptados son attn.wq_du, attn.gate_attn, attn.wk_dv, attn.wv_dv, attn.wo_ud, mlp.gate y mlp.selfspec_out_delta, con rangos de 64, 64, 64, 64, 64, 16 y 48 respectivamente y alpha de 128, 128, 128, 128, 128, 32 y 96.

El entrenamiento se realizo desde cero con lora_B inicializado a cero, sobre 4x Intel Arc Pro B70, 900 actualizaciones, batch efectivo de 8 secuencias y max_len=512, con una division estricta sin contaminacion (0 solapamiento exacto y 0 de 8-gramas con validacion y test). Se dividio en dos etapas: Stage 1 (pasos 1 a 550, lr de 4e-4 a 1,5e-4 coseno) con perdida 0,50 KL + 0,50 TV; y Stage 2 (pasos 551 a 900, lr de 1,5e-4 a 1e-5 coseno) con perdida 0,85 TV + 0,15 KL, calibrada para maximizar la aceptacion acoplada en T=1,0 con top_p=0,95. La innovacion principal es la decodificacion autoespeculativa exacta sin perdida: el borrador ejecuta Prelude -> Loop x1 + LoRA -> Coda (24 visitas de capa) con parada temprana por confianza (conf >= 0,45 y cum_conf >= 0,30) y copia de contexto por n-gramas (min_n=4..8, hasta 15 tokens); la verificacion ejecuta una pasada paralela de 3 bucles con los pesos base congelados y LoRA desactivado, con verificacion greedy exacta o rejection sampling exacto.

## Capacidades

- Generacion de texto autoregresiva mediante el modelo base Inkling-2-Mini (el adaptador no anade capacidades nuevas, solo acelera la decodificacion).
- Decodificacion autoespeculativa exacta sin perdida: borrador de hasta 12 tokens y verificacion paralela en una sola pasada.
- Verificacion greedy exacta (T=0,0) y rejection sampling exacto (T=1,0, top_p=0,95) con 0,0 de desplazamiento en la distribucion.
- Parada temprana por confianza por token y acumulada, mas copia de contexto por n-gramas de hasta 15 tokens.
- Compatibilidad con el modelo base MoE de 128 expertos, sin pesos objetivo adicionales en VRAM.
- Soporte de cuantizacion BF16 y Q8 del adaptador.
- Capacidades de razonamiento, matematicas, codigo y generales heredadas del modelo base (evaluadas en el benchmark de 60 prompts).
- No se documentan capacidades de tool calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Aceleracion de inferencia en GPUs de 12-16 GB: el adaptador ocupa 61,89 MB en BF16 o 31,05 MB en Q8, dejando presupuesto de VRAM libre para la cache KV en tarjetas como Intel Arc B580 y B50, con una eficiencia de visitas de capa de hasta 1,38x en modo greedy.
- Despliegue en produccion con verificacion exacta: al usar rejection sampling exacto con 0,0 de desplazamiento en la distribucion, es adecuado para servicios donde la fidelidad de la salida respecto al modelo base es critica.
- Generacion de codigo y matematicas en entornos con recursos limitados: el benchmark de 60 prompts incluye 15 de razonamiento, 15 de matematicas, 15 de codigo y 15 generales, con aceptacion de borrador del 71,2% en greedy.
- Servicios de chat multi-turno: la copia de contexto por n-gramas (min_n=4..8, hasta 15 tokens) acelera la generacion cuando hay repeticion de fragmentos del prompt, util en conversaciones con contexto compartido.
- Evaluacion e investigacion de decodificacion especulativa: sirve como referencia reproducible para estudiar metodos self-speculative con metricas de aceptacion, eficiencia de visitas de capa y proyeccion en C++ nativo.
- Integracion en pipelines PEFT: al ser un adaptador PEFT estandar con 252 tensores safetensors, se puede cargar y descargar dinamicamente sobre el modelo base sin duplicar pesos.
- Prototipado en hardware Intel Arc: entrenado y evaluado en Intel Arc Pro B70, es adecuado para equipos que trabajan con el stack de Intel y necesitan acelerar modelos MoE en ese hardware.

## Benchmarks y rendimiento

Resultados de destilacion en validacion retenida (100 secuencias, 31.502 tokens):

| Paso | Etapa | Top-1 greedy | Solapamiento T=1,0 | Solapamiento T=1,0 p=0,95 | KL forward | Entropia estudiante (profesor 0,608) |
|---:|---|---:|---:|---:|---:|---:|
| 0 (1-Loop sin adaptar) | Baseline | 60,63% | 55,85% | 54,90% | 1,1342 | 1,646 |
| 150 | Stage 1 | 82,13% | 82,89% | 82,01% | 0,2620 | 0,801 |
| 450 | Stage 1 | 83,15% | 84,14% | 83,31% | 0,2367 | 0,762 |
| 550 | Stage 1 fin | 83,14% | 84,24% | 83,40% | 0,2327 | 0,766 |
| 600 | Stage 2 | 83,39% | 84,64% | 84,10% | 0,2536 | 0,654 |
| 900 (exportado) | Stage 2 mejor | 83,73% (+23,11 pp) | 85,13% (+29,28 pp) | 84,63% (+29,73 pp) | 0,2450 (-78,4%) | 0,640 |

Benchmark en vivo con 60 prompts (15 razonamiento, 15 matematicas, 15 codigo, 15 generales), max_new_tokens=96, max_draft=12, conf_tau=0,45, cum_tau=0,30, max_copy=15, min_n=4..8, en Intel Arc Pro B70. Modo greedy (T=0,0):

| Configuracion | Tokens aceptados/paso (tau) | Tasa aceptacion borrador | k medio borrador | Tasa paso copia (acept./cuota) | PyTorch eager medido | Ideal visitas de capa | Proyeccion C++ nativo (1,10x verify) |
|---|---:|---:|---:|---|---:|---:|---:|
| Stock 3-Loop | 1,000 | — | 0,00 | 0,0% | 2,85 tok/s (1,00x) | 1,00x | 0,91x (ref 1,00x) |
| 1-Loop sin adaptar (LoRA OFF) | 2,227 | 52,5% | 2,34 | 0,0% | 2,77 tok/s (0,97x) | 1,03x | 0,98x |
| 1-Loop + LoRA 30,93M (copia OFF) | 4,543 (+104,0%) | 71,2% | 4,98 | 0,0% | 3,10 tok/s (1,09x) | 1,30x | 1,27x |
| 1-Loop + LoRA 30,93M + copia (<=15) | 4,458 | 69,1% | 4,69 | 5,3% (51,9% / 8,6% tok) | 3,24 tok/s (1,14x) | 1,38x | 1,34x |

El modo sampling (T=1,0, top_p=0,95, rejection sampling exacto) presenta una tabla equivalente en la model card, pero los datos de las filas posteriores a la primera no estan completos en la informacion proporcionada.

## Requisitos de hardware

- VRAM del adaptador: 61,89 MB en BF16 o aproximadamente 31,05 MB en Q8, sobre el modelo base Inkling-2-Mini ya residente en VRAM.
- GPUs objetivo: Intel Arc B580 y B50 (12-16 GB), con entrenamiento y evaluacion realizados en 4x Intel Arc Pro B70.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB con el modelo base cuantizado, dejando margen para la cache KV de contexto largo.
- Opciones de despliegue: PEFT (libreria declarada), safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 2,85 tok/s (Stock 3-Loop), 3,10 tok/s (LoRA sin copia) y 3,24 tok/s (LoRA con copia) en PyTorch eager sobre Intel Arc Pro B70; eficiencia ideal de visitas de capa de hasta 1,38x y proyeccion C++ nativo de 1,34x.
- Nota: el rendimiento medido en PyTorch eager incluye el coste de deconvolucion NVFP4 por LUT en la verificacion por lotes.

## Comparativa con modelos similares

| Modelo | Parametros del adaptador | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B-Line-Mini-Inkling-2-Mini-SelfSpec-1Loop-LoRA | 30,93 M | no disponible | 83,73% Top-1 greedy en validacion; 1,38x ideal visitas de capa | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| mtp.safetensors (sidecar del modelo base) | no disponible (tamano 607 MB) | no disponible | no disponible | no disponible | Referenciado en la model card |
| inkling-selfspec (metodo de Tarun Tomar) | no disponible | no disponible | no disponible | no disponible | Metodo inspirador citado |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no incluye los pesos del modelo base Inkling-2-Mini; es imprescindible descargarlo por separado y su licencia y disponibilidad no estan documentadas en la informacion disponible.
- Los idiomas soportados no estan disponibles; no se puede garantizar cobertura multilingue.
- La longitud de contexto del modelo base no esta documentada; el entrenamiento del adaptador uso max_len=512.
- El rendimiento medido en PyTorch eager (hasta 1,14x) es inferior a la eficiencia ideal de visitas de capa (1,38x) y a la proyeccion en C++ nativo (1,34x), que son estimaciones, no mediciones directas.
- La verificacion con rejection sampling exacto requiere ejecutar los pesos base con LoRA desactivado, lo que implica gestionar el cambio de modo del adaptador en produccion.
- El benchmark en vivo se limita a 60 prompts y max_new_tokens=96; no hay evaluacion a contextos largos ni a otros idiomas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validacion externa de la comunidad.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- La licencia Apache-2.0 cubre los pesos LoRA, pero el uso comercial del modelo base depende de su propia licencia.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini-SelfSpec-1Loop-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Metodo inspirador (inkling-selfspec, Tarun Tomar): no disponible como enlace directo en la informacion proporcionada.
