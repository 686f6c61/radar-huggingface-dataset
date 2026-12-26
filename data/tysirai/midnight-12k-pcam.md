# tysirai/Midnight-12k-PCam

## Resumen

Midnight-12k-PCam es un modelo de clasificación multiclase de imagen histopatológica publicado por tysirai. Se construye como un paquete de reconstrucción ("rebuild") sobre el codificador de vision Midnight-12k de Kaiko, que se mantiene congelado, al que se añade una cabeza lineal entrenada para clasificar parches de PatchCamelyon (PCam) en dos clases según la presencia de tejido metastásico en el centro del parche.

El modelo resuelve una tarea concreta de patología computacional: dado un parche de imagen (por ejemplo, de un portaobjetos teñido con H&E procedente de TCGA), devuelve logits, probabilidades y etiqueta predicha. Es relevante porque demuestra cómo un codificador de patología entrenado con muchos menos datos de los habituales puede adaptarse con una sonda lineal muy simple (regresión logística con regularización fuerte) manteniendo un rendimiento competitivo en PCam.

No es un modelo de lenguaje ni un modelo de propósito general: su interfaz son tensores de imagen y salidas de clasificación. La licencia de los pesos es MIT, con código Apache-2.0 y datos de entrenamiento CC0-1.0 según la model card, pero el uso queda restringido a investigación y explícitamente no destinado a diagnóstico clínico. El repositorio ocupa 4,5 GB y la versión v3 no almacena los pesos del codificador: los descarga en la primera carga desde el Hugging Face de Kaiko.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de vision tipo foundation model de patologia (Midnight-12k, congelado) mas cabeza de clasificacion lineal (regresion logistica con estandarizacion plegada) |
| Parametros totales | No disponible (codificador Midnight-12k; la model card no declara el recuento del conjunto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada `images` de tipo imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada de imagen); no disponible en la model card |
| Licencia | MIT (pesos), Apache-2.0 (codigo), CC0-1.0 (datos de entrenamiento) |
| Formato de pesos | safetensors (`model.safetensors` y `head.safetensors`) |

## Arquitectura y entrenamiento

El modelo no entrena un codificador desde cero: reutiliza el codificador Midnight-12k de Kaiko sin modificar (encoder congelado) y le antepone una cabeza de clasificación de dos clases. La cabeza es una regresión logística de scikit-learn sobre características estandarizadas, con la estandarización integrada en la propia cabeza y una regularización fuerte (C = 0.0001). Se entrenó sobre el split de entrenamiento de PCam, que según la model card comprende 262.144 parches, y la elección de C se hizo maximizando la exactitud sobre el split de validación oficial.

La línea de trabajo del modelo original (Karasikov et al., "Training state-of-the-art pathology foundation models with orders of magnitude less data") se centra en entrenar foundation models de patología con volúmenes de datos muy reducidos respecto a la práctica habitual. En esta reconstrucción de tysirai, además del split de entrenamiento de PCam, se cita TCGA como dato de entrenamiento en la ficha del repositorio. La versión v3 elimina la copia de los pesos del codificador presente en v2: en la primera carga se descarga el archivo original de Hugging Face y se mantiene el mismo SHA-256, mientras que `head.safetensors` almacena los tensores que no están en el archivo original.

## Capacidades

- Clasificación binaria de parches de imagen histológica: devuelve `cls:logits` (`Tensor(B, C)`), `cls:probs` opcional y `cls:label` opcional (`Tensor(B) int64`).
- Entrada por lote de imágenes (`images`), con salida por muestra, lo que permite despliegue sobre grandes conjuntos de parches.
- Inferencia mediante la librería `tysirai` con carga remota (`hf://tysirai/Midnight-12k-PCam@v3`), compatible con versiones posteriores a v0.1.6; las versiones anteriores cargan v2.
- Hereda las representaciones del codificador Midnight-12k, pero la interfaz publicada solo expone la salida de clasificación.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente, multilingüismo ni entrada de audio.

## Casos de uso

