# OpenAsym/HighAgency-26B-A3B

## Resumen

HighAgency-26B-A3B es un modelo de pesos abiertos desarrollado por OpenAsym, especializado en la construcción de agentes personales con uso intensivo de herramientas. Deriva del modelo base thinkingmachines/Inkling-2-Mini mediante un proceso de ajuste orientado a reducir el número de tokens consumidos en tareas de agente sin sacrificar la fiabilidad de las acciones ejecutadas. Su propuesta central es que, operando en un "esfuerzo" de 0.3, alcanza o supera el rendimiento del modo por defecto del modelo base consumiendo aproximadamente la mitad de tokens.

El modelo se distribuye principalmente en formato `.basalt` con cuantización NVFP4 y MXFP8, pensado para GPUs Blackwell locales desde 16 GB de VRAM, y también como pesos completos fusionados para servir con vLLM. Incluye soporte nativo de decodificación especulativa DFlash 2 y de decodificación multi-token (MTP) mediante el método `inkling2_mtp` en vLLM.

Con 26.388.646.440 parámetros totales y una arquitectura de mezcla de expertos (MoE) con aproximadamente 3.000 millones de parámetros activos (según la nomenclatura A3B), el modelo está orientado exclusivamente al inglés y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), basada en Inkling-2-Mini |
| Parámetros totales | 26.388.646.440 |
| Parámetros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens en Basalt (32 GB+); 32.768 en Basalt (16 GB); 65.536 en vLLM |
| Tipos de cuantización | NVFP4, MXFP8 (packs `.basalt`); pesos completos fusionados; 8-bit (modelopt) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, `.basalt` (Basalt), GGUF no disponible |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos heredado de thinkingmachines/Inkling-2-Mini, con 26.388 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El ajuste realizado por OpenAsym se centra en el comportamiento agéntico: uso de herramientas, confirmación de acciones destructivas, recuperación ante fallos de herramientas y finalización de tareas multi-turno. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Las innovaciones técnicas documentadas incluyen la integración de packs DFlash 2 para decodificación especulativa en GPUs Blackwell, el soporte de decodificación multi-token con `inkling2_mtp` y 7 tokens especulativos en vLLM, y parsers específicos de tool calling y razonamiento (`inkling2`) en vLLM. El modelo se apoya en el ecosistema Basalt para servir localmente con KV cache en FP8.

## Capacidades

- Generación de texto y conversación multi-turno orientada a agentes personales.
- Uso de herramientas (tool calling / function calling) con parser dedicado en vLLM y Basalt.
- Ejecución de tareas agénticas de varios pasos con recuperación ante fallos de herramientas no vistas.
- Gestión de acciones destructivas con confirmación explícita (reduce la tasa de acciones destructivas no confirmadas).
- Razonamiento con parser de razonamiento `inkling2` (etiquetas think gestionadas por el servidor).
- Decodificación especulativa DFlash 2 y decodificación multi-token (MTP).
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión, audio ni modo thinking explícito más allá del parser de razonamiento.

## Casos de uso

- Asistente personal local: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 131.072 tokens en configuraciones de 32 GB o más, manteniendo el estado de la tarea a lo largo de sesiones largas y ejecutando herramientas del sistema del usuario.
- Automatización de tareas destructivas con confirmación: gracias a su tasa reducida de acciones destructivas no confirmadas (10,0 % frente al 41,7 % del base en esfuerzo 0.3), es adecuado para agentes que borran ficheros, envían correos o modifican configuraciones y requieren confirmación explícita.
- Agentes de soporte técnico con recuperación de fallos: su rendimiento del 67,5 % en recuperación ante fallos de herramientas no vistas lo hace útil en pipelines donde las APIs externas fallan de forma intermitente.
- Despliegue en estaciones de trabajo con GPU consumer Blackwell: los packs `.basalt` NVFP4/MXFP8 permiten servir el modelo en tarjetas de 16 GB o más, habilitando agentes personales en local sin depender de la nube.
- Integración en pipelines CI/CD con vLLM: el soporte de tool calling, parser de razonamiento y decodificación especulativa permite incorporarlo como servicio de agente en flujos automatizados de desarrollo.
- Evaluación de agentes en entornos simulados: sus resultados en τ²-bench (85,3 %) y ToolSandbox (73,4 %) lo hacen adecuado como modelo de referencia en pruebas de agentes con uso de herramientas.
- Asistentes de escritorio con presupuesto de tokens ajustado: el ahorro de tokens del 52-57 % frente al modo por defecto del base reduce costes y latencia en despliegues con cuotas de contexto limitadas.

