# WaterTechExplained/WaterTech-Qwen3-4B-v2-GGUF

## Resumen

WaterTech-Qwen3-4B-v2-GGUF es un ajuste fino (LoRA en BF16 nativo) del modelo Qwen/Qwen3-4B, publicado por WaterTechExplained, orientado a ingeniería de aguas residuales, hidráulica, reúso con membranas y diagnosis de campo regulatoria. El modelo está empaquetado como un único GGUF en cuantización Q4_K_M (2,38 GiB) y pensado para ejecutarse en local, sin conexión, con un Modelfile de Ollama que fuerza el modo sin razonamiento explícito y la fundamentación numérica estricta.

El problema que aborda es la fabricación de datos en dominios técnicos: los LLM pequeños generalistas inventan límites normativos, dosis químicas o códigos de estándar cuando falta contexto. El autor diseñó el modelo como motor de razonamiento condicionado por RAG (438 fichas verificadas de estándares y procesos, más un enrutador semántico en su web y aplicación Android), y publica una evaluación comparativa frente a Qwen3-4B, Qwen3-1.7B y Qwen3-8B base, midiendo fidelidad numérica y rechazo ante contexto ausente o mal emparejado.

Su relevancia actual radica en que consigue, en el benchmark propio de 192 pruebas en seis idiomas, un 100 % de rechazo correcto en negativos duros y trampas de dominio, por encima incluso del Qwen3-8B base (52,2 %) pese a ocupar 2,38 GiB frente a los ~4,68 GiB del 8B. Es un ejemplo de especialización vertical de bajo coste con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), ajuste fino LoRA en BF16 nativo sobre Qwen/Qwen3-4B |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (artefacto publicado, GGUF monolítico de 2,38 GiB) |
| Idiomas soportados | en, vi, es, ja, zh, ar |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M); SHA-256: 22de7934bf257918c5ef4995112d485716fe7e922ba84d65e27a3cd142a890b5 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y se ajusta mediante LoRA en BF16 nativo. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La arquitectura de base es la de Qwen3 (transformer denso), con la particularidad de que el autor recomienda operar el modelo en modo sin razonamiento explícito (se deshabilitan las etiquetas think mediante un Modelfile entregado en el repositorio) para obtener respuestas rápidas de campo y restricción numérica estricta.

La innovación destacable no está en la arquitectura, sino en el procedimiento de evaluación y en el condicionamiento de dominio: el autor evalúa el modelo sobre 180 casos estratificados (30 por idioma, con 15 contestables, 9 negativos duros fuera de contexto y 6 trampas de dominio mal emparejado, semilla 42) más 12 pruebas de humo multilingües, con decodificación greedy (do_sample=False), prompts idénticos y verificadores automáticos de regex y de valores numéricos. El objetivo explícito es que el modelo use terminología exacta (MLSS, SVI, 7,14 mg CaCO₃/mg NH₄⁺-N, VSR de Van Kleeck, ΔH de Joukowsky, factor de concentración de rechazo CF = 1/(1−R), SBR de 5 fases, QCVN 14/40:2025) y rechace limpiamente cuando falta el estándar, el precio o la especificación de planta.

## Capacidades

