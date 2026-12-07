# ThakiCloud/ThakiOCR-KOEN-V1-Dense

## Resumen

ThakiOCR-KOEN-V1-Dense es un reconocedor de lineas de texto (line OCR) para coreano e ingles desarrollado por ThakiCloud. Con solo 2,13 millones de parametros, es un modelo deliberadamente pequeno que recibe una imagen recortada de una unica linea de texto en escala de grises y devuelve su transcripcion. No realiza deteccion de texto sobre una pagina completa; debe combinarse con un detector de lineas o un modelo de layout dentro de un pipeline de documentos.

El modelo se entrena desde cero con CTC (Connectionist Temporal Classification) sobre recortes de lineas del dataset sintetico NVIDIA OCR-Synthetic-Multilingual-v1, con un vocabulario de 14.152 caracteres que incluye las 11.172 silabas Hangul modernas, ASCII imprimible y bloques Jamo. Su interes radica en su tamano minimo (inferencia en CPU en pocos milisegundos) y su licencia Apache-2.0, lo que lo hace apto para prototipado rapido de pipelines OCR coreano-ingles.

Se trata de un lanzamiento de investigacion: el autor advierte explicitamente que las metricas provienen de una unica ejecucion y que la mayoria se midieron sobre datos sinteticos del mismo generador que el entrenamiento. El unico numero sobre documentos reales (un subconjunto de validacion de AI Hub) muestra debilidades claras, especialmente insercion espuria de espacios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con encoder convolucional (stem de 3 etapas de stride + bloques de convolucion 1-D depthwise con feed-forward con compuerta) y cabeza lineal densa CTC |
| Parametros totales | 2.130.249 (cabeza 1.825.737, encoder 304.512) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de linea de hasta 2048 px de ancho tras redimensionar a altura 48 |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | safetensors (fp32, solo `state_dict`) |

## Arquitectura y entrenamiento

La red es una CNN pura sin transformer: un stem convolucional con tres etapas de stride (2, 2 y 2 solo en altura), pooling medio sobre la altura, proyeccion lineal a 128 dimensiones y dos bloques de convolucion 1-D depthwise (kernel 5) con feed-forward con compuerta y LayerNorm. La cabeza es una capa lineal densa a 14.153 clases (14.152 caracteres mas blank CTC), con tokenizacion a nivel de silaba (una silaba Hangul equivale a una clase). El stride de salida es de 4 pixeles de ancho redimensionado por frame CTC y la decodificacion es CTC voraz (argmax, fusion de repeticiones, eliminacion de blanks) sin modelo de lenguaje.

El entrenamiento usa 879.645 lineas (435.510 coreanas, 444.135 inglesas) extraidas de los ficheros `ko/train/train_000.h5` y `en/train/train_000.h5` del dataset sintetico NVIDIA, divididas en train y held-out por grupo de documento fuente. La receta: 20.000 pasos de optimizador, batch 64, AdamW (lr 3e-4, weight decay 0.02), 1.000 pasos de warmup con decaimiento coseno, gradient clipping 5, autocast bf16 con perdida CTC en fp32, semilla 42, sin aumentacion de datos. Se entreno en una unica GPU B200 durante 1.407 segundos y se publica el checkpoint final fijo, sin early stopping ni seleccion sobre conjuntos de evaluacion.

## Capacidades

- Reconocimiento de texto en lineas recortadas de coreano e ingles, con salida de transcripcion plana.
- Tokenizacion a nivel de silaba Hangul, adecuada para texto coreano sin segmentacion morfologica.
- Procesamiento por lotes de imagenes de linea con padding a blanco a multiplos de 16.
- Preprocesado integrado: transposicion EXIF, escala de grises, redimensionado bilineal a altura 48 preservando aspecto y escalado de pixeles a [-1, 1].
- Inferencia en CPU y GPU con codigo autocontenido (`inference.py`) que incluye red, preprocesado y decodificador CTC voraz.
- CLI de linea de comandos para leer una o varias imagenes y modo demo.
- No soporta tool calling, function calling, agentes, vision general, audio ni modo de razonamiento.

## Casos de uso

- Digitalizacion de documentos coreanos en pipelines OCR: el modelo actua como etapa de reconocimiento por linea tras un detector de layout; su tamano de 2,13 M de parametros permite ejecutarlo en CPU junto al detector sin despliegue de GPU.
- Extraccion de texto de capturas de pantalla o interfaces renderizadas: al entrenarse sobre datos sinteticos de renderizado, encaja en escenarios de texto limpio generado por ordenador, como facturas electronicas o tickets digitales.
- Prototipado rapido de pipelines bilingues coreano-ingles: la licencia Apache-2.0 y el codigo autocontenido permiten integrarlo en pruebas de concepto sin dependencias pesadas.
- Indexacion de texto en aplicaciones de busqueda para contenido coreano: reconocimiento por linea de recortes previamente detectados para alimentar un indice full-text.
- Preprocesado de datasets de OCR: uso como etiquetador rapido de lineas sinteticas o de baja exigencia para generar datos auxiliares de entrenamiento.
- Validacion de calidad en pipelines de documentos escaneados: al ser rapido (1,29 ms por linea en B200, 5,61 ms en CPU de 4 hilos), puede ejecutarse como comprobador en tiempo real en flujos de digitalizacion.
- Educacion e investigacion: referencia ligera para experimentar con CTC y tokenizacion a nivel de silaba Hangul sin requerir hardware especializado.

