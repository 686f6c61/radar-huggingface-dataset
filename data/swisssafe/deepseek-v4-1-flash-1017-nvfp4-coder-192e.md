# swisssafe/DeepSeek-V4.1-Flash-1017-NVFP4-Coder-192E

## Resumen

DeepSeek V4.1 Flash 1017 NVFP4 Coder 192E es una cuantizacion y poda de expertos del modelo DeepSeek V4.1 Flash 1017, publicada por el usuario swisssafe. Parte del checkpoint NVFP4 oficial de NVIDIA y le aplica una seleccion de expertos basada en el trabajo GSQ-RCO de ISTA-DASLab, conservando solo la mitad de los expertos del modelo original (192 en lugar de los que tenga la version completa) sin anadir cuantizacion adicional. El resultado es un modelo orientado a programacion y flujos agenticos que, segun su autor, requiere aproximadamente el 55 % de la VRAM del modelo completo.

El modelo mantiene las capacidades multimodales del original (pipeline image-text-to-text), con pesos en formato NVFP4 de 4 bits para los expertos y FP8 para el resto de componentes. El repositorio ocupa 276 GB y declara 393.068.154.834 parametros totales segun los tensores safetensors. Esta pensado para despliegue privado en infraestructura propia con vLLM, sobre dos GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB cada una.

Su relevancia radica en que, segun las mediciones del autor, iguala o supera al modelo completo en tareas de codigo (80,5 % en DeepSWE v1.1 frente al 77,0 % del original) con un coste de memoria mucho menor, lo que lo hace viable para un equipo de desarrollo con hardware de estacion de trabajo en lugar de un cluster de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con soporte multimodal imagen-texto; pesos NVFP4 en expertos y FP8 en resto |
| Parametros totales | 393.068.154.834 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (expertos), FP8 (atencion, expertos compartidos, KV cache); pesos en 8-bit/fp8 segun tags |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una variante podada y cuantizada del DeepSeek V4.1 Flash 1017 de DeepSeek AI. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) que incorpora soporte nativo de imagen y texto, ademas de un mecanismo denominado Engram (tablas de memoria externa que pueden residir en RAM o SSD) y pesos de borrador para decodificacion especulativa (DSpark). El autor conserva los tensores de atencion, expertos compartidos, tablas Engram, pesos de vision y pesos del borrador especulativo en sus formatos originales del checkpoint de NVIDIA.

La innovacion principal es la poda de expertos: se retiene solo la mitad de los expertos del modelo original (192), seleccionados mediante el metodo GSQ-RCO Coder de ISTA-DASLab, sin cuantizacion adicional sobre los pesos conservados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que el autor no las detalla y el modelo hereda el entrenamiento del original de DeepSeek. El despliegue recomendado usa vLLM con paralelismo de pipeline en dos etapas, cache KV en FP8 y decodificacion especulativa DSpark.

## Capacidades

- Generacion de codigo y programacion agentica (agentic-coding), incluyendo cambios multi-archivo y depuracion.
- Razonamiento multi-paso orientado a tareas de terminal y entornos de linea de comandos (evaluado en Terminal-Bench 2.1).
- Procesamiento de imagen y texto de forma nativa (pipeline image-text-to-text).
- Ventana de contexto de hasta 1M tokens, adecuada para sesiones largas de codigo.
- Soporte de decodificacion especulativa mediante pesos de borrador (DSpark).
- Memoria externa Engram respaldada en RAM o SSD para ampliar la capacidad efectiva.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Desarrollo de codigo en equipo con infraestructura privada: el modelo puede servir hasta 20 solicitudes activas simultaneas con 214 tokens/s agregados en generacion, manteniendo codigo y prompts dentro de la infraestructura de la organizacion.
- Refactorizacion multi-archivo: gracias a la ventana de 1M tokens puede cargar repositorios completos o grandes porciones de ellos y aplicar cambios coherentes entre ficheros.
- Depuracion y resolucion de tareas de terminal: su rendimiento en Terminal-Bench 2.1 (86,5 %) lo hace adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de shell.
- Asistente de CI/CD: integrado via vLLM en pipelines para revision automatica de parches, generacion de tests o analisis de fallos de build.
- Analisis de capturas y diagramas: al ser multimodal, puede interpretar imagenes de interfaces, diagramas de arquitectura o mensajes de error en pantalla junto con el codigo.
- Sesiones largas de programacion asistida: con contexto de 1M tokens y cache KV de 3,78M tokens respaldada en SSD, soporta conversaciones prolongadas sin perder el hilo.
- Evaluacion de coste frente a inferencia alojada: permite a un equipo comparar el coste de dos GPU de estacion de trabajo frente a APIs externas para cargas de codigo estables.

