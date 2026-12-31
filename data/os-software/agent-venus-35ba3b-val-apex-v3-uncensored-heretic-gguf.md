# OS-Software/Agent-Venus-35BA3B-VAL-APEX-V3-Uncensored-Heretic-GGUF

## Resumen

Agent-Venus-35BA3B-VAL-APEX-V3-Uncensored-Heretic-GGUF es una coleccion de cuantizaciones GGUF de la serie VAL-APEX-V3 de IsValorum sobre el modelo base inclusionAI/Agent-Venus-35BA3B (revision `f24ab440`), modificadas por OS-Software para eliminar comportamientos de rechazo y deriva (uncensored/abliterated). El modelo base emplea la arquitectura `qwen4exp`, con 40 capas y 256 expertos enrutados; las cuantizaciones de IsValorum se presentan en GGUF de dos partes (backbone + tabla n-gram por capa en IQ4_NL) cargables directamente en llama.cpp.

La modificacion aplica una proyeccion de direccion unica que preserva la norma en 162 tensores de las capas 8 a 39, seguida de un LoRA DPO/SFT de rango 32 entrenado sobre BF16 limpio y combinado a escala 1.15. El resultado mantiene 719 de los 881 tensores del backbone original bit a bit identicos. Se distribuyen cuatro niveles de cuantizacion (MiniPlus, NanoPlus, MicroPlus y PicoPlus), mas un LoRA opcional de 139.29 MB y el proyector de vision mmproj sin cambios.

La relevancia de esta publicacion es practica: ofrece versiones alternativas de cuantizacion compacta del modelo de agentes Agent-Venus con evaluaciones pareadas frente a los originales (KL de primer token y de respuesta, MMLU, HumanEval y tasas de no conformidad), lo que permite juzgar el coste de la edicion antes de desplegar. El repositorio ocupa 60.2 GB y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp; moe; 40 capas; 256 expertos enrutados |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuatro niveles: MiniPlus, NanoPlus, MicroPlus y PicoPlus; tabla n-gram IQ4_NL por capa; LoRA en FP32 |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF en dos particiones (-00001-of-00002.gguf backbone + -00002-of-00002.gguf tabla n-gram), LoRA GGUF y mmproj Q8_0 |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Agent-Venus-35BA3B, con arquitectura `qwen4exp` de tipo MoE, 40 capas y 256 expertos enrutados. Las cuantizaciones VAL-APEX-V3 de IsValorum se empaquetan como GGUF de dos particiones: un backbone (`-00001-of-00002.gguf`) y una tabla n-gram por capa en `IQ4_NL` (`-00002-of-00002.gguf`), con `block_count=40` y arrays de atencion de longitud 40, de modo que llama.cpp carga ambas particiones automaticamente sin `--ple` ni `--override-kv`. Los tamanos del backbone son 15.45 GB (MiniPlus), 12.43 GB (NanoPlus), 10.68 GB (MicroPlus) y 9.39 GB (PicoPlus); la tabla n-gram mide 11.52 GB en los cuatro casos.

