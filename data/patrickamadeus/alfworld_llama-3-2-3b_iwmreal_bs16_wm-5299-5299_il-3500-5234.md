# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.3500.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` sobre tareas de agente en el entorno ALFWorld (tareas domésticas de TextWorld). Lo publica el usuario de Hugging Face `patrickamadeus` como parte del proyecto `imagined-experience`, un experimento de investigación sobre entrenamiento con "experiencia imaginada" (world model + imitation learning) para agentes que operan en entornos textuales.

El modelo se obtiene en dos etapas: primero se entrena como world model prediciendo la siguiente observación a partir de un estado y una acción (84.780 filas, 5.299 pasos, 1 época), y después se ajusta con filas expertas de ALFWorld (21.335 filas, programado hasta 5.234 pasos). El checkpoint publicado corresponde al paso 3.500 de esa segunda etapa, es decir, un snapshot a mitad de calendario, no el modelo final.

Es relevante como artefacto de investigación reproducible: incluye la convención de nombres, la configuración exacta de entrenamiento y un resultado medido de éxito del 78,1 % en 128 episodios del split *seen* de ALFWorld. No es un modelo de propósito general, sino un especialista en planificación y actuación dentro de entornos textuales tipo ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (3,61 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin documentar en la ficha) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Descargas / likes | 25 / 0 |
| Fecha de creacion | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3,6 mil millones de parámetros con atención causal estándar, y se somete a un ajuste fino completo (no LoRA ni adaptadores) mediante LlamaFactory SFT. La configuración documentada es: learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento tiene dos etapas encadenadas. La etapa 1 (`WM.5299.5299`) entrena al modelo como world model: dadas una observación de estado y una acción, predecir la siguiente observación real. El conjunto tiene 84.780 filas construidas a partir de transiciones expertas más alternativas propuestas por el propio Llama-3.2-3B-Instruct con sus resultados reales; se completan 5.299 pasos (1,00 época). La etapa 2 (`IL.3500.5234`) es imitation learning sobre 21.335 filas expertas liberadas en `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), con un calendario de 5.234 pasos (2,62 épocas). El checkpoint publicado es el paso 3.500 de esa segunda etapa, por lo que no corresponde al final del entrenamiento. El repositorio incluye una carpeta `resume/` con la configuración exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generación de texto autoregresiva en el dominio de tareas domésticas de ALFWorld (TextWorld): navegación, manipulación de objetos, acciones de inventario.
- Actuación como agente multi-paso: el modelo recibe observaciones del entorno y emite acciones; el resultado reportado se mide con 50 pasos de interacción y temperatura 0,4.
- Modelado de transiciones (world model) adquirido en la etapa 1: predicción de la siguiente observación a partir de estado y acción.
- Razonamiento textual dentro del entorno (no se documenta un modo de razonamiento extendido ni etiquetas think).
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct (generación de texto general, código, matemáticas básicas) previsiblemente degradadas o no evaluadas tras el ajuste específico; no documentadas en la ficha.
- Soporte de tool calling / function calling: no disponible en la documentación del modelo.
- Capacidades multilingües: no disponible en la documentación del modelo.
- Visión y audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Investigación en agentes textuales: el modelo sirve como política entrenada para ALFWorld y como punto de comparación reproducible frente a otras variantes del mismo experimento (`IWMreal`, `arm IWM`, rama `repro/srreal`). Es adecuado porque el repositorio incluye configuración, hashes y semilla.
- Evaluación de world models: la etapa 1 produce un modelo que predice la siguiente observación; puede usarse para medir la fidelidad de la simulación de transiciones en tareas domésticas y compararla con el entorno real.
- Reproducción de experimentos de "experiencia imaginada": el checkpoint intermedio permite estudiar el efecto de la etapa de imitation learning a mitad de calendario frente al modelo final, con un punto de control bien identificado (paso 3.500 de 5.234).
- Generación de trayectorias sintéticas de agente: dado que el modelo ha visto transiciones expertas y alternativas propias, puede emplearse para proponer acciones candidatas en entornos tipo TextWorld y filtrarlas después con un simulador.
- Baseline para ajuste fino posterior: al ser un full fine-tune sobre Llama-3.2-3B-Instruct, sirve como inicialización para nuevas etapas de entrenamiento en ALFWorld u otros entornos textuales con formato similar.
- Estudio de olvido catastrófico: comparar el rendimiento en tareas generales del modelo base frente a este checkpoint permite cuantificar cuánto se degrada la capacidad general tras el ajuste específico en ALFWorld.
- Docencia y análisis de convenciones de entrenamiento: el nombre del repositorio documenta la convención `<benchmark>_<model>_<ARM>_bs<batch>_<LABEL>.<step>.<steps>` y puede usarse como ejemplo de trazabilidad de experimentos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Condiciones |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 78,1 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, checkpoint en el paso 3.500 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, los 3,61 mil millones de parámetros ocupan aproximadamente 7,2 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 10-12 GB de VRAM en bf16. En cuantización de 8 bits, alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (estimaciones, no documentadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia en bf16 con contexto de 4.096 tokens.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 (RTX 3060 12 GB, RTX 4070, RTX 4090) y en tarjetas de 8 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión a GGUF), transformers con `AutoModelForCausalLM`. El formato publicado es safetensors, por lo que llama.cpp y Ollama necesitan conversión previa.
- Latencia y throughput estimados: no disponibles en la documentación del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`alfworld_Llama-3.2-3B_IWMreal_...`) | 3,61 mil millones | 4.096 tokens | 78,1 % de exito (split seen, 128 episodios) | llama3.2 | Hugging Face, 25 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3,61 mil millones | 128.000 tokens (según Llama 3.2) | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Otros arm del proyecto `imagined-experience` | 3,61 mil millones | no disponible | no disponible | llama3.2 | no disponible en la informacion proporcionada |

No se dispone de datos comparativos de otros modelos ajustados específicamente para ALFWorld en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.500 de 5.234): no representa el modelo final del experimento y su rendimiento puede ser inferior al del checkpoint completo.
- Dominio muy restringido: entrenado exclusivamente sobre ALFWorld y transiciones de world model; no es adecuado como modelo de propósito general.
- Sesgos: no documentados por el autor; al derivar de Llama 3.2 hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: alto fuera del dominio de ALFWorld; dentro del entorno, las acciones generadas pueden ser inválidas si el estado no se corresponde con las transiciones vistas.
- Limitación de contexto: la longitud máxima de entrenamiento es de 4.096 tokens, inferior a la ventana nativa de Llama 3.2; no se ha validado el comportamiento más allá de ese límite.
- Restricciones de licencia: la licencia Llama 3.2 Community License impone condiciones de uso comercial, atribución y política de uso aceptable; conviene revisarlas antes de cualquier despliegue productivo.
- Idiomas: no documentados; el entrenamiento se realizó sobre datos en inglés de ALFWorld, por lo que el rendimiento en castellano no está garantizado.
- Reproducibilidad: el autor indica que el estado del optimizador no se publica; solo se incluyen pesos y la carpeta `resume/` con configuración, hashes y commit.
- Uso en producción: no se documentan pruebas de robustez, seguridad ni evaluación fuera del split *seen* de ALFWorld.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.3500.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama de reproducción: `repro/srreal` en el repositorio anterior
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
- Documentación de la convención de nombres: `HF_UPLOAD.md` en el repositorio del proyecto
