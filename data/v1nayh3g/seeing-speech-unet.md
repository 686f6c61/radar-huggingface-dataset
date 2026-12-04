# v1nayh3g/seeing-speech-unet

## Resumen

Seeing Speech U-Net es una familia de modelos de segmentación de imágenes para resonancia magnética en tiempo real (rtMRI) del tracto vocal. Lo desarrolla v1nayh3g como reimplementación limpia del proyecto Seeing Speech, basado en el paper de ICASSP 2025 titulado "Role of the Pretraining and the Adaptation Data Sizes for Low-Resource Real-Time MRI Video Segmentation" (arXiv:2502.14418), cuyos autores son Tholan, Hegde, Sharma y Ghosh.

El modelo resuelve un problema concreto: delinear las fronteras aire-tejido del tracto vocal en fotogramas de rtMRI de 64×64 píxeles, generando tres máscaras (contorno superior C1, lengua y contorno inferior C2, y pared posterior de la garganta C3). Se trata de U-Nets pequeñas de 1,9 millones de parámetros, diseñadas específicamente para escenarios de pocos datos (few-shot): la idea central es que un modelo base entrenado con pocos hablantes puede adaptarse a un hablante nuevo con tan solo 5-15 fotogramas etiquetados, igualando o superando a un modelo entrenado con los vídeos completos de ese hablante.

Es relevante porque demuestra que la adaptación few-shot con modelos muy pequeños es viable para segmentación de rtMRI, lo que reduce drásticamente el coste de anotación en estudios de producción del habla. El repositorio ocupa 0,1 GB y la licencia es MIT, aunque el autor restringe explícitamente el uso a investigación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (encoder-decoder convolucional) con width=32 |
| Parametros totales | 1,9 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 64×64) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una U-Net convolucional clásica con anchura 32 (width=32), lo que da lugar a 1,9 millones de parámetros. Recibe fotogramas de rtMRI en escala de grises de 64×64 píxeles normalizados a [0, 1] y produce tres canales de máscara (C1, C2, C3) que se binarizan con sigmoide y umbral 0,5. La salida tiene forma (lote, 3, 64, 64), donde True indica tejido.

El entrenamiento se realizó sobre datos de USC-TIMIT de rtMRI en tiempo real (fotogramas de 68×68 redimensionados a 64×64) con máscaras de frontera aire-tejido. La familia de checkpoints cubre distintos regímenes de datos: desde 2 hablantes (F1M1) hasta 8 hablantes (F1234M1234) con 2, 4 u 8 vídeos por hablante. Los modelos base nunca vieron a los hablantes de test (F5 y M5), y se emplean como punto de partida para fine-tuning few-shot. El checkpoint `showcase.safetensors` se obtiene afinando `F1234M1234_8` con 15 fotogramas de F5/M5; el checkpoint `matched.safetensors` se entrenó con los vídeos 1-8 de F5/M5 como referencia de "entrenado en los hablantes nuevos". No se detalla en la información disponible la composición exacta del dataset, el número de tokens (no aplica) ni si hubo técnicas de aumento de datos más allá de lo descrito.

## Capacidades

- Segmentación de fronteras aire-tejido del tracto vocal en fotogramas de rtMRI de 64×64.
- Generación de tres máscaras simultáneas: C1 (contorno superior), C2 (lengua y contorno inferior) y C3 (pared posterior de la garganta).
- Adaptación few-shot a hablantes nuevos mediante fine-tuning con 5-15 fotogramas etiquetados.
- Inferencia por lotes (el ejemplo de uso procesa 8 fotogramas a la vez).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingües, de visión general, audio ni modo thinking.
- Capacidad especial: generalización entre hablantes con muy pocos datos de adaptación, que es el núcleo del paper.

## Casos de uso

- Investigación en producción del habla: segmentar automáticamente el tracto vocal en corpus de rtMRI para estudiar la cinemática articulatoria, usando `showcase.safetensors` como punto de partida y fine-tuning con pocos fotogramas por hablante nuevo.
- Anotación asistida de datasets: pre-segmentar fotogramas con un modelo base y corregir manualmente solo los errores, reduciendo el coste de anotación gracias a los Dice de 0,92-0,97 en hablantes no vistos.
- Adaptación a un hablante concreto en estudios longitudinales: afinar `F1234M1234_8.safetensors` con 5-15 fotogramas del sujeto para obtener Dice cercano a 0,97, útil cuando no hay vídeos suficientes del hablante.
- Análisis de la lengua (C2): pese a ser el contorno más difícil (Dice ~0,95 tras fine-tuning), permite estudiar patrones de movimiento lingual en fonética experimental.
- Docencia y reproducción de resultados: el repositorio incluye `finetune.py` y guía de datos, lo que facilita replicar el paper en cursos de procesado de imagen médica.
- Prototipado de pipelines de segmentación en rtMRI: al ser un modelo de 1,9 M de parámetros y 0,1 GB, se puede integrar en scripts de investigación sin infraestructura GPU pesada.

