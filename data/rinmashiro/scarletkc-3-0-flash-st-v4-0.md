# RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0

## Resumen

ScarletKc-3.0-Flash-ST-v4.0 es un ajuste fino (finetune) de tipo LoRA sobre el modelo base ScarletKc/ScarletKc-3.0-Flash, publicado por el usuario RINMASHIRO en Hugging Face. Se trata de una variante orientada a roleplay y narrativa creativa en chino, ingles y japones, con capacidad multimodal de imagen-texto a texto, construida sobre una arquitectura MoE dispersa etiquetada como qwen4_moe. El repositorio ocupa 113,7 GB y los metadatos del Hub declaran 56.823.261.843 parametros totales.

El modelo se presenta como un experimento personal de micro-ajuste de bajo impacto: segun la model card, solo se modificaria una fraccion minima de los parametros (220 matrices de atencion y expertos compartidos, unos 16,22 M sobre 55,98 B, es decir, el 0,0290 %), manteniendo congelados los 256 expertos MoE enrutados, el router, la tabla de embeddings PLE, el codificador visual y la cabeza de decodificacion especulativa MTP. La motivacion declarada es mejorar el estilo narrativo en chino, el control de limites de personaje y el razonamiento multi-nivel para角色扮演 en SillyTavern, sin degradar las capacidades generales del modelo base.

Es relevante ahora porque demuestra un patron de personalizacion muy ligero sobre modelos MoE grandes: adaptar el comportamiento estilistico y conversacional con un coste de entrenamiento minimo, conservando contexto largo, vision y decodificacion especulativa. La licencia declarada es Apache-2.0, aunque el contenido esta marcado como no apto para todos los publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (etiqueta qwen4_moe), multimodal imagen-texto a texto |
| Parametros totales | 56.823.261.843 (metadatos del Hub); la model card cita 55,98 B en el desglose del ajuste |
| Parametros activos | no disponible (la model card no detalla el numero exacto de parametros activos por token) |
| Longitud de contexto | no disponible como cifra oficial; la model card menciona pruebas de recuperacion con 19k tokens |
| Tipos de cuantizacion | BF16 completo en este repo; la model card enlaza un kit GGUF con Q4_K_S, Q4_K_M, Q5_K_M, Q6_K y Q8_0, ademas de mmproj y mtp |
| Idiomas soportados | zh, en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 fragmentos), transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE disperso de la familia qwen4, con capacidad multimodal (pipeline image-text-to-text) y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa. Segun la model card, el modelo base incorpora una tabla de embeddings por capa (Per-Layer Embedding, PLE) de 3-gramas de 20,5 B de parametros, un codificador visual y un router MoE con 256 expertos enrutados. En este finetune esos componentes quedan congelados al 100 %, y 27 de los 33 fragmentos safetensors serian byte a byte identicos al modelo base.

El entrenamiento descrito es un proceso de dos fases: Dual-Scope LoRA SFT seguido de DPO con anclaje de referencia en eventos de divergencia. Solo se actualizan 220 matrices de atencion y expertos compartidos (16,22 M de parametros, 0,0290 % del total). La model card menciona datos de destilacion de conversaciones de SillyTavern, extraccion estructurada de material narrativo para adultos y varios conjuntos publicos de alineacion (LooksJuicy/SillyTavern-Stage-Girls-Zh, IndexTeam/rolein, Congliu/Chinese-DeepSeek-R1-Distill-data-110k-SFT, python_code_instructions_18k_alpaca, WildChat-4.8M). No se especifica el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto narrativo y conversacional en chino, ingles y japones, con enfasis en roleplay y escritura creativa.
- Razonamiento con cuatro niveles de esfuerzo configurables (reasoning_effort: off, low, high, xhigh), con etiquetas think de longitud creciente (de 0 a unos 830 caracteres segun la model card).
- Capacidad multimodal de imagen-texto a texto mediante el codificador visual del modelo base.
- Soporte de contexto largo: la model card reporta pruebas de recuperacion de hechos con 19k tokens.
- Capacidad de codigo en Python, heredada del modelo base, con pruebas unitarias reportadas como superadas.
- Decodificacion especulativa mediante cabeza MTP con vocabulario alineado (mtp-Q8_0 en el kit GGUF).
- Control de limites de personaje y formato de "notas de director" en el bloque de pensamiento.
- Salida opcional con formato de plano/guion cuando se activa mediante instruccion de sistema.
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo esta ajustado especificamente para mantener personajes coherentes en conversaciones multi-turno, con control de limites y sin invadir las decisiones del usuario, gracias a los cuatro niveles de razonamiento configurables.
- Escritura creativa asistida en chino: generacion de narrativa con estilo literario y control de registro, aprovechando el ajuste sobre el modelo base orientado a prosa en chino.
- Simulacion de personajes para videojuegos o experiencias interactivas: la capacidad de mantener estado narrativo y respetar turnos de intervencion lo hace adecuado para dialogos ramificados con contexto largo.
- Analisis de imagenes con descripcion narrativa: al ser un modelo imagen-texto a texto, puede recibir una imagen y generar descripciones o continuaciones narrativas contextualizadas.
- Generacion de codigo Python en tareas auxiliares: conserva la capacidad de codigo del modelo base, segun las pruebas reportadas en la model card, aunque no es su especialidad.
- Prototipado de asistentes multilingues zh/en/ja: el soporte de tres idiomas permite desplegar un mismo modelo para conversaciones en esos idiomas sin cambiar de checkpoint.
- Investigacion sobre micro-ajuste de modelos MoE: el enfoque de LoRA de bajo rango sobre matrices de atencion y expertos compartidos sirve como referencia metodologica reproducible.

