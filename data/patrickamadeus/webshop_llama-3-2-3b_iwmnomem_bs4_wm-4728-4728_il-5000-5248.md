# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.5000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.5000.5248` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` sobre el repositorio `github.com/patrickamadeus/imagined-experience`. El modelo está especializado en la tarea WebShop, un entorno de compra online en el que un agente debe navegar por un catálogo de productos y ejecutar acciones para cumplir un objetivo sintético, y forma parte de un experimento de ablación sobre "experiencia imaginada" (IWM, *imagined world model*).

El entrenamiento se organiza en dos etapas: una primera de modelado del mundo (world model), con 18.911 filas de transiciones (estado, acción) → siguiente observación, y una segunda de imitación de experto (IL) sobre 15.678 filas expertas del dataset `osunlp/early-experience` (webshop/expert_sft.jsonl). Los pesos publicados corresponden al paso 5.000 de un calendario de 5.248 pasos, es decir, una instantánea intermedia: la etapa 1 está completa (4.728/4.728) y la etapa 2 está al 95,3 % aproximadamente.

Es relevante porque documenta de forma reproducible una receta de ajuste fino de un modelo de 3.600 millones de parámetros para agentes de decisión secuencial en entornos simulados, con resultados medidos (éxito 47,3 y puntuación 62,9 en 256 episodios de validación de WebShop) y trazabilidad completa del run (configuración, hashes de dataset y commit de git en `resume/`). No es un modelo de propósito general: es un artefacto de investigación acotado a un benchmark concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en safetensors en bf16, por lo que admiten cuantización posterior a 8 y 4 bits con herramientas estándar |
| Idiomas soportados | No disponible (heredados del modelo base Llama 3.2, sin especificar en la ficha) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (tamaño del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3.606.752.256 parámetros, inicializado desde `meta-llama/Llama-3.2-3B-Instruct` y ajustado en su totalidad (no LoRA). El entrenamiento se realizó con LlamaFactory en modo SFT, con tasa de aprendizaje 1e-5, calendario coseno con un 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens, semilla 0 y tamaño de lote efectivo de 4 filas por paso (un paso = una actualización del optimizador).

La etapa 1 (`WM.4728.4728`) entrena un modelado del mundo: pares (estado, acción) → siguiente observación, con 18.911 filas que combinan transiciones expertas con la observación real siguiente y alternativas generadas por el propio Llama-3.2-3B-Instruct en el simulador sin memoria (`MEMOSIM_MEMORY=none`). Se completó una época exacta (4.728/4.728 pasos). La etapa 2 (`IL.5000.5248`) parte de los pesos de la etapa 1 y entrena con 15.678 filas expertas de `osunlp/early-experience` (webshop/expert_sft.jsonl); los pesos publicados son la instantánea del paso 5.000 de 5.248, equivalente a 1,28 épocas sobre esas filas. No se menciona RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto y razonamiento en el dominio del modelo base Llama 3.2 3B Instruct.
- Ejecución de políticas de agente en el entorno WebShop: selección de acciones de búsqueda, navegación de productos y compra a partir de observaciones textuales.
- Modelado de transiciones (estado, acción) → siguiente observación, gracias a la etapa de world model.
- Razonamiento multi-paso acotado a 15 pasos de interacción por episodio en la evaluación publicada.
- Soporte de conversación multi-turno heredado del modelo base Instruct.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en agentes de decisión secuencial: reproducir o extender el experimento de ablación IWM comparando políticas entrenadas con y sin memoria del simulador sobre WebShop, usando los pesos del paso 5.000 como punto de partida o de referencia.
- Evaluación de world models para planificación: emplear la etapa 1 (transiciones estado-acción-observación) para medir la fidelidad de las predicciones de siguiente observación frente a las transiciones reales del simulador.
- Aprendizaje por imitación en entornos de comercio electrónico simulado: servir como política de referencia para estudiar el efecto de la inicialización con modelado del mundo antes del SFT experto.
- Generación de datos sintéticos de interacción: usar el modelo para proponer trayectorias alternativas en el simulador y auditar su calidad frente a las trayectorias expertas de `osunlp/early-experience`.
- Estudio de currículos de entrenamiento en dos etapas: analizar la diferencia entre la instantánea intermedia (paso 5.000) y el calendario completo (5.248 pasos) para decidir si merece la pena continuar el ajuste.
- Reproducibilidad de pipelines de ajuste fino: el directorio `resume/` con configuración exacta, hashes de dataset y commit de git permite reconstruir el run completo en una máquina de entrenamiento propia.
- Base para ajustes posteriores específicos de dominio: al ser un fine-tune completo de un modelo Instruct de 3,6B, puede reajustarse con presupuestos de VRAM moderados para otras tareas de agente textual.

## Benchmarks y rendimiento

Evaluación publicada en la model card sobre WebShop, con 256 episodios extraídos como validación de `verl-agent` (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos por episodio y temperatura 0,4, usando los pesos del paso 5.000 de 5.248:

| Benchmark | Metrica | Valor |
|---|---|---|
| WebShop (256 episodios, 15 pasos, temp. 0,4) | Tasa de éxito | 47,3 |
| WebShop (256 episodios, 15 pasos, temp. 0,4) | Puntuación | 62,9 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, más caché KV y activaciones; en la práctica, entre 8 y 10 GB para contexto corto y hasta 12-16 GB con el contexto completo de 4.096 tokens.
- VRAM estimada con cuantización a 8 bits: en torno a 4-5 GB de pesos; con 4 bits, en torno a 2,5-3 GB.
- GPU recomendadas para bf16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia; para reajuste fino completo con el optimizador paged AdamW 8-bit y lote efectivo 4, se recomienda al menos 24-48 GB según el largo de secuencia.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y, con cuantización a 4 bits, en tarjetas de 8-12 GB como RTX 3060 Ti o RTX 4070.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con `AutoModelForCausalLM`; los pesos safetensors son compatibles con las herramientas estándar de la familia Llama 3.2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.5000.5248` | 3,61B | 4.096 tokens (entrenamiento) | Agente WebShop + world model | llama3.2 | Hugging Face (30 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3,21B | 128.000 tokens (según ficha oficial de Llama 3.2) | Instrucciones generales | llama3.2 | Hugging Face (gated) |
| Políticas expertas de WebShop en `osunlp/early-experience` | No disponible | No disponible | Agente WebShop | No disponible | Dataset público en Hugging Face |

La comparación numérica de rendimiento entre estas alternativas no está disponible en la información proporcionada. La diferencia principal frente al modelo base es la especialización: el fine-tune reduce la ventana efectiva a 4.096 tokens y sustituye el comportamiento conversacional general por una política de agente en WebShop.

## Limitaciones y advertencias

- Es una instantánea intermedia: los pesos corresponden al paso 5.000 de 5.248, por lo que la etapa 2 no está completada (1,28 épocas de las previstas).
- El modelo está especializado en WebShop; fuera de ese dominio su comportamiento no está evaluado y previsiblemente degrada respecto al modelo base Instruct.
- No se documentan sesgos conocidos específicos del fine-tune; hereda los del modelo base Llama 3.2, no caracterizados en la ficha.
- Riesgo de alucinación en las predicciones del world model: las observaciones alternativas se generaron con el propio modelo base sin memoria, por lo que pueden contener transiciones irreales que el ajuste podría reproducir.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos de la Llama 3.2 Community License antes de cualquier despliegue comercial.
- La evaluación se limita a 256 episodios con una configuración concreta (15 pasos, temperatura 0,4); no hay intervalos de confianza ni evaluación multi-semilla publicada en la ficha.
- El estado del optimizador no se publica, por lo que no es posible reanudar el entrenamiento exactamente desde el paso 5.000 sin reconstruirlo.
- El repositorio tiene pocas descargas (30) y ningún "like", lo que indica que no ha sido validado de forma independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.5000.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Referencia de evaluación: `verl-agent` (validación de WebShop, semillas 1000+, 1.000 productos, objetivos sintéticos); no se proporciona URL en la información disponible.
