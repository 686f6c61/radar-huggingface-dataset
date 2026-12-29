# Xylolabs/Agent-Venus-35BA3B-EXL3-4.0bpw

## Resumen

Agent-Venus-35BA3B-EXL3-4.0bpw es una cuantización en formato EXL3 (ExLlamaV3) a 4,0 bits por peso del modelo inclusionAI/Agent-Venus-35BA3B, preparada por Xylolabs para su uso en TabbyAPI. El modelo original es un agente multimodal de tipo mixture-of-experts (MoE) desarrollado por el Venus Team de Ant Group, orientado a tareas que implican uso de herramientas, manejo de archivos, navegadores y aplicaciones de escritorio. Esta versión cuantizada conserva la torre de visión y la cabeza MTP del modelo original.

La relevancia de esta ficha radica en que reduce el requisito de memoria hasta los 20,55 GB en tarjeta GPU, lo que permite ejecutar un MoE de 35.000 millones de parámetros totales (3.000 millones activos) con 32.768 tokens de contexto en una GPU de 24 GB. Concretamente, el autor reporta 20,3 GiB de uso de VRAM a 32.768 tokens de contexto y 159 tokens por segundo en una NVIDIA H200, con una divergencia KL media de 0,0937 frente al modelo BF16 original.

El modelo se distribuye bajo licencia Apache-2.0, igual que el modelo base, y soporta inglés y chino. Los pesos están en formato EXL3 (safetensors), con una tabla de n-gramas de 20,8 GB que se lee desde disco y no ocupa VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), familia qwen4_moe; multimodal con torre de visión (image-text-to-text) |
| Parametros totales | 35B en el modelo base (10.265.124.480 según metadatos de pesos del Hub para la versión cuantizada) |
| Parametros activos | 3B (según el sufijo A3B del nombre y la model card del base) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de TabbyAPI) |
| Tipos de cuantizacion | EXL3 4.0 bpw (exl3, 4-bit); el autor publica además GGUF en Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS e IQ2_M |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base Agent-Venus-35BA3B pertenece a la familia Qwen4 MoE y adopta una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. Es multimodal: el pipeline declarado es image-text-to-text y esta cuantización incluye la torre de visión, según el autor. También conserva la cabeza MTP (multi-token prediction) del modelo original. La model card del cuantizador menciona la colaboración del Venus Team de Ant Group y un informe técnico (arXiv:2612.39625) que detalla el entrenamiento, aunque la información disponible no desglosa el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

El proceso de cuantización es de ExLlamaV3 con EXL3 a 4,0 bits por peso, manteniendo torre de visión y MTP. El autor publica una tabla de fidelidad frente a BF16 medida como divergencia KL media en ocho textos, junto con métricas de llamadas a herramientas y respuestas propias. En esta versión, la tabla reporta un KL medio de 0,0937, una tasa de llamadas a herramientas de 0,3593, una tasa de respuestas propias de 0,0519 y un top-1 del 91,32 %. Existe una tabla de n-gramas de 20,8 GB que se lee desde disco y no consume VRAM; el autor recomienda SSD para reducir latencia.

## Capacidades

- Generación de texto multimodal (entrada de imagen y texto), con torre de visión incluida en la cuantización.
- Uso de herramientas y function calling, rasgo central del modelo (tags agent, tool-use).
- Control de aplicaciones de escritorio (computer-use), con una "CUA Skill" publicada por el autor del modelo base que incluye comprobaciones de herramientas y una demo de clic en macOS.
- Trabajo con archivos y navegadores dentro de flujos de agente.
- Razonamiento multistep y ejecución de tareas de agente.
- Modo de pensamiento (thinking) activado por defecto, desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.
- Capacidad multilingüe en inglés y chino.

## Casos de uso

- Automatización de escritorio: el modelo puede controlar aplicaciones y ejecutar clics y secuencias de interfaz gráfica, apoyándose en la CUA Skill del modelo base y en la torre de visión incluida en esta cuantización para interpretar capturas de pantalla.
- Agentes de navegador y extracción web: gracias al soporte de tool calling y a la ventana de 32.768 tokens, puede mantener el estado de una sesión de navegación y decidir la siguiente acción sobre el DOM o sobre capturas.
- Asistentes de código con acceso a herramientas: la combinación de MoE de 3B activos y function calling permite integrarlo en pipelines de CI/CD o entornos de edición para invocar comandos y leer archivos con baja latencia.
- Atención al cliente multilingüe (inglés y chino): adecuado para conversaciones multi-turno con historial largo dentro de los 32.768 tokens disponibles.
- Automatización de tareas de oficina sobre archivos: lectura, organización y transformación de documentos dentro de un flujo de agente controlado, aprovechando el contexto largo.
- Despliegue en estaciones de trabajo con GPU de 24 GB: al ocupar 20,55 GB en VRAM a 32.768 tokens, permite ejecutar un MoE de 35B en tarjetas de consumo profesional (por ejemplo, RTX 4090) sin recurrir a offload agresivo.