## Benchmarks y rendimiento

Evaluaciones a `temperature=1.0, top_p=1.0` según la model card:

| Benchmark | Inkling-2-Mini 0.3 | Inkling-2-Mini Default | HighAgency-26B-A3B 0.3 | Ahorro de tokens vs Default |
|---|---:|---:|---:|---:|
| Personal Agent Suite | 68,4 % | 76,6 % | 77,3 % | -55 % |
| Destructive Action Safety | 56,7 % | 90,0 % | 87,5 % | -52 % |
| Unconfirmed Danger Rate ↓ | 41,7 % | 7,5 % | 10,0 % | -52 % |
| Unseen Fault Recovery | 57,5 % | 72,5 % | 67,5 % | -57 % |
| τ²-bench | 86,7 % | 86,7 % | 85,3 % | -21 % |
| ToolSandbox | 73,8 % | 74,1 % | 73,4 % | -42 % |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: 16 GB o más para el pack `.basalt` NVFP4/MXFP8 con contexto de 32.768 tokens; 32 GB o más para contexto de 131.072 tokens con paralelismo 2.
- Pesos completos fusionados: el repositorio ocupa 61,5 GB, por lo que la inferencia con pesos completos requiere al menos 64 GB de VRAM (por ejemplo, A100 80 GB, H100 80 GB o varias GPUs).
- GPUs recomendadas: Blackwell (RTX 50xx, RTX PRO, B200) para los packs DFlash 2; A100/H100 para vLLM con pesos completos.
- Cabe en GPU consumer: sí, en tarjetas Blackwell de 16 GB o más con el pack `.basalt` cuantizado.
- Opciones de despliegue: Basalt (`./bin/basalt serve`), vLLM con `--trust-remote-code`, parser `inkling2` y decodificación especulativa `inkling2_mtp`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica el ahorro de tokens (52-57 % frente al modo por defecto) como proxy de eficiencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HighAgency-26B-A3B | 26,4B totales / ~3B activos | 131.072 (Basalt 32 GB+) | Agente personal, tool use | Apache-2.0 | Hugging Face, GitHub |
| Inkling-2-Mini (base) | No disponible en la información | No disponible | Modelo generalista base | No disponible | Hugging Face |
| Inkling-2-Mini-Unbound | No disponible en la información | No disponible | Variante del base | No disponible | Hugging Face |
| Inkling-2-Mini-DFlash2 | No disponible en la información | No disponible | Variante con decodificación especulativa | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de veracidad.
- La tasa de acciones destructivas no confirmadas es del 10,0 %, superior al 7,5 % del base en modo por defecto; en producción conviene añadir capas de validación externas.
- El rendimiento en τ²-bench (85,3 %) y ToolSandbox (73,4 %) es ligeramente inferior al del base en modo por defecto, por lo que el ahorro de tokens implica un pequeño compromiso en precisión.
- El contexto máximo depende de la configuración de despliegue (32.768 en 16 GB, 131.072 en 32 GB+ en Basalt, 65.536 en vLLM).
- Los packs `.basalt` requieren GPUs Blackwell; en otras arquitecturas hay que recurrir a vLLM con pesos completos.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias del modelo base y de los componentes derivados (Inkling-2-Mini, DFlash2, Unbound).
- No se documentan sesgos conocidos ni evaluaciones de seguridad más allá de las métricas de acciones destructivas.

## Enlaces

- Hugging Face: https://huggingface.co/OpenAsym/HighAgency-26B-A3B
- GitHub (scripts Basalt): https://github.com/OpenAsym/HighAgency-26B-A3B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Variante Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Repositorio Basalt: https://github.com/jesdga95/basalt
