# Rukosenpa/soundwalker-panns-cnn14-onnx

## Resumen

Este repositorio contiene una exportación a ONNX del modelo **PANNs Cnn14**, una red neuronal convolucional entrenada a gran escala sobre AudioSet para reconocimiento de patrones de audio. La conversión ha sido realizada por el usuario Rukosenpa a partir del checkpoint original `Cnn14_mAP=0.431.pth`, publicado por Kong et al. (arXiv:1912.10211) en el registro de Zenodo 3987831. El modelo se ha reducido a su salida de embedding: un vector de 2048 dimensiones que representa el contenido acústico de una ventana de audio.

El uso principal declarado por el autor es el reproductor de música SoundWalker, que emplea estos embeddings para localizar pistas de sonido parecido dentro del dispositivo del usuario. La exportación incluye el front-end log-mel (STFT y banco de filtros mel de torchlibrosa) dentro del grafo, de modo que el modelo acepta directamente la forma de onda en float32 y no requiere un preprocesado externo en Python. El archivo único `cnn14-wave-fp32.onnx` ocupa 323.011.726 bytes (0,3 GB).

Es relevante porque simplifica el despliegue de un extractor de embeddings de audio ampliamente utilizado en entornos sin PyTorch (Rust, C++, navegador mediante ONNX Runtime Web), mantiene la licencia permisiva CC BY 4.0 del original y documenta con precisión los cambios aplicados, los hashes de verificación y una regresión conocida de ONNX Runtime con CoreML en ventanas con colas de ceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (PANNs Cnn14, red convolucional de 14 capas) con front-end log-mel integrado en el grafo (STFT + banco de filtros mel) |
| Parametros totales | No disponible en la informacion proporcionada (el archivo ONNX pesa 323.011.726 bytes en fp32; el head de clasificacion AudioSet no se exporta) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (la entrada es una ventana fija de 320.000 muestras = 10 s de audio mono a 32 kHz) |
| Tipos de cuantizacion | No disponible (solo se publica la variante fp32, `cnn14-wave-fp32.onnx`) |
| Idiomas soportados | No disponible (el modelo procesa audio, no texto; la model card no declara idiomas) |
| Licencia | CC BY 4.0 (Creative Commons Attribution 4.0 International) |
| Formato de pesos | ONNX (opset 17, exportador TorchScript, torch 2.15.0) |

## Arquitectura y entrenamiento

El modelo es una CNN de 14 capas convolucionales que operan sobre espectrogramas log-mel. La entrada es `waveform` de forma `[batch, 320000]` (float32, 10 s de audio mono a 32 kHz) y la salida es `embedding` de forma `[batch, 2048]` (float32, salida de `fc1` seguida de ReLU). El front-end integrado en el grafo usa ventana de 1024 muestras, hop de 320, 64 bandas mel, fmin de 50 Hz y fmax de 14.000 Hz. Durante la conversión se plegaron 12 capas BatchNorm sobre sus convoluciones precedentes (constant folding, sin cambio numérico apreciable en float32); la normalización `bn0` sobre las 64 bandas mel se mantiene como un único nodo `BatchNormalization`. El head de clasificación AudioSet (527 clases) no se exporta.

El modelo original fue entrenado por Kong, Cao, Iqbal, Wang, Wang y Plumbley sobre AudioSet (Google), cuyo audio proviene de vídeos de YouTube, alcanzando un mAP de 0,431 según el nombre del checkpoint. Esta exportación no añade entrenamiento ni ajuste fino: reproduce los pesos originales convertidos a ONNX. La exportación se puede reproducir con `scripts/model-eval/onnx/export_onnx.py --opset 17` en un entorno con torch 2.15.0, torchlibrosa 0.1.0, onnx 1.23.2 y onnxruntime 1.32.0; el archivo resultante es byte-reproducible para el checkpoint y toolchain fijados.

## Capacidades

- Extracción de embeddings de audio de 2048 dimensiones a partir de ventanas de 10 s de audio mono a 32 kHz.
- Cálculo de similitud acústica entre pistas: el pipeline de SoundWalker decodifica hasta 300 s, hace downmix a mono, remuestrea a 32 kHz, trocea en ventanas consecutivas de 10 s (hop igual a la ventana), rellena con ceros la cola parcial solo si tiene al menos 160.000 muestras, promedia los embeddings por ventana y normaliza L2.
- Uso como modelo de extracción de características (`pipeline: feature-extraction`) para tareas posteriores de recuperación, clustering o búsqueda por similitud.
- Procesamiento por lotes (la dimensión de batch es dinámica).
- Front-end incluido: no requiere STFT ni banco de filtros externos al grafo.
- No incluye clasificación AudioSet, generación de texto, visión, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Búsqueda de música similar en local (el caso declarado por el autor): generar un embedding por pista con el pipeline de ventana descrito y recuperar las pistas más próximas por similitud coseno, sin subir audio a la nube.
- Deduplicación de bibliotecas de audio: agrupar pistas o fragmentos acústicamente equivalentes a partir de la distancia coseno entre embeddings de 2048 dimensiones.
- Clasificación de audio por transferencia de aprendizaje: usar el embedding como entrada de un clasificador ligero (regresión logística, k-NN o MLP) entrenado con etiquetas propias.
- Análisis de contenido sonoro en aplicaciones de escritorio o móviles: integrar el grafo mediante ONNX Runtime en Rust, C++ o Python sin dependencia de PyTorch.
- Detección de similitud sonora en catálogos de efectos de sonido o jingles: indexar embeddings y consultar por fragmento de 10 s.
- Preprocesado para pipelines de recomendación o etiquetado automático: servir el modelo como microservicio con salida de vectores de 2048 floats y almacenar en un índice vectorial.
- Validación de integración y regresión en entornos con CoreML: usar el archivo como caso de prueba de ventanas con colas de ceros (véase la advertencia sobre `ort` 2.0.0-rc.15).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico asociado al modelo original es el mAP de 0,431 implícito en el nombre del checkpoint `Cnn14_mAP=0.431.pth`; no se reportan en la información proporcionada mediciones de MMLU, HumanEval, GSM8K ni de otras tareas de audio.

