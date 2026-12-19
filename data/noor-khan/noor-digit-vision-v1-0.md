# Noor-Khan/noor-digit-vision-v1.0

## Resumen

Noor Digit Vision v1.0 es una red neuronal convolucional residual (CNN) de 323.890 parámetros entrenada desde cero (inicialización aleatoria, sin pesos preentrenados ni ajuste fino) sobre el conjunto de datos MNIST de dígitos manuscritos. Lo desarrolla Noorullah Zamindar como parte de su portafolio de modelos pequeños ("Noor small-models portfolio"), y es el hermano menor de Noor Fashion Vision v1.0.

El modelo resuelve una única tarea: clasificar imágenes en escala de grises de 28x28 píxeles que contienen un dígito único manuscrito centrado, con tinta blanca sobre fondo negro. Su relevancia es principalmente educativa y de referencia: demuestra que una arquitectura residual compacta puede alcanzar un 99,63 % de exactitud en el conjunto de test oficial de MNIST con menos de 330.000 parámetros y 439 segundos de entrenamiento en una GPU Tesla T4.

No es un modelo de propósito general ni un producto: es un modelo de aprendizaje y portafolio, con licencia MIT, publicado en Hugging Face con el pipeline `image-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (ResNet compacta) con BatchNorm y activación SiLU |
| Parametros totales | 323.890 (la model card indica 323.890; los metadatos del Hub suman 325.186) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 28x28x1) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta declarada; la tarea es clasificación de imágenes, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `noor_digit_vision`, PyTorch) |

## Arquitectura y entrenamiento

La red procesa una imagen de entrada de 28x28 en escala de grises mediante la siguiente secuencia: convolución inicial ("stem") de 24 canales, dos bloques residuales de 24 canales, convolución con stride 2 a 48 canales, dos bloques residuales de 48 canales, convolución con stride 2 a 96 canales, un bloque residual de 96 canales, global average pooling, dropout de 0,1 y una capa lineal final de 10 clases. Se emplea BatchNorm y SiLU en toda la red.

El entrenamiento se realizó desde cero con el optimizador AdamW, un scheduler OneCycle con pico de tasa de aprendizaje de 0,002, tamaño de lote de 128, weight decay de 0,0005, label smoothing de 0,05, recorte de gradiente de 1,0 y semilla 42. La aumentación de datos imita la variabilidad de la escritura humana: rotación de hasta 10 grados, desplazamientos de hasta el 10 % y escala entre 0,9 y 1,1, sin volteos horizontales (un dígito reflejado no es un dígito que alguien escriba). La normalización usa media 0,1306 y desviación estándar 0,3080, calculadas solo sobre el split de entrenamiento. El entrenamiento duró 439 segundos en una Tesla T4; se conservó el checkpoint con mejor exactitud de validación (mejor época: 14 de 20) y el conjunto de test oficial se evaluó una sola vez al final.

## Capacidades

- Clasificación de imágenes de dígitos manuscritos (10 clases: 0-9) en formato MNIST: 28x28, escala de grises, dígito único centrado, tinta blanca sobre fondo negro.
- Salida de probabilidades por clase (capa lineal de 10 unidades tras global average pooling y dropout).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión general.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica; es un clasificador de imágenes.
- No dispone de modo de razonamiento ("thinking mode"), audio ni otras modalidades.

## Casos de uso

- Reconocimiento de dígitos en formularios escaneados: tras un preprocesado que recorte, centre, convierta a escala de grises y redimensione cada casilla a 28x28, el modelo clasifica el dígito con una exactitud de referencia del 99,63 % en MNIST; es adecuado para prototipos de digitalización de formularios sencillos.
- Docencia y aprendizaje de visión por computador: sirve como ejemplo completo y reproducible de una CNN residual entrenada desde cero, con hiperparámetros, aumentación y resultados documentados, ideal para cursos de deep learning.
- Línea base (baseline) en experimentos de clasificación de dígitos: al tener solo 323.890 parámetros y un entrenamiento de 439 segundos en T4, es una referencia rápida contra la que comparar arquitecturas o técnicas de aumentación propias.
- Validación de pipelines de inferencia y despliegue: su tamaño reducido permite probar integraciones con PyTorch, exportaciones y servidores de inferencia sin coste de GPU apreciable.
- Componente de un pipeline mayor de OCR de dígitos aislados: puede actuar como clasificador final de un segmentador previo que aísle caracteres individuales, siempre que la entrada se normalice al formato MNIST.
- Pruebas de robustez y evaluación de sesgos de etiquetado: permite estudiar el efecto del ruido de etiquetas en MNIST (la propia model card señala que algunas etiquetas del test son discutibles) y medir la sensibilidad a rotaciones, desplazamientos y escalas.
- Demostración educativa de aumentación de datos sin volteo: ilustra por qué ciertas transformaciones (volteo horizontal) son inválidas para dígitos y cómo diseñar aumentaciones coherentes con el dominio.

## Benchmarks y rendimiento

| Conjunto | Exactitud | Pérdida |
|---|---|---|
| Validación (6.000 imágenes, 600 por dígito, extraídas de train) | 0,9955 | 0,0600 |
| Test oficial (10.000 imágenes, evaluado una vez) | 0,9963 | 0,0554 |

Macro-F1 en test: 0,9962. Mejor época: 14 de 20.

| Dígito | Precisión | Recall | F1 |
|---|---|---|---|
| 0 | 0,9969 | 1,0000 | 0,9985 |
| 1 | 0,9974 | 1,0000 | 0,9987 |
| 2 | 0,9961 | 0,9990 | 0,9976 |
| 3 | 0,9980 | 0,9921 | 0,9950 |
| 4 | 0,9919 | 0,9959 | 0,9939 |
| 5 | 0,9889 | 0,9978 | 0,9933 |
| 6 | 0,9979 | 0,9948 | 0,9963 |
| 7 | 1,0000 | 0,9971 | 0,9985 |
| 8 | 0,9969 | 0,9969 | 0,9969 |
| 9 | 0,9980 | 0,9891 | 0,9935 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en precisión completa (323.890 parámetros en float32 equivalen a aproximadamente 1,3 MB), más el overhead del framework; cabe holgadamente en cualquier GPU y también en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 4090, RTX 3060 o incluso integradas) es más que suficiente. El entrenamiento original se realizó en una Tesla T4 en 439 segundos.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: PyTorch (formato nativo safetensors con la librería `noor_digit_vision`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de imágenes de este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo (323.890 parámetros) se espera una latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de clasificación de dígitos MNIST en la información proporcionada para establecer una comparativa cuantitativa. La model card menciona como hermano mayor a Noor Fashion Vision v1.0 (misma familia, tarea de clasificación de prendas), pero no se incluyen sus especificaciones en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento (MNIST test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noor Digit Vision v1.0 | 323.890 | no aplica | 0,9963 | MIT | Hugging Face |
| Noor Fashion Vision v1.0 | no disponible | no aplica | no disponible | no disponible | mencionado en la model card |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo reconoce dígitos únicos centrados, en escala de grises, de 28x28 píxeles, con tinta blanca sobre fondo negro. No ha visto fotografías de escritura, papel rayado, números de varios dígitos, numerales de otros alfabetos ni colores invertidos, y no generalizará a ellos sin preprocesado.
- Riesgo de alucinación/clasificación errónea fuera de dominio: al ser un clasificador de 10 clases, siempre asignará una de las 10 etiquetas aunque la entrada no sea un dígito o no se parezca al formato MNIST.
- Ruido de etiquetas: la propia model card advierte de que algunas etiquetas del test de MNIST son discutibles (algunas imágenes se parecen más a otro dígito que a su etiqueta), por lo que las últimas fracciones de porcentaje de exactitud reflejan en parte ruido de etiquetas y no capacidad de visión.
- Sesgos conocidos: no se documentan sesgos específicos más allá de la limitación de dominio y del posible sesgo de los datos MNIST (escritura manuscrita de una población concreta).
- Limitaciones de idioma: la etiqueta de idioma es "en", pero la tarea no es lingüística; no aplica soporte multilingüe.
- Restricciones de licencia: el modelo es MIT (uso comercial permitido con atribución), pero el conjunto MNIST subyacente es CC BY-SA 3.0 (LeCun, Cortes y Burges), lo que conviene tener en cuenta si se redistribuyen datos derivados.
- Caveat para producción: la model card indica explícitamente que es un modelo de portafolio y aprendizaje, no un producto; no debe desplegarse en producción sin validación en el dominio real y sin un preprocesado adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/Noor-Khan/noor-digit-vision-v1.0
- Dataset MNIST (referenciado en la model card): https://huggingface.co/datasets/ylecun/mnist
- No se han encontrado en la búsqueda web otros enlaces relevantes al modelo (los resultados de búsqueda corresponden a una artista homónima y no guardan relación con este modelo).