## Benchmarks y rendimiento

La model card incluye evaluaciones internas, no benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Evaluacion | Resultado reportado |
|---|---|
| Blind review de 16 preguntas, dos dominios, cuatro vias (literatura y cumplimiento de protocolo) | Ronda 1: 3,89/5,00 (literatura 4,14; prosa 4,03; puesto medio 2,06). Ronda 2: 3,53/5,00 (literatura 3,89; prosa 3,66; puesto medio 2,38; 0 truncamientos) |
| Prueba objetiva multi-turno (96 turnos + decodificacion greedy) | 0 etiquetas think sin cerrar, 0 bloques de pensamiento vacios, 0 repeticiones de cuatro lineas; barra de estado inicial 10/10; aislamiento de memoria 4/4; 0 menus no solicitados; 0 fugas de parentesis en estilo normal 20/20 |
| Conjunto de graduacion ciego (16 turnos de estres) | 16/16 salidas completas; 0 etiquetas think sin cerrar; 0 bloques vacios; 0 bucles de pensamiento; 15/16 sin repeticion en el cuerpo; 14/16 sin contaminacion de menu bajo indicaciones de estres |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: el repo pesa 113,7 GB, por lo que la carga completa en BF16 requiere del orden de 114 GB de VRAM o memoria unificada; no cabe en GPU de consumo individual.
- Cuantizaciones GGUF: la model card enlaza un kit con Q4_K_S, Q4_K_M, Q5_K_M, Q6_K y Q8_0, pensado para reducir el requisito de memoria; no se indican cifras exactas de VRAM por cuantizacion en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita. Por tamano, el BF16 completo requeriria GPUs de clase A100/H100 de 80 GB en configuracion multi-GPU o memoria unificada de gran capacidad.
- Modelos MoE con pocos parametros activos pueden ser viables en GPU de consumo con cuantizacion agresiva y offload, pero la model card no confirma que quepa en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: transformers (con AutoModelForImageTextToText y trust_remote_code), llama.cpp/GGUF mediante el kit enlazado; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v4.0 (este) | 56,8 B (MoE) | no disponible (pruebas a 19k) | Apache-2.0 | Hugging Face, 58 descargas |
| ScarletKc/ScarletKc-3.0-Flash (base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (ancestro) | 35 B (MoE, segun nombre) | no disponible | Apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (ancestro) | 35 B (MoE, segun nombre) | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a la genealogia declarada en la model card; no hay datos de rendimiento comparativo frente a alternativas de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta marcado como not-for-all-audiences y nsfw; la model card declara que no incorpora rechazos moralizantes, por lo que requiere control de uso y cumplimiento legal por parte del operador.
- Sesgos conocidos: no disponible; no se documentan sesgos especificos.
- Riesgo de alucinacion: no se reportan tasas; como modelo de lenguaje generativo, el riesgo existe y no hay evaluaciones de factualidad en la informacion disponible.
- Limitaciones de idioma: solo se declaran zh, en y ja; el comportamiento en otros idiomas no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el contenido generado y el uso en escenarios para adultos quedan bajo responsabilidad del usuario.
- Caveat de produccion: el modelo es un experimento personal con 58 descargas y 0 likes; no hay garantias de mantenimiento ni soporte. Las evaluaciones son internas y no verificadas de forma independiente.
- El ajuste modifica solo el 0,0290 % de los parametros segun la model card; los efectos sobre capacidades generales fuera del dominio de roleplay no estan medidos con benchmarks estandar.
- La model card menciona etiquetas think y requiere activar su parseo en SillyTavern para evitar que las notas internas contaminen el historial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Repositorio relacionado citado en la model card (pesos BF16): https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0
- Kit GGUF citado en la model card: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF
- Adaptador LoRA citado en la model card: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA
- Ancestro Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ancestro sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