## Requisitos de hardware

- Tamaño de pesos: 323.011.726 bytes en fp32 (≈0,30 GiB). No hay variante cuantizada publicada.
- VRAM estimada para inferencia: aproximadamente 0,3 GB para los pesos más la memoria de activaciones de un batch de ventanas de 10 s (no se proporciona cifra medida).
- GPU recomendadas: no disponibles en la información proporcionada; al tratarse de una CNN de ~0,3 GB, cabe en GPUs de consumo como las de la familia RTX 4090 o RTX 3060.
- Cabe en GPU de consumo: sí, por tamaño de pesos (≈0,3 GB en fp32); no se especifican modelos concretos probados.
- Opciones de despliegue: ONNX Runtime (Python, Rust mediante el crate `ort`), así como cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput: no disponibles.
- Nota de runtime: con `ort` 2.0.0-rc.15 en macOS, el `AutoDevicePolicy::MaxEfficiency` registra CoreML de forma silenciosa y, con optimización Level1 o superior, puede devolver valores corruptos en ventanas que terminan en una cola larga de ceros (normas de embedding en miles en lugar de ~12–16). La configuración de producción de SoundWalker es `GraphOptimizationLevel::All` con `AutoDevicePolicy::PreferCPU`; la misma salida que en Python onnxruntime.

## Comparativa con modelos similares

| Modelo | Arquitectura | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| PANNs Cnn14 (original, PyTorch) | CNN de 14 capas + head AudioSet | Embedding 2048-d + 527 clases | CC BY 4.0 | Zenodo 3987831 (checkpoint `Cnn14_mAP=0.431.pth`) |
| Este repo (`soundwalker-panns-cnn14-onnx`) | CNN de 14 capas exportada a ONNX, front-end integrado | Embedding 2048-d | CC BY 4.0 | Hugging Face, ONNX opset 17 |
| Otras exportaciones ONNX de PANNs Cnn14 | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

No se han proporcionado datos de benchmarks para comparar el rendimiento frente a otros extractores de embeddings de audio (por ejemplo, variantes de PANNs como Cnn14_16k o modelos tipo VGGish / YAMNet), por lo que la comparativa se limita a los datos disponibles.

## Limitaciones y advertencias

- Sesgos: los pesos originales se entrenaron sobre AudioSet, audio extraído de YouTube; la model card no documenta análisis de sesgos ni de cobertura por idioma o cultura musical.
- Alucinación: no aplica en el sentido de generación de texto, pero el embedding puede asignar similitud alta a audios acústicamente parecidos y semánticamente distintos; el umbral de recuperación debe calibrarse.
- Limitaciones del pipeline: solo se procesan pistas de al menos 0,5 s; el análisis cubre como máximo los primeros 300 s; las ventanas son fijas de 10 s (320.000 muestras a 32 kHz) y la cola parcial se rellena con ceros solo si alcanza 160.000 muestras.
- Restricciones de licencia: CC BY 4.0 exige atribución a los autores originales y al adaptador; el código original de `qiuqiangkong/audioset_tagging_cnn` está bajo MIT. La licencia no impone restricciones adicionales al uso comercial, más allá de la atribución y la indicación de cambios (CC BY 4.0 §3(a)(1)(B)).
- Caveat técnico relevante en producción: con el crate `ort` 2.0.0-rc.15 en macOS, fijar explícitamente el device policy (`PreferCPU` o CoreML con revalidación) para evitar la corrupción de embeddings en ventanas con colas de ceros.
- Advertencia de atribución: los autores originales no han revisado ni respaldado esta conversión.
- El modelo se distribuye "tal cual", sin garantías (CC BY 4.0 §5).

## Enlaces

- Hugging Face: https://huggingface.co/Rukosenpa/soundwalker-panns-cnn14-onnx
- Artículo PANNs: https://arxiv.org/abs/1912.10211
- Pesos originales (Zenodo 3987831): https://doi.org/10.5281/zenodo.3987831
- Código original: https://github.com/qiuqiangkong/audioset_tagging_cnn
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
- Licencia resumida: https://creativecommons.org/licenses/by/4.0/
- Repositorio SoundWalker (referenciado, sin URL en la información proporcionada): no disponible
