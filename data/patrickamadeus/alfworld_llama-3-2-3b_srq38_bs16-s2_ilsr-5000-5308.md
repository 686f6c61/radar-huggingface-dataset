# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.5000.5308

## Resumen

`alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.5000.5308` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un punto de control intermedio (paso 5.000 de un total de 5.308) de un experimento de entrenamiento orientado a tareas de agente en el entorno ALFWorld, un banco de pruebas de manipulación de objetos en mundos de texto.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original (3.606.752.256 parámetros en pesos safetensors), por lo que hereda sus capacidades generales de generación de texto y razonamiento, pero está especializado mediante aprendizaje por refuerzo o ajuste supervisado (los detalles exactos no se especifican en la información disponible) para resolver tareas de agente en ALFWorld. El nombre del repositorio sugiere una configuración con tamaño de lote 16, semilla o variante "s2", y una variante de entrenamiento denominada "ILSR" (posiblemente "Imitation Learning + Self-Refinement" u otra técnica, no confirmada).

La relevancia de este checkpoint es principalmente para investigadores que estudian el ajuste fino de modelos pequeños en entornos de agente y para quienes quieran reproducir o comparar experimentos de ALFWorld con Llama-3.2-3B. Al ser un peso intermedio y no un modelo final, su uso en producción no está recomendado sin una evaluación adicional. La licencia es la misma que la del modelo base (Llama 3.2), lo que permite uso comercial bajo las condiciones de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base: 128.000 tokens según Llama 3.2, no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (el base soporta multilingue, pero no se especifica en este checkpoint) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.600 millones de parámetros con atención causal estándar y normalización RMSNorm. No se introduce ninguna modificación arquitectónica conocida; el checkpoint mantiene la misma estructura que el modelo base, incluyendo su tokenizador y su ventana de contexto (presumiblemente 128.000 tokens, aunque no se confirma en la información proporcionada).

El entrenamiento se realizó sobre el entorno ALFWorld, un conjunto de tareas de agente basadas en texto donde el modelo debe navegar, manipular objetos y completar objetivos. El checkpoint corresponde al paso 5.000 de un total de 5.308, con un tamaño de lote de 16 y una configuración de ejecución denominada `srralfq38_s2` (rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`). No se especifican el número total de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO o aprendizaje por imitación. El nombre "ILSR" podría referirse a una variante de aprendizaje por imitación con refinamiento, pero no hay confirmación en la model card.

## Capacidades

- Generación de texto y razonamiento general, heredados del Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos textuales, específicamente ALFWorld (navegación, manipulación de objetos, cumplimiento de objetivos).
- Razonamiento multi-paso para descomponer instrucciones en acciones secuenciales.
- Soporte de tool calling y function calling (heredado del modelo base, no verificado en este checkpoint).
- Capacidades multilingües del modelo base (no confirmadas para este fine-tuning).
- No se dispone de información sobre modo "thinking", visión, audio u otras capacidades especiales en este checkpoint.

## Casos de uso

- Investigación en agentes textuales: el modelo puede utilizarse como punto de partida para experimentos de reproducción en ALFWorld, comparando su rendimiento con el del Llama-3.2-3B-Instruct sin ajustar.
- Evaluación de técnicas de fine-tuning: sirve para analizar el efecto de un entrenamiento intermedio (paso 5.000 de 5.308) en tareas de manipulación de objetos y planificación.
- Generación de trayectorias de agente: puede emplearse para producir secuencias de acciones en entornos simulados de texto, útil para generar datos de entrenamiento o para estudiar el comportamiento del agente.
- Prototipado de asistentes de tareas domésticas simuladas: en un entorno de texto, el modelo puede interpretar instrucciones como "coge la taza y ponla en la mesa" y generar los pasos necesarios.
- Análisis de robustez y alucinación en agentes: al ser un checkpoint intermedio, permite estudiar cómo evoluciona la tasa de errores y la coherencia de las acciones a lo largo del entrenamiento.
- Base para experimentos de curriculum learning: dado que el checkpoint está a mitad del schedule, puede usarse para comparar el rendimiento antes y después de completar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB (3.600 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,6 GB; en 4 bits: alrededor de 1,8 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: NVIDIA A100 (40 GB o 80 GB) para FP16 sin problemas; RTX 4090 (24 GB) para FP16 con margen; RTX 3090 (24 GB) también viable.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB) con cuantización de 8 bits o 4 bits; en RTX 4090 sin cuantización.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, Text Generation Inference (TGI), Transformers con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.5000.5308 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones (aproximado) | 128.000 tokens | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3.090 millones | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.800 millones | 128.000 tokens | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo para este checkpoint en ALFWorld ni en benchmarks estándar.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 5.000 de 5.308), no el modelo final; su rendimiento puede ser inferior al de un modelo completamente entrenado.
- No se han publicado métricas de evaluación, por lo que se desconoce su calidad real en tareas de agente.
- El modelo está especializado en ALFWorld; su rendimiento en otras tareas de agente o en conversación general puede degradarse respecto al base.
- Riesgo de alucinación y de generar acciones inválidas en entornos no vistos.
- Sesgos heredados del Llama-3.2-3B-Instruct, no evaluados en este fine-tuning.
- La licencia llama3.2 impone restricciones de uso comercial y requiere el cumplimiento de la política de uso aceptable de Meta.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- No se especifican los idiomas soportados en este checkpoint; el base es multilingüe, pero el fine-tuning puede haber reducido esa capacidad.
- El estado del optimizador no se incluye, solo los pesos; no es posible reanudar el entrenamiento exactamente desde este punto sin la configuración adicional (que se menciona en `resume/` pero no se detalla).

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.5000.5308
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
