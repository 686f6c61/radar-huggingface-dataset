# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.500.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` realizado por el usuario `patrickamadeus` sobre tareas de ALFWorld (entorno TextWorld de tareas domesticas). El modelo se entrenó en dos etapas: primero como world model (predecir la siguiente observación a partir de estado y acción, 84.780 filas, 5.299 pasos, una época completa) y después con imitación de experto sobre 21.335 filas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), de las cuales se completó el 37 % (500 de 5.234 pasos). Los pesos publicados corresponden a ese corte intermedio de la segunda etapa.

Se trata de un artefacto de investigación reproducible, no de un modelo de propósito general: el nombre codifica el benchmark, la variante de entrenamiento (`IWMreal`), el tamaño de batch efectivo (16) y el progreso de cada etapa (`WM.5299.5299` completada, `IL.500.5234` en curso). La relevancia es metodológica: documenta cómo combinar datos de transiciones reales con datos de imitación para agentes en entornos textuales, con una métrica de éxito del 69,5 % en 128 episodios del split visto de ALFWorld.

La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer denso, 3.606.752.256 parámetros según los metadatos del Hub), con ventana de entrenamiento de 4.096 tokens y licencia Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct, ajuste fino completo) |
| Parametros totales | 3.606.752.256 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo de Llama 3.2 3B: no disponible en la información |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en bf16; el repo ocupa 7,2 GB) |
| Idiomas soportados | No disponible explícitamente; hereda los del modelo base Llama 3.2 3B Instruct |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se somete a un ajuste fino completo con LlamaFactory SFT: learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0. No se emplea RLHF ni DPO en estas etapas; el entrenamiento es supervisado.

La etapa 1 (`WM.5299.5299`) entrena un world model con 84.780 filas de la forma (estado, acción) -> siguiente observación real, combinando transiciones de experto con alternativas propuestas por el propio Llama-3.2-3B-Instruct y sus resultados reales. Se completó una época (5.299 de 5.299 pasos). La etapa 2 (`IL.500.5234`) parte de los pesos de la etapa 1 y aplica imitación de experto sobre 21.335 filas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`); el checkpoint publicado es el paso 500 de 5.234 (0,37 épocas). El estado del optimizador no se publica; el directorio `resume/` del repo contiene la configuración exacta, hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas domésticas de ALFWorld (TextWorld): interpretar observaciones y emitir acciones válidas.
- Modelado de transiciones: predecir la siguiente observación dado un estado y una acción (capacidad entrenada en la etapa 1).
- Imitación de políticas de experto en el entorno ALFWorld (etapa 2, parcialmente completada).
- Soporte de tool calling / function calling: no disponible explícitamente; hereda el del modelo base Llama 3.2 3B Instruct.
- Soporte de agentes y razonamiento multi-paso: orientado a agentes de entorno textual con horizonte de 50 pasos en la evaluación.
- Capacidades multilingües: no disponibles explícitamente; dependen del modelo base.
- Capacidades especiales: ninguna declarada (sin visión, audio ni modo de razonamiento explícito).

## Casos de uso

- Evaluación de agentes en ALFWorld: usar el checkpoint como política para resolver episodios del split visto con hasta 50 pasos y temperatura 0,4, replicando la configuración de `verl-agent` (semillas 1000+) para obtener la métrica de éxito del 69,5 %.
- Investigación en world models para agentes: emplear la etapa 1 para predecir la siguiente observación de una transición (estado, acción) y estudiar el efecto de mezclar transiciones de experto con alternativas generadas por el propio modelo.
- Reproducción de experimentos de imitación de experto: el directorio `resume/` con configuración, hashes y commit permite reproducir el entrenamiento y comparar checkpoints intermedios frente al paso 500 publicado.
- Generación de datos sintéticos de transiciones: usar el modelo como generador de acciones alternativas y registrar sus resultados reales en el entorno, tal como se hizo para construir las 84.780 filas del world model.
- Estudio de checkpoints intermedios: analizar cómo evoluciona la tasa de éxito entre el paso 500 y el final del schedule de 5.234 pasos en la etapa de imitación.
- Punto de partida para ajustes posteriores en entornos TextWorld: reutilizar los pesos como inicialización para nuevas tareas domésticas o variantes del benchmark con menor coste que partir del modelo base.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split visto) | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4; pesos en el paso 500 de 5.234 | 69,5 % de éxito |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (estimaciones a partir del número de parámetros; no se publican cuantizaciones del checkpoint).
- GPU recomendadas: A100, H100 o L40S para evaluación de agentes con muchas generaciones concurrentes; RTX 4090 o RTX 3090 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16/fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM o TGI para servir el modelo en bf16; llama.cpp u Ollama requieren convertir los pesos safetensors a GGUF, conversión no publicada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.500.5234`) | 3.606.752.256 | 4.096 tokens en entrenamiento | 69,5 % de éxito (128 episodios, split visto) | llama3.2 | Hugging Face (23 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3.606.752.256 | No disponible en la información | No disponible | llama3.2 | Hugging Face |
| Otros modelos ajustados para ALFWorld | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de alternativas en ALFWorld en la información proporcionada, por lo que la comparativa cuantitativa se limita al modelo base sin métricas publicadas.

## Limitaciones y advertencias

- Checkpoint intermedio: la etapa de imitación de experto está al 37 % del schedule (500 de 5.234 pasos); el rendimiento final puede diferir del reportado.
- Evaluación limitada: solo se reporta el split visto de ALFWorld con 128 episodios; no hay datos de generalización a entornos no vistos.
- Dominio estrecho: el ajuste fino está especializado en tareas domésticas de TextWorld; el comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: como modelo de lenguaje, puede generar observaciones o acciones inexistentes en el entorno; el world model entrenado mitiga parcialmente este riesgo, pero no lo elimina.
- Sesgos: no se documentan análisis de sesgo; hereda los del modelo base Llama 3.2 3B Instruct.
- Licencia: Llama 3.2, con las restricciones de uso comercial y de redistribución de la licencia comunitaria de Llama; es necesario revisar sus términos antes de uso en producción.
- Estado del optimizador no publicado: no es posible reanudar el entrenamiento exactamente desde el checkpoint sin la máquina de entrenamiento original.
- Idiomas: no se documenta el soporte multilingüe específico tras el ajuste fino; el entrenamiento se realizó sobre datos en inglés de ALFWorld.
- Sin cuantizaciones publicadas: usar el modelo en llama.cpp u Ollama requiere conversión manual a GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.500.5234
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (ramas `repro/srreal`, ficheros `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de imitación de experto: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
