# towardsinnovationlab/Qwen3.5-4B-cxr-decision

## Resumen

Qwen3.5-4B-cxr-decision es un modelo de decisión especializado en la clasificación de radiografías de tórax pediátricas. Lo desarrolla towardsinnovationlab y se construye mediante un ajuste fino con LoRA sobre el modelo base unsloth/Qwen3.5-4B, un modelo multimodal de 4 mil millones de parámetros. A diferencia de un modelo generativo convencional, no produce texto libre: devuelve una distribución de probabilidad calibrada sobre tres clases (normal, neumonía bacteriana y neumonía viral) mediante una cabeza de decisión entrenada específicamente.

El modelo aborda un problema concreto de triaje radiológico pediátrico: distinguir entre pulmones sanos y dos etiologías de neumonía con patrones radiológicos distintos (consolidación lobar focal en la bacteriana, patrón intersticial difuso bilateral en la viral). La calibración se realizó mediante temperature scaling sobre el conjunto de validación, de modo que las probabilidades devueltas son interpretables como confianza real del modelo, algo relevante en entornos donde la incertidumbre debe comunicarse de forma fiable.

Es relevante ahora porque ejemplifica una tendencia creciente: reutilizar modelos fundacionales multimodales como extractores de representaciones y añadir cabezas de decisión ligeras y calibradas para tareas verticales, en lugar de entrenar clasificadores desde cero. El repositorio ocupa 0,2 GB e incluye únicamente los adaptadores LoRA, la cabeza de decisión y los parámetros de calibración; los pesos del modelo base se cargan aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3.5-4B (multimodal, vision-language) con adaptador LoRA r=16 y cabeza de decisión calibrada |
| Parametros totales | 4B (modelo base); el adaptador LoRA y la cabeza de decisión añaden un número no disponible de parámetros |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de carga usa max_seq_length=2048) |
| Tipos de cuantizacion | Base cargado en 4 bits (load_in_4bit=True); versión GGUF Q8_0 disponible en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA y cabeza); GGUF Q8_0 en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-4B, un transformer multimodal con torre de visión y capacidad de procesamiento de imágenes, sobre el que se aplica un ajuste fino con LoRA de rango 16 manteniendo el base cuantizado a 4 bits. Sobre las representaciones del modelo se entrena una cabeza de decisión que produce logits sobre las opciones definidas en la tarea (tres clases diagnósticas). La inferencia se realiza a través de la interfaz `FastDecisionModel` de Unsloth, que gestiona la carga del base, la fusión del adaptador y el paso por la cabeza.

El entrenamiento utilizó el conjunto público Chest X-Ray Images (Pneumonia) de Kaggle, con 5.856 imágenes pediátricas. Se seleccionó una muestra balanceada de 900 imágenes para entrenamiento (300 por clase) y 150 para validación (50 por clase), preservando el conjunto de test oficial de 624 imágenes para la evaluación final. Las imágenes se convirtieron a RGB y se redimensionaron a un máximo de 512 píxeles de dimensión mayor, conservando la relación de aspecto. La calibración de probabilidades se efectuó con temperature scaling sobre validación. No se documenta el uso de RLHF ni DPO; se trata de un ajuste supervisado con cabeza de clasificación.

## Capacidades

- Clasificación de radiografías de tórax pediátricas en tres clases: normal, neumonía bacteriana y neumonía viral.
- Devolución de probabilidades calibradas por clase (no texto generativo), aptas para umbrales de decisión y comunicación de incertidumbre.
- Procesamiento de imágenes en color RGB redimensionadas a 512 píxeles de dimensión máxima.
- Interfaz estructurada de decisión: se define un estado (contexto clínico), una pregunta y criterios por opción, y el modelo devuelve la opción elegida más la distribución de probabilidad.
- Capacidades generativas y de razonamiento del modelo base Qwen3.5-4B no garantizadas en este ajuste, ya que la cabeza de decisión sustituye la salida textual.
- Soporte de tool calling, agentes, multilingüismo o modo thinking: no disponible para este ajuste específico.

## Casos de uso

