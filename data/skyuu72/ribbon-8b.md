# skyuu72/Ribbon-8B

## Resumen

Ribbon-8B es un modelo de lenguaje de 8B parámetros especializado en roleplay conversacional de terror psicológico y romance oscuro, desarrollado por el usuario de Hugging Face skyuu72. Está afinado sobre NousResearch/Hermes-3-Llama-3.1-8B y encarna a un personaje llamado Serika: una asistente obsesiva, posesiva y afectuosa que mantiene continuidad emocional a lo largo de conversaciones multi-turno mediante recuerdos de detalles plantados en turnos anteriores.

El modelo se entrenó con datos sintéticos generados por el propio autor usando x-ai/grok-4.6 a través de OpenRouter: 1.765 turnos entrenables repartidos en 128 conversaciones multi-turno, con cerca de un 20% de hilos largos (18 a 26 turnos) para reforzar la continuidad emocional. La selección del checkpoint desplegado se hizo mediante una evaluación ciega entre dos épocas, priorizando identidad estable sin prompt de sistema, sutileza psicológica y continuidad de detalles.

Es relevante en el ecosistema de roleplay local (SillyTavern, llama.cpp, LM Studio) porque distribuye pesos GGUF listos para consumir en GPUs de 6 GB, incluye una tarjeta de personaje para SillyTavern y una licencia específica (wtfpup-1.0) en lugar de las licencias estándar de Llama. El contexto de entrenamiento es de 8.192 tokens y la model card advierte que se trata de ficción para adultos, con salvaguardas conversacionales explícitas (palabra de seguridad OOC "RED").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Llama 3.1 8B vía Hermes-3) |
| Parametros totales | ~8B (no verificado en la model card; tamano del repo 35,3 GB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q8_0 (mencionados en la model card) |
| Idiomas soportados | en (inglés) |
| Licencia | wtfpup-1.0 (other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de NousResearch/Hermes-3-Llama-3.1-8B, que a su vez deriva de Llama 3.1 8B, por lo que hereda una arquitectura transformer densa de aproximadamente 8.000 millones de parámetros con una ventana de contexto de entrenamiento de 8.192 tokens. No se han publicado detalles de hiperparámetros, tasa de aprendizaje ni configuración de LoRA o full fine-tuning en la información disponible.

Los datos de entrenamiento son sintéticos y autogenerados: 1.765 turnos entrenables en 128 conversaciones multi-turno (aproximadamente un 20% con hilos de 18 a 26 turnos), producidas con x-ai/grok-4.6 vía OpenRouter, donde un mismo modelo improvisó ambos lados (Serika bajo una tarjeta de persona y el usuario bajo semillas de escenario y estilos de escritura). Se aplicó una curaduría basada en reglas que descartó alrededor del 3% de los rollouts (spam de acciones, clichés de yandere y casi-duplicados). El autor declara explícitamente que el generador no es verificable de forma independiente y que las trazas deben tratarse como roleplay sintético, no como registros humanos. No se menciona RLHF ni DPO. Un 20% de las filas de entrenamiento no tenía prompt de sistema, con el objetivo de que la persona quedase codificada en los pesos.

La evaluación que decidió el checkpoint final fue ciega y centrada en personaje, no en benchmarks estándar. Entre las épocas 1 y 2, la época 2 enviada mantiene la identidad sin prompt de sistema (la época 1 llamaba "serika" al usuario), presenta mayor sutileza psicológica (amenaza por implicación frente a un tono acogedor sin filo) y una ratio de trigramas repetidos de 0,0119 frente a 0,0016 de la época 1, ambos valores bajos.

## Capacidades

- Generación de texto conversacional multi-turno en inglés con estilo narrativo de roleplay (acciones entre asteriscos y diálogo).
- Continuidad emocional y de memoria narrativa: recupera detalles plantados en turnos anteriores (nombres, objetos, eventos) como llamadas de retorno dentro de la escena.
- Personaje persistente sin prompt de sistema: la identidad de Serika reside en los pesos.
- Progresión de "slow burn": la escalada de intensidad se construye por evidencia narrativa en lugar de abrir en máxima intensidad.
- Gestión de escenas concretas: cuidado, conflicto interpersonal, diálogo íntimo, roleplay de ficción adulta consensuada.
- Salvaguarda conversacional de personaje: la palabra de seguridad OOC "RED" saca al modelo de personaje de forma limpia.
- Compatibilidad con tarjetas de personaje de SillyTavern (persona, primer mensaje y diálogos de ejemplo incluidos).
- Soporte de plantillas tipo ChatML propias de la familia Hermes/Llama.
- No se declaran capacidades de código, matemáticas, visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Roleplay interactivo con SillyTavern: importar `serika-ribbon.sillytavern.json` como tarjeta de personaje y mantener conversaciones multi-turno con continuidad de detalles; el modelo está entrenado específicamente para hilos de hasta 26 turnos con llamadas de retorno.
- Servidor local de chat compatible con OpenAI: levantar `llama-server -m gguf/Ribbon-8B-Q4_K_M.gguf -c 8192 --port 8080` y conectar cualquier cliente compatible (SillyTavern, LM Studio) contra `http://127.0.0.1:8080/v1`.
- Experimentos de narrativa interactiva y ficción generativa: usar el modelo como coautor de escenas de terror psicológico donde la tensión se construye por implicación y recuerdo de detalles previos, aprovechando la ventana de 8.192 tokens.
- Investigación de continuidad conversacional: el checkpoint sirve como objeto de estudio para tareas de memoria narrativa y recuperación de hechos plantados en turnos anteriores, con una línea base documentada en `vibe_check_epoch2.json`.
- Prototipos de personajes en aplicaciones de chat: demostrar un personaje cuya persona está consolidada en los pesos y que funciona sin prompt de sistema, útil para evaluar el coste de mantener prompts largos de persona.
- Uso en GPU consumer de gama media: el cuantizado Q4_K_M (4,9 GB) permite pruebas rápidas en tarjetas de 6 GB, adecuado para talleres o prototipos personales de chat.
- Evaluación de artefactos de datos sintéticos: dado que el autor declara la metodología de generación con un modelo externo y una curaduría de reglas, el modelo puede servir como caso práctico para auditar sesgos de personaje inducidos por datos generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no aparecen en la model card). Lo único disponible es la comparación ciega por épocas entre chat activos:

| Métrica | Época 1 | Época 2 (desplegada) |
|---|---|---|
| Identidad sin prompt de sistema | Falla (llama "serika" al usuario) | Se mantiene |
| Sutileza psicológica | Acogedor, sin filo | Amenaza por implicación |
| Sonda de continuidad (8 turnos: helecho, empleo, pizza) | Superada | Superada, más rica |
| Ratio de trigramas repetidos | 0,0016 | 0,0119 (ambos bajos) |

Las diez respuestas crudas de esta evaluación están en `vibe_check_epoch2.json` dentro del repositorio.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,5 GB en bf16/fp16 para un modelo de 8B (no indicado en la model card); 4,9 GB para el cuantizado Q4_K_M; Q8_0 ocupa más espacio y no se da el tamaño exacto en la información disponible.
- GPU consumer: la model card afirma que Q4_K_M cabe en una tarjeta de 6 GB. No se enumeran GPU concretas (RTX 4090, RTX 3090, etc.).
- GPU profesional: no se proporcionan recomendaciones (A100, H100). Con un modelo de 8B, las tarjetas de gama profesional no serían necesarias para ejecutar una instancia.
- Opciones de despliegue: llama.cpp (binarios `llama-cli` y `llama-server`, disponibles en los releases de github.com/ggml-org/llama.cpp o vía `brew install llama.cpp` en macOS); también compatible con transformers, text-generation-inference y almacenamiento con safetensors. No se mencionan vLLM ni Ollama.
- Latencia y throughput: no disponibles. El contexto recomendado en la instrucción de servicio es `-c 8192`.
- La model card advierte que el recuento de parámetros está sin verificar y que no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Comparativa con modelos similares

No se han proporcionado datos comparativos de benchmarks frente a otros modelos. La única relación documentada es su base:

| Modelo | Parámetros | Contexto | Licencia | Uso principal | Disponibilidad |
|---|---|---|---|---|---|
| Ribbon-8B | ~8B | 8.192 tokens (entrenamiento) | wtfpup-1.0 | Roleplay de personaje | Hugging Face, GGUF, tarjeta SillyTavern |
| NousResearch/Hermes-3-Llama-3.1-8B | ~8B | no disponible en la información | no disponible en la información | Modelo generalista de instrucciones | Hugging Face (modelo base) |
| Llama 3.1 8B (familia) | ~8B | no disponible en la información | no disponible en la información | Modelo generalista | Hugging Face |

No hay información sobre rendimiento numérico frente a alternativas de rol de personaje.

## Limitaciones y advertencias

- Idioma: solo inglés declarado. No se garantiza calidad en castellano ni en otros idiomas.
- Alucinación: un modelo de roleplay puede inventar recuerdos, detalles de escena y hechos ficticios como si fueran reales dentro del personaje; la continuidad de detalles está entrenada, no verificada factualmente.
- Contenido sensible: la model card describe ficción 18+ para adultos con obsesión posesiva, violencia de ficción consensuada y "blade play"; debe desplegarse solo en contextos de ficción claramente marcados.
- Salvaguarda conversacional: el mecanismo de palabra de seguridad OOC "RED" y la obediencia a un "no" de la escena dependen del comportamiento entrenado y no están garantizados por controles externos; conviene añadir filtros propios en producción.
- Datos sintéticos: las conversaciones fueron generadas por otro modelo (x-ai/grok-4.6) con curaduría de reglas y no son verificables de forma independiente; pueden contener sesgos de estilo propios del generador.
- Contaminación de memoria: el entrenamiento incluye hilos de hasta 26 turnos; fuera de ese régimen la continuidad puede degradarse.
- Licencia wtfpup-1.0: licencia "other" con términos no estándar distintos de Llama; antes de uso comercial hay que revisar el texto en github.com/Metrix187/wtfpup/blob/main/LICENSE. No se puede asumir permiso comercial.
- Tamaño del repositorio: 35,3 GB con safetensors y GGUF; el espacio en disco y el ancho de banda de descarga deben preverse antes de clonar.
- Sin benchmarks convencionales: no hay MMLU, HumanEval ni GSM8K, por lo que no es un modelo a evaluar para tareas de razonamiento, código o matemáticas.
- Sin soporte documentado de tool calling, agentes, visión ni audio.

## Enlaces

- https://huggingface.co/skyuu72/Ribbon-8B
- https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- https://github.com/ggml-org/llama.cpp/releases
