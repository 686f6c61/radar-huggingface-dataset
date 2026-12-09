# patrickamadeus/textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.100.148

## Resumen

textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.100.148 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en TextCraft, un entorno de fabricación basado en texto donde un agente debe ejecutar secuencias de acciones para alcanzar un objetivo (por ejemplo, fabricar un objeto combinando materiales). El nombre codifica el pipeline de entrenamiento: primero un modelo del mundo implícito (IWM, implicit world modeling) sobre 16.200 filas de pares (estado, acción) hacia la siguiente observación, y después imitación de 2.992 trayectorias expertas.

El interés técnico del modelo está en su estrategia de entrenamiento en dos etapas: la primera etapa enseña al modelo a predecir las consecuencias reales de acciones alternativas (recolectadas con rewind), y la segunda etapa imita directamente las trayectorias de un experto. Esta combinación de modelado del mundo seguido de imitación es poco habitual en modelos pequeños y resulta relevante para quienes investigan agentes basados en modelos de lenguaje con planificación a corto plazo en entornos de texto.

El modelo tiene 3.606.752.256 parámetros, un tamaño de repositorio de 7,2 GB y una ventana de contexto de 4.096 tokens durante el entrenamiento. La segunda etapa quedó como una instantánea en el paso 100 de 148, por lo que los pesos no corresponden a un entrenamiento finalizado. La licencia es llama3.2, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, fine-tune completo) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin documentar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (no LoRA) del transformer decoder-only Llama-3.2-3B-Instruct, entrenado con LlamaFactory SFT en bf16 con paged AdamW de 8 bits, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0. El entrenamiento se divide en dos etapas secuenciales. La primera, denominada IWM (implicit world modeling, "Early Experience"), entrena al modelo sobre 16.200 filas que mapean (estado, acción) a la siguiente observación, recolectadas con la técnica de rewind; se completó una época en 507 pasos con batch efectivo de 32. La segunda etapa, IL (imitation learning), entrena sobre 2.992 trayectorias expertas, una fila por paso, y quedó como instantánea en el paso 100 de un schedule de 148 pasos (1,07 épocas).

La innovación principal es el orden de las etapas: primero se enseña al modelo a predecir las consecuencias de acciones alternativas (modelado del mundo) y después se le entrena para imitar al experto. Ambos conjuntos de datos provienen del proyecto osunlp/early-experience, en las particiones textcraft/iwm_sft.jsonl y textcraft/expert_sft.jsonl. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento de corto alcance, heredados del modelo base Llama-3.2-3B-Instruct.
- Planificación de secuencias de acciones en el entorno TextCraft: dado un objetivo de fabricación, producir los pasos para alcanzarlo.
- Modelado del mundo implícito: predecir la siguiente observación a partir de un estado y una acción, capacidad adquirida en la primera etapa.
- Imitación de trayectorias expertas en tareas de fabricación basadas en texto.
- Soporte de tool calling y function calling: no documentado específicamente para este fine-tune; el modelo base lo soporta, pero no hay evidencia de que se conserve tras el ajuste.
- Capacidades multilingües: no documentadas para este fine-tune.
- Modo thinking: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Agentes en entornos de fabricación basados en texto: el modelo puede ejecutar episodios completos de TextCraft de hasta 20 rondas, eligiendo acciones para transformar materiales en el objeto objetivo, tal como se evalúa en la model card.
- Investigación en modelado del mundo para agentes: sirve como referencia para estudiar si preentrenar con pares (estado, acción) mejora la imitación posterior en entornos de texto con estado discreto.
- Evaluación de estrategias de entrenamiento en dos etapas: útil para comparar IWM frente a imitación directa en tareas de planificación de horizonte corto con modelos de 3B parámetros.
- Generación de datos sintéticos de trayectorias: dado un objetivo, el modelo puede proponer secuencias de acciones que después se filtran o validan contra el simulador.
- Baseline para experimentos de ajuste fino con LlamaFactory: la receta completa (learning rate, schedule, batch, precisión) está documentada y es reproducible.
- Estudio de la degradación por instantáneas intermedias: al ser un checkpoint en el paso 100 de 148, permite analizar el efecto de evaluar pesos a mitad de schedule frente a pesos finales.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| TextCraft | 170 objetivos sin trayectoria publicada, un episodio por objetivo, 20 rondas, temperatura 0,4, pesos en la actualización 100 de 148 | 46,5 % de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican versiones cuantizadas en el repo.
- GPU recomendadas: A100 o H100 para evaluación por lotes y throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 (RTX 3060 Ti 8 GB, RTX 3070, RTX 4060 Ti 16 GB) y en tarjetas con 4-6 GB si se cuantiza, aunque no hay GGUF oficial.
- Opciones de despliegue: vLLM y TGI para servir en bf16; llama.cpp u Ollama requerirían convertir los pesos safetensors a GGUF, paso no documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWM (este modelo) | 3,6 B | 4.096 | Agentes TextCraft, modelado del mundo + imitación | llama3.2 | Hugging Face, 36 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | Instrucciones generales, tool calling | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de la familia Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Instrucciones generales, multilingüe | Apache 2.0 (variantes) | Hugging Face |

La comparación directa con el modelo base es la más informativa: este fine-tune sacrifica parte de la generalidad y del contexto largo (4.096 frente a 128.000 tokens) a cambio de especialización en TextCraft. No se dispone de resultados de benchmarks de los modelos alternativos en TextCraft para comparar el 46,5 % de éxito.

## Limitaciones y advertencias

- Es un checkpoint intermedio: la etapa de imitación se detuvo en el paso 100 de 148, por lo que los pesos no corresponden a un entrenamiento completado y el rendimiento puede no ser el máximo alcanzable.
- Especialización estrecha: el modelo está ajustado para TextCraft y es probable que haya perdido capacidades generales del modelo base, como tool calling o conversación multilingüe.
- Ventana de contexto de 4.096 tokens, muy inferior a los 128.000 del modelo base; no apta para documentos largos ni conversaciones extensas.
- Riesgo de alucinación en la predicción de observaciones: el modelado del mundo implícito puede generar transiciones plausibles pero incorrectas en el entorno.
- Idiomas soportados no documentados; no hay evidencia de que el ajuste haya preservado el multilingüismo del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución heredadas de Meta; conviene revisar los términos antes de un despliegue en producción.
- Sin datos de sesgos publicados; al derivar de Llama 3.2, hereda los sesgos del modelo base, pero no se han evaluado tras el fine-tune.
- Solo 36 descargas y 0 likes: no hay validación comunitaria ni informes independientes de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.100.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento (proyecto Early Experience): https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
