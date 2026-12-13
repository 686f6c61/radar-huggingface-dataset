# Swight5/Moonburst-CTX-Megaview-3.0

## Resumen

Moonburst-CTX-Megaview-3.0 es un paquete de adaptadores y codigo de integracion publicado por el usuario Swight5 (firmado como "Chuck") en Hugging Face, orientado a reconocimiento de texto en imagenes (OCR visual). No se trata de un modelo base completo, sino de un adaptador DoRA entrenado junto con un checkpoint "reflex" local y codigo Python, empaquetado en formato MLX para ejecucion en Apple Silicon. El repositorio ocupa 0,4 GB y requiere descargar por separado el modelo padre cuantizado a 4 bits y su procesador para poder realizar inferencia.

El modelo declara un pipeline `image-text-to-text` y una licencia Apache 2.0. La model card reporta 88.694.784 parametros de adaptador y un pico de memoria de 11,215 GB durante el entrenamiento. Las evaluaciones registradas son sobre OCRBench, con un 72,00% de acierto en configuracion base y un 83,20% usando hasta seis mosaicos de alta resolucion (AnyRes6), si bien el propio autor advierte que la comparacion mezcla presupuestos de procesamiento de imagen distintos.

La relevancia de esta ficha es limitada: el repositorio no tiene descargas ni likes, la procedencia de los datos de entrenamiento se declara incompleta, el ejemplo de integracion no ha sido revalidado contra una instalacion limpia del padre y el propio autor desaconseja su uso para decisiones criticas. Es, por tanto, un experimento de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA sobre un modelo padre multimodal (vision + texto); detalles del transformer base no disponibles |
| Parametros totales | No disponible (el paquete solo declara 88.694.784 parametros de adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo padre requerido es de 4 bits; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fragmentados (con script `restore_weights.py` para reconstruirlos), formato MLX |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un adaptador DoRA (Weight-Decomposed Low-Rank Adaptation) entrenado sobre un modelo padre multimodal no identificado en la model card, con un checkpoint "reflex" separado y codigo de integracion en Python. El paquete esta etiquetado como `moonburst_v3` y usa la libreria MLX, lo que lo restringe a entornos Apple Silicon. No se especifica la arquitectura del transformer subyacente, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El autor aporta un "training receipt" con 88.694.784 parametros de adaptador y 11,215 GB de memoria pico, y advierte explicitamente que los totales logicos historicos incluyen componentes externos y no deben interpretarse como recuento de parametros activos. La procedencia completa de las entradas de entrenamiento se declara incompleta. La innovacion tecnica destacable es el uso de hasta seis mosaicos de alta resolucion (AnyRes6) durante el entrenamiento para mejorar el reconocimiento de texto en imagenes, aunque el propio autor senala que la mejora de 112 respuestas correctas adicionales no puede atribuirse unicamente al entrenamiento porque la comparacion mezcla presupuestos de procesamiento distintos.

## Capacidades

- Reconocimiento de texto en imagenes (OCR) y transcripcion literal de texto visible.
- Procesamiento de imagenes de alta resolucion mediante mosaicos multiples (hasta seis tiles).
- Generacion de texto a partir de imagen y prompt de texto (pipeline `image-text-to-text`).
- Integracion mediante API Python con `AutoModel.from_pretrained` y `trust_remote_code`.
- Ejecucion local en Apple Silicon a traves de MLX.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede transcribir texto visible en facturas, formularios o articulos mediante la funcion `predict_ocr_text`, adecuado para entornos de escritorio en Mac con MLX donde no se quiera enviar imagenes a la nube.
- Extraccion de texto de capturas de pantalla en flujos de accesibilidad: permite convertir imagenes en texto para lectores de pantalla o busquedas internas, siempre con revision humana por la tasa de error registrada (72-83% en OCRBench).
- Prototipado de pipelines de OCR en investigacion: sirve como banco de pruebas para comparar adaptadores DoRA frente a modelos base en tareas de vision-texto, dado su bajo peso (0,4 GB) y su licencia permisiva.
- Indexacion de archivos fotograficos con texto: util para catalogar imagenes que contienen rotulos, carteles o documentos en un archivo personal en macOS.
- Preprocesado de datasets visuales: puede emplearse para generar transcripciones preliminares de imagenes en la construccion de corpus, con verificacion posterior.
- Educacion y experimentacion con MLX: adecuado para aprender a integrar adaptadores y checkpoints externos en Apple Silicon, revisando previamente el codigo Python incluido.
- No recomendado para decisiones de emergencia ni para produccion critica, segun advierte el propio autor.

## Benchmarks y rendimiento

| Tarea | Configuracion | Correctas | Precision |
|---|---|---:|---:|
| OCRBench | Base | 720/1000 | 72,00% |
| OCRBench | AnyRes6 | 832/1000 | 83,20% |

El autor advierte que la comparacion mezcla presupuestos de procesamiento de imagen distintos y que las 112 respuestas correctas adicionales no pueden atribuirse solo al entrenamiento. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entorno obligatorio: Apple Silicon con MLX, runtime de vision, Transformers, PyTorch, NumPy y Pillow.
- Memoria pico registrada durante el entrenamiento: 11,215 GB (referencia orientativa, no equivale a VRAM de inferencia).
- Modelo padre requerido: cuantizado a 4 bits, obtenido por separado; su huella de memoria no se detalla.
- Espacio en disco: el paquete ocupa 0,4 GB, pero el script de restauracion requiere espacio libre para una segunda copia de los pesos.
- GPU recomendadas: no disponibles; el diseno esta orientado a chips Apple (M1/M2/M3/M4 y variantes Pro/Max/Ultra), no a GPU NVIDIA.
- Opciones de despliegue: MLX con el codigo Python incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El paquete no es un modelo autonomo: requiere un modelo padre cuantizado a 4 bits y su procesador obtenidos por separado, ademas de variables de entorno (`MOONBURST_V3_SYSTEM2_DIR`, `MOONBURST_V3_ADAPTER_DIR`).
- El ejemplo de integracion no ha sido revalidado contra una instalacion limpia del padre; el paquete compacto no reproduce todas las rutas de benchmark.
- El autor desaconseja explicitamente su uso para decisiones de emergencia.
- Precision OCR limitada: 72-83% en OCRBench, con recomendacion de verificar texto pequeno y manuscrito contra la imagen original.
- Procedencia de datos de entrenamiento incompleta, lo que dificulta evaluar sesgos y riesgos de licencia de los datos originales.
- Restriccion de plataforma: solo Apple Silicon con MLX.
- Idiomas soportados no documentados.
- Riesgo de alucinacion en transcripciones no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo padre puede tener condiciones propias no detalladas.
- Repositorio sin descargas ni likes: ausencia de validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Swight5/Moonburst-CTX-Megaview-3.0
- Discusiones: https://huggingface.co/Swight5/Moonburst-CTX-Megaview-3.0/discussions
- Casos de fallo (referenciado en la model card): FAILURE_CASES.md dentro del repositorio
- Licencia (referenciada): LICENSE dentro del repositorio
- Creditos de datos (referenciado): THIRD_PARTY_NOTICES.txt dentro del repositorio
- Resultados de evaluacion (referenciado): assets/results.png dentro del repositorio
