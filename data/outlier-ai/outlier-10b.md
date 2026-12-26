# Outlier-Ai/Outlier-10B

## Resumen

Outlier-10B es un checkpoint de investigación publicado por Outlier-Ai, un modelo de lenguaje de 10.000 millones de parámetros construido como adaptador (overlay) sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Su rasgo diferencial es el uso de una arquitectura de mezcla de expertos (MoE) con pesos ternarios cuantizados, orientada a inferencia local en dispositivos de gama alta, especialmente Apple Silicon. El modelo se distribuye bajo licencia Apache 2.0 y declara soporte para 15 idiomas.

Es relevante para desarrolladores e investigadores porque explora una línea poco habitual: adaptar un transformer denso de 7B añadiendo un overlay MoE disperso y cuantizado en ternario, lo que promete reducir el coste energético y el espacio de almacenamiento a cambio de una menor precisión de pesos. El repositorio ocupa 60,9 GB, lo que sugiere la coexistencia de múltiples variantes de cuantización y pesos originales, más que un único artefacto ligero.

No obstante, la model card advierte explícitamente de que se trata de un artefacto de investigación no recomendado para producción, sustituido por la línea v1.8 de Outlier (Nano 4B, Lite 9B, Quick 26B y Core 27B). Las cifras citadas en la card proceden de experimentos internos y no de pruebas de publicación, por lo que deben tratarse como provisionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) como adaptador sobre Qwen2.5-7B-Instruct, con pesos ternarios cuantizados |
| Parametros totales | 10B (según el nombre del repositorio; el conteo de parámetros activos frente a totales no está desglosado en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-7B-Instruct maneja 32.768 tokens, pero la card no confirma la ventana efectiva tras la adaptación) |
| Tipos de cuantizacion | Ternaria (ternary quantized), según las etiquetas; no se detallan otras variantes |
| Idiomas soportados | 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco |
| Licencia | Apache-2.0 |
| Formato de pesos | Repositorio de transformers; safetensors presumible según la librería declarada, aunque no se especifica explícitamente |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct y le aplica un overlay MoE con pesos ternarios. La relación con el modelo base se declara como "adapter", lo que implica que la arquitectura subyacente es la del transformer decoder standard de Qwen2.5, con la capa de expertos añadida como mecanismo disperso. La cuantización ternaria reduce cada peso a uno de tres valores, lo que disminuye drásticamente el coste de memoria y aceleración a cambio de una pérdida de expresividad que suele compensarse mediante escalado por grupo.

Los detalles de entrenamiento no están disponibles: la tanqueta de datasets está vacía y no se especifican número de tokens, composición del corpus, ni si hubo fases de RLHF o DPO. El modelo base Qwen2.5-7B-Instruct fue instruido con técnicas de alineación convencionales, pero no hay información sobre si Outlier-10B realizó ajuste adicional o rescate de capacidades. La card insiste en que las afirmaciones técnicas de revisiones anteriores deben considerarse provisionales y que el artefacto puede contener adaptadores o variantes experimentales que nunca llegaron a producto.

## Capacidades