## Benchmarks y rendimiento

Los resultados publicados en la model card son Dice medio sobre las tres máscaras, evaluado en hablantes no vistos F5 y M5 (vídeos 13-15 de USC-TIMIT):

| Checkpoint | Entrenamiento | Dice en F5/M5 |
|---|---|---|
| `showcase.safetensors` | F1234M1234_8 + fine-tuning con 15 fotogramas de F5/M5 | 0,970 |
| `matched.safetensors` | Vídeos 1-8 de F5/M5 | 0,957 |
| `F1234M1234_8.safetensors` | 8 hablantes, 8 vídeos cada uno | 0,921 |
| `F1234M1234_4.safetensors` | 8 hablantes, 4 vídeos cada uno | 0,928 |
| `F1234M1234_2.safetensors` | 8 hablantes, 2 vídeos cada uno | 0,927 |
| `F123M123_8.safetensors` | 6 hablantes, 8 vídeos | 0,917 |
| `F123M123_4.safetensors` | 6 hablantes, 4 vídeos | 0,905 |
| `F123M123_2.safetensors` | 6 hablantes, 2 vídeos | 0,903 |
| `F12M12_8.safetensors` | 4 hablantes, 8 vídeos | 0,892 |
| `F12M12_4.safetensors` | 4 hablantes, 4 vídeos | 0,908 |
| `F12M12_2.safetensors` | 4 hablantes, 2 vídeos | 0,887 |
| `F1M1_8.safetensors` | 2 hablantes, 8 vídeos | 0,905 |
| `F1M1_4.safetensors` | 2 hablantes, 4 vídeos | 0,907 |
| `F1M1_2.safetensors` | 2 hablantes, 2 vídeos | 0,889 |

Por contorno, tras fine-tuning el Dice es de aproximadamente 0,95 para C2 (lengua) y de 0,97-0,99 para C1 y C3. No se han publicado en la información disponible resultados de benchmarks de otros modelos comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado que el modelo tiene 1,9 M de parámetros y procesa fotogramas de 64×64. Cabe holgadamente en cualquier GPU consumer e incluso en CPU para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo no aprovecha su capacidad.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: PyTorch nativo con `safetensors` y `huggingface_hub` (según el ejemplo de la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos de segmentación de rtMRI del tracto vocal, por lo que la comparación cuantitativa no está disponible. Cualitativamente, este modelo se distingue por su tamaño reducido (1,9 M de parámetros) y su enfoque few-shot, frente a aproximaciones genéricas de segmentación médica de mayor tamaño que requerirían más datos de adaptación. La comparación con otros modelos del paper original (no incluidos en este repositorio) tampoco está detallada en la model card.

## Limitaciones y advertencias

- Ámbito restringido: solo válido para rtMRI sagital media con el mismo campo de visión y orientación que USC-TIMIT; en otros escáneres o resoluciones se espera menor precisión sin fine-tuning.
- El contorno más difícil es C2 (lengua), con Dice ~0,95 tras fine-tuning frente a 0,97-0,99 de C1 y C3.
- Uso exclusivo en investigación: el autor indica explícitamente que no está validado para uso clínico.
- Los modelos base nunca vieron a los hablantes de test, por lo que su rendimiento sin adaptación es inferior (Dice 0,887-0,928 según configuración).
- No se documentan sesgos demográficos ni de otro tipo; la evaluación se limita a los hablantes F5 y M5 de USC-TIMIT.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto), pero sí existe riesgo de segmentaciones erróneas en fotogramas atípicos.
- Licencia MIT permite uso comercial según el texto de la licencia, pero la model card restringe el uso a investigación; conviene verificar esta discrepancia antes de un uso comercial.
- Los datos de entrenamiento (USC-TIMIT) no se incluyen en el repositorio; hay que obtenerlos por separado siguiendo la guía de datos.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/v1nayh3g/seeing-speech-unet
- Repositorio del proyecto: https://github.com/v1nayh3g/seeing-speech
- Script de fine-tuning: https://github.com/v1nayh3g/seeing-speech/blob/main/01-few-shot-vocal-tract-segmentation/finetune.py
- Guía de datos: https://github.com/v1nayh3g/seeing-speech/blob/main/data/README.md
- Paper (arXiv): https://arxiv.org/abs/2502.14418
