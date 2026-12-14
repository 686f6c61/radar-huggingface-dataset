# nenuadrian/mvGPT-checkpoints

## Resumen

mvGPT-checkpoints es una colección de puntos de control (checkpoints) del proyecto educativo Minimum Viable GPT (mvGPT), desarrollado por el autor independiente nenuadrian para una serie de YouTube en la que se entrena un modelo de lenguaje desde cero delante de la cámara. No es un modelo único, sino un repositorio de 5,9 GB que agrupa el resultado de cada episodio: desde un transformer de 14,6M de parámetros preentrenado en diez minutos con un portátil hasta un modelo de 110,2M de parámetros entrenado sobre FineWeb-Edu durante una noche en una RTX 4090.

El interés del repositorio es didáctico y de reproducibilidad: cada archivo `model.pt` contiene la configuración, los pesos y el tokenizador, y se carga con la función `load_checkpoint` de la librería mvGPT. La serie cubre el ciclo completo de alineamiento y arquitecturas alternativas: preentrenamiento, SFT, DPO, PPO con distintos pesos de KL, LoRA, embeddings posicionales rotatorios (RoPE), tokenizador BPE, entrenamiento distribuido (DDP), modelos de difusión enmascarada, ajuste para tool calling, agentes multi-rol, extensión de contexto con PI y YaRN, y arquitecturas Hyena e híbridas Hyena-atención.

Es relevante ahora porque ofrece, con licencia MIT, un conjunto de referencia pequeño y ejecutable en hardware de consumo para estudiar técnicas modernas de entrenamiento y alineamiento sin necesidad de infraestructura industrial. No obstante, se trata de modelos de juguete orientados al aprendizaje, no de asistentes listos para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (variantes con RoPE, BPE, difusión enmascarada, Hyena e híbrida Hyena-atención) |
| Parametros totales | Desde 14,6M (pretrain) hasta 110,2M (pretrain-web); 91,3M en pretrain-ddp |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en los modelos long-pi y long-yarn; ventanas de 1.024 en small-attention-1024 y small-hyena-1024; no disponible para el resto |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `adapters.pt`, `sae.pt`) |

## Arquitectura y entrenamiento

Los modelos base son transformers decoder-only de escala reducida (14,6M a 110,2M de parámetros) entrenados sobre TinyStories y TinyStoriesInstruct para las primeras fases, y sobre FineWeb-Edu (3,6B tokens) para los modelos web. La serie explora variantes arquitectónicas concretas: sustitución de la atención por capas Hyena (`web-hyena`), híbridos con atención solo en los bloques 3 y 9 (`web-hybrid`), y modelos de difusión enmascarada (`pretrain-rope-bpe-diffusion`, `diffusion-ddp`), incluidos los convertidos desde modelos de predicción del siguiente token.

El entrenamiento abarca el pipeline de alineamiento completo: SFT sobre TinyStories-Instruct, DPO, PPO con pesos de KL de 0,05 y 0,5, y LoRA con fusión de adaptadores. También incluye entrenamiento distribuido con DDP en 4 RTX 4090 (30 minutos para el modelo de 91,3M), extensión de contexto mediante Position Interpolation (PI) y YaRN hasta 4.096 tokens, y un autoencoder disperso (SAE) de 12.288 características y 32 activas por token entrenado sobre el stream tras el bloque 6 del modelo web. Los tiempos de entrenamiento son deliberadamente cortos (de 5 a 30 minutos, salvo la noche del modelo web), lo que refleja el carácter demostrativo del proyecto.

## Capacidades

- Generación de texto en inglés a pequeña escala, orientada a relatos simples (TinyStories) y texto educativo web (FineWeb-Edu).
- Ajuste de instrucciones mediante SFT y alineamiento con DPO y PPO.
- Tool calling básico: el checkpoint `tools` está ajustado para invocar una calculadora.
- Comportamiento de agente multi-rol: el checkpoint `agent` cubre tres roles y `graph-agent` añade un cuarto rol para consultar smollerGraph en Cypher.
- Consulta de grafos en Cypher mediante el checkpoint `graph`.
- Extensión de contexto hasta 4.096 tokens con PI y YaRN.
- Generación no autorregresiva mediante difusión enmascarada en los checkpoints de difusión.
- Capacidades multilingües: no disponibles (solo inglés).

