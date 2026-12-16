# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.8000.8953

## Resumen

`alfworld_Llama-3.2-3B_ILlong_bs16_IL.8000.8953` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario de Hugging Face `patrickamadeus`, orientado a tareas de agente en el entorno ALFWorld (tareas domésticas de TextWorld). El modelo se ha entrenado mediante SFT supervisado con LlamaFactory sobre 21.335 filas expertas del conjunto `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), y los pesos publicados corresponden al paso 8.000 de una planificación de 8.953 pasos (aproximadamente 6,00 épocas).

Se trata, por tanto, de un modelo de 3,6 mil millones de parámetros con arquitectura transformer tipo Llama 3.2, especializado en razonamiento secuencial y ejecución de acciones dentro de entornos de texto. Su relevancia es acotada: no es un modelo generalista nuevo, sino un checkpoint de investigación reproducible que documenta configuración, hashes de dataset y commit de git, útil para estudiar imitación de experto en agentes y para reproducir experimentos de planificación multi-paso.

El autor reporta una tasa de éxito del 73,4 % en 128 episodios del split `seen` de ALFWorld, evaluados con 50 pasos, temperatura 0,4 y semillas desde 1000. El repositorio ocupa 7,2 GB y acumula 28 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama 3.2 (no disponible el detalle exacto de capas y cabezas en la informacion proporcionada) |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (max length configurado en SFT); no se especifica la ventana nativa del modelo base |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en bf16/fp32 segun el repo) |
| Idiomas soportados | No disponible en la model card; hereda los del modelo base Llama 3.2 (ingles principalmente, con soporte multilingue oficial de Meta) |
| Licencia | Llama 3.2 Community License (`llama3.2`) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso del checkpoint | 8.000 de 8.953 (snapshot intermedio de la planificacion) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención causal estándar y 3,6 B de parámetros. Sobre esa base se realiza un ajuste fino completo (no LoRA ni adaptadores) con LlamaFactory en modo SFT. La configuración reportada es: lr 1e-5, planificación coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El conjunto de entrenamiento son 21.335 filas expertas de ALFWorld procedentes de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`). Con batch efectivo de 16 filas por paso, el paso 8.000 corresponde a unas 6,00 épocas sobre ese dataset. El brazo de entrenamiento se denomina `ILlong` (imitación de experto con trayectorias largas) y la ejecución pertenece a la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El autor indica que el estado del optimizador no se publica; solo se suben pesos, junto con una carpeta `resume/` que contiene la configuración exacta, hashes de dataset y commit de git.

No se documentan innovaciones técnicas propias (decodificación especulativa, atención lineal, RLHF o DPO). El entrenamiento es exclusivamente SFT supervisado sobre trayectorias de experto, sin etapa de refuerzo declarada.

## Capacidades

- Generación de texto y razonamiento secuencial orientado a agentes en entornos de texto.
- Ejecución de acciones dentro de ALFWorld: navegación entre habitaciones, manipulación de objetos y cumplimiento de objetivos domésticos.
- Planificación multi-paso con hasta 50 pasos por episodio en la evaluación reportada.
- Seguimiento de instrucciones heredado del modelo base Llama 3.2-3B-Instruct.
- Capacidad multilingüe heredada del modelo base (no verificada específicamente tras el ajuste).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Investigación en agentes de texto: el checkpoint sirve como referencia reproducible para estudiar imitación de experto en ALFWorld, comparando curvas de éxito frente a otros brazos del mismo experimento.
- Evaluación de planificación multi-paso: útil para medir hasta qué punto un modelo de 3 B puede encadenar 50 acciones coherentes con el estado del entorno, gracias a su entrenamiento específico en trayectorias largas (`ILlong`).
- Reproducción de experimentos: la carpeta `resume/` con configuración, hashes y commit permite replicar el ajuste en otra máquina con LlamaFactory y el dataset público de `osunlp/early-experience`.
- Base para ajuste posterior en tareas domésticas: al estar ajustado sobre el dominio ALFWorld, puede servir como inicialización para fine-tuning en entornos TextWorld relacionados con menos datos.
- Estudio de olvido catastrófico: al ser un fine-tune completo sobre un dominio estrecho, es un caso útil para medir cuánto se degradan las capacidades generales del Llama 3.2-3B-Instruct original.
- Docencia y prototipado de agentes: con 3,6 B de parámetros y pesos safetensors de 7,2 GB, el modelo se puede cargar en una GPU de consumo para demostraciones de agentes en entornos simulados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| ALFWorld (split `seen`) | 73,4 % de éxito | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en el paso 8.000 de 8.953 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 7,2 GB solo para pesos, más overhead de KV cache; en cuantización de 8 bits, del orden de 4 GB; en 4 bits, del orden de 2,5 GB. Estas cifras son estimaciones a partir del tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: A100, H100 o L40S para servir en producción; RTX 4090, RTX 3090 o RTX 4080 son suficientes para inferencia en bf16 o cuantizada.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 6 GB o más si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con safetensors; el autor no publica recetas específicas de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_ILlong_bs16_IL.8000.8953 | 3,6 B | 4.096 (entrenamiento) | Agentes en ALFWorld | Llama 3.2 | Hugging Face, 28 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B reportados por Meta (3,6 B en pesos) | 128.000 nativo | Uso general e instrucciones | Llama 3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 nativo | Uso general, tool calling | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 nativo | Uso general, razonamiento | MIT | Hugging Face |

La comparativa con los modelos generalistas es solo orientativa: el checkpoint de `patrickamadeus` está especializado en ALFWorld y no se han publicado métricas generales que permitan compararlo en MMLU o HumanEval. Frente a ellos pierde en ventana de contexto y en versatilidad, y gana en la tarea concreta de agente doméstico con 73,4 % de éxito reportado.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se ha hecho exclusivamente sobre trayectorias de ALFWorld, por lo que es esperable degradación en tareas generales respecto al Llama 3.2-3B-Instruct original (olvido catastrófico no medido en la información disponible).
- Checkpoint intermedio: los pesos corresponden al paso 8.000 de 8.953, no al final de la planificación; el rendimiento puede variar ligeramente respecto al checkpoint final.
- Evaluación limitada: el único resultado publicado es el 73,4 % en 128 episodios del split `seen`; no hay evaluación en `unseen` ni en otros entornos.
- Riesgo de alucinación: no se documenta análisis específico; en tareas de agente, las alucinaciones sobre el estado del entorno pueden provocar acciones inválidas.
- Idiomas: la model card no declara idiomas soportados; el entrenamiento está en inglés (ALFWorld), lo que puede degradar el rendimiento en castellano.
- Licencia Llama 3.2: uso comercial permitido con condiciones (atribución, política de uso aceptable, umbral de 700 millones de usuarios mensuales para licencia separada); es necesario revisar los términos completos antes de desplegar en producción.
- Estado del optimizador no publicado: no se puede reanudar el entrenamiento desde este repositorio sin volver a generar el estado.
- Sin soporte documentado de tool calling ni de modo de razonamiento extendido; no asumir estas capacidades en integraciones de producción.
- Repositorio con muy poca tracción (28 descargas, 0 likes): no hay evidencia comunitaria de estabilidad o mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.8000.8953
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de experimentos: https://github.com/patrickamadeus/imagined-experience
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (herramienta de SFT): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