## Benchmarks y rendimiento

Evaluacion con decodificacion voraz, batch 128, metricas de cadena exacta tras NFC Unicode (sin normalizar mayusculas ni puntuacion), 5.000 lineas por conjunto y una unica ejecucion:

| Conjunto | Descripcion | CER | WER | Linea exacta |
|---|---|---|---|---|
| Synthetic KO held-out | Lineas sinteticas coreanas de NVIDIA, grupos de documento no vistos en entrenamiento | 16,70% | 38,65% | 39,90% |
| Synthetic EN held-out | Lineas sinteticas inglesas de NVIDIA, grupos de documento no vistos en entrenamiento | 11,08% | 28,18% | 51,96% |
| Real KO development set | Recortes de palabras de un subconjunto de validacion de AI Hub (dataset 71299), solo evaluacion | 37,14% | 128,67% | 40,18% |

En el conjunto real de desarrollo, el CER baja al 17,81% si se ignoran los espacios. El autor advierte que los conjuntos sinteticos comparten generador y fichero fuente con el entrenamiento, por lo que sobreestiman la precision en documentos reales, y que el conjunto real es una medicion de desarrollo, no un test independiente.

Latencia (batch 1, entrada de 512 px de ancho, fp32): 1,29 ms de mediana en una GPU B200; 5,61 ms de mediana en 4 hilos de CPU de servidor de centro de datos. No se midieron CPUs de portatil ni de movil.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 por los 2,13 M de parametros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 4090, A100, H100, B200) acelera el procesamiento por lotes.
- Cabe en GPU consumer: si, en todas las GPU con al menos 1 GB de memoria; tambien en CPU de portatil y entornos embebidos.
- Opciones de despliegue: codigo de inferencia propio (`inference.py` con torch, numpy, Pillow y safetensors); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura CNN.
- Latencia y throughput: 1,29 ms por linea en B200 y 5,61 ms por linea en CPU de servidor de 4 hilos (batch 1, 512 px de ancho, fp32); el throughput escala con el batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiOCR-KOEN-V1-Dense | 2,13 M | Linea de hasta 2048 px de ancho | ko, en | Apache-2.0 | Hugging Face |
| TrOCR (Microsoft) | 62 M (small) / 334 M (base) | Linea de imagen | en (principalmente) | MIT | Hugging Face, transformers |
| PaddleOCR (reconocedor coreano) | variable por modelo | Linea de imagen | multilingue (incluye ko) | Apache-2.0 | PaddleOCR, Hugging Face |
| EasyOCR (reconocedor coreano) | variable por modelo | Linea de imagen | multilingue (incluye ko) | Apache-2.0 | GitHub, PyPI |

Los modelos comparables de la categoria (TrOCR, PaddleOCR, EasyOCR) son significativamente mayores y estan entrenados sobre datos reales ademas de sinteticos; ThakiOCR-KOEN-V1-Dense destaca por su tamano minimo y su velocidad en CPU, pero no se han publicado comparaciones directas en los mismos conjuntos de evaluacion en la informacion disponible.

## Limitaciones y advertencias

- Insercion espuria de espacios en documentos reales: en el 38% de los recortes reales de palabras coreanas el modelo inserta espacios entre silabas (por ejemplo, `평면도` leido como `평 면 도`); las lineas sinteticas de entrenamiento tienen estadisticas de espaciado distintas a los recortes escaneados.
- Brecha de dominio: entrenado solo con renderizados sinteticos; no vio texto escaneado, fotografiado, de bajo contraste, manuscrito ni estilizado.
- Entrada solo de linea: alimentar una pagina completa o un bloque multilinea produce resultados erroneos.
- Lineas largas: las lineas de mas de 2048 px de ancho tras redimensionar a altura 48 se rechazan en lugar de comprimirse; deben dividirse previamente.
- Efectos de lote: la convolucion depthwise ve el padding blanco al final de las lineas, por lo que la salida de una linea puede variar ligeramente segun las demas lineas del lote.
- Semilla unica: no se midio la varianza entre ejecuciones.
- Las metricas sobre datos sinteticos sobreestiman la precision en documentos reales; el conjunto real de AI Hub es una medicion de desarrollo, no un test independiente.
- Riesgo de alucinacion en la transcripcion: el decodificador CTC voraz sin modelo de lenguaje puede producir caracteres plausibles pero incorrectos en texto degradado.
- Licencia Apache-2.0 permite uso comercial, pero el autor la presenta como lanzamiento de investigacion y no reclama estado del arte; el dataset de entrenamiento NVIDIA requiere atribucion CC BY 4.0 segun el fichero NOTICE.
- No se documentan sesgos especificos mas alla de la brecha de dominio sintetico-real.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/ThakiOCR-KOEN-V1-Dense
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/OCR-Synthetic-Multilingual-v1
- Tarjeta del modelo en coreano: [MODEL_CARD.ko.md](MODEL_CARD.ko.md) (referenciada en el repositorio)
