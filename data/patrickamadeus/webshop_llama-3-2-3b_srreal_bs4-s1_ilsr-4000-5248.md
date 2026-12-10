# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.4000.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.4000.5248 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento más largo: concretamente, los pesos corresponden al paso 4.000 de un schedule de 5.248 pasos, dentro de un experimento denominado "imagined-experience" (repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, run srrws_s1, brazo SRreal). El nombre del modelo sugiere un entrenamiento orientado a la tarea WebShop (navegación y compra en entornos web simulados), aunque la model card no lo confirma explícitamente.

El modelo hereda la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer decoder-only de aproximadamente 3.606 millones de parámetros (3,6B), con licencia Llama 3.2. El repositorio ocupa 7,2 GB e incluye únicamente los pesos en formato safetensors; el estado del optimizador no se publica, y la carpeta `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git.

Su relevancia es limitada y muy específica: se trata de un artefacto de investigación reproducible más que de un modelo listo para producción. No tiene descargas ni likes, no declara pipeline ni idiomas soportados, y no incluye resultados de evaluación. Resulta útil para quien quiera reproducir o auditar el experimento de "imagined experience" sobre WebShop, no como sustituto general del Llama-3.2-3B-Instruct.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parámetros totales | 3.606.752.256 (3,6B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128k tokens, pero el fine-tuning no lo declara) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3, del que este checkpoint hereda todos los hiperparámetros estructurales. El ajuste fino se realizó sobre el checkpoint instruct ya entrenado, partiendo de él como modelo base.

El entrenamiento corresponde al paso 4.000 de un schedule de 5.248 pasos, con tamaño de batch 4 y semilla 1 (según la nomenclatura `bs4-s1`), dentro del run `srrws_s1` y el brazo `SRreal` del proyecto "imagined-experience". El nombre del modelo apunta a la tarea WebShop, un entorno de compra web en el que el agente debe navegar y seleccionar productos; el sufijo `ILSR` podría referirse a una variante de aprendizaje por refuerzo o imitación, pero la model card no lo detalla. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la carpeta `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git para reproducibilidad.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del Llama-3.2-3B-Instruct base.
- Seguimiento de instrucciones multi-turno, con el formato de chat de Llama 3.
- Capacidad esperada de tool calling y function calling, por herencia del modelo instruct original (no verificada en este checkpoint).
- Razonamiento multi-paso orientado a agentes, presumiblemente reforzado por el entrenamiento en WebShop.
- Navegación y selección de productos en entornos web simulados (tarea WebShop), según el nombre del modelo.
- Capacidades multilingües: no declaradas; se asume el perfil multilingüe del Llama-3.2-3B-Instruct, sin garantía.
- No se declaran capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Reproducción de experimentos de agentes web: el checkpoint permite reanudar o auditar el entrenamiento en el paso 4.000 dentro del proyecto "imagined-experience", usando la configuración de `resume/` para verificar hashes y commit.
- Investigación en aprendizaje por refuerzo o imitación sobre WebShop: sirve como punto de partida para comparar el brazo `SRreal` con otras variantes del mismo run.
- Evaluación de agentes de compra simulada: se puede desplegar en el entorno WebShop para medir tasas de éxito en la selección de productos, aunque no hay métricas publicadas.
- Estudio de olvido catastrófico: al ser un fine-tuning sobre un instruct general, permite analizar cuánto se degradan las capacidades generales (MMLU, HumanEval) tras 4.000 pasos de entrenamiento específico.
- Generación de datos sintéticos de trayectorias de compra: el modelo puede producir secuencias de acciones y clics para aumentar datasets de entrenamiento de agentes.
- Baseline en pipelines de investigación: integrable con vLLM o llama.cpp para servir respuestas rápidas en experimentos de ablación, dado su tamaño de 3,6B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 9-12 GB en total según longitud de contexto).
- VRAM estimada en cuantización 8 bits: unos 4 GB; en 4 bits (GGUF Q4): unos 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para serving de alta concurrencia; RTX 4090 (24 GB) para fp16 con contexto largo; RTX 3090/4080 (16-24 GB) para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior en fp16 con contexto corto, y en GPUs de 8 GB con cuantización 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; los pesos safetensors requieren conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal (este) | 3,6B | No disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigación en el paso 4.000 |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base; capacidades generales y evaluaciones publicadas |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento multilingüe |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa con licencia MIT y contexto largo |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.000 de 5.248): no representa el modelo final del run y puede tener un rendimiento inferior al del último paso.
- No se han publicado evaluaciones ni benchmarks; no hay evidencia de que supere al Llama-3.2-3B-Instruct base en tareas generales.
- El fine-tuning específico en WebShop puede degradar capacidades generales (olvido catastrófico) y aumentar la alucinación fuera del dominio de compra.
- Sesgos conocidos: hereda los sesgos del Llama-3.2-3B-Instruct y los del dataset de entrenamiento, no documentados.
- Idiomas soportados no declarados; el uso multilingüe no está garantizado.
- Licencia Llama 3.2: restricciones de uso comercial y obligación de cumplir la política de uso aceptable de Meta; revisar los términos antes de desplegar en producción.
- El repositorio no incluye el estado del optimizador, por lo que la reanudación exacta del entrenamiento requiere reconstruirlo desde la configuración de `resume/`.
- No hay pipeline declarado ni demo; el uso requiere cargar los pesos manualmente con transformers.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.4000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