## Casos de uso

- Estudio del pipeline de alineamiento: reproducir paso a paso SFT, DPO y PPO sobre un modelo de 14,6M de parámetros para entender el efecto de cada etapa sin coste de infraestructura.
- Docencia y formación: usar los checkpoints como material de clase para explicar tokenización por palabras frente a BPE, RoPE y entrenamiento distribuido con resultados observables en minutos.
- Experimentación con arquitecturas alternativas: comparar `small-attention-1024` frente a `small-hyena-1024` en igualdad de canales y ventana para medir el impacto de Hyena frente a la atención.
- Investigación en difusión para lenguaje: partir de `diffusion-ddp-converted` para estudiar la conversión de un modelo autorregresivo a difusión enmascarada con un presupuesto de 15 minutos en 4 RTX 4090.
- Análisis de interpretabilidad: emplear el SAE de 12.288 características para inspeccionar activaciones del modelo web tras el bloque 6 y estudiar representaciones dispersas.
- Prototipado de agentes y tool calling: usar `agent` y `graph-agent` como banco de pruebas de bajo coste para diseñar flujos multi-rol y llamadas a herramientas antes de escalar a modelos mayores.
- Extensión de contexto: evaluar PI frente a YaRN en `long-pi` y `long-yarn` para comparar calidad a 4.096 tokens con un modelo de 110,2M de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta tiempos de entrenamiento y tamaños de modelo, no métricas de evaluación (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; un modelo de 110,2M de parámetros en fp32 ocupa aproximadamente 0,44 GB de pesos, y en fp16 alrededor de 0,22 GB, más el estado del optimizador y activaciones durante el entrenamiento.
- GPU recomendadas: RTX 4090 para entrenamiento (la serie usa 4 unidades para DDP); cualquier GPU consumer moderna sirve para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU para los checkpoints más pequeños.
- Opciones de despliegue: la librería propia mvGPT (`load_checkpoint`); para transformers y Transformers.js existe el modelo en `nenuadrian/mvGPT`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mvGPT-checkpoints (pretrain-web) | 110,2M | no disponible (4.096 en variantes long) | MIT | Hugging Face |
| TinyLlama | 1,1B | 2.048 | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face |

La comparación es aproximada: mvGPT-checkpoints es una colección didáctica con múltiples variantes, no un modelo único con benchmarks publicados, por lo que no es posible comparar rendimiento de forma rigurosa con las alternativas.

## Limitaciones y advertencias

- Modelos de juguete: el tamaño (14,6M-110,2M) y los tiempos de entrenamiento (minutos) limitan severamente la calidad y coherencia del texto generado.
- Solo inglés: no hay soporte multilingüe documentado.
- Riesgo elevado de alucinación y de generar texto incoherente, especialmente en los checkpoints entrenados solo con TinyStories.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Contexto limitado: la mayoría de checkpoints no documentan ventana; solo las variantes long alcanzan 4.096 tokens.
- Orientado a educación y experimentación, no a producción: no se documentan garantías de estabilidad, seguridad ni filtrado de contenido.
- Licencia MIT: permite uso comercial, pero la ausencia de evaluación de sesgos y seguridad hace desaconsejable su despliegue en aplicaciones reales sin auditoría previa.
- Los checkpoints de agente y tool calling están ajustados a herramientas concretas (calculadora, smollerGraph) y no generalizan a otras APIs.

## Enlaces

- Hugging Face: https://huggingface.co/nenuadrian/mvGPT-checkpoints
- Modelo para transformers y Transformers.js: https://huggingface.co/nenuadrian/mvGPT
- Repositorio de código: https://github.com/nenuadrian/mvGPT
- Serie Minimum Viable GPT: https://mvgpt.nenuadrian.com
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset TinyStoriesInstruct: https://huggingface.co/datasets/roneneldan/TinyStoriesInstruct
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
