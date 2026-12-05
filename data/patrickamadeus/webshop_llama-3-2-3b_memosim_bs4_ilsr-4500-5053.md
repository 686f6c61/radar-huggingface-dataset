# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4500.5053 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un experimento de investigación centrado en el entorno WebShop (un benchmark de compras online con agentes), entrenado dentro del repositorio github.com/patrickamadeus/imagined-experience, en la rama repro/srreal y bajo el brazo experimental denominado MemoSim. El modelo no es un lanzamiento de producto, sino un artefacto intermedio de un pipeline de investigación sobre aprendizaje por refuerzo o imitación en agentes.

El checkpoint corresponde al paso 4.500 de un total de 5.053 pasos de entrenamiento, con un tamaño de batch de 4 (bs4) y una configuración de entrenamiento que el autor conserva en la carpeta resume/ del repositorio (configuración exacta, hashes del dataset y commit de git). El repositorio contiene únicamente los pesos, no el estado del optimizador, que permanece en la máquina de entrenamiento. El tamaño del repo es de 12,9 GB, coherente con pesos en precisión completa o bfloat16 de un modelo de 3.212.749.824 parámetros.

Por su naturaleza, es relevante para investigadores que quieran reproducir o inspeccionar resultados de ajuste fino sobre Llama-3.2-3B-Instruct en tareas de agentes con interacción en entornos simulados, no para uso en producción general. La model card es extremadamente escueta y no documenta capacidades, benchmarks ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la del modelo base Llama-3.2-3B-Instruct es 128.000 tokens, no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible en el repo (solo pesos safetensors; no se publican GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, con 3.212.749.824 parámetros. Sobre esta base, el autor ha aplicado un ajuste fino cuyo detalle exacto no se documenta en la model card más allá de los metadatos del run: identificador NR_RUN=srrwsmemoq, brazo MemoSim, rama repro/srreal del repositorio imagined-experience, batch size 4 y un total de 5.053 pasos, de los cuales este checkpoint corresponde al paso 4.500.

El nombre del modelo sugiere un entrenamiento orientado al entorno WebShop (benchmark de agentes para compras online) y una variante metodológica denominada MemoSim, presumiblemente relacionada con memoria o simulación de experiencias imaginadas, aunque no se aporta información sobre la composición del dataset, el número de tokens de entrenamiento, si hubo RLHF/DPO o qué innovación técnica concreta introduce. La carpeta resume/ del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, que son la referencia para reproducir el entrenamiento. No se documenta ninguna innovación arquitectónica adicional sobre el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama-3.2-3B-Instruct.
- Capacidad esperada de seguir instrucciones y mantener conversaciones multi-turno, aunque el ajuste fino específico puede haber alterado el comportamiento hacia tareas de agente.
- Posible especialización en interacción con entornos simulados de compras (WebShop), según el nombre del modelo; no confirmado en la model card.
- Soporte de tool calling / function calling: no documentado para este checkpoint; el modelo base lo soporta parcialmente, pero no hay garantía tras el ajuste fino.
- Capacidades multilingües: no documentadas; el modelo base es multilingüe, pero no se especifica el comportamiento tras el fine-tuning.
- Modo thinking, visión o audio: no disponible.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Investigación en agentes de compra online: el checkpoint puede emplearse para reproducir o comparar resultados del brazo MemoSim en el entorno WebShop, evaluando la política aprendida en tareas de navegación y selección de productos.
- Reproducibilidad de experimentos: al incluir la configuración y los hashes en resume/, sirve para verificar la evolución del entrenamiento en el paso 4.500 frente a checkpoints posteriores o anteriores.
- Análisis de ajuste fino sobre Llama-3.2-3B: útil para estudiar cómo cambia el comportamiento del modelo base tras un entrenamiento con refuerzo o imitación en un dominio concreto.
- Evaluación de metodologías de memoria o simulación: si MemoSim implica mecanismos de memoria episódica o simulación de experiencias, el checkpoint permite inspeccionar su efecto en las respuestas del agente.
- Baseline en experimentos de agentes: puede usarse como referencia intermedia en una comparativa de checkpoints del mismo run (paso 4.500 frente a 5.053).
- Docencia y divulgación: ejemplo práctico de fine-tuning de un modelo de 3B para tareas de agente, con trazabilidad de configuración y dataset.
- No se recomienda su uso en producción, atención al cliente real ni generación de código, dado que no hay documentación de calidad ni benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (aunque el repo no publica versiones cuantizadas).
- GPU recomendadas: NVIDIA A100, H100 o L40S para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en precisión completa o bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4090), siempre que se use cuantización o se limite el contexto.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser un checkpoint de investigación, conviene validar el comportamiento antes de integrarlo en pipelines.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4500.5053 | 3,21B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint de investigación en el paso 4.500 de 5.053 |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | llama3.2 | Hugging Face (ampliamente disponible) | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación de rendimiento no es posible porque el checkpoint no publica benchmarks; los tres modelos alternativos cuentan con evaluaciones oficiales y documentación completa, a diferencia de este artefacto de investigación.

## Limitaciones y advertencias

- Model card extremadamente escueta: no documenta dataset, metodología, hiperparámetros ni evaluación, lo que dificulta su uso fuera del contexto del experimento original.
- Sesgos conocidos: no documentados; al derivar de Llama-3.2-3B-Instruct, hereda los sesgos del modelo base y los del dataset de ajuste fino, que no se especifica.
- Riesgo de alucinación: no evaluado para este checkpoint; el ajuste fino en un dominio concreto puede aumentar la confianza en respuestas incorrectas dentro de ese dominio.
- Limitaciones de contexto e idioma: no documentadas; el modelo base soporta 128.000 tokens y es multilingüe, pero el fine-tuning puede haber degradado estas capacidades.
- Restricciones de licencia: la licencia llama3.2 (Llama 3.2 Community License) impone condiciones de uso comercial, atribución y restricciones de redistribución; es necesario revisar los términos antes de cualquier uso en producción.
- Checkpoint intermedio: corresponde al paso 4.500 de 5.053, por lo que no es el modelo final del run; puede presentar un comportamiento distinto al del checkpoint final.
- Sin estado del optimizador: el repositorio solo contiene pesos, lo que limita la reanudación exacta del entrenamiento sin la configuración de resume/.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- No apto para producción sin una evaluación exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4500.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Benchmark WebShop: https://webshop-pnlp.github.io/