- Generación de texto y conversación multi-turno en 15 idiomas.
- Razonamiento y resolución de problemas aritméticos y lógicos, evidenciado por los ejemplos de widget de la card (problemas de matemáticas, rejillas de lógica y problemas de trenes).
- Instrucciones conversacionales heredadas de Qwen2.5-7B-Instruct.
- Ejecución local en Apple Silicon (etiquetas apple-silicon, mac, local-llm, on-device).
- Inferencia energéticamente eficiente por la cuantización ternaria y la dispersión de expertos.
- Compatibilidad con endpoints de inferencia estándar (etiqueta endpoints_compatible).
- No se mencionan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- **Asistente conversacional local en macOS**: desplegar el modelo en una Mac para tareas de texto, resumen y Q&A sin conexión, aprovechando la cuantización ternaria para reducir el consumo de memoria unificada.
- **Investigación en cuantización ternaria**: usar el checkpoint como banco de pruebas para estudiar la degradación de precisión frente a Qwen2.5-7B y evaluar técnicas de escalado por grupo.
- **Estudio de arquitecturas MoE sobre modelos densos**: analizar cómo un overlay disperso afecta al número de parámetros activos y a la calidad en tareas de razonamiento.
- **Prototipado de demos educativas**: resolver problemas matemáticos paso a paso (tipo "5 máquinas, 5 minutos") en entornos docentes con hardware de consumo.
- **Evaluación de razonamiento multilingüe**: comparar el rendimiento en español, francés, alemán y otros idiomas soportados frente al base Qwen2.5-7B-Instruct.
- **Pruebas de despliegue edge**: medir latencia y throughput en Apple Silicon mediante runners compatibles con transformers o convertidores a MLX.
- **Reproducibilidad de resultados históricos**: replicar experimentos de la línea Outlier anterior a v1.8 para publicaciones o auditorías.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La card menciona únicamente la etiqueta "mmlu-verified" y ejemplos cualitativos de razonamiento, pero no ofrece cifras de MMLU, GSM8K, HumanEval ni comparaciones frente a otros modelos. Cualquier valor numérico adicional debe considerarse no verificado.

## Requisitos de hardware

- **VRAM estimada**: no disponible con exactitud; un modelo de 10B en cuantización ternaria puede situarse por debajo de los pesos de 16 bits (que ocuparían ~20 GB), pero el repositorio completo ocupa 60,9 GB, por lo que conviene descargar solo los archivos necesarios.
- **GPU recomendadas**: Apple Silicon con memoria unificada amplia (M2/M3/M4 Max o Ultra) por la orientación explícita a macOS; en otras plataformas, GPU con al menos 16-24 GB de VRAM para variantes cuantizadas.
- **¿Cabe en consumer GPU?**: probablemente sí en configuraciones de 16 GB o más si la cuantización ternaria está bien empaquetada, aunque no hay confirmación oficial.
- **Opciones de despliegue**: transformers (librería declarada); también podría convertirse a MLX para Apple Silicon. vLLM, llama.cpp, Ollama y TGI no se mencionan para este modelo.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Outlier-10B | 10B (MoE ternario sobre Qwen2.5-7B) | no disponible | Apache-2.0 | Repo de investigación, no recomendado |
| Qwen2.5-7B-Instruct | 7B denso | 32.768 tokens | Apache-2.0 | Amplia, producción |
| Outlier-Nano 4B | 4B | no disponible | Apache-2.0 | Línea actual, gratuita |
| Outlier-Lite 9B | 9B | no disponible | Apache-2.0 | Línea actual, gratuita |
| Outlier-Quick 26B | 26B | no disponible | Apache-2.0 | Línea actual, Pro |

El modelo base Qwen2.5-7B-Instruct sigue siendo la referencia de facto para comparar calidad, y la propia Outlier recomienda sus modelos v1.8 en lugar de este checkpoint.

## Limitaciones y advertencias

- **Estado obsoleto**: la card indica explícitamente que está sustituido y no es la descarga recomendada.
- **No apto para producción**: los resultados citados son de experimentos internos; puede haber adaptadores o variantes experimentales no validadas.
- **Pérdida de precisión por cuantización ternaria**: sin datos que cuantifiquen la degradación frente al modelo base.
- **Riesgo de alucinación**: no evaluado; al ser un checkpoint de investigación no se han publicado tasas de error factibles.
- **Contexto no confirmado**: la ventana efectiva tras la adaptación no está documentada.
- **Entrenamiento desconocido**: no hay información sobre el corpus, posible sesgo o técnicas de alineación aplicadas.
- **Tamaño del repositorio elevado**: 60,9 GB dificultan la descarga y el almacenamiento en entornos limitados.
- **Licencia Apache-2.0**: permisiva para uso comercial, pero debe respetarse la atribución y los términos heredados del modelo base Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-10B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor: https://outlier.host/
- Nota: las búsquedas web devuelven dominios homónimos ajenos al proyecto (outlier.ai, outlier.org, playoutlier.com), que no corresponden a Outlier-Ai ni a este modelo.
