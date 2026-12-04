# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.515.515

## Resumen

`textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.515.515` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un experimento de entrenamiento identificado como "textcraft", correspondiente al paso 515 de un calendario de 515 pasos, con la rama `IL` y el brazo `IL`, dentro del repositorio `github.com/patrickamadeus/imagined-experience`. El modelo conserva la arquitectura y el tamaño del modelo base: un transformer decoder-only de 3.606.752.256 parámetros.

El interés de esta publicación es fundamentalmente experimental y de reproducibilidad: el autor sube únicamente los pesos (sin estado del optimizador) e incluye en el repositorio una carpeta `resume/` con la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se documenta qué tarea concreta resuelve el ajuste, qué datos se usaron ni qué mejoras aporta sobre el modelo base, por lo que debe tratarse como un artefacto de investigación más que como un modelo listo para producción.

No hay métricas, demos ni descripción funcional publicadas. Con 0 descargas y 0 likes en el momento de la consulta, es un modelo de nicho orientado a quienes quieran reproducir o auditar el experimento de entrenamiento del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el base Llama 3.2 3B Instruct soporta 128k tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizaciones estandar de Llama, no verificadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `meta-llama/Llama-3.2-3B-Instruct`: un transformer decoder-only con normalización RMSNorm, atención con RoPE y GQA (grouped-query attention), sin mezcla de expertos. El checkpoint publicado corresponde al paso 515 de un calendario de 515 pasos, con tamaño de batch 32 (según el identificador `bs32`), en la rama `repro/srreal` del repositorio `imagined-experience` del autor. El identificador incluye las etiquetas `IL` y `iwm_IL`, que probablemente designan el brazo y la variante del experimento, aunque su significado no se explica en la model card.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o alguna técnica de alineación adicional. El autor indica que solo se publican los pesos y que el estado del optimizador permanece en la máquina de entrenamiento; la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el experimento. No se documenta ninguna innovación técnica propia (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y conversación multi-turno: hereda las capacidades del modelo base Llama 3.2 3B Instruct.
- Razonamiento e instrucciones: el modelo base está ajustado para seguir instrucciones, aunque no se ha verificado que el fine-tune conserve o mejore esta capacidad.
- Generación de código y matemáticas: capacidad esperable por herencia del base, no documentada para este checkpoint.
- Tool calling / function calling: no documentado en la model card; el modelo base Llama 3.2 3B Instruct admite plantillas de tool calling, pero no se confirma su funcionamiento tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como "no disponible".
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el repositorio incluye `resume/` con configuración, hashes de dataset y commit de git, lo que permite a investigadores replicar exactamente el entrenamiento del paso 515.
- Auditoría de checkpoints intermedios: útil para estudiar cómo evoluciona el modelo a lo largo del calendario de entrenamiento y comparar el paso 515 con el modelo base.
- Investigación sobre dinámica de entrenamiento: al publicarse solo los pesos y no el estado del optimizador, sirve para analizar el efecto del ajuste sin la contaminación del estado interno del optimizador.
- Evaluación comparativa de fine-tunes: puede emplearse como punto de referencia en estudios que comparen variantes de ajuste sobre Llama 3.2 3B.
- Experimentación académica con licencia Llama 3.2: el modelo puede usarse en entornos de investigación que ya acepten los términos de la Llama 3.2 Community License.
- Pruebas de pipelines de despliegue: al ser un safetensors de ~7,2 GB, sirve para validar flujos de carga y servicio (vLLM, TGI, llama.cpp) con un modelo de 3B antes de pasar a modelos mayores.
- Generación de texto experimental: si el ajuste conserva las capacidades del base, podría usarse para tareas de generación y conversación, aunque sin garantías documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 7,2 GB solo para pesos, más overhead de KV cache y activaciones; en cuantización de 8 bits, en torno a 4 GB; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con margen amplio; RTX 3090/4080 (16-24 GB) también suficientes en fp16.
- GPU de consumo: cabe en GPUs consumer con 8 GB o más en cuantización de 4-8 bits (RTX 3060 Ti, RTX 4060, RTX 3070, etc.); en fp16 requiere al menos 12-16 GB para contexto moderado.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; al ser un Llama 3.2 3B estándar, es compatible con las herramientas habituales, aunque el autor no ha publicado configuraciones específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.515.515 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Fine-tune experimental del paso 515, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base oficial, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32k tokens (128k en variantes) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación con el modelo base es la más directa: este checkpoint no documenta mejoras sobre `Llama-3.2-3B-Instruct` y carece de benchmarks propios, por lo que su rendimiento relativo es desconocido. Frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de métricas publicadas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al heredar el modelo base, es probable que arrastre los sesgos de Llama 3.2 3B Instruct, pero no se ha evaluado.
- Riesgo de alucinación: no evaluado para este checkpoint; el ajuste podría alterar el comportamiento del base sin documentación al respecto.
- Limitaciones de contexto e idioma: la model card no especifica la longitud de contexto efectiva tras el ajuste ni los idiomas soportados.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial (umbral de 700 millones de usuarios mensuales, obligaciones de atribución y restricciones de uso aceptable); debe revisarse antes de cualquier despliegue comercial.
- Ausencia de benchmarks y de evaluación de calidad: no hay evidencia de que el fine-tune mejore al modelo base; podría degradarlo.
- Publicación incompleta: solo se publican los pesos, sin estado del optimizador ni dataset; la reproducibilidad depende de la carpeta `resume/` y del repositorio externo.
- Modelo de nicho con 0 descargas: no hay validación por parte de la comunidad ni soporte del autor más allá de la model card.
- No se documenta el propósito del ajuste (`textcraft`), por lo que no se recomienda su uso en producción sin una evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.515.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
