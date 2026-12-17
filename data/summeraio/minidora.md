# summerAIO/minidora

## Resumen

Minidora es un modelo de lenguaje experimental de tamano ultrarreducido desarrollado por el usuario summerAIO y publicado en Hugging Face bajo licencia MIT. Su rasgo diferencial es que no procesa tokens subword convencionales, sino grupos de tres bytes UTF-8 mapeados a tres canales (R, G y B) inspirados en la estructura de un pixel RGB. Cada canal dispone de su propia tabla de embeddings y de su propia cabeza de prediccion sobre un vocabulario de 256 valores de byte.

El modelo se construye sobre la arquitectura recurrente personalizada PNRLM4 (clase `PNRLM4ForByteRGB`), con 4 capas, tamano oculto de 256, tamano intermedio de 768 y rango de cabeza de 4. Los metadatos del Hub registran 8.172.068 parametros totales, mientras que la model card menciona aproximadamente 3,42 millones, una discrepancia que conviene tener en cuenta. El repositorio ocupa 0,4 GB en formato safetensors con pesos en FP32.

Su relevancia es fundamentalmente investigadora: explora el modelado de lenguaje a nivel de byte con una representacion estructurada en canales y una arquitectura recurrente compacta, entrenada mediante una estrategia de SFT con anclaje en reglas simbolicas (symbolic rule grounding SFT) y con componentes congelados fuera de la capa de salida. No es un modelo orientado a produccion, sino una prueba de concepto de modelado byte-level de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PNRLM4 (recurrente personalizada, 4 bloques) |
| Parametros totales | 8.172.068 segun metadatos del Hub; aproximadamente 3,42 M segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32) |
| Idiomas soportados | japones (ja) declarado en tags; el diseno byte-level es potencialmente multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, PyTorch) |

## Arquitectura y entrenamiento

Minidora emplea una representacion de texto en tres canales inspirada en pixeles RGB. Cada posicion de la secuencia agrupa tres bytes UTF-8 consecutivos: el primer byte se asigna al canal R, el segundo al canal G y el tercero al canal B. Cada canal tiene su propia tabla de embeddings de 256 entradas, y las tres representaciones se combinan en un estado oculto compartido. La arquitectura PNRLM4 consta de cuatro bloques recurrentes, cada uno con normalizacion RMS, actualizaciones de estado recurrente, parametros de decaimiento aprendidos, mezcla recurrente de bajo rango y capas feed-forward con compuertas.

La salida se produce mediante tres cabezas independientes (R, G y B), cada una prediciendo un byte sobre un vocabulario de 256 valores; las tres predicciones conjuntas representan el siguiente grupo de tres bytes. La funcion de perdida es la media de las tres entropias cruzadas por canal. El entrenamiento se realizo con una estrategia de preentrenamiento parcialmente congelada (componentes fuera de la capa de salida congelados) y un metodo de SFT denominado symbolic rule grounding. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El modelo ofrece dos rutas de ejecucion: una implementacion CUDA opcional para acelerar el calculo recurrente y un fallback estandar en PyTorch.

## Capacidades

- Generacion de texto byte-level mediante la interfaz `generate_text()` con muestreo por temperatura y filtrado Top-K.
- Prediccion directa de bytes por canal (logits R, G y B) a traves de la API de bajo nivel con entrada `pixel_bytes` de forma `(batch_size, sequence_length, 3)`.
- Entrenamiento supervisado mediante el argumento `labels`, con perdida de entropia cruzada media por canal.
- Extraccion de caracteristicas (pipeline `feature-extraction`) y acceso a estados ocultos recurrentes por capa.
- Procesamiento multilingue a nivel de byte, con japonés como idioma declarado y manejo de secuencias UTF-8 invalidas mediante caracteres de reemplazo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion en modelado de lenguaje byte-level: Minidora sirve como banco de pruebas para estudiar representaciones estructuradas en canales RGB frente a tokenizacion subword, con un coste computacional minimo.
- Experimentos de arquitecturas recurrentes compactas: sus cuatro bloques PNRLM4 con decaimiento aprendido y mezcla de bajo rango permiten evaluar alternativas a transformers en secuencias de bytes.
- Prototipado educativo: el modelo cabe en CPU y en cualquier GPU consumer, lo que facilita demostraciones de generacion de texto y de entrenamiento supervisado en entornos docentes.
- Pruebas de SFT con anclaje simbolico: el metodo symbolic rule grounding SFT puede reproducirse y compararse en tareas controladas con reglas explicitas.
- Analisis de robustez UTF-8: al operar directamente sobre bytes, es util para estudiar el comportamiento ante secuencias mal formadas y caracteres de reemplazo.
- Evaluacion de inferencia hibrida CUDA/PyTorch: permite medir el impacto de la ruta CUDA opcional frente al fallback en hardware NVIDIA modesto.
- Generacion de texto en japones a pequena escala: con prompts como "こんにちは" y parametros `max_pixels`, `temp` y `topk`, puede usarse en demos de generacion controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamano del repositorio (0,4 GB) y los 8,17 M de parametros registrados; no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para la ruta acelerada opcional; el fallback en PyTorch funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU, por su tamano ultrarreducido.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, Minidora se diferencia de modelos byte-level como ByT5 o CANINE por su representacion en tres canales RGB y su arquitectura recurrente PNRLM4, pero no hay cifras publicadas que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Minidora | 8,17 M (Hub) / ~3,42 M (card) | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia en el recuento de parametros: los metadatos del Hub indican 8.172.068 y la model card aproximadamente 3,42 millones; conviene verificar antes de citar cifras.
- Modelo experimental de investigacion: no esta disenado para uso en produccion ni para tareas de alta fiabilidad.
- Riesgo elevado de alucinacion y de texto incoherente por su tamano minimo y su entrenamiento limitado.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones con ventanas largas.
- Idioma: solo el japones esta declarado en los tags; el rendimiento en castellano u otros idiomas no esta verificado.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo se declara experimental y sin garantias.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; debe auditarse antes de desplegar.
- La ruta CUDA es opcional y puede no compilar en todos los entornos; el fallback en PyTorch es mas lento.
- La decodificacion de secuencias UTF-8 invalidas usa caracteres de reemplazo, lo que puede degradar la calidad de la salida.

## Enlaces

- Hugging Face: https://huggingface.co/summerAIO/minidora
- Imagen de la model card: https://cdn-uploads.huggingface.co/production/uploads/69e94913e947e9e6a0ae9d77/tR1ASbYh2nhiYeHZ0x4NF.png
