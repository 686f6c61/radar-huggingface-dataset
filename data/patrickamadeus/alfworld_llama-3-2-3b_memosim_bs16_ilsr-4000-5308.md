# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.4000.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.4000.5308 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un experimento de investigación sobre aprendizaje por refuerzo o imitación en entornos de agente, entrenado sobre el benchmark ALFWorld y generado en el marco del repositorio github.com/patrickamadeus/imagined-experience (rama repro/srreal). No es un modelo de propósito general nuevo, sino una variante especializada del Llama 3.2 3B Instruct orientada a tareas de navegación y manipulación de objetos en entornos textuales.

El checkpoint corresponde al paso 4.000 de un schedule de 5.308 pasos, con un tamaño de batch de 16 (bs16) y la variante de entrenamiento denominada MemoSim. El repositorio incluye únicamente los pesos en formato safetensors, junto con una carpeta resume/ que contiene la configuración exacta de entrenamiento, hashes del dataset y el commit de git. No se incluye el estado del optimizador.

Por su naturaleza experimental y su bajo número de descargas (0) y likes (0), se trata de un artefacto de investigación más que de un modelo listo para producción. Su interés radica en documentar una receta concreta de entrenamiento de agentes sobre ALFWorld con Llama 3.2 3B, y en servir como punto de partida para reproducir o comparar experimentos de aprendizaje en entornos interactivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado sobre Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros con atención causal estándar y RoPE. Sobre esta base se ha realizado un ajuste fino cuyo detalle exacto no se documenta en la model card más allá de los metadatos del entrenamiento: run NR_RUN=srralfmemo, brazo MemoSim, rama repro/srreal del repositorio imagined-experience, batch size 16 y checkpoint en el paso 4.000 de 5.308.

El nombre del checkpoint sugiere un entrenamiento sobre ALFWorld (entorno textual de tareas domésticas) con una variante denominada MemoSim, probablemente relacionada con simulación de memoria o de experiencias imaginadas durante el aprendizaje. El sufijo ILSR podría corresponder a una variante de aprendizaje por imitación o refuerzo, pero no se aporta definición explícita. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La carpeta resume/ del repositorio contiene la configuración exacta y los hashes del dataset, lo que permite reproducir el experimento, pero esa información no se detalla en la model card.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del modelo base Llama 3.2 3B Instruct (no se confirma el conjunto exacto de idiomas para este checkpoint).
- Razonamiento multi-paso orientado a tareas de agente en entornos textuales, especialmente las tareas de ALFWorld (navegar entre habitaciones, recoger y colocar objetos, seguir instrucciones compuestas).
- Formato de instrucciones heredado del modelo Instruct base, con soporte de plantillas de chat de Llama 3.2.
- Posible soporte de tool calling y function calling heredado del modelo base, aunque no se documenta ni se valida en este checkpoint.
- Capacidad de seguir trayectorias de acciones y generar comandos de acción en formato textual (acciones tipo go to, take, put, etc., típicas de ALFWorld).
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación en aprendizaje de agentes: el checkpoint sirve como referencia para reproducir y comparar el entrenamiento MemoSim sobre ALFWorld con Llama 3.2 3B, usando la configuración de resume/ para replicar el experimento.
- Evaluación de políticas de navegación en entornos textuales: se puede integrar en el entorno ALFWorld para medir tasas de éxito en tareas domésticas simuladas y comparar con el modelo base sin ajustar.
- Estudio de olvido catastrófico: al ser un ajuste fino sobre un modelo Instruct, permite analizar cuánto se degradan las capacidades generales del base tras el entrenamiento específico de agente.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones etiquetadas para aumentar datasets de entrenamiento de otros agentes en dominios similares.
- Baseline en competiciones o benchmarks de agentes textuales: útil como punto de comparación de bajo coste (3B parámetros) frente a modelos mayores en tareas de ALFWorld.
- Docencia y experimentación reproducible: al incluir configuración, hashes y commit, es adecuado para cursos o talleres sobre ajuste fino de agentes con recursos limitados.
- Prototipado de asistentes de instrucciones paso a paso en dominios cerrados, siempre que se valide previamente su comportamiento fuera de ALFWorld.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- Cuantización a 8 bits: en torno a 4 GB de pesos; a 4 bits: en torno a 2 GB, aunque no se publican variantes GGUF ni GPTQ oficiales, por lo que habría que generarlas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para fp16 sin restricciones; RTX 3090, RTX 4080 o RTX 4070 Ti para fp16 con contextos cortos; GPUs de 8 GB (RTX 3060 Ti, RTX 4060) solo con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y 4070 Ti en fp16; en 8 GB requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se genere previamente la conversión a GGUF si se quiere usar llama.cpp u Ollama (no se incluye en el repo).
- Latencia y throughput estimados: no disponibles; al ser un modelo de 3B, en una RTX 4090 se espera un throughput del orden de decenas a cientos de tokens por segundo en fp16, pero no se aportan medidas concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.4000.5308 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint experimental de agente sobre ALFWorld |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base; propósito general, sin ajuste de agente |
| meta-llama/Llama-3.2-1B-Instruct | 1.240.000.000 aprox. | 128.000 tokens | llama3.2 | Hugging Face | Alternativa más ligera para agentes con menos recursos |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva para uso comercial |

No se dispone de datos de rendimiento comparado en benchmarks para el checkpoint experimental, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no ha pasado por validación comunitaria ni por una evaluación publicada de calidad.
- No se documentan sesgos conocidos; al heredar de Llama 3.2 3B Instruct, arrastra los sesgos del modelo base y de los datos de ajuste, que no se detallan.
- Riesgo de alucinación elevado en tareas fuera de ALFWorld, ya que el ajuste fino sobre un dominio concreto puede degradar el comportamiento general.
- El checkpoint está en el paso 4.000 de 5.308, por lo que no es el modelo final del schedule; su rendimiento puede ser inferior al de un checkpoint posterior.
- No se especifican los idiomas soportados ni se valida el multilingüismo tras el ajuste.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Llama 3.2 antes de cualquier despliegue en producción.
- No se publican variantes cuantizadas ni plantillas de chat específicas para este checkpoint; se asume la plantilla de Llama 3.2, pero no se confirma.
- El estado del optimizador no está incluido, por lo que no se puede reanudar el entrenamiento exactamente desde este punto sin la configuración de resume/ y el estado original.
- Uso previsto: investigación y reproducción de experimentos; no apto para producción sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.4000.5308
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Benchmark ALFWorld: https://alfworld.github.io/
