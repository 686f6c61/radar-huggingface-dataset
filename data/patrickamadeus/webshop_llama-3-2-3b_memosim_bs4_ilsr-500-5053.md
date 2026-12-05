# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.500.5053 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un artefacto de investigación más que de un modelo listo para producción: el autor indica explícitamente que son los pesos correspondientes al paso 500 de un entrenamiento programado para 5.053 pasos, dentro de una ejecución identificada como NR_RUN=srrwsmemoq, con el brazo experimental "MemoSim" y la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El estado del optimizador no se incluye en el repositorio.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct, un transformer decoder-only denso de aproximadamente 3.212 millones de parámetros (3,21 mil millones según los pesos en safetensors), con licencia Llama 3.2 y formato de pesos safetensors. El nombre del checkpoint sugiere un entrenamiento orientado a tareas de tipo WebShop (entornos de compra simulada) con batch size 4 e ILSR (probablemente alguna variante de aprendizaje por refuerzo o imitación), aunque la model card no detalla la metodología ni los datos de entrenamiento.

Su relevancia es limitada fuera del contexto de la investigación que lo genera: no tiene descargas ni "likes", no se publican resultados de benchmarks, y el autor lo presenta únicamente como un punto intermedio de una ejecución reproducible. Es útil para quien quiera reproducir o auditar el experimento "imagined-experience", no como base para aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 (3,21 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 (license: llama3.2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA, grouped-query attention) y RoPE, tal como define Meta en la familia Llama 3.2. Este checkpoint no modifica la arquitectura; solo ajusta los pesos mediante fine-tuning. El repositorio contiene únicamente los pesos del paso 500 de un entrenamiento de 5.053 pasos, con estado del optimizador retenido en la máquina de entrenamiento y una carpeta resume/ con la configuración exacta, hashes del dataset y commit de git.

Según la model card, el entrenamiento pertenece a la ejecución NR_RUN=srrwsmemoq, brazo "MemoSim", rama repro/srreal del repositorio imagined-experience. El nombre del checkpoint (webshop, bs4, ILSR) apunta a un entorno tipo WebShop con batch size 4 y una variante de aprendizaje denominada ILSR, pero no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct, aunque el ajuste fino puede haber alterado su comportamiento original.
- Capacidad potencial para tareas de tipo WebShop (navegación de catálogos, selección de productos, interacción con entornos de compra simulada), deducida del nombre del checkpoint y no verificada en la model card.
- Soporte de tool calling / function calling: no confirmado para este checkpoint (el modelo base lo soporta, pero el fine-tuning puede degradarlo).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; el modelo base soporta ocho idiomas oficiales (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), pero no se garantiza que el ajuste fino las preserve.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite auditar el estado del entrenamiento en el paso 500 de la ejecución srrwsmemoq dentro del repositorio imagined-experience, comparando curvas de aprendizaje con los checkpoints posteriores.
- Estudio de dinámicas de ajuste fino sobre Llama 3.2 3B: al ser un punto intermedio, sirve para analizar cómo evolucionan los pesos y el comportamiento a lo largo del entrenamiento (paso 500 de 5.053).
- Evaluación de metodologías ILSR en entornos WebShop: útil para investigadores que quieran contrastar la variante ILSR con otras técnicas de aprendizaje por refuerzo o imitación en tareas de compra simulada.
- Base para experimentos de continuación de entrenamiento: al incluir la configuración y los hashes en resume/, se puede reanudar el entrenamiento desde este punto en una máquina propia.
- Docencia y formación en fine-tuning de LLM: ejemplo real de artefacto intermedio con metadatos de reproducibilidad (commit, hashes, configuración).
- Pruebas de robustez y alineación: permite estudiar si un checkpoint parcial de un fine-tuning conserva o pierde las salvaguardas del modelo base Instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (estimaciones basadas en el tamaño de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 y en tarjetas con 4-6 GB si se cuantiza (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a GGUF para las herramientas que lo requieran.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.500.5053 | 3,21 mil millones | No disponible | Llama 3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 mil millones | 128k tokens | Llama 3.2 | Hugging Face (ampliamente usado) | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,09 mil millones | 32k tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 mil millones | 128k tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 5.053): su rendimiento está por debajo del modelo final y no representa el resultado completo del entrenamiento.
- No se han publicado benchmarks ni evaluaciones de calidad; no hay evidencia de que supere o iguale al modelo base en ninguna tarea.
- El ajuste fino puede haber degradado capacidades del modelo base (tool calling, multilingüismo, alineación), sin que el autor lo documente.
- Riesgo de alucinación y sesgos: no evaluados para este checkpoint; se heredan los del modelo base y se añaden los del dataset de ajuste, no especificado.
- Restricciones de licencia: la licencia Llama 3.2 impone condiciones de uso comercial, atribución y políticas de uso aceptable; es necesario revisarlas antes de cualquier despliegue.
- Idiomas soportados no confirmados; el ajuste fino podría haber reducido el soporte multilingüe del modelo base.
- El estado del optimizador no está incluido, por lo que la reanudación exacta del entrenamiento requiere reconstruirlo a partir de la configuración en resume/.
- Sin descargas ni validación comunitaria: no hay señales de que el artefacto haya sido probado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.500.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
