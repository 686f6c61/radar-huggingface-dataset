# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.500.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.500.5234` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. El nombre codifica el contexto experimental: se trata de un entrenamiento sobre el entorno ALFWorld (tareas de agente en mundos textuales), con una variante de entrenamiento denominada "IWM" (probablemente "imagined world model" o similar) dentro del repositorio `imagined-experience`, con batch size 16 y una ventana o paso de entrenamiento (WM) de 3719.3719, y un límite de iteraciones (IL) de 500.5234.

El checkpoint corresponde al paso 500 de un schedule de 5.234 pasos, por lo que representa un estado intermedio, no final, del entrenamiento. El autor indica explícitamente que solo se publican los pesos, mientras que el estado del optimizador permanece en la máquina de entrenamiento; la carpeta `resume/` contiene la configuración exacta, hashes del dataset y el commit de git. Con 3.606.752.256 parámetros reales (según safetensors) y un tamaño de repo de 7,2 GB, es un modelo de 3B parámetros en precisión de 16 bits.

Su relevancia es fundamentalmente de investigación: se trata de un artefacto experimental para reproducir experimentos de aprendizaje por experiencia imaginada en agentes, no un modelo listo para producción. No tiene descargas ni likes, y no se han publicado resultados de benchmarks ni una model card descriptiva más allá de la nota técnica de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama-3.2-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base, no confirmados) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención causal estándar, normalización RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). No se trata de un modelo MoE ni de una arquitectura híbrida SSM. El checkpoint ha sido ajustado mediante fine-tuning sobre el modelo Instruct, partiendo de `meta-llama/Llama-3.2-3B-Instruct`.

El entrenamiento se enmarca en el repositorio `github.com/patrickamadeus/imagined-experience`, rama `repro/srreal`, con el identificador de ejecución `NR_RUN=srralfabmemo` y el brazo experimental `IWM`. El nombre sugiere un entrenamiento con "experiencia imaginada" (imagined experience) sobre ALFWorld, un benchmark de agentes textuales con tareas de navegación y manipulación de objetos en entornos domésticos simulados. El batch size es 16, y este checkpoint corresponde al paso 500 de 5.234. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. La model card no documenta innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del modelo base Llama-3.2-3B-Instruct.
- Razonamiento multi-paso orientado a agentes: el ajuste sobre ALFWorld sugiere entrenamiento para tareas de planificación y ejecución de acciones en entornos textuales.
- Posible soporte de tool calling y function calling heredado del modelo Instruct base (no confirmado en la model card).
- Capacidades multilingües heredadas del modelo base (no documentadas ni verificadas en este checkpoint).
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.
- Al ser un checkpoint intermedio (paso 500 de 5.234), sus capacidades pueden estar parcialmente desarrolladas y no representan el estado final del entrenamiento.

## Casos de uso

- Investigación en agentes textuales: reproducir los experimentos del repositorio `imagined-experience` sobre ALFWorld, cargando este checkpoint para comparar curvas de aprendizaje en el paso 500 frente a otros brazos experimentales.
- Estudio de "experiencia imaginada" en RL: analizar cómo evoluciona el comportamiento del agente cuando se entrena con rollouts imaginados, usando este checkpoint como punto de control intermedio para inspeccionar políticas emergentes.
- Evaluación de checkpoints intermedios: comparar el rendimiento en tareas de ALFWorld entre el paso 500 y el estado final del schedule de 5.234 pasos para estudiar dinámicas de entrenamiento.
- Baseline para fine-tuning de agentes: servir como punto de partida para experimentos propios de ajuste en entornos de texto, dado que ya ha sido expuesto a tareas de manipulación y navegación.
- Análisis de estabilidad del entrenamiento: inspeccionar los pesos y la carpeta `resume/` para verificar la reproducibilidad de la configuración (hashes de dataset y commit de git).
- Docencia y divulgación: ilustrar cómo se nombran y publican checkpoints experimentales en Hugging Face, incluyendo la separación entre pesos y estado del optimizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (típicamente 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2,5-3 GB (estimaciones según el tamaño de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: NVIDIA A100, H100 o L40S para inferencia en FP16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 sin problema.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión) y transformers con PyTorch.
- Latencia y throughput: no disponibles; al ser un modelo de 3B, se espera un throughput alto en GPUs modernas, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWM...) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (según model card oficial) | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, listo para producción |
| Qwen2.5-3B-Instruct | 3,1B | 32K (128K en variantes) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Hugging Face | Alternativa con licencia MIT |

La comparación con el modelo base es la más relevante: este checkpoint es un fine-tuning experimental del Llama-3.2-3B-Instruct, por lo que hereda sus limitaciones y licencia, pero añade un ajuste específico para ALFWorld que no está documentado con métricas. Frente a alternativas como Qwen2.5-3B o Phi-3.5-mini, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 o MIT) y el propósito experimental.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 500 de 5.234, por lo que el entrenamiento no ha finalizado y el rendimiento puede ser inferior al de un modelo completamente entrenado.
- Sin benchmarks publicados: no hay métricas que permitan evaluar su calidad en ALFWorld ni en tareas generales.
- Sin model card descriptiva: la documentación se limita a una nota técnica sobre el entrenamiento; no se detallan datos, sesgos ni limitaciones.
- Riesgo de alucinación: heredado del modelo base Llama-3.2-3B-Instruct, agravado por el ajuste en un dominio específico.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de ALFWorld, que puede tener sesgos en la representación de entornos domésticos.
- Limitaciones de idioma: no se confirma qué idiomas soporta este checkpoint; el ajuste en ALFWorld (en inglés) puede degradar el multilingüismo del modelo base.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial (límite de 700 millones de usuarios mensuales, obligación de atribución y restricciones de uso aceptable). Es necesario revisar la licencia antes de cualquier despliegue comercial.
- Uso en producción desaconsejado: es un artefacto de investigación sin garantías de calidad, sin pruebas de robustez y sin soporte del autor.
- Reproducibilidad: la carpeta `resume/` contiene la configuración, pero el estado del optimizador no se publica, lo que limita la reproducción exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
