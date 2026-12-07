# wiz-io/handwritten-digits-generator

## Resumen

El modelo `handwritten-digits-generator` es un autoencoder variacional condicional (VAE condicional) desarrollado por el usuario wiz-io, diseñado para generar imágenes de dígitos manuscritos. Su función principal es escribir secuencias numéricas completas (por ejemplo, "2026") dibujando cada dígito con un estilo de escritura distinto y aleatorio. Resuelve un problema muy acotado: la síntesis de dígitos manuscritos sintéticos a partir de un número dado, sin necesidad de un modelo generativo de gran escala.

Técnicamente es un modelo muy pequeño, de aproximadamente 271.233 parámetros (0,27 M), implementado en PyTorch y distribuido en formato safetensors. Se entrenó durante 50 épocas sobre un subconjunto de 10.000 imágenes de MNIST publicado por el mismo autor, con una pérdida final de entrenamiento de 95,7 (74,6 de reconstrucción y 21,1 de divergencia KL por imagen). No es un modelo de lenguaje ni procesa texto de forma general: la "condición" es el dígito solicitado y el control de estilo se ejerce mediante un parámetro de temperatura.

Su relevancia es limitada y muy específica: sirve como ejemplo didáctico de VAE condicional, como generador de datos sintéticos de dígitos para aumento de datasets o pruebas de pipelines de OCR, y como demostración de despliegue ligero en CPU. No debe confundirse con un modelo multimodal ni con un generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional condicional (VAE condicional) |
| Parametros totales | 271.233 (aprox. 0,27 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo es tan pequeño que la cuantizacion no aporta) |
| Idiomas soportados | no disponible (genera dígitos, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un VAE condicional implementado en el fichero `digit_writer.py`. La entrada condicional es el dígito que se desea generar, y la salida es una imagen de ese dígito con un estilo de escritura muestreado del espacio latente. El control de variabilidad se realiza mediante el parámetro `temperature` en la llamada a `write_number`: valores bajos producen dígitos más "medios" y legibles, valores altos producen trazos más variados y desordenados.

El entrenamiento se ejecutó durante 50 épocas sobre el dataset `wiz-io/handwritten-digits`, un subconjunto de 10.000 imágenes de MNIST, mediante un Hugging Face Job en CPU. La pérdida final fue de 95,7 por imagen, desglosada en 74,6 de reconstrucción y 21,1 de divergencia KL. El repositorio de entrenamiento (`wiz-io/handwritten-digits-training`) es privado y contiene checkpoints por época, métricas y rejillas de muestras. No se documentan innovaciones técnicas destacables más allá del propio esquema VAE condicional estándar.

## Capacidades

- Generación de imágenes de dígitos manuscritos individuales condicionadas al dígito solicitado.
- Composición de secuencias numéricas completas (por ejemplo, "2026") concatenando dígitos generados.
- Control de estilo mediante el parámetro `temperature` (menor temperatura, trazos más promedio; mayor temperatura, mayor variedad).
- Generación incondicional de dígitos mediante el pipeline `unconditional-image-generation`.
- Ejecución en CPU: el modelo es lo bastante pequeño como para inferir sin GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión general, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Aumento de datos para OCR: generar miles de dígitos manuscritos sintéticos con estilos variados para ampliar datasets de entrenamiento de reconocedores de dígitos, especialmente en clases con pocas muestras.
- Pruebas de pipelines de preprocesado de imágenes: producir entradas controladas (dígitos conocidos con estilos aleatorios) para validar segmentación, binarización y normalización en un pipeline de visión.
- Docencia y demostración de VAEs: ilustrar de forma tangible cómo un VAE condicional muestrea el espacio latente y cómo la temperatura afecta a la diversidad de las muestras.
- Generación de números de ejemplo en maquetas y prototipos de interfaz: rellenar campos numéricos con caligrafía realista sin depender de fuentes manuscritas.
- Test de robustez de clasificadores de dígitos: alimentar un clasificador entrenado en MNIST con muestras sintéticas de estilos extremos (temperatura alta) para medir su degradación.
- Benchmark ligero de despliegue: servir como caso de prueba de extremo a extremo de un flujo de Hugging Face Hub (descarga de código y pesos, carga en CPU, inferencia y guardado de imagen) en entornos con recursos mínimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la pérdida de entrenamiento final: 95,7 por imagen (74,6 de reconstrucción + 21,1 de KL) tras 50 épocas.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo (0,27 M de parámetros) cabe en memoria de sistema y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Si se desea GPU, cualquier tarjeta con soporte PyTorch (por ejemplo, GTX 1650, RTX 3060) sirve sobradamente.
- Cabe en cualquier GPU consumer, e incluso en dispositivos embebidos con PyTorch.
- Opciones de despliegue: PyTorch nativo mediante el script `digit_writer.py` descargado del Hub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia de milisegundos por dígito en CPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiz-io/handwritten-digits-generator | 0,27 M | no aplica | Generación de dígitos manuscritos (VAE condicional) | MIT | Hugging Face Hub |
| VAE estándar entrenado en MNIST | variable (típicamente 0,1-1 M) | no aplica | Generación incondicional de dígitos | variable | Implementaciones públicas múltiples |
| GAN de dígitos MNIST (p. ej. DCGAN) | variable (típicamente 0,5-3 M) | no aplica | Generación incondicional de dígitos | variable | Implementaciones públicas múltiples |
| Modelos de difusión para MNIST | variable (mayor) | no aplica | Generación de dígitos | variable | Implementaciones públicas múltiples |

No se dispone de datos de rendimiento comparativo publicados para este modelo frente a las alternativas citadas, por lo que la comparación se limita a parámetros, tarea y licencia.

## Limitaciones y advertencias

- Ámbito extremadamente restringido: solo genera dígitos manuscritos; no procesa texto, no responde preguntas y no tiene capacidades generales.
- Entrenado sobre un subconjunto de 10.000 imágenes de MNIST, por lo que hereda los sesgos y el estilo de ese corpus (dígitos centrados, trazo claro, fondo uniforme); puede generalizar mal a estilos de escritura muy distintos.
- Riesgo de generar dígitos ambiguos o ilegibles con temperaturas altas; no hay mecanismo de verificación de legibilidad.
- No se documentan evaluaciones de calidad (FID, precisión de un clasificador sobre las muestras) ni de sesgo; la única métrica reportada es la pérdida de entrenamiento.
- El repositorio de entrenamiento es privado, lo que dificulta la reproducibilidad completa del proceso.
- La licencia MIT permite uso comercial, pero el modelo carece de garantías y su valor en producción es marginal salvo como generador de datos sintéticos auxiliar.
- El código de uso requiere descargar y ejecutar `digit_writer.py` desde el Hub, lo que implica ejecutar código de terceros; conviene revisarlo antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiz-io/handwritten-digits-generator
- Dataset de entrenamiento: https://huggingface.co/datasets/wiz-io/handwritten-digits
