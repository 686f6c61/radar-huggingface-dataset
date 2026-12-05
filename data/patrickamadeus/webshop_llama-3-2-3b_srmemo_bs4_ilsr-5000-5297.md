# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.5000.5297

## Resumen

El modelo `webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.5000.5297` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento más largo: concretamente, los pesos corresponden al paso 5.000 de un schedule de 5.297 pasos, dentro de una ejecución identificada como `NR_RUN=srrwsmemo`, brazo `SRmemo`, rama `repro/srreal` del repositorio GitHub `patrickamadeus/imagined-experience`. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (entornos de compra simulados) con algún esquema de memoria o "self-reflection".

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer denso, 3.212.749.824 parámetros totales, según los safetensors publicados) y la licencia Llama 3.2. No se documentan en la model card detalles sobre datos de entrenamiento, hiperparámetros (más allá del batch size implícito en `bs4`), composición del dataset ni metodología de alineación adicional. El repositorio ocupa 12,9 GB e incluye únicamente los pesos, además de una carpeta `resume/` con la configuración exacta de entrenamiento, hashes de datasets y commit de git.

Su relevancia es limitada fuera del contexto del proyecto de investigación del autor: no tiene descargas ni likes, no declara pipeline ni idiomas, y no se han publicado benchmarks. Debe tratarse como un artefacto de investigación reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2, decoder-only) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B Instruct: 128.000 tokens, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3, tal como define el modelo base. El autor no describe modificaciones estructurales; el checkpoint es un ajuste fino completo (no se indica si es LoRA fusionado o full fine-tune) sobre los pesos de `meta-llama/Llama-3.2-3B-Instruct`.

El entrenamiento se realizó sobre un schedule de 5.297 pasos con batch size 4 (según el sufijo `bs4` del nombre), y este repositorio contiene los pesos del paso 5.000, es decir, un checkpoint casi final pero no el último. El identificador `SRmemo` y la rama `repro/srreal` del repositorio `imagined-experience` apuntan a un experimento sobre memoria o reflexión en entornos de tipo WebShop, aunque la model card no aporta detalles sobre el dataset, el número de tokens vistos, ni si hubo RLHF, DPO u otra fase de alineación posterior. La carpeta `resume/` del repositorio contiene la configuración exacta, hashes de datasets y commit de git, lo que permite reproducir el entrenamiento, pero esa información no se ha incluido en la ficha.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct.
- Instrucciones multi-turno y seguimiento de instrucciones (el modelo base es Instruct).
- Especialización probable en tareas de agente en entornos WebShop (compra simulada), aunque no se documenta explícitamente en la model card.
- Soporte de tool calling / function calling: no confirmado en la información disponible (el modelo base lo soporta parcialmente, pero este fine-tune no lo declara).
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponible.
- No se declaran capacidades especiales adicionales más allá de las heredadas del modelo base.

## Casos de uso

- Investigación en agentes para entornos WebShop: el modelo puede utilizarse como política de decisión en entornos simulados de compra, dado que el nombre y el proyecto de origen sugieren este dominio de entrenamiento.
- Reproducción de experimentos: útil para replicar los resultados del proyecto `imagined-experience` en la rama `repro/srreal`, cargando el checkpoint del paso 5.000 con la configuración de `resume/`.
- Evaluación de estrategias de memoria/reflexión: el sufijo `SRmemo` indica un brazo experimental centrado en memoria, por lo que sirve para comparar contra otros brazos del mismo estudio.
- Generación de instrucciones y texto general: al estar basado en Llama 3.2 3B Instruct, puede usarse para tareas de instrucción sencillas en prototipos, siempre que se acepte la licencia Llama 3.2.
- Ajuste fino posterior (continued fine-tuning): al ser un checkpoint intermedio, puede servir como inicialización para experimentos posteriores del mismo grupo.
- Docencia y experimentación con fine-tuning de Llama 3.2: el repositorio incluye configuración reproducible, lo que facilita su uso en cursos o talleres sobre ajuste fino de modelos pequeños.
- No se recomienda su uso en producción sin una evaluación previa, dado que no hay benchmarks ni documentación de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,5 GB solo para pesos (3.212.749.824 parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contexto corto.
- VRAM estimada en cuantización 8 bits: ~3,5-4 GB de pesos; en 4 bits: ~2 GB de pesos.
- GPU recomendadas: A100, H100, L40S para despliegue en fp16 con contexto largo; RTX 4090, RTX 3090, RTX A6000 para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y similares, especialmente en cuantización 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no incluida en el repo), Ollama (previa conversión), transformers con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.5000.5297 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | ~3.100 millones | 32.768 tokens (128K en variantes) | Apache 2.0 (variantes) | Hugging Face | Alternativa de tamaño similar, licencia más permisiva |
| Gemma 2 2B Instruct | ~2.600 millones | 8.192 tokens | Gemma license | Hugging Face | Alternativa de tamaño similar de Google |

La comparativa se limita a parámetros, contexto y licencia; no se dispone de datos de rendimiento del modelo evaluado.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de calidad; el rendimiento real es desconocido.
- Es un checkpoint intermedio (paso 5.000 de 5.297), no el modelo final del entrenamiento; puede presentar inestabilidades propias de un estado no final.
- No se documentan sesgos conocidos, pero al derivar de Llama 3.2 3B Instruct hereda los sesgos del modelo base y de los datos de ajuste fino, no especificados.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros; sin evaluación específica, debe asumirse un riesgo alto en tareas factuales.
- Limitaciones de contexto e idioma: no declaradas; se desconoce si el fine-tune preserva la ventana de 128K del modelo base o si el entrenamiento la reduce.
- Licencia Llama 3.2: permite uso comercial con restricciones (política de uso aceptable, obligación de atribución "Built with Llama", umbral de 700 millones de usuarios mensuales para licencia adicional). Debe revisarse antes de uso en producción.
- El repositorio incluye solo pesos y una carpeta `resume/`; no se proporciona tokenizador, configuración de generación ni plantilla de chat, por lo que es necesario reutilizar los del modelo base.
- No apto para producción sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.5000.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto (según model card): https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
