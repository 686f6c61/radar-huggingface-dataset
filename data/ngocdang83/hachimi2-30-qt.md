# ngocdang83/Hachimi2-30-QT

## Resumen

Hachimi2-30-QT es un modelo de traduccion automatica neuronal chino-vietnamita desarrollado por ngocdang83, especializado en ficcion web china (webnovel) traducida al vietnamita en el estilo QT o *truyen convert*, con pronombres como *ta*, *nguoi*, *han* y *nang*. El modelo cuenta con 31,26 millones de parametros y una arquitectura Marian modificada con RoPE y SwiGLU, segun los metadatos del repositorio.

Su relevancia inmediata radica en la eficiencia: frente a su predecesor HachimiMT-60-QT v2.0, reduce el numero de parametros un 45% (de 56,96M a 31,26M) y ejecuta en CPU 1,37 veces mas rapido (72,50 frente a 52,96 frases por segundo en INT8 con 8 hilos), manteniendo e incluso mejorando la calidad medida por BLEU normalizado y por evaluacion ciega con jueces de IA. Incluye pesos en formato CTranslate2 (CPU INT8 y GPU FP16), ONNX Runtime y PyTorch FP32, ademas de una demo WebGPU que se ejecuta en el navegador con unos 63 MB de pesos.

El modelo esta dirigido a un caso de uso muy concreto: traducir lineas independientes de novelas chinas (genero xianxia y similares) hacia vietnamita, con soporte para preservar lineas en blanco y conversion de chino tradicional a simplificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian modificada con RoPE y SwiGLU (transformer encoder-decoder) |
| Parametros totales | 31.274.032 (31,26M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 511 tokens SentencePiece por linea antes del token de fin; maximo 256 tokens de salida por linea |
| Tipos de cuantizacion | FP32 (PyTorch), FP16 (GPU), INT8 (CPU) |
| Idiomas soportados | Chino (zh) y vietnamita (vi) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | CTranslate2 (INT8 y FP16), ONNX Runtime, safetensors/FP32 para PyTorch |
| Vocabulario | 11.696 entradas SentencePiece |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

Se trata de un modelo de traduccion encoder-decoder de la familia Marian, pero con la arquitectura extendida respecto a la clase estandar `MarianMTModel` de `transformers`: incorpora positional embeddings rotatorios (RoPE) y activacion SwiGLU en lugar de las variantes convencionales. Esta modificacion implica que la clase estandar de Marian no puede construir la arquitectura y la carga falla por discrepancia de tamano, por lo que el autor proporciona `marian_arch_ext.py` y una funcion `load_torch` para instanciar el modelo correctamente. La inferencia con ONNX Runtime y CTranslate2 hace uso de KV caching.

Los datos de entrenamiento no estan detallados en la model card: no se indica el numero de tokens, la composicion del dataset, ni si se aplico RLHF, DPO o cualquier etapa de ajuste por preferencias. El dominio declarado de uso es la ficcion web china traducida al vietnamita en estilo QT. El modelo incluye un vocabulario de 11.696 entradas SentencePiece y una ventana por linea de hasta 511 tokens de entrada, lo que lo hace adecuado para segmentos de texto cortos y medios propios de una novela.

## Capacidades

- Traduccion directa chino a vietnamita linea a linea, preservando lineas en blanco.
- Conversion automatica de chino tradicional a simplificado antes de traducir.
- Generacion en estilo QT / truyen convert con pronombres caracteristicos (*ta*, *nguoi*, *han*, *nang*).
- Inferencia por lotes: la funcion `translate` acepta una cadena o una lista de cadenas y devuelve el mismo tipo.
- Decodificacion con beam search (beam size 4 por defecto, maximo 256 tokens de salida por linea).
- Ejecucion en CPU (INT8) y en GPU NVIDIA (FP16, requiere CUDA 12 cuBLAS).
- Despliegue en navegador mediante ONNX Runtime WebGPU (demo disponible).
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso: es un modelo de traduccion secuencial puro.
- No soporta vision ni audio.

## Casos de uso

- Traduccion masiva de novelas web chinas al vietnamita: el modelo procesa cada linea de forma independiente y conserva lineas en blanco, lo que permite integrarlo en pipelines de scraping y traduccion por capitulos completos con salida inmediata.
- Traduccion en el navegador sin servidor: gracias a la demo WebGPU con unos 63 MB de pesos, un lector puede traducir pasajes desde su propio navegador sin enviar texto a servicios externos.
- Aplicaciones de lectura personal en escritorio o movil: con CTranslate2 INT8 (31,7 MB) el modelo cabe en recursos muy limitados y se puede ejecutar en CPU a 72,5 frases por segundo con 8 hilos.
- Preprocesado para sistemas de traduccion de mayor tamano: por su bajo coste, puede usarse como primera etapa o para pre-traduccion con reordenacion previa al revisor humano.
- Generacion de subtitulos y dialogos breves en series o comics chinos con pronombres QT consistentes.
- Evaluacion comparativa de calidad de traduccion: sirve como referencia ligera en benchmarks de traduccion zh-vi frente a modelos mayores.
- Traduccion asistida en herramientas de edicion: al aceptar listas de cadenas, encaja en pipelines de edicion por lotes donde cada parrafo se traduce y se revisa individualmente.

## Benchmarks y rendimiento

| Metrica | FP32 (evaluacion) | FP16 GPU | INT8 CPU |
|---|---:|---:|---:|
| BLEU normalizado, 1.368 frases | 56,76 | 56,73 | 56,46 |
| BLEU normalizado, 5.135 frases | 57,42 | 57,39 | 57,27 |

Todas las mediciones usan CTranslate2 4.7.2, beam size 4, lotes de 32 y hasta 256 tokens de salida.

Comparativa con el modelo predecesor:

| Medida | HachimiMT-60-QT v2.0 | Hachimi2-30-QT | Diferencia |
|---|---:|---:|---:|
| Parametros | 56,96M | 31,26M | -45% |
| Pesos INT8 | 58,1 MB | 31,7 MB | -45% |
| Velocidad INT8 CPU (frases/s) | 52,96 | 72,50 | 1,37x |
| BLEU normalizado, 1.368 frases | 55,89 | 56,71 | +0,82 [+0,36, +1,32] |
| BLEU normalizado, 5.135 frases | 56,53 | 57,42 | +0,89 [+0,67, +1,12] |
| Pasajes con error grave (evaluacion ciega, 1.931 pasajes) | 5,44% | 4,14% | -1,29 pp |
| Pasajes con cualquier error (misma evaluacion) | 14,14% | 10,41% | -3,73 pp |
| Pasajes con error grave (dos jueces, 220 pasajes) | 2,50% | 1,36% | -1,14 pp |
| Casos dificiles conocidos superados (INT8, beam 1) | 70/75 | 66/75 | -4 |

En la evaluacion ciega con Claude Sonnet 5.6 como juez, el modelo redujo el porcentaje de pasajes con error grave (4,14% frente a 5,44%), aunque un segundo juez encontro diferencias no concluyentes. El modelo pasa menos casos dificiles conocidos que su predecesor (66/75 frente a 70/75).

## Requisitos de hardware

- VRAM estimada: no aplica para CPU. En GPU NVIDIA, el paquete FP16 ocupa 62,5 MB de pesos; el FP32 de PyTorch ocupa 125,1 MB y el INT8 para CPU 31,7 MB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 12 cuBLAS es suficiente dado el tamano; no se requieren GPU de datacenter.
- Cabe en cualquier GPU consumer, incluso integradas, y en CPU modesta: la ejecucion base es por CPU con INT8 y 8 hilos alcanza 72,5 frases por segundo.
- Opciones de despliegue: CTranslate2 4.7.2 (recomendado), ONNX Runtime 1.x (CPU o CUDA), PyTorch con `load_torch` y `marian_arch_ext.py`, y demo WebGPU en navegador. No usar `MarianMTModel.from_pretrained` ni pipelines de `transformers` porque fallan.
- Latencia y throughput: INT8 CPU con 8 hilos, beam size 4 y lotes de 32: 72,50 frases por segundo. No se publican cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (5.135 frases) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Hachimi2-30-QT | 31,26M | 511 tokens entrada / 256 salida | 57,42 | CC-BY-SA-4.0 | Repositorio Hugging Face, demo WebGPU |
| HachimiMT-60-QT v2.0 | 56,96M | No disponible en la informacion | 56,53 | CC-BY-SA-4.0 (segun repositorio citado) | Repositorio Hugging Face |
| MarianMT estandar | No disponible | No disponible | No disponible | MIT (modelo base) | Transformers |

No se dispone de datos de otros modelos comparables de traduccion zh-vi en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de confusion entre nombres propios y palabras comunes; el autor recomienda revisar nombres ambiguos, cantidades y roles de hablante.
- Puede repetir frases, especialmente con entradas largas o lotes con composicion atipica.
- La precision numerica y la composicion de los lotes pueden afectar a la salida.
- Ventana limitada: cada linea puede tener hasta 511 tokens SentencePiece; entradas mayores provocan `ValueError` y deben dividirse en fronteras de frase.
- El modelo traduce lineas de forma independiente, por lo que no conserva coherencia entre lineas de un mismo parrafo o dialogo largo.
- El vocabulario de 11.696 entradas puede limitar la cobertura de terminos raros o formas tradicionales.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribucion y compartir derivados bajo la misma licencia; ademas impone obligaciones de "share alike" sobre obras adaptadas.
- El modelo no esta verificado por terceros independientes; las comparativas proceden del propio autor.
- No se indica si se aplico filtrado o evaluacion de sesgos durante el entrenamiento.
- El rendimiento en GPU depende de cuBLAS CUDA 12 y no esta medido formalmente en la documentacion.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/ngocdang83/Hachimi2-30-QT
- Modelo predecesor: https://huggingface.co/ngocdang83/HachimiMT-60-QT
- Demo WebGPU: https://moxhi.vietphrase.app/?model=hachimi2-30
