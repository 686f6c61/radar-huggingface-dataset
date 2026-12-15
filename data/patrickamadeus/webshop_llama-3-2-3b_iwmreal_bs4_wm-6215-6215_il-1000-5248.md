# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.1000.5248

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` realizado por el usuario patrickamadeus sobre el entorno WebShop (compra online simulada). El modelo forma parte del brazo experimental `IWMreal` del proyecto `imagined-experience`, cuyo objetivo es evaluar si el entrenamiento con un modelo del mundo (world model) seguido de imitación de expertos mejora el rendimiento de un agente en tareas de navegación web con objetivos sintéticos.

Los pesos corresponden al paso 1.000 de una segunda etapa de 5.248 pasos de imitación de expertos (IL), inicializada tras una primera etapa de 6.215 pasos sobre 24.860 filas de world model. El repositorio contiene únicamente los pesos en safetensors (7,2 GB), sin estado del optimizador; la configuración exacta, hashes del dataset y commit de git se guardan en la carpeta `resume/`.

Es relevante como artefacto de investigación reproducible para estudiar el efecto del preentrenamiento con transiciones reales frente a alternativas generadas por el propio modelo, y no como un modelo de propósito general: el checkpoint está a un 26 % del schedule de la segunda etapa y sus métricas son específicas de WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (max length declarado) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles en la model card (heredados del modelo base Llama 3.2, que soporta inglés y otros idiomas oficiales de Llama 3.2) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0. El entrenamiento se divide en dos etapas:

1. **Etapa world model (`WM.6215.6215`)**: 24.860 filas de transiciones `(estado, acción) -> siguiente observación real`, compuestas por transiciones de expertos y por alternativas propuestas por el propio Llama-3.2-3B-Instruct junto con su resultado real. Se completó 1,00 época (6.215 pasos de 6.215, batch efectivo 4).
2. **Etapa de imitación de expertos (`IL.1000.5248`)**: 15.678 filas expertas liberadas del dataset `osunlp/early-experience` (`webshop/expert_sft.jsonl`). El checkpoint publicado corresponde al paso 1.000 de 5.248, es decir, 0,26 épocas.

La innovación metodológica no está en la arquitectura (Llama 3.2 estándar) sino en el pipeline de datos: el modelo del mundo se entrena con transiciones reales y con alternativas generadas por el propio modelo base, y después se inicializa la etapa de imitación desde esos pesos. El nombre del repositorio codifica el benchmark (`webshop`), el modelo, el brazo (`IWMreal`), el batch (`bs4`) y los pasos de cada etapa.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados de Llama-3.2-3B-Instruct.
- Actuación como agente en el entorno WebShop: selección de acciones de búsqueda y compra a partir de observaciones textuales de la tienda.
- Modelado de transiciones `(estado, acción) -> siguiente observación` en el dominio WebShop (etapa world model).
- Razonamiento multi-paso limitado al horizonte de 15 pasos usado en la evaluación.
- Soporte de tool calling / function calling: no documentado en la model card (el modelo base Llama 3.2 lo soporta, pero no se verifica en este checkpoint).
- Capacidades multilingües: no documentadas en la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- **Investigación en agentes web**: evaluar el efecto de entrenar primero un world model y luego imitar expertos en WebShop, comparando el brazo `IWMreal` con otros brazos del proyecto `imagined-experience`.
- **Reproducción de experimentos**: el repositorio incluye `resume/` con la configuración exacta, hashes del dataset y commit de git, lo que permite reproducir el paso 1.000 de la etapa IL sobre `osunlp/early-experience`.
- **Punto de partida para continuar el schedule**: al ser un snapshot al 26 % de la etapa IL, sirve como inicialización para completar los 5.248 pasos o para hacer ablaciones sobre el número de pasos de world model.
- **Generación de datos sintéticos de transiciones**: el modelo puede proponer acciones alternativas en WebShop para enriquecer el dataset de world model, tal como se hizo en la etapa 1.
- **Evaluación de robustez en entornos simulados**: usar el checkpoint como referencia de un agente parcialmente entrenado para medir la degradación frente al modelo base Instruct.
- **Estudio de la licencia y trazabilidad de derivados**: ejemplo práctico de un derivado de Llama 3.2 con nombre estructurado y metadatos de procedencia, útil para auditorías de modelos open source.

## Benchmarks y rendimiento

Evaluación en WebShop con 256 episodios extraídos como validación de `verl-agent` (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos, temperatura 0,4, pesos en el update 1.000 de 5.248:

| Metrica | Valor |
|---|---|
| Success rate | 14,1 |
| Score | 55,2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contexto de 4.096 tokens.
- En cuantización de 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2,5 GB (estimaciones basadas en el tamaño de pesos, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia cómoda en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización 4/8 bits, en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no incluida), Ollama (previa conversión), transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal (este) | 3,6 B | 4.096 (entrenamiento) | Agente WebShop, snapshot IL 26 % | llama3.2 | Hugging Face, 31 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | Instrucciones generales | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Instrucciones generales, multilingüe | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | Instrucciones generales | MIT | Hugging Face |

La comparativa de rendimiento específico en WebShop con los modelos alternativos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 1.000 de 5.248 pasos de la etapa IL (0,26 épocas), por lo que el rendimiento está lejos del modelo final del schedule.
- Dominio muy restringido: entrenado exclusivamente para WebShop; no es un modelo de propósito general.
- Métricas modestas: success rate 14,1 y score 55,2 en la evaluación declarada, con 256 episodios y temperatura 0,4; la varianza entre semillas no se reporta.
- Sin datos de sesgo, alucinación o comportamiento fuera de dominio; hereda los sesgos de Llama 3.2.
- Idiomas no documentados explícitamente en la model card.
- Licencia llama3.2: uso comercial sujeto a los términos de la Llama 3.2 Community License (incluye restricciones de atribución y umbral de usuarios activos mensuales).
- No se publican cuantizaciones ni scripts de conversión; el despliegue con llama.cpp u Ollama requiere trabajo adicional.
- El estado del optimizador no está en el repositorio (solo en la máquina de entrenamiento), lo que impide reanudar el entrenamiento exactamente desde este checkpoint sin reconstruirlo.
- La fecha de creación del repositorio (2026-12-12) y el nombre del proyecto indican un experimento reciente con poca validación externa (31 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.1000.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama de reproducción: `repro/srreal` en el repositorio anterior
- Dataset de expertos: `osunlp/early-experience` (archivo `webshop/expert_sft.jsonl`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Documentación de procedencia citada en la model card: `report/DESIGN.md`, `report/DECISIONS.md` (D-107, D-108) y `HF_UPLOAD.md` en el repositorio del proyecto