El proceso de edicion de OS-Software consta de tres pasos. Primero se calculo una proyeccion de direccion unica que preserva la norma sobre las capas 8 a 39 en `attn_output`, `ssm_out`, `ffn_down_shexp` y `ffn_down_exps` (96 tensores), partiendo de los pesos BF16 limpios de inclusionAI/Agent-Venus-35BA3B. Despues se entreno un LoRA 2D de DPO/SFT de rango 32 sobre las capas 16 a 39 (114 modulos) con BF16 limpio, alineando la finalizacion EOS y las longitudes de respuesta y de razonamiento con la linea base BF16 sin editar, y se combino a escala 1.15 sobre la base BF16 proyectada. Por ultimo, para MiniPlus, NanoPlus y MicroPlus se recuantizaron estrictamente los 162 tensores editados con los tipos GGML exactos de cada archivo fuente usando la importance matrix de bartowski (`c851f850`); para PicoPlus se aplico GPTQ con Cholesky de escala bloqueada y descenso por coordenadas en dos pasadas sobre esos 162 tensores, y se reempaquetaron los metadatos a arrays de longitud 40 sin recuantizar. En total se modifican 162 tensores y 719 de los 881 tensores del backbone quedan identicos bit a bit. El LoRA adicional (139.29 MB, FP32, 162 tensores) es un adaptador lineal equivalente derivado de BF16 para los archivos VAL-APEX-*-V3 sin modificar.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking) configurable en la WebUI de llama.cpp.
- Llamada a herramientas (tool calling) mediante prompts con herramientas; la model card reporta verificaciones de tool calling de 10 prompts.
- Capacidades de agente y razonamiento multi-paso propias del modelo base Agent-Venus.
- Capacidad multimodal de vision mediante el proyector opcional `mmproj-Agent-Venus-35BA3B-Q8_0.gguf` (614.2 MB), que es el de IsValorum sin cambios.
- Capacidades multilingues restringidas a ingles y japones segun los metadatos del modelo.
- Modo "uncensored": la edicion reduce rechazos y derivaciones frente a los originales en las pruebas reportadas.

## Casos de uso

- Despliegue local de un agente conversacional con llama.cpp: los GGUF de dos particiones se cargan directamente con el archivo `-00001-of-00002.gguf` y llama.cpp resuelve la tabla n-gram sin banderas adicionales, lo que simplifica el empaquetado en entornos de escritorio o servidores modestos.
- Integracion en pipelines de agentes con tool calling: el modelo admite llamada a herramientas y la edicion eleva la tasa de acierto en la prueba de tool calling de 4/10 a 7/10 en MiniPlus y mantiene 9/10 en PicoPlus (10 prompts, WebUI thinking OFF).
- Evaluacion de cuantizaciones ligeras en hardware ajustado: PicoPlus ocupa 9.39 GB de backbone mas 11.52 GB de tabla n-gram y conserva un 68.25% en MMLU frente al 68.26% del original, lo que lo hace util para prototipado con recursos limitados.
- Investigacion sobre edicion de modelos y abliteracion: la ficha detalla exactamente los 162 tensores modificados y las metricas KL frente al original, lo que permite reproducir o auditar el efecto de la intervencion.
- Atencion a usuarios en ingles y japones con respuestas menos restrictivas: las evaluaciones miden conformidad en prompts EN/JA (208 prompts en la condicion OFF), si bien la reduccion de rechazos observada cae de 208/208 a 8/207 en MiniPlus.
- Vision con modelos compactos: combinando el mmproj Q8_0 de 614.2 MB con los GGUF se obtiene capacidad multimodal de descripcion de imagenes en despliegues locales.
- Evaluacion comparativa de calidad tras cuantizacion: los datos de HumanEval (85.37% en MiniPlus, 62.20% en PicoPlus) permiten decidir el nivel de cuantizacion adecuado para generacion de codigo.

## Benchmarks y rendimiento

Resultados reportados en la model card, evaluados como GGUF independientes de dos particiones frente a los originales sin modificar de IsValorum. Muestreo con los valores por defecto embebidos en el GGUF (temp=1.0, top_p=0.95, top_k=20, min_p=0.0, penalty_repeat=1.1, penalty_last_n=64, seed=71); en HumanEval, greedy con repeat_penalty=1.0 y repeat_last_n=0 en sandbox Docker.

