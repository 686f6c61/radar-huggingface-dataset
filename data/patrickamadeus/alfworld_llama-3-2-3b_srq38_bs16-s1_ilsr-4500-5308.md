# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.4500.5308

## Resumen

alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.4500.5308 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el contexto de entrenamiento: un experimento sobre ALFWorld (entorno de tareas agénticas de manipulación de objetos en texto), con un brazo de entrenamiento denominado "SRreal", batch size 16, semilla o run "s1", y un checkpoint guardado en el paso 4.500 de un total de 5.308. Se trata, por tanto, de un artefacto de investigación más que de un modelo listo para producción.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct: un transformer decoder-only de aproximadamente 3.606 millones de parámetros (3,6 B), con una ventana de contexto de 128.000 tokens en su versión original. El ajuste se realizó presumiblemente con técnicas de aprendizaje por refuerzo o aprendizaje por imitación sobre trayectorias del entorno ALFWorld, según se deduce del nombre del proyecto ("imagined-experience") y de las siglas ILSR presentes en el identificador.

La relevancia de esta ficha es limitada para uso general: el autor publica únicamente los pesos en formato safetensors (7,2 GB), sin model card descriptiva, sin métricas de evaluación y sin documentación de uso. La información disponible no permite confirmar el pipeline, los idiomas soportados ni los resultados de benchmarks. Se documenta aquí como lo que es: un checkpoint intermedio de un experimento de investigación sobre agentes basados en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), derivada de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | No disponible; los pesos publicados estan en safetensors (presumiblemente BF16/FP16) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm y codificación posicional RoPE. El modelo base fue entrenado por Meta con datos multilingües y ajustado por instrucciones y preferencias (RLHF/DPO); esta ficha no puede confirmar los detalles exactos del modelo base más allá de lo que declara la propia Meta en su model card.

El ajuste realizado por patrickamadeus corresponde a un experimento sobre ALFWorld, un entorno de texto con tareas de manipulación de objetos y navegación entre habitaciones. El identificador del repositorio indica un entrenamiento con batch size 16, un brazo experimental "SRreal" y un checkpoint en el paso 4.500 de 5.308. El proyecto se aloja en github.com/patrickamadeus/imagined-experience, rama repro/srreal. La model card menciona que el estado del optimizador no se publica y que el directorio resume/ contiene la configuración exacta, los hashes del dataset y el commit de git. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF, DPO o aprendizaje por imitación; las siglas ILSR podrían sugerir aprendizaje por imitación con refuerzo, pero no se confirma en la información disponible.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones conversacionales multi-turno (capacidad del modelo base, no verificada tras el ajuste).
- Razonamiento agéntico orientado a entornos textuales de tipo ALFWorld: interpretación de observaciones, selección de acciones y planificación de pasos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para este checkpoint concreto; el modelo base Llama 3.2 3B Instruct sí lo soporta.
- Capacidades multilingües: no disponibles; el modelo base soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés, pero no se ha verificado su preservación tras el ajuste.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en agentes basados en modelos de lenguaje: el checkpoint sirve para reproducir o comparar el brazo experimental "SRreal" del proyecto imagined-experience en tareas de ALFWorld, evaluando la tasa de éxito en episodios de manipulación de objetos.
- Análisis de aprendizaje por refuerzo o imitación sobre entornos textuales: permite estudiar la evolución de las políticas aprendidas comparando checkpoints intermedios (paso 4.500 frente al paso final 5.308).
- Reproducibilidad de experimentos: junto con el directorio resume/ (configuración, hashes de dataset y commit), facilita la réplica exacta del entrenamiento en una máquina propia.
- Evaluación de degradación de capacidades generales: útil para medir cuánto pierde un modelo de 3,6 B en tareas generales (generación, código, matemáticas) tras un ajuste intensivo en un dominio estrecho como ALFWorld.
- Generación de trayectorias sintéticas para entornos de agentes: el modelo puede producir secuencias de acciones plausibles que sirvan como datos de entrenamiento o de comparación en pipelines de investigación.
- Pruebas de alineación y robustez en entornos simulados: al ser un modelo pequeño de 3,6 B, cabe en GPUs de consumo y permite iterar rápidamente en experimentos de seguridad y comportamiento agéntico sin grandes costes de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits (GGUF Q4_K_M), alrededor de 2,5 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16.
- GPU de consumo: cabe en tarjetas con 8 GB o más en cuantización de 4 u 8 bits (RTX 3060 Ti, RTX 4060, RTX 3070); en BF16 requiere 12 GB o más.
- Opciones de despliegue: los pesos están en safetensors, por lo que pueden cargarse con Transformers, vLLM o TGI. Para llama.cpp u Ollama sería necesario convertir a GGUF previamente, ya que el repositorio no incluye versiones GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia orientativa del modelo base de 3,6 B, en una RTX 4090 se esperan decenas de tokens por segundo en BF16, pero no se ha verificado para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.4500.5308 | 3,6 B | No disponible | llama3.2 | Peso publicados en HF, sin documentación |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128.000 tokens | llama3.2 | Modelo base oficial de Meta |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Modelo oficial de Alibaba |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Modelo oficial de Microsoft |

La comparación con alternativas de la misma categoría (modelos densos de 3 a 4 B para instrucciones y agentes) muestra que este checkpoint carece de documentación de rendimiento y de garantías de calidad, a diferencia de los modelos oficiales. Su interés es exclusivamente de investigación.

## Limitaciones y advertencias

- Ausencia de model card descriptiva: no se documentan datos de entrenamiento, hiperparámetros completos, métricas ni instrucciones de uso.
- Riesgo elevado de alucinación y de degradación de capacidades generales: al ser un ajuste intensivo sobre un dominio estrecho (ALFWorld), es probable que el modelo haya perdido parte del comportamiento instructivo del modelo base, aunque no se ha verificado.
- Sesgos: no documentados; hereda los sesgos del modelo base Llama 3.2 3B Instruct, que no se han evaluado en este checkpoint.
- Idiomas: no confirmados; el ajuste podría haber reducido el soporte multilingüe del modelo base.
- Licencia: Llama 3.2 Community License, que impone restricciones de uso comercial (entre ellas, la obligación de incluir el aviso "Built with Llama" y limitaciones para empresas con más de 700 millones de usuarios mensuales). Es necesario revisar los términos completos antes de cualquier uso en producción.
- Checkpoint intermedio: no es el modelo final del entrenamiento (paso 4.500 de 5.308), por lo que su rendimiento puede ser inferior al del checkpoint final.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento exactamente desde este repositorio sin el estado guardado en la máquina del autor.
- Sin garantías para producción: no se recomienda su uso en aplicaciones comerciales o críticas sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.4500.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (entorno de referencia): no disponible en la información proporcionada.