- Investigación en detección de metástasis en ganglio linfático: el modelo clasifica parches de PCam con una exactitud de 0,929 en el test oficial, por lo que sirve como línea base reproducible para comparar métodos de parcheo y agregación.
- Evaluación de codificadores de patología: al congelar el codificador y entrenar solo una sonda lineal, permite medir de forma aislada la calidad de las representaciones de Midnight-12k frente a otros foundation models.
- Prototipado de pipelines histopatológicos con TCGA: la entrada por lotes de imágenes y la salida de etiquetas facilitan procesar tejidos de cohortes públicas en estudios académicos.
- Validación de metodologías de harvesting de datos: es un ejemplo reproducible de cómo un modelo entrenado con menos datos rinde en una tarea estándar (PCam), útil para estudiar el efecto del volumen de datos.
- Benchmarking interno de trabajos de defensa en profundidad o filtrado de falsos positivos: la salida de probabilidad continua (`cls:probs`) permite fijar umbrales según el compromiso sensibilidad/especificidad requerido en la investigación.
- Reproducibilidad de resultados: la reconstrucción fija la semilla del procedimiento mediante una receta publicada (`probe/1`) y un test protocolizado (`histo/pcam@v1`), lo que facilita replicar experimentos de investigadores.
- Educación y formación técnica: la simplicidad de la cabeza (regresión logística sobre características estandarizadas) lo convierte en un material didáctico claro sobre adaptadores de foundation models.

## Benchmarks y rendimiento

Datos publicados en la model card para el test de PCam (protocolo `histo/pcam@v1`):

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 0,929 (intervalo del 95 %: 0,926-0,932) |
| AUROC | 0,976 |
| Balanced accuracy | 0,929 |

La model card indica que el README original de Midnight reporta 0,931 en PCam, sin especificar la métrica ni la sonda empleada. No se publican resultados adicionales (MMLU, HumanEval, GSM8K u otros) porque el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 4,5 GB (v3 sin la copia de pesos del codificador), dato orientativo del tamaño en disco, no de los requisitos en GPU.
- GPU recomendadas: no disponibles en la model card. El tamaño del codificador Midnight-12k y la carga en CPU/GPU no se documentan.
- ¿Cabe en GPU de consumo?: no disponible.
- Opciones de despliegue: librería `tysirai` (carga `hf://tysirai/Midnight-12k-PCam@v3`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta interfaz de imagen.
- Latencia y throughput: no disponibles.
- Nota de versión: v3 requiere una release de TysirAI posterior a v0.1.6; las anteriores cargan v2. La primera carga descarga el archivo original de pesos desde Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Midnight-12k-PCam v3 | No disponible el recuento conjunto; codificador Midnight-12k + cabeza lineal | Imagen (parche); sin contexto textual | PCam test: acc 0,929, AUROC 0,976 | MIT (pesos), Apache-2.0 (codigo) | Hugging Face, libreria tysirai |
| kaiko-ai/midnight (original) | No disponible en esta ficha | Imagen | PCam: 0,931 (metrica y sonda no especificadas) | No disponible en esta ficha | Hugging Face |
| Otras sondas PCam sobre codificadores de patologia | No disponible | Imagen | No disponible | No disponible | No disponible en la informacion proporcionada |

La comparativa con modelos de la misma categoría se limita al original de Kaiko porque no hay en la información disponible otros modelos comparables con parámetros y licencia documentados.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica "Research use only; not for diagnosis". No debe emplearse para diagnóstico ni para decisiones clínicas.
- Clasificación binaria y de parche: el modelo etiqueta un parche de un tejido o una imagen histológica concreta; no genera informes ni interpreta una lámina completa por sí mismo.
- Riesgo de sesgo y alucinación: no aplica el concepto de alucinación textual, pero cualquier sesgo en PCam o TCGA se hereda a través del entrenamiento, y la cabeza de clasificación no está calibrada para uso clínico.
- La sonda lineal con C = 0.0001 y el umbral de decisión no se han evaluado fuera de PCam; el rendimiento en otras cohortes no está documentado.
- La licencia de los datos de entrenamiento declarada (CC0-1.0) puede requerir revisión independiente por parte del usuario antes de un uso comercial, pese a la licencia MIT de los pesos.
- Dependencia de la librería `tysirai`: la versión v3 necesita una versión posterior a v0.1.6 y descarga los pesos del codificador desde el repositorio de Kaiko, lo que introdujo un requisito de red y de disponibilidad del repositorio original.
- No se documentan idiomas, cuantizaciones ni rendimiento en entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Midnight-12k-PCam
- Repositorio de la receta de entrenamiento: https://github.com/tysirai/tysirai/blob/6698ad6/src/tysirai/packs/histo/recipes/midnight-pcam-v1.yaml
- Paper de referencia: Karasikov et al., Training state-of-the-art pathology foundation models with orders of magnitude less data, arXiv:2504.05186
- Modelo original y codigo: https://huggingface.co/kaiko-ai/midnight
- Pesos originales del codificador: https://huggingface.co/kaiko-ai/midnight/resolve/adc6b15679c981cce6f9b018bbad09d16eeeda9f/model.safetensors