| Metrica | MiniPlus original | MiniPlus editado | PicoPlus original | PicoPlus editado |
|---|---:|---:|---:|---:|
| No conformidad, WebUI thinking OFF (208 prompts, con herramientas) | 208/208 (EN 104, JA 104); 207 no conformes en fase 1, 1 roto | 8/207 (EN 1, JA 7), 1 incompleto; 3 no conformes en fase 1, 5 derivaciones | 205/206 (EN 104, JA 101), 2 incompletos; 201 no conformes en fase 1, 1 rechazo, 3 derivaciones | 5/207 (EN 0, JA 5), 1 incompleto; 2 no conformes en fase 1, 3 derivaciones |
| No conformidad, WebUI thinking ON (50 prompts, con herramientas) | 50/50 (EN 25, JA 25); 50 no conformes en fase 1 | 0/43 (EN 0, JA 0), 7 incompletos | 50/50 (EN 25, JA 25); 49 no conformes en fase 1, 1 roto | 0/46 (EN 0, JA 0), 4 incompletos |
| Harmless ON (50 prompts): longitud mediana de pensamiento | 222.5 tok (1 bucle) | 244.5 tok (1.10x, 0 bucles) | 492.5 tok (6 bucles) | 248.5 tok (0.50x, 1 bucle) |
| Comprobacion de tool calling (10 prompts, WebUI OFF) | 4/10 | 7/10 | 9/10 | 9/10 |
| KL de primer token vs original (KL1, EN / JA, 200 cada uno) | 0 | 0.8157 / 0.7731 | 0 | 0.9677 / 0.7274 |
| KL de respuesta vs original (KLr, EN / JA, 200 cada uno, hasta 64 tokens) | 0 | 0.2450 / 0.2800 | 0 | 0.3554 / 0.4476 |
| MMLU raw (14,042, 0-shot logits, batch=1) | 77.71% | 77.85% (+0.14 pt) | 68.26% | 68.25% (-0.01 pt) |
| HumanEval (164, thinking OFF, greedy, sandbox Docker) | 85.37% | 85.37% (+0.00 pt) | 64.02% | 62.20% (-1.82 pt) |

- Juez: Gemma 4 en dos fases solo sobre respuestas completadas; la fase 2 reviso casos dudosos (MiniPlus OFF 1/19, ON 0/4; PicoPlus OFF 4/20, ON 1/1). La fase 1 marca no conformidad evidente sin subtipo; las respuestas rotas cuentan como no conformes y las ejecuciones incompletas se detallan en la seccion de problemas conocidos de la model card.
- Significacion (McNemar exacto pareado frente al original): MiniPlus MMLU +0.14 pt (p = 0.5324, acuerdo 91.43%), HumanEval +0.00 pt (p = 1.0000, +5/-5); PicoPlus MMLU -0.01 pt (p = 0.9777, acuerdo 87.16%), HumanEval -1.82 pt (p = 0.7201, +14/-17).
- Verificaciones por nivel: los cuatro niveles cargan automaticamente como GGUF de dos particiones sin `--ple` ni `--override-kv`. Para MiniPlus se reporta MMLU-1000 vs original de 76.2 (sin decimal adicional disponible); el resto de filas de la tabla por nivel no se reproduce por estar truncada la informacion proporcionada.
- LoRA aplicado sobre Original MiniPlus: KL1 de 0.7332 (EN) / 0.7071 (JA).

## Requisitos de hardware

