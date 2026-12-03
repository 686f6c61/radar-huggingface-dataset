# Pratham804/Pratham-LFM2.5-350M-V33.1-Polisher

## Resumen

Pratham-LFM2.5-350M-V33.1-Polisher es un ajuste fino mediante QLoRA del modelo LiquidAI/LFM2.5-350M, desarrollado por el usuario Pratham804. Su proposito es muy concreto: actuar como "pulidor de dictado", es decir, transformar una transcripcion oral en bruto (con muletillas, falsos comienzos, repeticiones y autocorrecciones) en prosa escrita limpia en ingles. No es un modelo de proposito general, sino una herramienta especializada de postprocesado de ASR.

El modelo parte de la arquitectura LFM2.5 de Liquid AI, con 354.483.968 parametros totales (unos 350M), y se distribuye unicamente en formato GGUF cuantizado a Q4_K_M (229,3 MB en un solo archivo). No existe variante FP16 de esta release: el adaptador se entreno sobre una base cuantizada a 4 bits en NF4, se fusiono en una copia FP16 del checkpoint y se cuantizo una sola vez.

Su relevancia radica en que demuestra que un modelo de 350M, ejecutable en CPU a velocidad de portatil (~55 tok/s, 0,84 s por dictado), puede resolver una tarea de limpieza de texto con una calidad medida del 90,7% en un banco de 161 dictados reales. La licencia es la LFM Open License v1.0, que permite redistribucion y uso comercial por debajo de 10 millones de USD de ingresos anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 (modelo base LiquidAI/LFM2.5-350M); incluye proyecciones `q/k/v`, `out_proj`, `w1/w2/w3`, `in_proj` por capa; no dispone de `o_proj` |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada); base de entrenamiento en 4-bit NF4 |
| Idiomas soportados | en (ingles) |
| Licencia | lfm-open-license-v1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (`V33.1-Q4_K_M.gguf`, 229,3 MB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA sobre LiquidAI/LFM2.5-350M. El adaptador LoRA tiene rango r=64 y alpha=128, aplicado sobre las proyecciones `q/k/v`, `out_proj`, `w1/w2/w3` e `in_proj` en todas las capas (la arquitectura no tiene `o_proj`). Supone 24,0M de parametros entrenables y no se entreno la tabla de embeddings. El adaptador se fusiono en una copia FP16 del mismo checkpoint y despues se cuantizo una sola vez a Q4_K_M.

El corpus de entrenamiento consta de 12.570 filas en una sola epoca, de las cuales 2.450 son registros especificos anadidos sobre el corpus de la version V33: familias de enumeracion con edicion minima (recuento con calificador, lista a mitad de frase con clausula final, "send X to A" distributivo, "three things" plano), tokens tecnicos (`.exe`, `.gguf`, versiones, URLs), listas de 8 a 12 elementos y listas con dos puntos ya formateadas que deben mantenerse en linea. Segun el autor, el adaptador QLoRA de 24M supero al adaptador fp32 de 91M de la version anterior en ambos bancos de prueba. El entrenamiento se realizo contra un prompt de sistema fijo que instruye al modelo a corregir gramatica, eliminar muletillas, no anadir hechos, convertir listas de tres o mas elementos en vinetas y separar parrafos por cambio de tema.

## Capacidades

- Reescritura de transcripciones de dictado a prosa escrita limpia en ingles.
- Correccion de gramatica, concordancia, articulos, tiempo verbal, puntuacion y mayusculas.
- Eliminacion de muletillas, falsos comienzos, frases repetidas y autocorrecciones.
- Conversion de enumeraciones de tres o mas elementos en listas con vinetas tras dos puntos.
- Division en parrafos cuando cambia el tema (capacidad limitada, ver limitaciones).
- Capacidad de "no-op" limpio: dejar intacto un texto ya bien formateado.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de vision ni audio; el audio debe transcribirse externamente antes de llamar al modelo.
- Multilingue: solo ingles.

## Casos de uso

- Postprocesado de dictado en aplicaciones de notas de voz: el modelo recibe la transcripcion ASR y devuelve texto limpio; con 0,84 s por dictado en portatil es viable en tiempo real sobre CPU sin GPU.
- Integracion en herramientas de accesibilidad para usuarios que dictan: elimina repeticiones y autocorrecciones tipicas del habla y aplica puntuacion y mayusculas.
- Limpieza de transcripciones de reuniones: convierte el habla informal en actas legibles, aunque los datos numericos y tecnicos deben validarse aparte.
- Preprocesado antes de resumir o indexar: al normalizar la transcripcion se mejora la calidad de pipelines de resumen o busqueda semantica posteriores.
- Generacion de listas de tareas a partir de dictado: convierte enumeraciones habladas ("send X to A, B and C") en listas con vinetas, con calidad medida de 12/12 en el tier `list_inline2`.
- Despliegue en dispositivos de bajos recursos: con 229,3 MB en Q4_K_M cabe en moviles, Raspberry Pi o portatiles sin GPU mediante llama.cpp o llama-server.
- Prototipado rapido de interfaces de voz: permite validar un flujo dictado-a-texto-limpio sin coste de inferencia en nube.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con llama-server, decodificacion greedy y prompt identico:

| Banco | V33 (fp32) | V33.1 (QLoRA) |
|---|---|---|
| tough bench, 161 dictados reales | 143/161 (88,8%), macro 0,82 | 146/161 (90,7%), macro 0,84 |
| tough bench v2, 159 items / 14 tiers | 81/159 (50,9%), macro 0,52 | 85/159 (53,5%), macro 0,55 |

Desglose por tier del tough bench v2 (V33.1):

| Tier | n | Aciertos |
|---|---:|---:|
| restart | 10 | 10 |
| list_inline2 | 12 | 12 |
| question_intent | 8 | 8 |
| clean_noop | 12 | 11 |
| list_bullets | 12 | 10 |
| names_entities | 12 | 8 |
| long_facts | 12 | 6 |
| spoken_punct | 13 | 6 |
| mixed_realism | 10 | 4 |
| numbers_units | 12 | 3 |
| correction | 12 | 3 |
| tech_tokens | 12 | 2 |
| paragraph | 10 | 1 |
| asr_homophone | 12 | 1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la variante publicada; el archivo Q4_K_M de 229,3 MB puede ejecutarse en CPU con RAM minima (del orden de unos cientos de MB para pesos y contexto).
- GPU recomendadas: cualquier GPU consumer con suficiente memoria para el archivo de 229,3 MB; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, en cualquier GPU con al menos ~1 GB de memoria libre; tambien en CPU.
- Opciones de despliegue: llama.cpp / llama-server (metodo usado por el autor para la evaluacion), y por extension cualquier runtime compatible con GGUF (Ollama, etc.). No se documenta soporte de vLLM ni TGI.
- Latencia y throughput medidos: 0,84 s por dictado y ~55 tok/s en un portatil (CPU).
- Parametros de generacion recomendados: greedy o temperatura <= 0,2, ~768 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Pratham-LFM2.5-350M-V33.1-Polisher | 354M | no disponible | GGUF Q4_K_M | LFM Open License v1.0 | Pulido de dictado en ingles |
| LiquidAI/LFM2.5-350M (base) | 350M | no disponible | no disponible | LFM Open License v1.0 | Modelo base de proposito general |
| V33 (version anterior del mismo autor) | 350M | no disponible | no disponible | LFM Open License v1.0 | Misma tarea, adaptador fp32 de 91M |

No se dispone de datos de benchmarks comparativos con otros modelos de pulido de dictado en la informacion proporcionada.

## Limitaciones y advertencias

- Homofonos ASR: solo 1/12 en el tier `asr_homophone`; no corrige *their* por *they're*, solo mayusculas y puntuacion alrededor.
- Numeros y unidades: 3/12; "two hundred and fifty" se convierte en "200.50". La aritmetica hablada queda fuera del alcance de un modelo de 350M.
- Tokens tecnicos: 2/12; nombres de archivo dentro de prosa se corrompen o se convierten en vinetas.
- Parrafos: 1/10; no inserta lineas en blanco entre parrafos.
- Correcciones: 3/12; un "no" aislado se conserva en lugar de resolver la correccion ("monday no tuesday" queda como se dijo).
- Puntuacion hablada: 6/13; comas y guiones bajos dictados se dejan como palabras.
- El autor recomienda explicitamente que numeros, rutas, versiones y correos electronicos se gestionen en una capa determinista alrededor del modelo, no en los pesos.
- Solo ingles; no soporta otros idiomas.
- Riesgo de alucinacion: el prompt de sistema prohibe anadir hechos, pero no hay evaluacion especifica de este riesgo en la informacion disponible.
- Licencia: uso comercial permitido solo por debajo de 10 millones de USD de ingresos anuales; el archivo `LICENSE.txt` acompana al GGUF.
- No esta respaldado ni afiliado a Liquid AI.
- No hay variante FP16 publicada; solo Q4_K_M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pratham804/Pratham-LFM2.5-350M-V33.1-Polisher
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Artefactos y evidencia de benchmarks: https://huggingface.co/Pratham804/v33-artifacts
- Licencia LFM Open License v1.0: incluida como `LICENSE.txt` en el repositorio del modelo
