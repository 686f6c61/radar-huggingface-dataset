# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.6000.8953

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre el benchmark ALFWorld, un entorno de tareas domesticas de tipo TextWorld. Lo publica el usuario `patrickamadeus` como parte del repositorio de investigacion `imagined-experience`, en la rama `repro/srreal` y bajo el brazo experimental `ILlong`. El modelo resuelve tareas de planificacion y actuacion en texto (interactuar con un entorno domestico simulado mediante acciones y observaciones) y su interes radica en que documenta un punto concreto del entrenamiento (paso 6.000 de 8.953) con trazabilidad completa de configuracion e hiperparametros.

Arquitectura transformer decoder-only tipo Llama 3.2, con 3.606.752.256 parametros totales y ventana de contexto de 4.096 tokens segun la configuracion de entrenamiento. Es un modelo de nicho, orientado a investigacion en agentes y aprendizaje por imitacion, no a uso general en produccion. La relevancia actual es metodologica: sirve como referencia reproducible de SFT sobre ALFWorld y como punto de comparacion frente a otros brazos del mismo estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin cuantizaciones oficiales) |
| Idiomas soportados | no disponible (heredados de Llama 3.2: ingles principalmente) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento | 6.000 de 8.953 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `Llama-3.2-3B-Instruct` mediante SFT con LlamaFactory. La configuracion declarada es: learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precision bf16, optimizador paged AdamW 8-bit, longitud maxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso de optimizacion (bs16).

Los datos de entrenamiento son 21.335 filas expertas del conjunto `osunlp/early-experience` (`alfworld/expert_sft.jsonl`). El checkpoint corresponde al paso 6.000 de un schedule de 8.953 pasos, lo que equivale a 4,50 epocas sobre esas 21.335 filas. Al ser un snapshot intermedio, los pesos no representan el modelo final del schedule. El repositorio incluye la carpeta `resume/` con la configuracion exacta, hashes del dataset y commit de git, lo que permite reproducir el punto de entrenamiento. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles y, de forma limitada, otros idiomas heredados de Llama 3.2.
- Razonamiento y planificacion en entornos textuales: seleccion de acciones y seguimiento de objetivos en tareas domesticas simuladas (ALFWorld).
- Formato de agente interactivo: el modelo ha sido entrenado para emitir acciones sobre un entorno de TextWorld y procesar observaciones.
- Razonamiento multi-paso dentro de un episodio de hasta 50 pasos.
- Capacidad de seguir instrucciones conversacionales basicas, heredada del modelo Instruct de base.
- Soporte de tool calling: no disponible de forma especifica en esta ficha; heredado parcialmente del base Instruct, sin validacion en el ajuste.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (etiquetas think): no documentado.

## Casos de uso

- Investigacion en aprendizaje por imitacion para agentes: el checkpoint permite reproducir el paso 6.000 de un schedule SFT sobre ALFWorld y comparar curvas de exito frente a otros brazos del estudio (`ILlong` frente a otros ARM).
- Evaluacion de agentes en entornos TextWorld: sirve como politica base para episodios de 50 pasos con temperatura 0,4, replicando la evaluacion del autor sobre el split `seen`.
- Linea base en estudios de generalizacion de agentes: al estar entrenado solo con filas expertas de ALFWorld, es util para medir cuanto transfiere el SFT de un dominio a tareas domesticas relacionadas.
- Analisis de checkpoints intermedios: permite estudiar como evoluciona el rendimiento a lo largo del schedule (paso 6.000 de 8.953) y detectar saturacion o sobreajuste.
- Prototipado de pipelines de agentes en local: con 3.600 millones de parametros cabe en GPUs de consumo en cuantizacion de 4 bits, lo que facilita iterar sobre prompts y entornos antes de escalar a modelos mayores.
- Docencia y reproduccion cientifica: la trazabilidad completa (config, hashes, commit) lo hace adecuado para practicas de ajuste fino y evaluacion reproducible en entornos academicos.
- Comparacion de metodos de entrenamiento: al compartir base y dataset con otros brazos del mismo repositorio, permite aislar el efecto del brazo experimental (`ILlong`) sobre el exito en ALFWorld.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 75,8 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos del paso 6.000 de 8.953 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se proporcionan resultados de modelos comparables en la misma evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica, entre 8 y 10 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, aproximadamente 2,5 GB.
- GPU recomendadas para bf16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) con margen amplio.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y, en cuantizacion de 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; para evaluacion de agentes, el autor usa el entorno de `verl-agent`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_ILlong_bs16_IL.6000.8953 | 3,6 B | 4.096 | SFT sobre ALFWorld (checkpoint intermedio) | llama3.2 | Hugging Face, 18 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | Instruct generalista | llama3.2 | Hugging Face, ampliamente usado |
| Otros brazos de `imagined-experience` | 3,6 B | 4.096 | Variantes de entrenamiento sobre ALFWorld | llama3.2 | No disponible en la informacion proporcionada |

La comparativa con modelos de la misma categoria orientados a agentes en ALFWorld no esta disponible en la informacion proporcionada. Frente a su modelo base, este checkpoint sacrifica capacidades generalistas y contexto largo (128.000 frente a 4.096 tokens) a cambio de especializacion en tareas domesticas de ALFWorld.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 6.000 de 8.953): no representa el modelo final del schedule y su rendimiento puede no ser el maximo alcanzado.
- Especializacion estrecha: entrenado solo con filas expertas de ALFWorld, por lo que su comportamiento fuera de ese dominio no esta garantizado.
- Contexto limitado a 4.096 tokens, muy por debajo de los 128.000 tokens del Llama 3.2 Instruct original.
- Riesgo de alucinacion en tareas abiertas: al ser un modelo pequeno (3,6 B) ajustado en un dominio concreto, la generacion libre fuera de ALFWorld es poco fiable.
- Idiomas: no se documenta soporte multilingue especifico; el entrenamiento se realiza sobre datos en ingles.
- Licencia llama3.2: uso comercial sujeto a los terminos de la Llama 3.2 Community License, con restricciones para empresas de mas de 700 millones de usuarios mensuales y requisitos de atribucion.
- Sesgos: no documentados por el autor; hereda los sesgos del modelo base y del dataset de expertos de ALFWorld.
- Trazabilidad: el optimizador no se publica (solo pesos), por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuracion de `resume/`.
- Uso en produccion: no recomendado; es un artefacto de investigacion con 18 descargas y sin validacion fuera del entorno de evaluacion del autor.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.6000.8953
- Repositorio de investigacion: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de expertos: https://huggingface.co/datasets/osunlp/early-experience
- Entorno de evaluacion: verl-agent (referenciado por el autor, sin URL directa en la informacion proporcionada)
