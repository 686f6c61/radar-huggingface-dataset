# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.2500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.2500.5308` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct` desarrollado por el usuario patrickamadeus. Se trata de un checkpoint intermedio extraído en el paso 2.500 de un entrenamiento planificado de 5.308 pasos, correspondiente a la ejecución `NR_RUN=srralfmemos2`, con la variante "MemoSim" y la rama `repro/srreal` del repositorio GitHub `patrickamadeus/imagined-experience`. El nombre del modelo sugiere un entrenamiento orientado a tareas de agente en entornos ALFWorld (entorno de referencia para agentes que resuelven tareas domésticas en texto).

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only con 3.606.752.256 parámetros totales, publicado en formato safetensors con un tamaño de repositorio de 7,2 GB. Al ser un checkpoint intermedio de un proceso de ajuste fino, no es un modelo final pulido ni una versión oficial de Meta; es un artefacto de investigación reproducible que documenta un estado concreto del entrenamiento.

La relevancia de esta ficha es acotada: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no incluye model card descriptiva más allá de metadatos de entrenamiento, y no se han publicado resultados de benchmarks ni especificaciones de uso. Debe tratarse como material de investigación reproducible, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se hereda la del modelo base, no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con normalización RMSNorm, activación SwiGLU y atención con RoPE, del que se heredan 3.606.752.256 parámetros. El autor no documenta cambios estructurales en la model card; el ajuste fino se aplica sobre los pesos existentes sin indicar modificaciones de arquitectura.

El entrenamiento corresponde a la ejecución `srralfmemos2`, variante "MemoSim", rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El checkpoint publicado es el paso 2.500 de un schedule de 5.308 pasos, con tamaño de batch 16 (según el sufijo `bs16-s2`). El autor indica que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento. El directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o alguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones multi-turno, propia del ajuste instruct del modelo base.
- Capacidad potencial de actuación como agente en entornos tipo ALFWorld, inferida del nombre del checkpoint y del repositorio, aunque no confirmada en la model card.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada (el modelo base lo soporta, pero no se verifica en este ajuste).
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo para agentes: el checkpoint documenta un estado intermedio de un entrenamiento orientado a tareas de agente (ALFWorld), útil para reproducir curvas de aprendizaje y comparar variantes como "MemoSim".
- Reproducibilidad de experimentos: el directorio `resume/` con configuración, hashes de dataset y commit de git permite reanudar o auditar el entrenamiento, lo que lo hace adecuado para trabajos de replicación académica.
- Estudio de ajuste fino sobre Llama 3.2 3B: sirve como punto de comparación frente al modelo base Instruct para medir el efecto del ajuste en tareas concretas.
- Evaluación de checkpoints intermedios: al ser el paso 2.500 de 5.308, permite analizar cómo evoluciona el rendimiento a lo largo del entrenamiento frente al checkpoint final.
- Desarrollo de pipelines de agentes en entornos textuales: si el ajuste está orientado a ALFWorld, puede integrarse en bucles de planificación y ejecución de acciones sobre entornos simulados de texto.
- Docencia y experimentación con modelos pequeños: sus 3,6 mil millones de parámetros permiten ejecutarlo en hardware de gama media para prácticas de ajuste fino y evaluación de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 10-12 GB de VRAM.
- VRAM estimada en cuantización de 8 bits: en torno a 4-5 GB; en 4 bits, en torno a 2,5-3,5 GB (estimaciones basadas en el tamaño de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con contexto largo; RTX 4090, RTX 3090 o RTX A6000 para inferencia en FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en FP16 (por ejemplo RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en tarjetas con 8 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan o carguen los pesos safetensors; no se publican variantes GGUF en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.2500.5308 | 3.606.752.256 | No disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de ajuste fino, sin benchmarks publicados |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.000.000 aprox. | 128k (según model card oficial) | llama3.2 | Hugging Face, ampliamente distribuido | Modelo base oficial, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32k (según model card oficial) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3.820.000.000 aprox. | 128k (según model card oficial) | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

Los datos de los modelos comparativos provienen de sus model cards oficiales; no se dispone de benchmarks de este checkpoint para una comparación de rendimiento directa.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.500 de 5.308), no un modelo final; su rendimiento puede ser inferior al de un ajuste completado.
- No se han publicado benchmarks, evaluaciones ni métricas de calidad para este checkpoint.
- No se documentan sesgos conocidos, pero al derivar de Llama 3.2 3B Instruct hereda los sesgos del modelo base y de los datos de ajuste, no especificados.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; no se ha evaluado en este checkpoint.
- Limitaciones de contexto e idioma: no disponibles; no se confirma que se mantenga la ventana de contexto del modelo base tras el ajuste.
- Restricciones de licencia: la licencia llama3.2 (Llama 3.2 Community License) impone condiciones para uso comercial, incluida la obligación de atribución y restricciones para empresas con más de 700 millones de usuarios mensuales; debe revisarse antes de cualquier despliegue en producción.
- El autor indica que solo se publican los pesos y que el estado del optimizador no está incluido, lo que limita la reanudación exacta del entrenamiento desde este repositorio.
- No hay pipeline declarado ni variantes cuantizadas publicadas, lo que añade trabajo de conversión para despliegues ligeros.
- Uso previsto: investigación y reproducibilidad; no se recomienda su uso en producción sin una evaluación previa propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.2500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- No se han encontrado papers, blogs, demos ni otros enlaces relevantes en la busqueda web.
