# patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s1_WM.308.308_IL.148.148

## Resumen

`textcraft_Llama-3.2-3B_IWMreal_bs32-s1_WM.308.308_IL.148.148` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio de un entrenamiento experimental: el nombre codifica los hiperparámetros del proceso (batch size 32, step 1, ventana de mundo 308.308, longitud de instrucción 148.148) y la model card indica que son los pesos en el paso 148 de un schedule de 148 pasos, es decir, el checkpoint final de ese schedule concreto.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct: un transformer decoder-only de aproximadamente 3.606 millones de parámetros (3,6 B), con ventana de contexto de 128.000 tokens en la versión original de Meta. Sin embargo, no se ha publicado información sobre el dataset de ajuste, el objetivo de entrenamiento ni los resultados obtenidos, por lo que su comportamiento real más allá del modelo base no está documentado.

La relevancia de esta ficha es limitada y de carácter técnico: sirve como ejemplo de checkpoint de investigación con nomenclatura de hiperparámetros y como recordatorio de que un fine-tune sin model card descriptiva no debe desplegarse en producción sin una evaluación propia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline no está declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precisión original) |
| Idiomas soportados | no disponibles (heredados del modelo base, sin confirmar) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso del checkpoint | 148 de 148 (schedule completo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE), entrenado originalmente por Meta con un corpus multilingüe y ajustado con RLHF y DPO para seguir instrucciones. El fine-tune de `patrickamadeus` parte de esos pesos y aplica un entrenamiento adicional cuyo schedule consta de 148 pasos con batch size 32.

No se dispone de información sobre el dataset utilizado, el número de tokens vistos, la composición de los datos ni la técnica de ajuste (SFT, DPO, RLHF u otra). El nombre del repositorio sugiere un experimento con ventana de mundo ("WM.308.308") y longitud de instrucción ("IL.148.148"), pero estos términos no están definidos en la model card y no deben interpretarse como especificaciones verificadas. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) más allá de la que ya incorpora el modelo base.

## Capacidades

- Generación de texto y seguimiento de instrucciones conversacionales, heredados del modelo base Llama 3.2 3B Instruct.
- Razonamiento básico y respuesta a preguntas, con el nivel propio de un modelo de 3,6 B parámetros.
- Generación de código y matemáticas sencillas, limitada por el tamaño del modelo.
- Soporte de tool calling y function calling según el formato de Llama 3.2 Instruct (no verificado en este checkpoint).
- Capacidades multilingües heredadas del modelo base (8 idiomas oficiales: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), sin confirmación de que el fine-tune las preserve.
- No se ha documentado ningún modo de razonamiento extendido, visión, audio ni capacidades especiales adicionales en este checkpoint.

## Casos de uso

- Evaluación de fine-tunes experimentales: servir como punto de partida para comparar el efecto de un schedule corto (148 pasos) frente al modelo base en tareas de instrucción, midiendo degradación o mejora con un conjunto de validación propio.
- Investigación sobre nomenclatura de hiperparámetros: el nombre del repositorio codifica batch size, step y ventanas de entrenamiento, lo que lo hace útil como caso de estudio de trazabilidad de experimentos.
- Reproducción de experimentos: cargar los pesos con `transformers` y verificar que el checkpoint se comporta de forma coherente con Llama 3.2 3B Instruct antes de aplicar cualquier ajuste adicional.
- Generación de texto asistida en local: con 3,6 B parámetros y cuantización a 4 bits (aproximadamente 2 GB de VRAM), puede ejecutarse en GPUs de consumo para prototipos de chat o resumen, siempre que se valide su calidad.
- Base para un segundo fine-tune: al ser un checkpoint completo en safetensors, puede reutilizarse como inicialización de un entrenamiento posterior con LoRA o QLoRA sobre datos propios.
- Docencia y demostraciones: ilustra el ciclo completo de publicación de un fine-tune en Hugging Face, incluida la licencia heredada y la ausencia de model card descriptiva.
- No se recomienda su uso en atención al cliente, producción o tareas críticas sin una evaluación exhaustiva previa, dado que no hay datos de rendimiento publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 10-12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB de pesos.
- GPU recomendadas: NVIDIA A100 40 GB, H100 80 GB o L40S para inferencia en precisión completa con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores, especialmente con cuantización a 8 o 4 bits.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, vLLM, TGI, llama.cpp (tras convertir a GGUF), Ollama (tras crear la Modelfile) y LM Studio.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto. No se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (`textcraft_Llama-3.2-3B_IWMreal_bs32-s1_WM.308.308_IL.148.148`) | 3,6 B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Fine-tune experimental sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial con RLHF/DPO |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128k en variantes) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Gemma-2-2B-it | 2,6 B | 8.192 tokens | Gemma Terms | Hugging Face | Modelo pequeño de Google con licencia propia |

La comparación se limita a parámetros, contexto y licencia; no hay datos de rendimiento de este checkpoint que permitan comparar calidad. El modelo base Llama 3.2 3B Instruct es la referencia natural, y cualquier diferencia observada en el fine-tune debería medirse con evaluaciones propias.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no se documenta el dataset, el objetivo del entrenamiento ni los resultados, lo que impide evaluar su calidad de forma objetiva.
- Riesgo de degradación respecto al modelo base: un schedule de solo 148 pasos con batch size 32 puede provocar olvido catastrófico o sobreajuste a un corpus no especificado.
- Riesgo de alucinación: inherente a los modelos de 3,6 B parámetros y no mitigado por información adicional en este checkpoint.
- Sesgos: se heredan los del modelo base Llama 3.2, sin que se haya documentado ningún filtrado o mitigación adicional.
- Idiomas: no confirmados; el fine-tune podría haber reducido el soporte multilingüe del modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial, obligaciones de atribución ("Built with Llama") y restricciones para usuarios con más de 700 millones de usuarios activos mensuales, entre otras cláusulas.
- Contexto: no se ha verificado que el fine-tune preserve la ventana de 128.000 tokens del modelo base; conviene probar con contextos largos antes de asumirlo.
- Producción: no debe desplegarse sin una evaluación propia de calidad, seguridad y sesgos, dada la falta de benchmarks y de documentación.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s1_WM.308.308_IL.148.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio oficial de Llama: https://github.com/meta-llama/llama-models
- Documentación de Llama 3.2: https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
