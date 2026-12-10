# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r4

## Resumen

Este modelo es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 3B de Meta, publicado por el usuario sanggusti en Hugging Face. El identificador del repositorio sugiere que el entrenamiento se ha orientado a tareas de razonamiento matematico sobre GSM8K, probablemente en un contexto de investigacion sobre el efecto del idioma en el entrenamiento (el sufijo "su" podria referirse a Sundanese o a un identificador de configuracion experimental, y "language_medium" a una condicion de mezcla de idiomas). No obstante, la model card no confirma ninguna de estas hipotesis.

Se trata de un modelo denso de aproximadamente 3.210 millones de parametros, con arquitectura transformer decoder-only heredada de Llama 3.2, distribuido en formato safetensors y compatible con la libreria transformers. El repositorio ocupa 6,5 GB, lo que corresponde a los pesos en precision bf16/fp16.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un experimento academico de bajo perfil (0 descargas, 0 likes en el momento de la consulta) cuya model card esta practicamente vacia, generada automaticamente por la plataforma. Sirve como ejemplo de artefacto de investigacion reproducible pero mal documentado, y por tanto debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B soporta 128.000 tokens, pero el autor no lo confirma para este ajuste) |
| Tipos de cuantizacion | no disponible en el repositorio; al ser compatible con transformers y safetensors, admite cuantizacion posterior a 8 y 4 bits mediante herramientas externas |
| Idiomas soportados | no disponible (la model card no lo especifica) |
| Licencia | no disponible (la model card no la declara; el modelo base Llama 3.2 usa la Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B: un transformer decoder-only denso con atencion por causalidad, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo base emplea Grouped Query Attention (GQA) para reducir el coste de la cache KV durante la inferencia. El ajuste fino se ha realizado con la libreria TRL de Hugging Face en modalidad SFT (supervised fine-tuning), segun las etiquetas del repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF o DPO, ni los hiperparametros utilizados. El nombre del repositorio sugiere un entrenamiento sobre GSM8K (un dataset de problemas matematicos de nivel escolar) y una variable experimental relacionada con el idioma, pero el autor no lo documenta. Tampoco se especifica si se congelaron capas, si se aplico LoRA o si el ajuste fue completo; el tamano del repo (6,5 GB) es coherente con un ajuste completo en bf16, aunque tambien podria corresponder a un merge de adaptadores.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo base Llama 3.2 3B.
- Razonamiento matematico basico, presumiblemente reforzado por el ajuste sobre GSM8K (no verificado).
- Capacidad multilingue heredada del modelo base (Llama 3.2 soporta oficialmente ingles, aleman, frances, hindi, italiano, portugues, espanol y tailandes), aunque el ajuste fino podria haber degradado el rendimiento en idiomas distintos del usado en el entrenamiento.
- Soporte de tool calling y function calling: no confirmado para este ajuste; el modelo base Llama 3.2 lo soporta en su variante instruct, pero este repositorio no declara dicha capacidad.
- Razonamiento multi-paso y uso como agente: no confirmado.
- Capacidades de vision o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Investigacion sobre efecto del idioma en el ajuste fino: el modelo puede utilizarse como punto de comparacion en experimentos que midan como varía el rendimiento en GSM8K segun la condicion linguistica del entrenamiento. Es adecuado porque su nombre codifica una configuracion experimental concreta.
- Reproduccion de experimentos academicos: util para replicar resultados de un pipeline SFT con TRL sobre Llama 3.2 3B, dado que el repositorio incluye los pesos finales en safetensors.
- Evaluacion de modelos pequenos en matematicas: sirve como baseline de 3B parametros en benchmarks tipo GSM8K, aunque sin datos publicados de rendimiento la comparacion debe hacerse empiricamente.
- Prototipado rapido en local: al ser un modelo de 3B parametros, cabe en GPUs de consumo (por ejemplo, RTX 3060 de 12 GB en bf16, o menos con cuantizacion) y permite iterar sin coste de API.
- Fine-tuning posterior como base: puede servir como punto de partida para ajustes adicionales en dominios especificos, siempre que se respete la licencia del modelo base.
- Docencia y formacion: util en cursos sobre ajuste fino supervisado con TRL, ya que el repositorio ilustra el flujo completo desde el modelo base hasta el artefacto publicado.
- Analisis de sesgos linguisticos: permite estudiar si un ajuste en un idioma concreto degrada el rendimiento en otros, comparando contra el Llama 3.2 3B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GB en bf16/fp16 (tamano del repo); en cuantizacion de 8 bits baja a unos 3,5 GB y en 4 bits a unos 2 GB.
- GPUs recomendadas: A100 40 GB o H100 para servir con alto throughput; RTX 4090 (24 GB) para desarrollo e inferencia en bf16 con margen amplio; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si. Una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4070 de 12 GB pueden ejecutarlo en bf16; tarjetas de 8 GB requieren cuantizacion a 8 o 4 bits.
- Opciones de despliegue: transformers (nativo), vLLM y TGI para serving en produccion, llama.cpp y Ollama para inferencia local con cuantizacion GGUF (previa conversion, ya que el repo solo incluye safetensors).
- Latencia y throughput estimados: no disponibles; dependeran del hardware y del backend. Como referencia orientativa para un modelo de 3B en bf16 sobre una RTX 4090, se espera un throughput del orden de decenas de tokens por segundo por peticion, pero no hay mediciones publicadas para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r4 | 3.212 M | no disponible | no disponible | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B | 3.212 M | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente adoptado |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128.000 tokens | Llama 3.2 Community License | Hugging Face, con soporte de tool calling |
| Qwen/Qwen2.5-3B | 3.090 M | 32.768 tokens (128.000 en variantes ampliadas) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para el modelo objeto de esta ficha, por lo que la comparacion se limita a parametros, contexto y licencia. El modelo base Llama 3.2 3B y su variante Instruct son las referencias naturales, dado que este ajuste parte de ellos.

## Limitaciones y advertencias

- La model card esta vacia y generada automaticamente: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto.
- Riesgo elevado de alucinacion y de comportamiento impredecible, especialmente fuera del dominio de entrenamiento (probablemente GSM8K), al no haberse documentado el proceso de alineacion.
- Posible degradacion del multilingue: si el ajuste se hizo en un solo idioma, el rendimiento en castellano u otros idiomas puede ser inferior al del Llama 3.2 3B original.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. Al derivar de Llama 3.2, es probable que herede la Llama 3.2 Community License, pero el autor no lo indica y la responsabilidad recae en el usuario.
- Sin datos de sesgos: no se ha documentado ningun analisis de sesgo, toxicidad o seguridad.
- Sin garantias de soporte: 0 descargas y 0 likes indican un artefacto de investigacion sin comunidad ni mantenimiento.
- No apto para produccion sin evaluacion previa: se recomienda validar empiricamente el modelo en la tarea objetivo y compararlo contra el modelo base antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r4
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- Modelo base Llama 3.2 3B Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Libreria TRL (usada para el SFT): https://github.com/huggingface/trl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto de carbono citada en la model card (Lacoste et al., 2019): https://mlco2.github.io/impact
- Paper de referencia citado en la model card: https://arxiv.org/abs/1910.09700