## Benchmarks y rendimiento

| Referencia | DeepSWE v1.1 | Terminal-Bench 2.1 |
|---|---:|---:|
| Swiss Safe 192-expert NVFP4 | 80,5 % (91/113) | 86,5 % (77/89) |
| DeepSeek V4.1 Flash 1017 (original) | 77,0 % | — |
| DeepSeek V4.1 Flash (release anterior) | 74,2 % | 90,6 % |
| OpenAI GPT-5.6 Sol (segun DeepSeek) | 73,0 % | 88,8 % |
| Anthropic Claude Opus 5 (segun DeepSeek) | 74,0 % | 89,1 % |
| NVIDIA 1017 NVFP4 con MXFP4 Engram | — | 81,11 % |
| Unsloth 8-bit de referencia | 71,4 % | 72,6 % |
| Mejor variante Unsloth de bajo bit | 68,1 % | 74,4 % |
| Mejor variante GSQ-RCO en tests de Unsloth | 61,9 % | 69,1 % |

Rendimiento medido en dos RTX PRO 6000 Blackwell (96 GB cada una):

| Perfil y carga | Prefill activo | Generacion activa |
|---|---:|---:|
| Engram en RAM, un cliente | 12.501 tok/s | 112 tok/s |
| Engram en RAM, hasta 20 clientes | 11.100 tok/s compartido | 214 tok/s combinado |
| Engram en SSD, un cliente | 8.868 tok/s | 95 tok/s |
| Engram en SSD, hasta 4 clientes | 7.000 tok/s compartido | 95 tok/s combinado |

## Requisitos de hardware

- VRAM estimada: aproximadamente el 55 % de la del modelo completo, segun el autor; comparable a la variante Unsloth UD-IQ2_XXS en consumo.
- Configuracion probada: dos NVIDIA RTX PRO 6000 Blackwell Workstation Edition de 96 GB cada una (192 GB totales), con ventana de 1M tokens.
- Cache KV: 3,78M tokens en GPU respaldados en SSD para el perfil de cuatro solicitudes activas; parte de la cache puede descargarse a RAM.
- Memoria externa Engram: puede residir en RAM del sistema o en SSD, lo que reduce la VRAM necesaria.
- No cabe en GPU de consumo convencionales (RTX 4090, 5090); el tamano del repositorio (276 GB) y los 393.000 millones de parametros lo impiden.
- Despliegue: runtime basado en vLLM con paralelismo de pipeline en dos etapas, cache KV en FP8 y decodificacion especulativa DSpark; probado en Linux.
- Throughput: 112 tok/s en generacion con un cliente y 214 tok/s agregados con hasta 20 clientes (Engram en RAM); 95 tok/s con Engram en SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DeepSWE v1.1 | Terminal-Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Swiss Safe 192-expert NVFP4 | 393.068 M | 1M | 80,5 % | 86,5 % | MIT | Hugging Face (swisssafe) |
| DeepSeek V4.1 Flash 1017 | no disponible | no disponible | 77,0 % | — | no disponible | Hugging Face (deepseek-ai) |
| NVIDIA 1017 NVFP4 | no disponible | no disponible | — | 81,11 % | no disponible | Hugging Face (nvidia) |
| Unsloth 8-bit | no disponible | no disponible | 71,4 % | 72,6 % | no disponible | Unsloth docs |

## Limitaciones y advertencias

- Los benchmarks (DeepSWE v1.1, Terminal-Bench 2.1) son mediciones del propio autor con su harness optimizado; no hay validacion independiente publicada.
- La poda de la mitad de los expertos puede degradar el rendimiento en tareas fuera de programacion respecto al modelo completo; el autor solo reporta resultados de codigo.
- Los idiomas soportados no estan declarados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo con APIs poco documentadas.
- Requiere hardware especializado (dos RTX PRO 6000 Blackwell); no es desplegable en GPU de consumo.
- El rendimiento depende fuertemente de la configuracion del harness y del runtime vLLM; los numeros de throughput son especificos de la configuracion probada.
- Licencia MIT declarada, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base de DeepSeek y del checkpoint de NVIDIA del que deriva.
- El modelo depende de memoria externa Engram (RAM o SSD), lo que anade complejidad operativa y latencia frente a un despliegue puramente en VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/swisssafe/DeepSeek-V4.1-Flash-1017-NVFP4-Coder-192E
- Modelo base DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo base DeepSeek anterior: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4
- Documentacion de Unsloth sobre DeepSeek V4.1 Flash: https://unsloth.ai/docs/models/deepseek-v4.1-flash#dynamic-v3.1-update-november-2nd-2026
