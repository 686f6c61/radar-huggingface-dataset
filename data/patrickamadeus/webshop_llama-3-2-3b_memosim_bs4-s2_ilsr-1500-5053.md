# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.1500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.1500.5053 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. No se trata de un modelo nuevo entrenado desde cero, sino de una instantánea de pesos correspondiente al paso 1.500 de un calendario de entrenamiento de 5.053 pasos, dentro de un experimento de investigación sobre agentes que operan en entornos WebShop (comercio electrónico simulado). El nombre codifica los hiperparámetros del experimento: arm MemoSim, batch size 4, semilla 2 y una tasa ILSR de 0,1500.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros y una ventana de contexto de 128.000 tokens (la estándar de la familia Llama 3.2). El ajuste fino parece orientado a tareas de razonamiento multi-paso y toma de decisiones secuencial en entornos simulados, un área de investigación activa en el desarrollo de agentes autónomos.

Su relevancia es fundamentalmente académica y experimental: se publica como material reproducible de un experimento (el repositorio imagined-experience en GitHub), no como un modelo listo para producción. El checkpoint incluye únicamente los pesos, no el estado del optimizador, y el directorio resume/ contiene la configuración exacta, los hashes del dataset y el commit de git. Cualquier uso debe considerar que es un artefacto intermedio de un proceso de entrenamiento en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (heredados del modelo base: principalmente ingles y multilingue limitado) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), activaciones SwiGLU, normalización RMSNorm y codificación posicional RoPE. El modelo base fue entrenado por Meta con aproximadamente 9 billones de tokens y posteriormente alineado mediante RLHF y DPO. El checkpoint aquí descrito no modifica esa arquitectura, sino que aplica un ajuste fino adicional sobre ella.

El ajuste fino forma parte del proyecto imagined-experience (rama repro/srreal), un experimento sobre agentes que aprenden mediante experiencia imaginada o simulada en el entorno WebShop. Los detalles concretos del dataset de ajuste no están disponibles en la información proporcionada; la model card solo indica que el directorio resume/ contiene los hashes del dataset y la configuración exacta. El checkpoint corresponde al paso 1.500 de 5.053, con batch size 4 y semilla 2, lo que sugiere un entrenamiento relativamente corto y de investigación, no un ajuste fino extensivo de producción. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de las propias del modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredados de Llama 3.2 3B Instruct.
- Razonamiento multi-paso orientado a agentes en entornos simulados (WebShop), presumiblemente reforzado por el ajuste fino.
- Toma de decisiones secuenciales y selección de acciones en entornos de comercio electrónico simulado.
- Soporte de tool calling y function calling heredado del modelo base Instruct.
- Capacidades multilingües limitadas, las del modelo base (predominantemente inglés).
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Investigación en agentes basados en lenguaje: el checkpoint sirve como punto de partida o referencia para reproducir el experimento imagined-experience y comparar el comportamiento del agente en el paso 1.500 frente a otros checkpoints de la misma ejecución.
- Evaluación de aprendizaje por experiencia simulada: permite analizar cómo evoluciona la política del agente en WebShop a medida que avanza el entrenamiento, usando este checkpoint como muestra intermedia.
- Reproducibilidad académica: combinado con el directorio resume/ (configuración, hashes y commit), permite replicar exactamente el estado del entrenamiento en el paso 1.500.
- Estudio de ajuste fino sobre modelos pequeños: útil para investigadores que analizan el efecto de hiperparámetros como batch size 4 o la tasa ILSR en modelos de 3B parámetros.
- Prototipado de agentes de compra simulada: en un entorno de desarrollo controlado, se puede probar el comportamiento del modelo en tareas de navegación y selección de productos dentro de WebShop.
- Base para experimentos de comparación: al ser un checkpoint intermedio, sirve como referencia para medir la contribución del resto del entrenamiento (pasos 1.500 a 5.053) en el rendimiento final del agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 10-12 GB de VRAM.
- En cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2,5 GB, aunque no se han publicado cuantizaciones oficiales de este checkpoint.
- GPU recomendadas: NVIDIA A100, H100 o L40S para inferencia en FP16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 4070 (12 GB) con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque requerirían convertir los pesos safetensors a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; al ser un modelo de 3B, se espera un throughput alto en GPU modernas, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim (este checkpoint) | 3,6B | 128K | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Hugging Face |

La comparación de rendimiento no está disponible para este checkpoint, ya que no se han publicado benchmarks. Frente a los modelos de la tabla, su principal diferencia es que es un artefacto de investigación con un ajuste fino específico para agentes WebShop, no un modelo generalista listo para producción.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.053): no representa el estado final del entrenamiento y su rendimiento puede ser inferior al del modelo base en tareas generales.
- No se han publicado evaluaciones de sesgo, alucinación ni seguridad para este checkpoint; hereda los riesgos del modelo base, que puede generar información falsa con fluidez.
- El ajuste fino sobre un entorno simulado (WebShop) puede degradar capacidades generales del modelo base (olvido catastrófico), especialmente en tareas ajenas al dominio de entrenamiento.
- Idiomas soportados no documentados; se espera un comportamiento predominantemente en inglés, con posible degradación en castellano.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la Llama 3.2 Community License, que incluye restricciones (por ejemplo, para entidades con más de 700 millones de usuarios mensuales) y obligaciones de atribución ("Built with Llama").
- Solo se publican los pesos, no el estado del optimizador; no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración adicional.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; no hay garantías de calidad ni soporte.
- No se debe usar en producción sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.1500.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