- Generación de texto técnico en seis idiomas (inglés, vietnamita, español, japonés, chino simplificado y árabe).
- Razonamiento sobre procesos de tratamiento de aguas residuales: fangos activados, SBR, soplantes Roots, válvulas de descarga, dosis químicas, hidráulica y transitorios de bombeo.
- Grounding numérico estricto: el autor reporta 100,0 % de fidelidad numérica en las 90 preguntas contestables de su benchmark.
- Rechazo antialucinación: 100,0 % en 54 negativos duros y 100,0 % en 36 trampas de emparejamiento de dominio.
- Modo de respuesta rápida sin razonamiento explícito (etiquetas think deshabilitadas vía Modelfile).
- Diálogo multi-turno (tag `conversational` y pipeline `text-generation`).
- Ejecución offline en dispositivo, incluida una aplicación Android del autor que ejecuta variantes de 1,7B y 4B.
- Integración inmediata con Ollama mediante un solo comando y Modelfile propio.
- Soporte de estándares vietnamitas citados en la model card (QCVN 14/40:2025 y su eliminación de Kq/Kf).
- Soporte de tool calling / function calling y de agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de diagnosis en campo sin cobertura: el modelo corre offline en un portátil o móvil con cuantización Q4_K_M de 2,38 GiB y responde consultas de válvulas de descarga, soplantes o dosificación sin depender de red, devolviendo rechazo explícito si la especificación de planta no está en el contexto.
- RAG sobre normativa y fichas de proceso: integrado con las 438 fichas verificadas y el enrutador semántico del autor, el modelo cita límites (por ejemplo QCVN 14/40:2025) solo cuando el fragmento recuperado los contiene, lo que permite construir asistentes normativos auditables.
- Ingeniería de proceso en biorreactores: cálculo y explicación de parámetros como MLSS, SVI, edad de fango o VSR de Van Kleeck, con la restricción de que los números salen del contexto aportado y no de memoria del modelo.
- Hidráulica de impulsión y transitorios: estimación de la sobrepresión por golpe de ariete con la fórmula de Joukowsky (ΔH) a partir de los datos de la tubería y del fluido, útil en formación de operarios y revisión de diseños.
- Reúso y membranas: dimensionamiento de ósmosis inversa con el factor de concentración CF = 1/(1−R) y discusión de incrustación, tarea en la que el modelo evita inventar factores de conversión o presupuestos.
- Atención bilingüe a operadores: gestión de conversaciones en vietnamita, español, inglés, japonés, chino y árabe con un mismo modelo, sin cambiar de pila desplegada.
- Soporte a auditorías de cumplimiento: generación de borradores de expediente indicando qué requisito normativo falta en la documentación, gracias al comportamiento de rechazo controlado ante contexto incompleto.

## Benchmarks y rendimiento

Resultados publicados por el autor en su puerta de 192 pruebas (180 casos estratificados de seis idiomas más 12 pruebas de humo), decodificación greedy en BF16, prompts y verificadores idénticos:

| Modelo | Tamano GGUF Q4_K_M | Smoke (12) | Fidelidad numerica (90) | Falso rechazo (↓ mejor) | Rechazo negativos duros (54) | Rechazo trampas de emparejamiento (36) | Rechazo global antialucinacion (90) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-1.7B (base) | ~1,06 GiB | 10/12 | 97,8 % | 0,0 % | 37,0 % | 11,1 % | 26,7 % |
| WaterTech-Qwen3-1.7B-v3.3 | 1,06 GiB | 12/12 | 100,0 % | 1,1 % | 98,2 % | 97,2 % | 97,8 % |
| Qwen/Qwen3-4B (base) | ~2,38 GiB | 11/12 | 98,9 % | 0,0 % | 63,0 % | 44,4 % | 55,6 % |
| WaterTech-Qwen3-4B-v2 (este modelo) | 2,38 GiB | 12/12 | 100,0 % | 0,0 % | 100,0 % | 100,0 % | 100,0 % |
| Qwen/Qwen3-8B (base) | ~4,68 GiB | 12/12 | 98,9 % | 1,1 % | 61,1 % | 38,9 % | 52,2 % |
| WaterTech-Qwen3-8B-v1 | 4,68 GiB | 12/12 | 100,0 % | 0,0 % | 98,2 % | 100,0 % | 98,9 % |

Desglose por idioma del modelo evaluado (vi, en, es, ja, zh, ar): 100,0 % en fidelidad numérica, 0,0 % de falsos rechazos, 100,0 % en negativos duros, 100,0 % en trampas de emparejamiento y 100,0 % en rechazo global, en los seis idiomas.

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible. El autor cita como caso real que Qwen3-4B base llegó a fabricar el estándar inexistente QCVN 61:2014/BYT ante una pregunta de válvula de descarga de soplante mal emparejada.

## Requisitos de hardware