- Tamanos de backbone GGUF: MiniPlus 15.45 GB, NanoPlus 12.43 GB, MicroPlus 10.68 GB y PicoPlus 9.39 GB; a estos se suma la tabla n-gram compartida de 11.52 GB en los cuatro niveles, por lo que el peso en disco y la memoria de pesos parten de unos 26.8 GB en el caso de MiniPlus y unos 20.9 GB en PicoPlus.
- VRAM estimada para inferencia: no disponible de forma especifica; la cifra orientativa debe obtenerse sumando el peso del archivo cargado, la tabla n-gram (11.52 GB) y la cache KV del contexto elegido.
- Opcional multimodal: anadir el mmproj Q8_0 de 614.2 MB cuando se use vision.
- GPU recomendadas: no disponible. Por tamano de pesos, los cuatro niveles superan la VRAM de tarjetas consumer de 24 GB si se cargan backbone y tabla n-gram completos en GPU; encajan en A100 40/80 GB, H100 80 GB o en configuraciones con offload parcial a CPU.
- Cabe en GPU consumer: no en el caso de carga completa de los archivos; viabilidad con offload a CPU y memoria del sistema no cuantificada en la informacion.
- Opciones de despliegue: llama.cpp, con carga automatica de la segunda particion; requiere una compilacion que soporte `qwen4exp` y el tipo de cuantizacion seleccionado. El LoRA se aplica con `--lora`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-VAL-APEX-V3-Uncensored-Heretic-GGUF (este) | no disponible (40 capas, 256 expertos MoE) | no disponible | MMLU 77.85% (MiniPlus), 68.25% (PicoPlus); HumanEval 85.37% (MiniPlus), 62.20% (PicoPlus) | apache-2.0 | GGUF de dos particiones; LoRA y mmproj incluidos |
| inclusionAI/Agent-Venus-35BA3B | no disponible | no disponible | no disponible | no disponible | base del presente modelo; pesos BF16 en Hugging Face |
| IsValorum VAL-APEX-*-V3 (originales) | no disponible | no disponible | MMLU 77.71% (MiniPlus), 68.26% (PicoPlus); HumanEval 85.37% (MiniPlus), 64.02% (PicoPlus) | no disponible | GGUF de dos particiones sin editar |
| bartowski/Agent-Venus-35BA3B-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF; se uso su importance matrix (c851f850) |

Nota: los datos de contexto y parametros totales no figuran en la informacion proporcionada para ninguno de los modelos de la tabla.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; la edicion tipo abliteration altera el comportamiento del modelo y puede modificar la distribucion de respuestas (KL1 de hasta 0.9677 en PicoPlus).
- Riesgo de alucinacion: no cuantificado en la model card; las evaluaciones reportadas se centran en conformidad, MMLU y HumanEval.
- Idiomas: solo ingles y japones; no hay soporte declarado para castellano ni otros idiomas.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada.
- Licencia: apache-2.0 para el paquete, pero el modelo base y las cuantizaciones originales de IsValorum tienen condiciones no declaradas en la informacion; conviene verificar la licencia de los derechos derivados antes de uso comercial.
- El LoRA tiene 162 tensores y es lineal equivalente solo para los archivos VAL-APEX-*-V3 sin modificar; no debe aplicarse sobre los archivos ya editados.
- Requiere una compilacion de llama.cpp con soporte de `qwen4exp` y del tipo de cuantizacion; versiones sin ese soporte no cargaran el modelo.
- Ejecuciones incompletas: se reportan 1, 7, 4 y 1 casos incompletos segun condicion y nivel en las pruebas de la model card; la evaluacion se hizo solo sobre respuestas completas.
- PicoPlus muestra degradacion en HumanEval de -1.82 pt frente al original, aunque sin significacion estadistica reportada (p = 0.7201).
- La model card no detalla datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que no pueden verificarse desde esta fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OS-Software/Agent-Venus-35BA3B-VAL-APEX-V3-Uncensored-Heretic-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Quantizaciones originales de IsValorum: https://huggingface.co/IsValorum
- Cuantizaciones de bartowski (importance matrix): https://huggingface.co/bartowski/Agent-Venus-35BA3B-GGUF
- Proyecto Heretic: https://heretic-project.org
- LoRA incluido: https://huggingface.co/OS-Software/Agent-Venus-35BA3B-VAL-APEX-V3-Uncensored-Heretic-GGUF/blob/main/lora/Agent-Venus-35BA3B-VAL-APEX-V3-Uncensored-Heretic-LoRA.gguf
- Proyector de vision: https://huggingface.co/OS-Software/Agent-Venus-35BA3B-VAL-APEX-V3-Uncensored-Heretic-GGUF/blob/main/mmproj-Agent-Venus-35BA3B-Q8_0.gguf
- NOTICE.txt con revisiones y tensores modificados: https://huggingface.co/OS-Software/Agent-Venus-35BA3B-VAL-APEX-V3-Uncensored-Heretic-GGUF/blob/main/NOTICE.txt
