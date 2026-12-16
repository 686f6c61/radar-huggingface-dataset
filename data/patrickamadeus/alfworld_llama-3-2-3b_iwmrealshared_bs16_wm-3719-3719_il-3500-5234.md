# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.3500.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre tareas de ALFWorld (entornos domésticos de TextWorld). Lo publica el usuario de Hugging Face `patrickamadeus` como parte del repositorio de investigación `imagined-experience`, en la rama `repro/srreal` y bajo el brazo experimental `IWMrealshared`. El modelo está pensado para actuar como política de agente en ALFWorld: recibe observaciones textuales del entorno y emite acciones.

El entrenamiento se divide en dos etapas encadenadas. La primera (etapa WM, 3.719 pasos sobre 59.495 filas) entrena un modelo del mundo que predice la siguiente observación a partir de `(estado, acción)`, combinando transiciones expertas reales con alternativas generadas por Llama-3.2-3B-Instruct y etiquetadas con el resultado real del entorno. La segunda (etapa IL, 3.500 de 5.234 pasos planificados, 21.335 filas expertas de `osunlp/early-experience`) hace imitación de experto. Los pesos publicados son una instantánea a mitad de la segunda etapa.

Es relevante porque documenta de forma reproducible (configuración, hashes de dataset y commit en `resume/`) una receta de ajuste fino para agentes textuales con modelado del mundo compartido, y reporta un 78,1 % de éxito en 128 episodios del split `seen` de ALFWorld. Su utilidad práctica es acotada: es un artefacto de investigación, no un modelo generalista listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 (3,61 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible en la información proporcionada; al ser pesos safetensors en bf16, son aplicables cuantizaciones estándar de la familia Llama (no verificadas por el autor) |
| Idiomas soportados | No disponible (el modelo base soporta varios idiomas, pero la model card no declara lista de idiomas) |
| Licencia | `llama3.2` (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only densa heredada de Llama-3.2-3B-Instruct, sin modificaciones estructurales. El ajuste es completo (no LoRA), con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso, donde un paso equivale a una actualización del optimizador.

La etapa 1 (`WM.3719.3719`) entrena el modelo del mundo sobre 59.495 filas `(estado, acción) -> siguiente observación`, una época completa, partiendo de Llama-3.2-3B-Instruct. Las filas mezclan transiciones expertas con la observación real siguiente y alternativas propuestas por el propio Llama-3.2-3B-Instruct etiquetadas con el resultado que devolvió el entorno real. La etapa 2 (`IL.3500.5234`) parte de los pesos de la etapa 1 y hace imitación sobre 21.335 filas expertas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), alcanzando 2,62 épocas en el paso 3.500 de una planificación de 5.234. Los pesos publicados corresponden a ese paso 3.500, es decir, un checkpoint intermedio y no el final del schedule. El estado del optimizador no se publica; el directorio `resume/` contiene la configuración exacta, los hashes de los datasets y el commit de git.

## Capacidades

- Generación de texto en formato instructivo, heredada del modelo base.
- Actuación como política de agente en entornos textuales de ALFWorld: dado un historial de observaciones y acciones, produce la siguiente acción.
- Predicción de la siguiente observación a partir de estado y acción (etapa de modelado del mundo).
- Razonamiento multi-paso dentro de episodios de hasta 50 pasos de interacción con el entorno.
- Seguimiento de instrucciones en inglés, dado que ALFWorld y las filas expertas están en inglés.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en agentes textuales: usar el checkpoint como política base en ALFWorld para reproducir el resultado reportado (78,1 % de éxito en 128 episodios del split `seen`, 50 pasos, temperatura 0,4) y comparar variantes de la ablación IWM.
- Modelado del mundo para planificación: emplear el modelo en la tarea `(estado, acción) -> siguiente observación` para simular transiciones antes de ejecutar acciones reales en el entorno, reduciendo interacciones costosas.
- Aprendizaje por imitación con datos expertos: servir de punto de partida para ajustes posteriores sobre `alfworld/expert_sft.jsonl` u otros conjuntos de trayectorias expertas en entornos domésticos.
- Evaluación de recetas de entrenamiento en dos etapas: comparar el efecto de la etapa WM previa frente a un ajuste directo de imitación, gracias a que el nombre del checkpoint codifica pasos y épocas de cada etapa.
- Generación de datos sintéticos de transiciones: usar el modelo para proponer acciones alternativas y filtrarlas con el entorno real, replicando el procedimiento de la etapa 1.
- Reproducibilidad de experimentos: el directorio `resume/` con configuración, hashes y commit permite reconstruir el entrenamiento en una máquina propia para auditoría o extensión del schedule hasta los 5.234 pasos.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld, split `seen` | 128 episodios con semillas 1000+, 50 pasos, temperatura 0,4 | 78,1 % de éxito (pesos en el update 3.500 de 5.234) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo de pesos, más caché KV y activaciones; con contexto de 4.096 tokens y batch pequeño, el total ronda los 9-10 GB.
- En cuantización de 8 bits: aproximadamente 3,6 GB de pesos, con un total práctico de 5-6 GB.
- En cuantización de 4 bits: aproximadamente 1,8-2 GB de pesos, con un total práctico de 3-4 GB.
- GPU recomendadas para servicio: A100 40 GB, H100 80 GB o L40S para lotes grandes y baja latencia.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura en bf16; en RTX 3090 (24 GB) y en tarjetas de 12 GB con cuantización de 8 bits; en tarjetas de 8 GB solo con cuantización de 4 bits.
- Opciones de despliegue: vLLM y TGI para servicio con pesos safetensors; llama.cpp y Ollama tras conversión a GGUF; transformers con `device_map` para pruebas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`alfworld_Llama-3.2-3B_IWMrealshared`) | 3,61 B | 4.096 | 78,1 % de éxito (seen, 128 episodios) | llama3.2 | Hugging Face, 32 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,21 B | 128.000 (modelo base) | No disponible | llama3.2 | Hugging Face, oficial |
| Políticas de agente entrenadas para ALFWorld (p. ej. variantes de ReAct o BUTLER) | Variable | Variable | No disponible en la información proporcionada | Variable | Variable |

La comparación directa con el modelo base no es posible porque la model card no reporta el rendimiento de Llama-3.2-3B-Instruct sin ajustar en ALFWorld. Tampoco se dispone de cifras de otros agentes para ALFWorld en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.500 de 5.234): el rendimiento podría mejorar si se completase el schedule, y no debe tratarse como el resultado final del experimento.
- El ajuste está especializado en ALFWorld y en el inglés; el rendimiento fuera de ese dominio no está evaluado y previsiblemente degrada las capacidades generales del modelo base.
- Riesgo de alucinación de observaciones y acciones en el rol de modelo del mundo: las transiciones generadas pueden no corresponder al entorno real, por lo que conviene validarlas contra el simulador.
- Los resultados reportados (78,1 %) provienen de 128 episodios del split `seen`, sin datos del split `unseen` ni intervalos de confianza; la varianza con 128 episodios es apreciable.
- Licencia `llama3.2`: sujeta a la Llama 3.2 Community License, con umbral de 700 millones de usuarios mensuales para licencia comercial y requisitos de atribución ("Built with Llama").
- No se publica el estado del optimizador, por lo que reanudar el entrenamiento exactamente desde el paso 3.500 requiere reconstruir el estado del optimizador.
- Uso práctico limitado fuera de investigación: 32 descargas y 0 likes indican un artefacto experimental sin comunidad de validación.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.3500.5234
- Repositorio de investigación: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`; ficheros `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
- Referencia de evaluación: `verl-agent` (validación de ALFWorld)
