# nhuyhoan2004/campplus-vi-spk-onnx

## Resumen

CAM++ Vietnamese speaker embedding — ONNX es la exportación al formato ONNX del modelo `nhuyhoan2004/campplus-vi-spk`, un sistema de reconocimiento de locutor basado en la arquitectura CAM++ (familia 3D-Speaker) y ajustado fino para vietnamita. El modelo extrae embeddings de locutor de 192 dimensiones a partir de audio mono de 16 kHz, pensados para tareas de verificación de locutor (speaker verification) y diarización (speaker diarization). Desarrollado por el usuario nhuyhoan2004, deriva del modelo preentrenado `iic/speech_campplus_sv_zh-cn_16k-common` (mandarín) y fue adaptado a vietnamita sobre datos privados de 450 locutores de entrenamiento.

La relevancia de esta versión concreta es práctica: al estar exportada a ONNX (opset 17, fp32, 28 MB), se ejecuta con `onnxruntime` sin necesidad de PyTorch ni del código fuente de 3D-Speaker, lo que simplifica el despliegue en producción y en entornos con dependencias reducidas. El modelo es muy ligero (6,85 M de parámetros) y su salida es un vector de 192 componentes que se compara mediante similitud coseno.

No se trata de un modelo generativo de lenguaje, sino de un extractor de características biométricas de voz. Su ámbito es el procesamiento de audio y su único idioma declarado es el vietnamita, aunque la tarea (verificación de locutor) es en gran medida independiente del contenido lingüístico. La licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAM++ (3D-Speaker), red de embeddings de locutor |
| Parametros totales | 6,85 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de audio de longitud variable; frames dinámicos) |
| Tipos de cuantizacion | exportación fp32 (28 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | vi (vietnamita) |
| Licencia | no disponible |
| Formato de pesos | ONNX (opset 17); modelo base en PyTorch |
| Dimension de embedding | 192 |
| Frecuencia de muestreo | 16 kHz mono |
| Entrada | `feats` float32 `(batch, frames, 80)` |
| Salida | `embedding` float32 `(batch, 192)`, sin normalizar |
| Tamano del repositorio | 0,0 GB (no disponible con precision) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura CAM++, un diseño de red neuronal para extracción de embeddings de locutor de la familia 3D-Speaker. La entrada no es la forma de onda cruda, sino características fbank de Kaldi con 80 bins, ventanas de 25 ms y desplazamiento de 10 ms, ventana povey, dither 0, `energy_floor = 1.0`, forma de onda float en [-1, 1] y normalización de media por enunciado a lo largo del tiempo. La red produce un vector de 192 dimensiones por enunciado que no viene normalizado; para comparar dos locutores se aplica normalización L2 y producto escalar (similitud coseno).

El ajuste fino se realizó a partir del modelo preentrenado `iic/speech_campplus_sv_zh-cn_16k-common` sobre datos privados de vietnamita con 450 locutores de entrenamiento, usando AAM-softmax durante 20 épocas (se conserva el checkpoint de la época 20). No se aplicó aumento de datos por ruido ni reverberación, lo que condiciona el rendimiento en audio real ruidoso. La exportación a ONNX se hizo con `torch.onnx.export` en opset 17; la diferencia máxima absoluta entre las salidas ONNX y PyTorch es de 8,5e-6 y la similitud coseno entre ambos embeddings es igual o superior a 0,9999999 (para 98–3.000 frames y batch 1–4), por lo que los resultados de benchmark del modelo PyTorch son aplicables tal cual al modelo ONNX.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio de 16 kHz.
- Verificación de locutor: comparación de dos audios mediante similitud coseno para decidir si pertenecen al mismo hablante.
- Diarización de locutores: uso de los embeddings como base para segmentar y agrupar intervenciones por hablante.
- Procesamiento por lotes con batch y número de frames dinámicos.
- Ejecución sin PyTorch ni código de 3D-Speaker, únicamente con `onnxruntime`.
- Independencia del contenido lingüístico en la tarea de identificación de voz (aunque el ajuste se hizo sobre vietnamita).
- No soporta generación de texto, tool calling, agentes, visión ni audio-a-texto; no es un modelo de lenguaje.

## Casos de uso

- Verificación biométrica de locutor en aplicaciones de acceso: comparar el embedding de una muestra de voz con el registrado previamente y aplicar un umbral de coseno elegido sobre datos propios (por ejemplo, en el punto de EER).
- Diarización de reuniones y transcripciones: extraer embeddings por segmento y agruparlos para etiquetar quién habla en cada tramo de una grabación en vietnamita.
- Autenticación en call centers: verificar la identidad del cliente en llamadas entrantes combinando el score de coseno con otras señales, dado el bajo coste computacional del modelo (6,85 M de parámetros).
- Indexación y búsqueda por voz en archivos de audio: generar un embedding por locutor y almacenarlo para búsquedas de similitud en bases de datos vectoriales.
- Detección de locutores duplicados en datasets de audio: comparar embeddings entre grabaciones para deduplicar hablantes antes de entrenar otros modelos.
- Control de calidad de grabaciones: verificar que dos tomas corresponden al mismo hablante declarado en un pipeline de producción de datos de voz.
- Despliegue en entornos con recursos limitados o sin PyTorch: al ser ONNX de 28 MB, puede ejecutarse en CPU con `onnxruntime` en servicios contenedorizados ligeros.

## Benchmarks y rendimiento

Resultados de EER (%) con puntuación coseno y sin normalización de scores, según la model card:

| Benchmark | Pruebas | Preentrenado (zh-cn) | Este modelo |
|---|---:|---:|---:|
| Vietnam-Celeb test — todos los pares | 8.551.180 | 11,06 | 9,66 |
| Vietnam-Celeb test — balanceado | 15.652 | 9,23 | 8,84 |
| VIVOS — todos | 19.500 | 2,35 | 1,61 |
| VIVOS — difícil (mismo género) | 19.500 | 3,29 | 2,27 |
| Test interno (100 locutores no vistos en entrenamiento) | 38.188 | 6,82 | 1,45 |

Los protocolos de Vietnam-Celeb son autodefinidos sobre el split `test` (no son las listas oficiales Vietnam-Celeb-E/H). Para detalles de datos, construcción de trials, minDCF y scripts de reproducción, la model card remite a la del modelo PyTorch base.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo ONNX fp32 ocupa 28 MB, por lo que cabe holgadamente en cualquier GPU e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con `onnxruntime`. Cualquier GPU moderna (RTX 4090, A100, H100) acelera el proceso, pero no es necesaria.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde, dado el reducido tamaño (6,85 M de parámetros).
- Opciones de despliegue: `onnxruntime` con el script `infer_onnx.py` incluido; también es posible integrarlo en servicios propios que consuman el grafo ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| campplus-vi-spk-onnx (este) | 6,85 M | vi | ONNX | no disponible | Exportación ONNX, sin dependencia de PyTorch |
| nhuyhoan2004/campplus-vi-spk (base) | 6,85 M | vi | PyTorch | no disponible | Modelo original en PyTorch |
| iic/speech_campplus_sv_zh-cn_16k-common | no disponible | zh-cn | PyTorch (3D-Speaker) | no disponible | Preentrenado del que deriva este modelo |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo los EER del preentrenado frente a este modelo recogidos en la sección de benchmarks.

## Limitaciones y advertencias

- Solo 450 locutores de entrenamiento y sin aumento por ruido o reverberación: la precisión cae de forma notable en audio real ruidoso.
- Requiere audio mono a 16 kHz; es necesario remuestrear otras frecuencias antes de la inferencia.
- No existe un umbral de coseno universal: debe calibrarse sobre una lista de trials propia (por ejemplo, en el punto de EER o con una tasa de falsa aceptación aceptable).
- Los scores son más estables con audio limpio y de duración igual o superior a 3 segundos.
- El modelo está ajustado para vietnamita; el rendimiento en otros idiomas no está documentado.
- Licencia no especificada: conviene verificar las condiciones de uso comercial antes de desplegarlo en producción.
- La salida no viene normalizada; es imprescindible aplicar normalización L2 antes de calcular la similitud coseno.
- Riesgo de alucinación no aplica (no es un modelo generativo); el riesgo principal es la falsa aceptación o rechazo de locutores en condiciones acústicas adversas.

## Enlaces

- Modelo ONNX en Hugging Face: https://huggingface.co/nhuyhoan2004/campplus-vi-spk-onnx
- Modelo PyTorch base: https://huggingface.co/nhuyhoan2004/campplus-vi-spk
- Notebook de demostración (Colab): https://colab.research.google.com/#fileId=https://huggingface.co/nhuyhoan2004/campplus-vi-spk/blob/main/demo_hf.ipynb
- Modelo preentrenado de origen (3D-Speaker): https://huggingface.co/iic/speech_campplus_sv_zh-cn_16k-common
- kaldi-native-fbank: https://github.com/csukuangfj/kaldi-native-fbank
