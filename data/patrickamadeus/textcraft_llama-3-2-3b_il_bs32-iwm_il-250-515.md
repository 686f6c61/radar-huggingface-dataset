# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.250.515

## Resumen

`textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.250.515` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: concretamente, los pesos correspondientes al paso 250 de un programa de entrenamiento de 515 pasos, dentro de una ejecución identificada como `srrtcilwm`, brazo `IL` y rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del modelo codifica los hiperparámetros principales: tamaño de batch 32 (`bs32`), inicialización `iwm` y el citado paso 250 sobre 515.

El modelo hereda la arquitectura y el tamaño del Llama 3.2 3B Instruct original: un transformer denso de 3.606.752.256 parámetros (según los safetensors del repositorio), con una ventana de contexto de 128.000 tokens y licencia Llama 3.2. No se documenta en la model card ninguna modificación arquitectónica, cambio de tokenizador ni ampliación de capacidades; el repositorio contiene únicamente los pesos y una carpeta `resume/` con la configuración de entrenamiento, los hashes del dataset y el commit de git, pero no el estado del optimizador.

La relevancia de esta ficha es limitada y de carácter experimental: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni datos de evaluación publicados. Resulta útil como ejemplo de checkpoint intermedio reproducible (el autor conserva la traza completa de configuración y datos), pero no está pensado como modelo listo para producción. Cualquier uso debería partir de la premisa de que no se han publicado métricas de calidad ni comparativas frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Llama 3.2 3B Instruct; sin cambios documentados) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no verificada en este fine-tune) |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en safetensors; compatible con cuantizaciones estándar de Llama 3.2, no publicadas por el autor) |
| Idiomas soportados | no disponible (el modelo base soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés; este fine-tune no declara idiomas) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm pre-normativa y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con aproximadamente 9 billones de tokens y posteriormente alineado mediante SFT y RLHF/DPO; este checkpoint conserva esa arquitectura sin que la model card documente ninguna alteración estructural.

El ajuste fino lo realiza el autor sobre el modelo Instruct con un batch size de 32 y un schedule de 515 pasos, del cual se publica el paso 250 (aproximadamente el 48,5 % del entrenamiento). La nomenclatura `IL` e `iwm` corresponde a los brazos del experimento `imagined-experience`; no se detalla en la información disponible el significado de esas siglas, el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación adicionales (DPO, RLHF o similares). Tampoco se indica si se congelaron capas o se entrenó el modelo completo. La carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento, pero esos artefactos no se han publicado en la información consultada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Llama 3.2 3B Instruct.
- Generación de código y resolución de problemas matemáticos básicos a nivel de un modelo de 3B.
- Soporte de tool calling y function calling, tal como lo ofrece el modelo base (formato de plantilla de chat de Llama 3.2).
- Capacidad de razonamiento multi-paso y uso como agente, condicionada a la ventana de contexto del modelo base.
- Capacidades multilingües heredadas del modelo base (ocho idiomas oficiales), aunque este fine-tune no las declara explícitamente.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.
- Al ser un checkpoint intermedio del paso 250, no se garantiza que las capacidades del modelo base se conserven íntegramente.

## Casos de uso

- Investigación sobre ajuste fino reproducible: el repositorio conserva la configuración, los hashes del dataset y el commit de git en `resume/`, lo que permite replicar el entrenamiento y estudiar el efecto del paso 250 frente al modelo final.
- Análisis de checkpoints intermedios: útil para estudiar cómo evoluciona la calidad de un modelo a lo largo de un schedule de 515 pasos comparando este artefacto con el checkpoint final.
- Prototipado rápido en local: con 3.6B parámetros y cuantización de 4 bits cabe en GPUs de consumo, lo que permite probar pipelines de generación de texto sin infraestructura dedicada.
- Generación de texto asistida en entornos de desarrollo: puede integrarse en herramientas de autocompletado o resumen de documentación técnica, siempre con validación humana dado que no hay métricas publicadas.
- Experimentos de evaluación comparativa: sirve como punto de partida para medir la degradación o mejora respecto al Llama 3.2 3B Instruct original en tareas concretas del dominio de entrenamiento.
- Docencia y formación: ejemplo práctico de fine-tune con nombre codificado de hiperparámetros y trazabilidad de datos para cursos de ajuste fino de LLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (el repositorio ocupa 7,2 GB).
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB; en 4 bits (GGUF Q4_K_M), en torno a 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits en tarjetas con 6-8 GB o más (RTX 3060, RTX 4060, etc.), y en FP16 en tarjetas de 16 GB o más.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con `AutoModelForCausalLM`; al ser safetensors estándar de Llama 3.2, es compatible con las herramientas habituales.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.250.515 | 3,6B | 128k (heredado) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio del paso 250/515; sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial de Meta; benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,1B | 32k (128k en variantes) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Gemma-2-2B-it | 2,6B | 8k | Gemma Terms | Hugging Face | Alternativa de Google, contexto más corto |

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 250 de 515, por lo que su calidad puede ser inferior a la del modelo final del schedule y a la del Llama 3.2 3B Instruct original.
- Ausencia total de evaluación: no hay benchmarks, métricas ni comparativas publicadas; no se puede afirmar que mejore al modelo base en ninguna tarea.
- Riesgo de alucinación: inherente a los modelos de 3B y no mitigado por ningún proceso de alineación documentado en este fine-tune.
- Sesgos: no se documenta ninguna evaluación de sesgos ni composición del dataset de entrenamiento, por lo que se desconocen los sesgos introducidos.
- Idiomas: el fine-tune no declara idiomas soportados; el multilingüismo depende de lo que conserve del modelo base y puede haberse degradado.
- Licencia Llama 3.2: el uso comercial está sujeto a la Llama 3.2 Community License (límite de 700 millones de usuarios mensuales, obligaciones de atribución y restricciones de uso aceptable); debe revisarse antes de cualquier despliegue en producción.
- Sin pipeline declarado ni estado del optimizador: el repositorio solo contiene pesos y metadatos de reanudación; no es un artefacto listo para producción ni para continuar el entrenamiento sin la configuración completa.
- Cero tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusión que permitan validar su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.250.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento citado en la model card: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
