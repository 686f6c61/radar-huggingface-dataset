# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.3500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.3500.5308` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio extraído en el paso 3.500 de un entrenamiento planificado a 5.308 pasos, dentro de una ejecución denominada `srralfmemos1`, con la variante o «brazo» experimental `MemoSim` y la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El contexto de la experimentación (ALFWorld, «imagined experience», «MemoSim») apunta a investigación sobre agentes que aprenden a resolver tareas de entornos textuales mediante simulación de experiencia y memoria.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros totales según los pesos en safetensors, y se distribuye bajo la licencia comunitaria Llama 3.2. No es un modelo de propósito general pensado para producción, sino un artefacto de investigación: un checkpoint intermedio de un experimento de ajuste fino sobre tareas de agente en ALFWorld, publicado probablemente para reproducibilidad.

Su relevancia es, por tanto, acotada: sirve para estudiar el efecto del entrenamiento en el paso 3.500 sobre el comportamiento del modelo base en tareas de agente, y como referencia para quienes replican el pipeline del repositorio. No hay información publicada sobre evaluación, idiomas soportados ni rendimiento en benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Llama 3.2 3B Instruct soporta 128K tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 (licencia comunitaria de Meta) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y las innovaciones de la familia Llama 3.2 para modelos pequeños. El fine-tune no modifica la arquitectura, solo los pesos, por lo que el tamaño (3.606.752.256 parámetros) coincide con el del modelo base.

El entrenamiento se realizó sobre el modelo base Instruct en el marco del repositorio `imagined-experience`, con la variante `MemoSim` y el identificador de ejecución `srralfmemos1`. El checkpoint publicado corresponde al paso 3.500 de un total de 5.308 pasos, con un tamaño de lote (bs) de 16 y la semilla o configuración `s1`. El nombre del modelo incluye la referencia `ILSR`, que probablemente designa una variante de la metodología de entrenamiento (no especificada en la model card). El autor indica que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento, y el directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se detalla en la información disponible la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF, DPO o SFT específicas más allá del ajuste sobre el modelo Instruct.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones (modelo base Instruct).
- Entrenamiento orientado a tareas de agente en entornos textuales (ALFWorld), según el contexto del nombre y el repositorio.
- Soporte de tool calling / function calling: no confirmado para este fine-tune (el modelo base Llama 3.2 lo soporta, pero no hay evidencia de que el fine-tune lo preserve).
- Soporte de agentes y razonamiento multi-paso: es el dominio previsto del entrenamiento, aunque no hay evaluación publicada.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo base Llama 3.2 3B Instruct no incluye visión ni audio.

## Casos de uso

- Investigación en agentes textuales: el modelo puede utilizarse para reproducir experimentos del repositorio `imagined-experience` en entornos ALFWorld, evaluando el comportamiento en el paso 3.500 del entrenamiento.
- Estudio de checkpoints intermedios: sirve para analizar la evolución del aprendizaje comparando este checkpoint con otros pasos de la misma ejecución y con el modelo base.
- Reproducibilidad de experimentos: al incluir `resume/` con configuración, hashes de dataset y commit de git, permite replicar el entrenamiento y verificar resultados.
- Generación de texto en tareas de instrucción general: como fine-tune de un modelo Instruct, puede usarse para generación de texto y respuesta a instrucciones, aunque sin garantías de rendimiento evaluado.
- Base para nuevos ajustes finos: puede servir como punto de partida para experimentos posteriores sobre tareas de agente o razonamiento multi-paso.
- Evaluación comparativa de metodologías de memoria y simulación: el brazo `MemoSim` permite contrastar con otras variantes del mismo pipeline experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos cortos.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits: alrededor de 2 GB de pesos, más overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 en contextos moderados (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); para servir en producción con concurrencia, A100 o H100.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más (fp16) o 4-6 GB (cuantizado).
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI, transformers (el formato safetensors es compatible con todos ellos; para llama.cpp/Ollama sería necesario convertir a GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_MemoSim) | 3.606.752.256 | No disponible | No evaluado | Llama 3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.606.752.256 | 128K tokens | Benchmarks publicados por Meta | Llama 3.2 | Hugging Face (ampliamente disponible) |
| Qwen2.5-3B-Instruct | ~3.090 millones | 32K tokens (128K en variantes) | Benchmarks publicados por Alibaba | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | ~3.820 millones | 128K tokens | Benchmarks publicados por Microsoft | MIT | Hugging Face |

La comparación directa con alternativas es limitada porque este checkpoint no cuenta con evaluación publicada. Frente al modelo base Llama 3.2 3B Instruct, la diferencia principal es el ajuste fino sobre tareas de agente, sin datos que confirmen mejora o degradación en benchmarks generales.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.500 de 5.308), no el modelo final de la ejecución; su comportamiento puede no representar el resultado completo del entrenamiento.
- No hay evaluación publicada: se desconoce su rendimiento en MMLU, HumanEval, GSM8K o tareas de agente, y no se puede asumir que mejore al modelo base.
- Riesgo de alucinación: heredado del modelo base, sin mitigaciones documentadas.
- Sesgos conocidos: no documentados; se heredan los del modelo base Llama 3.2, no evaluados en este fine-tune.
- Idiomas soportados: no especificados; el modelo base es multilingüe, pero el fine-tune podría haber alterado el equilibrio lingüístico.
- Restricciones de licencia: la licencia Llama 3.2 impone condiciones de uso comercial (política de uso aceptable de Meta, obligación de atribución y límites para empresas con más de 700 millones de usuarios mensuales).
- Uso en producción: no recomendado sin evaluación previa; el modelo está pensado para investigación y reproducibilidad.
- El autor no publica el estado del optimizador ni el dataset completo, solo los hashes en `resume/`, lo que limita la reproducibilidad completa.
- No se confirma la preservación de capacidades de tool calling del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.3500.5308
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
