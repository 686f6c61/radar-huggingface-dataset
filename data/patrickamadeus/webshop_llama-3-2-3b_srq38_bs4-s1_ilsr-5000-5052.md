# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.5000.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.5000.5052 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint intermedio de un proceso de entrenamiento más amplio: concretamente, los pesos correspondientes al paso 5.000 de un schedule de 5.052 pasos de un run identificado como `srrwsq38_s1`, en la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (entornos de compra simulada y agentes que interactúan con interfaces web), aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: 3.606.752.256 parámetros reales según los safetensors del repositorio, lo que supone aproximadamente 3,6 mil millones de parámetros. El repositorio ocupa 7,2 GB y solo contiene pesos e información de configuración del run (`resume/`), sin el estado del optimizador, que permanece en la máquina de entrenamiento.

Por su naturaleza de checkpoint de investigación, la relevancia es limitada para producción: no hay pipeline declarado, no hay idiomas declarados, no hay datos de benchmarks y las descargas y likes son cero. Es un artefacto de reproducibilidad científica más que un modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 (3,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors de Llama, es compatible con cuantizaciones GGUF/AWQ/GPTQ derivadas del formato original |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU. El modelo base fue entrenado por Meta con datos multilingües y ajustado con preferencias humanas (RLHF/DPO) para instrucciones y diálogo. Este checkpoint hereda esa arquitectura sin modificaciones estructurales conocidas.

El entrenamiento de este fine-tune se realizó durante 5.000 pasos de un schedule de 5.052, con tamaño de batch 4 y semilla 1 (según el nombre `bs4-s1`), en el run `srrwsq38_s1`, brazo `SRreal`. El repositorio `imagined-experience` sugiere un experimento sobre experiencias imaginadas o simulación de entornos, probablemente WebShop, dado el prefijo del nombre. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o SFT puro. El directorio `resume/` contiene la configuración exacta, hashes del dataset y commit de git, pero esa información no se ha incluido en la model card. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto e instrucciones: hereda las capacidades del Llama-3.2-3B-Instruct, incluyendo seguimiento de instrucciones y diálogo multi-turno.
- Razonamiento y código: capacidad básica de un modelo de 3B, sin datos específicos de rendimiento en este fine-tune.
- Tool calling / function calling: no confirmado en la información disponible; el modelo base Llama-3.2-3B-Instruct no destaca por soporte nativo robusto de tool calling comparado con modelos mayores.
- Agentes y razonamiento multi-paso: el nombre del modelo (WebShop) sugiere entrenamiento orientado a agentes en entornos de compra, pero no hay documentación que lo confirme.
- Capacidades multilingües: no disponibles; el modelo base soporta varios idiomas, pero no se declara nada para este checkpoint.
- Capacidades especiales: no se documentan thinking mode, visión ni audio.

## Casos de uso

- Reproducibilidad de investigación: cargar el checkpoint en el paso 5.000 para replicar exactamente el run `srrwsq38_s1` y comparar con el estado final del schedule; adecuado porque el repositorio incluye `resume/` con configuración, hashes y commit.
- Estudio de dinámica de entrenamiento: analizar cómo evolucionan los pesos y el comportamiento entre el paso 5.000 y el 5.052, útil para investigar convergencia en fine-tunes cortos.
- Experimentos de agentes en WebShop: si el nombre refleja el dataset, usar el modelo como política base en entornos de compra simulada para evaluar tasas de éxito en tareas de navegación web.
- Baseline de fine-tuning: comparar futuros ajustes sobre Llama-3.2-3B contra este checkpoint intermedio para medir el efecto de continuar el entrenamiento.
- Pruebas de alineación y seguridad: evaluar si un fine-tune corto (5.000 pasos) sobre un modelo alineado conserva o degrada las salvaguardas del Llama-3.2-3B-Instruct original.
- Docencia y divulgación: ejemplo práctico de cómo se publica un checkpoint intermedio con metadatos de reproducibilidad (config, hashes, commit) en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contexto moderado. En cuantización de 8 bits, unos 4 GB; en 4 bits, unos 2-3 GB.
- GPU recomendadas: A100 40GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16/BF16 con contexto estándar; RTX 3090/4080 (16-24 GB) para cuantizaciones de 8 bits.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB o superiores en cuantización 4-8 bits; en FP16 requiere al menos 12-16 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se conviertan los safetensors a los formatos correspondientes (GGUF para llama.cpp/Ollama).
- Latencia y throughput estimados: no disponibles; al ser un modelo de 3B, se espera un throughput alto en GPUs modernas, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38 (este) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face, muy usado |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face, muy usado |

No se dispone de datos de rendimiento comparativo para este checkpoint; la comparación se limita a parámetros, contexto y licencia. El modelo base Llama-3.2-3B-Instruct y los alternativos tienen documentación y benchmarks públicos, mientras que este fine-tune carece de ellos.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del Llama-3.2-3B-Instruct y los del dataset de fine-tuning, que no se documenta; no hay evaluación de sesgos para este checkpoint.
- Riesgo de alucinación: propio de un modelo de 3B, agravado por un fine-tune corto sin evaluación publicada; no se recomienda su uso en producción sin validación.
- Limitaciones de contexto o idioma: no se declara contexto ni idiomas soportados; no se debe asumir el contexto de 128.000 tokens del modelo base sin verificación.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial, atribución y restricciones de la Llama 3.2 Community License; es obligatorio revisar sus términos antes de cualquier despliegue.
- Caveat para producción: es un checkpoint intermedio (paso 5.000 de 5.052), sin pipeline declarado, sin benchmarks y con cero descargas; su uso previsto es la reproducibilidad de investigación, no el servicio a usuarios.
- El estado del optimizador no está incluido, por lo que no se puede reanudar el entrenamiento exactamente desde este repositorio sin la máquina original.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.5000.5052
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