- Triaje radiológico pediátrico en investigación: el modelo clasifica una radiografía de tórax infantil en normal, bacteriana o viral con probabilidades calibradas, útil para estudiar flujos de derivación y priorización en entornos con escasez de radiólogos.
- Segunda lectura asistida en estudios retrospectivos: dado un conjunto de radiografías etiquetadas, se ejecuta el modelo para comparar sus probabilidades con el diagnóstico de referencia y analizar la concordancia y la calibración.
- Docencia y formación médica: se emplea como ejemplo práctico de clasificación multimodal calibrada para enseñar a estudiantes cómo se comporta un modelo ante patrones radiológicos de consolidación frente a patrón intersticial.
- Evaluación de calibración en IA médica: al devolver distribuciones calibradas, permite estudiar métricas como sensibilidad, especificidad y fiabilidad de la confianza en un conjunto de test fijo de 624 imágenes.
- Prototipado de pipelines de visión médica: sirve como bloque de clasificación dentro de un pipeline que preprocesa imágenes (RGB, 512 px) y consume salidas estructuradas para integrarse en herramientas de análisis.
- Investigación sobre ajuste eficiente: al ser un adaptador LoRA sobre un base de 4B cuantizado, es un caso de estudio de bajo coste computacional para reproducir experimentos de fine-tuning con Unsloth.
- Inferencia local con GGUF: la versión Q8_0 permite desplegar el modelo en entornos locales con builds de llama.cpp compatibles con modelos de decisión multimodales, útil para pruebas offline sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre las 624 imágenes del conjunto de test oficial:

| Metrica | Plain | Adjusted |
|---|---|---|
| Accuracy | 0,803 | 0,803 |
| Balanced accuracy | 0,801 | 0,801 |
| Sensibilidad a neumonía | 0,964 | 0,964 |
| Especificidad | 0,812 | 0,812 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el base se carga en 4 bits (aproximadamente 2-3 GB para 4B parámetros en 4 bits), más el adaptador LoRA y la cabeza de decisión; el repositorio de adaptadores ocupa 0,2 GB. Estimación total en torno a 3-4 GB de VRAM en 4 bits, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para la carga en 4 bits; GPU de datacenter (A100, H100) no necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares, dado el tamaño del base y la carga en 4 bits.
- Opciones de despliegue: interfaz `FastDecisionModel` de Unsloth (requiere `pip install unsloth`); versión GGUF Q8_0 para llama.cpp con soporte de modelos de decisión multimodales. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El autor indica que la librería opcional `causal_conv1d` puede mejorar el rendimiento computacional, pero no es necesaria.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es un ajuste vertical especializado sobre Qwen3.5-4B, por lo que su comparación natural sería con el base sin ajustar (unsloth/Qwen3.5-4B) o con clasificadores específicos de radiografía de tórax, pero no se aportan datos de rendimiento de esas alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-cxr-decision | 4B (base) + LoRA | no disponible | accuracy 0,803 en test | apache-2.0 | Hugging Face |
| unsloth/Qwen3.5-4B | 4B | no disponible | no disponible | no disponible | Hugging Face |
| Clasificadores específicos de CXR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un dispositivo médico: el autor declara explícitamente que el modelo es solo para investigación y fines educativos y que no debe usarse para diagnóstico clínico ni decisiones de tratamiento.
- Sesgos de dataset: entrenado con una muestra balanceada artificialmente (300 por clase) del conjunto de Kaggle, lo que puede no reflejar la prevalencia real de las clases en poblaciones clínicas.
- Dominio restringido: solo radiografías de tórax pediátricas en proyección anteroposterior de niños de 1 a 5 años; su uso fuera de ese dominio no está validado.
- Riesgo de error: la especificidad es 0,812, lo que implica falsos positivos de neumonía en aproximadamente el 19% de los casos normales; la sensibilidad alta (0,964) puede favorecer sobreclasificación de neumonía.
- Salida no generativa: no produce explicaciones textuales ni informes; solo probabilidades sobre opciones predefinidas, lo que limita su auditabilidad clínica.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto oficial; el ejemplo de carga usa max_seq_length=2048.
- Dependencia de la interfaz: requiere la librería Unsloth y su clase `FastDecisionModel`; no es un modelo estándar cargable con transformers directamente.
- Licencia: apache-2.0 para el ajuste, pero el dataset de Kaggle tiene sus propias condiciones de uso que deben respetarse.
- Advertencia de kernel: si no se instala `causal_conv1d`, aparece un aviso de fallback de PyTorch que no impide la inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/towardsinnovationlab/Qwen3.5-4B-cxr-decision
- Versión GGUF Q8_0: https://huggingface.co/towardsinnovationlab/Qwen3.5-4B-cxr-decision-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Dataset de Kaggle: https://www.kaggle.com/datasets/paultimothymooney/chest-xray-pneumonia
- Librería Unsloth: https://github.com/unslothai/unsloth
