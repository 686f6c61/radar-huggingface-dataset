# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.4000.5214

## Resumen

alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.4000.5214 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio, correspondiente al paso 4.000 de un total de 5.214 pasos de entrenamiento, dentro de una ejecución experimental denominada NR_RUN=srralfmemoown, con la variante (arm) SRmemo y la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo ALFWorld (entornos de agentes basados en texto), aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura y el tamaño del modelo base: un transformer decoder-only de 3.606.752.256 parámetros (aproximadamente 3,2B en el modelo original de Meta, con el incremento habitual por el vocabulario ampliado de Llama 3.2). No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste sobre los pesos de Llama-3.2-3B-Instruct, por lo que hereda sus capacidades de instrucción, su ventana de contexto y su tokenizador.

La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 1 like en el momento de la consulta, no incluye resultados de benchmarks, no documenta idiomas soportados y el repositorio solo contiene pesos y un directorio `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git. Es, por tanto, un artefacto de investigación reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero el fine-tune no lo documenta) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision de entrenamiento; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint meta-llama/Llama-3.2-3B-Instruct. La arquitectura subyacente es la de Llama 3.2: transformer decoder-only con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con destilación de logits desde modelos mayores de la familia Llama 3.1, seguido de ajuste por instrucciones y preferencias. El fine-tune aquí presentado no modifica esa arquitectura; solo actualiza los pesos.

Los detalles de entrenamiento son escasos. La model card indica que se trata del paso 4.000 de un schedule de 5.214 pasos, con batch size 16 (según el nombre `bs16`) y la variante SRmemo. El repositorio incluye un directorio `resume/` con la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento, pero no se especifica el número de tokens vistos, la composición del dataset, ni si hubo RLHF, DPO o alguna innovación técnica adicional. El nombre del modelo sugiere un entrenamiento sobre ALFWorld (entorno de agentes textuales), pero no hay confirmación explícita en la información disponible.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Llama-3.2-3B-Instruct, incluyendo instrucciones multi-turno y razonamiento básico.
- Código y matemáticas: el modelo base tiene competencia limitada en estas áreas dado su tamaño (3B); el fine-tune no documenta mejoras específicas.
- Tool calling / function calling: no documentado en la información disponible; el modelo base no incluye un formato de tool calling nativo.
- Agentes y razonamiento multi-paso: el nombre del modelo (alfworld) sugiere entrenamiento para entornos de agentes, pero no se documentan capacidades específicas ni resultados.
- Capacidades multilingües: no disponibles; el modelo base soporta principalmente inglés y varios idiomas europeos, pero el fine-tune no lo especifica.
- Capacidades especiales: no se documentan thinking mode, visión ni audio.

## Casos de uso

- Investigación en agentes textuales: el modelo puede usarse como checkpoint de referencia para reproducir experimentos de entrenamiento en entornos tipo ALFWorld, gracias a que el repo incluye la configuración exacta en `resume/`.
- Reproducibilidad de experimentos: investigadores pueden cargar los pesos en el paso 4.000 y comparar con el checkpoint final (paso 5.214) para estudiar la dinámica de entrenamiento.
- Evaluación de fine-tuning sobre Llama-3.2-3B: sirve como caso de estudio de cómo un ajuste con batch size 16 y una variante concreta (SRmemo) afecta al comportamiento del modelo base.
- Generación de texto con instrucciones: al heredar de Llama-3.2-3B-Instruct, puede usarse para tareas genéricas de generación y resumen, aunque sin garantías de calidad específica.
- Prototipado de pipelines de agentes: útil para probar integraciones con frameworks de agentes (ReAct, Reflexion) en un entorno controlado y de bajo coste computacional.
- Docencia y experimentación: adecuado para cursos o talleres sobre fine-tuning de modelos pequeños, dado que el checkpoint es intermedio y el repo incluye los metadatos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para los pesos (3.606.752.256 parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para los pesos; en 4 bits, alrededor de 2,5 GB (aunque no se publican cuantizaciones oficiales, pueden generarse con herramientas estándar).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en fp16 (RTX 3060 Ti 8 GB, RTX 3070, RTX 4060 Ti 16 GB) o en 4 bits en tarjetas con 4-6 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (tras conversión a GGUF), Transformers con accelerate.
- Latencia y throughput: no disponibles; al ser un modelo de 3B, se espera un throughput alto en GPU modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.4000.5214 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de fine-tune, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft con licencia MIT |

La comparativa se basa en características públicas de los modelos alternativos; no se dispone de datos de rendimiento del modelo evaluado para comparar empíricamente.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Llama-3.2-3B-Instruct, que no están documentados en esta ficha.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje de 3B; el fine-tune no lo mitiga de forma documentada.
- Limitaciones de contexto o idioma: no se documentan; se desconoce si el fine-tune preserva la ventana de 128.000 tokens del modelo base o si el entrenamiento la modifica.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial (incluida la obligación de atribución y restricciones para empresas con más de 700 millones de usuarios mensuales); es necesario revisar los términos completos.
- Caveat para producción: es un checkpoint intermedio (paso 4.000 de 5.214), no el modelo final; no se han publicado evaluaciones, y el repositorio tiene 0 descargas, por lo que no hay evidencia de uso en producción.
- El modelo no incluye tokenizador ni configuración de generación en la información proporcionada; es necesario usar los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.4000.5214
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