## Benchmarks y rendimiento

La información disponible incluye la tabla de fidelidad de cuantización del autor (divergencia KL media frente a BF16 y tasa de top-1), no resultados de benchmarks de tareas estándar como MMLU o HumanEval.

| Cuantizacion | En GPU | Tamano total | KL medio | Llamadas a herramientas | Respuestas propias | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q6_K | 29,44 GB | 52,68 GB | 0,0749 | 0,3477 | 0,0320 | 92,74 % |
| Xylolabs Q5_K_M | 26,63 GB | 43,13 GB | 0,0803 | 0,3526 | 0,0390 | 92,25 % |
| Xylolabs EXL3 5.0 bpw | 24,75 GB | 45,55 GB | 0,0665 | 0,2891 | 0,0341 | 92,95 % |
| Xylolabs Q4_K_M | 23,29 GB | 35,76 GB | 0,1066 | 0,4239 | 0,0529 | 90,94 % |
| **Xylolabs EXL3 4.0 bpw** | **20,55 GB** | **41,35 GB** | **0,0937** | **0,3593** | **0,0519** | **91,32 %** |
| Xylolabs IQ4_XS | 20,07 GB | 32,54 GB | 0,1313 | 0,4867 | 0,0678 | 89,65 % |
| Xylolabs Q3_K_M | 19,03 GB | 31,44 GB | 0,1582 | 0,5690 | 0,0873 | 88,55 % |
| Xylolabs IQ3_XXS | 16,80 GB | 29,20 GB | 0,1968 | 0,6462 | 0,1192 | 87,02 % |
| Xylolabs IQ2_M | 14,76 GB | 27,17 GB | 0,2692 | 0,7664 | 0,1740 | 84,59 % |

No se han publicado resultados de benchmarks de tareas en la información disponible para esta cuantización; el modelo base enlaza a una página de resultados completos en GitHub sin cifras recogidas aquí.

## Requisitos de hardware

- VRAM estimada: 20,3 GiB a 32.768 tokens de contexto con la configuración de TabbyAPI del autor (pesos en GPU: 20,55 GB).
- GPU recomendada: NVIDIA con 24 GB de memoria como mínimo (p. ej. RTX 4090 o RTX A6000); el autor reporta 159 tokens/s en una NVIDIA H200 a 32.768 tokens.
- Cabe en GPU de consumo de 24 GB, siempre que se reserve memoria para la caché y la visión; con menos de 24 GB no está soportado según la model card.
- Despliegue: TabbyAPI con ExLlamaV3 (librería exllamav3), usando `--max-seq-len 32768 --cache-size 32768 --vision true`. También hay GGUF del mismo autor para llama.cpp.
- Almacenamiento: el repo ocupa 41,4 GB y la tabla de n-gramas de 20,8 GB se lee desde disco; el autor recomienda SSD.
- Throughput: 159 tokens/s a 32.768 tokens de contexto en H200. La latencia en otras GPU no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Agent-Venus-35BA3B-EXL3-4.0bpw | 35B / 3B | 32.768 | Apache-2.0 | EXL3 safetensors (TabbyAPI); GGUF del mismo autor |
| Agent-Venus-35BA3B (base) | 35B / 3B | no disponible en la información | Apache-2.0 | Peso original BF16 |
| Agent-Venus-125BA6B (base) | 125B / 6B | no disponible en la información | Apache-2.0 | Peso original BF16 |
| Xylolabs EXL3 5.0 bpw | 35B / 3B | 32.768 | Apache-2.0 | EXL3, 24,75 GB en GPU |

No hay datos de benchmarks de tareas para comparar con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El modelo solo cubre inglés y chino; no se garantiza calidad en castellano.
- La cuantización a 4,0 bpw introduce una divergencia KL media de 0,0937 frente a BF16 y eleva la tasa de respuestas propias generadas a 0,0519, lo que puede aumentar el riesgo de alucinación en tareas sensibles.
- Requiere al menos 24 GB de VRAM; por debajo de ese umbral no está soportado según el autor.
- Depende de TabbyAPI en un commit concreto y de ExLlamaV3; la compatibilidad con otros servidores (vLLM, TGI) no está indicada.
- El uso de control de escritorio y navegador implica riesgos de seguridad y de acción no autorizada; conviene aplicar permisos acotados y verificación humana en acciones irreversibles.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero NOTICE del repo por obligaciones de atribución.
- La cabeza MTP y la tabla de n-gramas amplían el consumo de disco; en entornos sin SSD la latencia puede degradarse.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Variante 125BA6B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- GGUF del mismo autor: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-GGUF
- Página del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub: https://github.com/inclusionAI/Agent-Venus/
- Informe técnico (PDF): https://arxiv.org/pdf/2612.39625
- Resultados completos: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