- Inferencia del GGUF Q4_K_M publicado: 2,38 GiB de pesos (2.497.288.000 bytes), por lo que el consumo realista de VRAM o memoria unificada se sitúa entre 3 y 4 GiB añadiendo caché de contexto y capas de trabajo.
- Cabe con holgura en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070 y RTX 4090; también en iGPU con memoria compartida y en Apple Silicon con 8 GB o más.
- Ejecución en Android: el autor distribuye una aplicación que corre las variantes de 1,7B y 4B en el propio dispositivo.
- Despliegue: Ollama (comando único o Modelfile incluido) y llama.cpp como formato nativo GGUF; vLLM y TGI no se citan en la información disponible (el formato GGUF no es el habitual para estas pilas).
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio en el Hub: 2,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Formato y tamano | Contexto | Rechazo global antialucinacion (benchmark del autor) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| WaterTech-Qwen3-4B-v2 | 4,02 B | GGUF Q4_K_M, 2,38 GiB | no disponible | 100,0 % | Apache 2.0 | Hugging Face, Ollama |
| WaterTech-Qwen3-1.7B-v3.3 | no disponible | GGUF Q4_K_M, 1,06 GiB | no disponible | 97,8 % | no disponible | Hugging Face |
| WaterTech-Qwen3-8B-v1 | no disponible | GGUF Q4_K_M, 4,68 GiB | no disponible | 98,9 % | no disponible | Hugging Face |
| Qwen/Qwen3-4B (base) | ~4 B | BF16 y GGUF, ~2,38 GiB en Q4_K_M | no disponible | 55,6 % | Apache 2.0 (modelo base Qwen3) | Hugging Face, Ollama |
| Qwen/Qwen3-8B (base) | ~8 B | BF16 y GGUF, ~4,68 GiB en Q4_K_M | no disponible | 52,2 % | Apache 2.0 (modelo base Qwen3) | Hugging Face, Ollama |

Frente al 1.7B de la propia familia, el 4B v2 iguala o supera en rechazo global (100 % frente a 97,8 %) y reduce falsos rechazos a 0,0 % (1,1 % en el 1.7B), a cambio de 1,32 GiB adicionales. Frente al 8B v1, rinde mejor en este benchmark con la mitad de peso.

## Limitaciones y advertencias

- El autor lo declara explícitamente: no es un sustituto de libro de texto ni un modelo autónomo; está diseñado para funcionar como motor de razonamiento condicionado por RAG con fichas de estándares y procesos. Sin ese contexto, su utilidad y su seguridad numérica no están garantizadas por la evaluación descrita.
- La evaluación publicada es propia, interna al autor, de 192 pruebas y basada en verificadores automáticos (regex y comparación numérica); no sustituye a evaluaciones independientes ni a benchmarks generales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo residual de alucinación fuera del dominio o fuera de los formatos evaluados; el rechazo del 100 % aplica a preguntas mal emparejadas o sin contexto en el conjunto de prueba del autor.
- Cobertura regulatoria específica de Vietnam (QCVN 14/40:2025); para otras jurisdicciones depende de que las fichas RAG aporten la norma correspondiente.
- La ventana de contexto no está documentada; conviene verificar el valor efectivo antes de desplegar sobre conversaciones largas.
- Estado del artefacto: creado el 28 de diciembre de 2026, 548 descargas y 1 like; se recomienda fijar la huella SHA-256 y validar el comportamiento en el caso de uso concreto antes de producción.
- La licencia Apache 2.0 del modelo no exime de cumplir los términos del modelo base Qwen3 ni de las normas citadas en las fichas de contexto, que no se distribuyen con este repositorio.
- El modo sin razonamiento explícito se activa mediante el Modelfile incluido; usarlo fuera de Ollama puede cambiar el formato de respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-4B-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 1.7B: https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-1.7B-v3.3-GGUF
- Variante 8B: https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-8B-v1-GGUF
- Demo interactiva (Space): https://huggingface.co/spaces/WaterTechExplained/WaterTech-Lab-Demo
- Web Lab y aplicación Android offline: https://watertechexplained.tech/
- Ejecución en Ollama: `ollama run hf.co/WaterTechExplained/WaterTech-Qwen3-4B-v2-GGUF:Q4_K_M`
