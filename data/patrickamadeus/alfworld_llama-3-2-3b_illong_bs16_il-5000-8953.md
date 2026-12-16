# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.5000.8953

## Resumen

`alfworld_Llama-3.2-3B_ILlong_bs16_IL.5000.8953` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` realizado por el usuario patrickamadeus sobre el benchmark ALFWorld, un conjunto de tareas domésticas de tipo TextWorld para evaluar agentes que operan mediante texto. El modelo se entrenó con supervisión de trayectorias expertas (SFT) procedentes de 21.335 filas expertas del conjunto `osunlp/early-experience` (fichero `alfworld/expert_sft.jsonl`), con el objetivo de que el modelo ejecute tareas de manipulación de objetos en entornos simulados mediante razonamiento y acciones textuales.

Los pesos publicados corresponden al paso 5.000 de un calendario de 8.953 pasos (3,75 épocas sobre las 21.335 filas expertas), por lo que es una instantánea intermedia y no un modelo finalizado. La relevancia es acotada: se trata de un artefacto de investigación reproducible (incluye configuración de entrenamiento, hashes de dataset y commit de git en `resume/`) orientado a experimentos de aprendizaje por imitación en agentes, no a un modelo de propósito general. Con 3.606.752.256 parámetros y un tamaño de repositorio de 7,2 GB, hereda toda la arquitectura de Llama 3.2 3B Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; la del modelo base Llama 3.2 3B es 131.072) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible en la model card (el modelo base Llama 3.2 soporta oficialmente 8 idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con 3.606.752.256 parámetros. El ajuste es completo (no LoRA ni adaptadores), realizado con LlamaFactory SFT, tasa de aprendizaje 1e-5, calendario coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0. El lote efectivo es de 16 filas por paso, y cada paso corresponde a una actualización del optimizador.

El conjunto de entrenamiento son 21.335 filas expertas de ALFWorld procedentes de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`). Los pesos publicados son una instantánea del paso 5.000 de un calendario de 8.953 pasos, equivalente a 3,75 épocas sobre esas filas; el estado del optimizador no se publica. No se documenta en la información disponible el uso de RLHF, DPO u otras técnicas de alineación posteriores al SFT, ni innovaciones técnicas adicionales sobre la arquitectura base.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas domésticas simuladas de ALFWorld (TextWorld).
- Ejecución de planes de acción textuales para manipular objetos, navegar entre habitaciones y resolver objetivos tipo "coloca X en Y".
- Razonamiento multi-paso orientado a agentes: el entrenamiento con trayectorias expertas favorece la producción de secuencias de acciones encadenadas.
- Hereda las capacidades del modelo base Llama 3.2 3B Instruct: generación de texto, código, matemáticas básicas y soporte multilingüe (8 idiomas oficiales del base).
- Soporte de tool calling / function calling: heredado del modelo base, aunque no se ha validado específicamente tras el ajuste.
- Capacidades de visión: no disponibles (Llama 3.2 3B es un modelo solo de texto; la variante con visión es Llama 3.2 11B Vision).
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Investigación en agentes de texto: reproducción y extensión de experimentos de aprendizaje por imitación sobre ALFWorld, usando los pesos como punto de partida o como referencia intermedia del entrenamiento.
- Evaluación de políticas de imitación: comparar el rendimiento de una instantánea intermedia (paso 5.000) frente al modelo final (paso 8.953) para estudiar la dinámica de convergencia en tareas de manipulación doméstica.
- Generación de trayectorias sintéticas para aumento de datos: el modelo puede producir secuencias de acciones plausibles en entornos TextWorld que luego se filtran y se añaden a conjuntos de entrenamiento de agentes.
- Agentes de planificación en entornos simulados: integración en bucles de interacción texto-acción donde el entorno devuelve observaciones textuales y el modelo propone la siguiente acción.
- Línea base para comparativas de SFT: servir como referencia cuantitativa (77,3 % de éxito en 128 episodios del split seen) frente a otros métodos de ajuste o modelos de mayor tamaño.
- Reproducibilidad de experimentos: el repositorio incluye configuración exacta, hashes de dataset y commit de git, lo que permite replicar el entrenamiento en infraestructura propia con LlamaFactory.
- Prototipado de asistentes de tareas domésticas en texto: escenarios de laboratorio donde se simula un hogar y se evalúa la capacidad del modelo de seguir instrucciones secuenciales.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de éxito | 77,3 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos del paso 5.000 de 8.953 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no hay cuantizaciones oficiales publicadas, pero el modelo base Llama 3.2 3B se cuantiza sin problemas con llama.cpp y herramientas estándar).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con contexto completo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070 12 GB o superiores en bf16; en GPUs de 8 GB es necesario cuantizar a 8 o 4 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers con safetensors. Al ser un fine-tune de Llama 3.2 3B, es compatible con el ecosistema estándar de Llama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_ILlong_bs16_IL.5000.8953 | 3,6 B | 4.096 (entrenamiento) | 77,3 % éxito (seen, 128 episodios) | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,6 B | 131.072 | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de la literatura (p. ej. los de osunlp/early-experience) | variable | variable | no disponible en esta ficha | variable | Hugging Face / GitHub |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Es una instantánea intermedia (paso 5.000 de 8.953): el rendimiento puede ser inferior al del modelo al final del calendario de entrenamiento.
- El ajuste está especializado en ALFWorld; fuera de ese dominio, el comportamiento puede degradarse respecto al modelo base Llama 3.2 3B Instruct.
- Longitud de contexto efectiva limitada a 4.096 tokens durante el entrenamiento, muy por debajo de los 131.072 tokens del modelo base; no se ha validado el comportamiento con contextos más largos tras el ajuste.
- Riesgo de alucinación de acciones o de estados del entorno: al ser un modelo de 3 B parámetros entrenado con SFT sobre trayectorias expertas, puede generar acciones inválidas o inconsistentes con la observación.
- Sesgos heredados del modelo base Llama 3.2 3B Instruct y de los datos expertos de ALFWorld, que cubren un conjunto acotado de tareas domésticas.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial (incluido el requisito de atribución "Built with Llama" y cláusulas específicas para empresas con más de 700 millones de usuarios mensuales).
- No se publican cuantizaciones oficiales ni resultados de benchmarks fuera de ALFWorld; el pipeline no está declarado en el Hub.
- El estado del optimizador no se incluye, por lo que reanudar el entrenamiento exactamente desde el paso 5.000 requiere reproducir la configuración desde `resume/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.5000.8953
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Documentación de ALFWorld: https://alfworld.github.io/
