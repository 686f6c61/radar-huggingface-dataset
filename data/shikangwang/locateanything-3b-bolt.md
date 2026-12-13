# ShikangWang/locateanything-3b-bolt

## Resumen

locateanything-3b-bolt es un modelo de grounding visual especializado en la detección de pernos y tuercas industriales. Se trata de un ajuste fino mediante LoRA (r64, fusionado en pesos bf16 completos) sobre nvidia/LocateAnything-3B, un modelo multimodal de 3.500 millones de parámetros que combina una torre visual de resolución nativa con decodificación paralela de cajas (PBD). El autor es ShikangWang y el modelo se publicó en diciembre de 2026.

El modelo resuelve un problema muy concreto: dada una imagen y un prompt nominal (por ejemplo, "perno"), devuelve en una sola pasada todas las cajas delimitadoras de cabezas de perno y tuercas presentes en la imagen, sin depender de generadores de propuestas de región externos. Está entrenado sobre un dataset industrial propio de 2.906 imágenes positivas y 617 negativas, con una única clase que agrupa cabezas de perno y tuercas sin distinguir modelo, especificación ni material.

Su relevancia práctica radica en la precisión reportada: F1@0.5 de 0,9558 y F1@0.75 de 0,9227 sobre un conjunto de validación de 200 imágenes y 464 cajas, con un IoU medio de 0,8860. Es un modelo de nicho, orientado a inspección industrial y conteo de componentes, no a propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre visual de resolución nativa + LLM con decodificación paralela de cajas, PBD); código de arquitectura personalizado |
| Parametros totales | 3.517.975.280 (aproximadamente 3,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (fichero único model.safetensors, 7.036.045.880 bytes, aproximadamente 6,55 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de nvidia/LocateAnything-3B: una torre visual que procesa la imagen a resolución nativa (con escalado interno del lado largo a 1024 píxeles) acoplada a un modelo de lenguaje que genera las cajas de forma paralela mediante PBD (parallel box decoding), emitiendo todas las coordenadas en un solo paso hacia delante. Las cajas se expresan en coordenadas normalizadas de 0 a 1000 y se reescalan a píxeles según las dimensiones de la imagen original.

El ajuste fino se realizó con LoRA de rango 64 aplicado únicamente a la parte LLM, manteniendo congelado el tronco visual, y posteriormente se fusionó en pesos bf16 completos. El entrenamiento usó 2.906 imágenes positivas y 617 negativas (17,5 % del total); las negativas se construyeron recortando las regiones con cajas de imágenes anotadas y filtrando falsos negativos con una versión inicial del modelo. Se aplicó aumento de datos geométrico en línea (volteos horizontal y vertical, rotaciones de 0/90/180/270 grados, escalado isométrico) y perturbación de color, remuestreado en cada época. La configuración fue de 542 pasos (2 épocas, batch 1 con acumulación de gradiente 8), optimizador con scheduler coseno, learning rate máximo de 1e-4, warmup de 50 pasos y weight decay de 0,01, sobre una única GPU de 24 GB en bf16.

## Capacidades

- Grounding visual de una sola clase: localiza todas las cabezas de perno y tuercas de una imagen a partir de un prompt nominal.
- Detección en una sola pasada: genera todas las cajas simultáneamente sin generador de propuestas externo.
- Salida de cajas en coordenadas normalizadas (0-1000) convertibles a píxeles de la imagen original.
- Manejo de imágenes negativas: aprende a devolver cero cajas en escenas sin pernos, incluidos fondos de textura compleja como chapa de acero estriada.
- Entrada multimodal imagen + texto (pipeline image-text-to-text).
- Capacidades multilingües limitadas a chino e inglés en los prompts.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Inspección de calidad en línea de producción: el modelo cuenta y localiza pernos y tuercas en imágenes de cámara industrial, permitiendo verificar que cada pieza montada tiene sus fijaciones presentes antes de pasar a la siguiente fase.
- Inventario y conteo de componentes: dado un lote fotografiado sobre una superficie, el modelo devuelve todas las cajas en una pasada, lo que facilita el recuento automático de existencias de tornillería.
- Verificación de montaje en ensamblaje: comparar las cajas detectadas con la posición esperada de cada fijación para detectar pernos ausentes o mal colocados en una bancada o estructura.
- Auditoría de mantenimiento industrial: procesar fotografías de campo de maquinaria para documentar la presencia y ubicación de fijaciones antes y después de una intervención.
- Detección en imágenes de alta resolución mediante teselado: para fotografías 4K o escenas con pernos pequeños y densos, dividir la imagen en bloques y ejecutar el modelo por separado en cada uno, ya que el reescalado global a 1024 reduce la recall de objetivos pequeños.
- Generación de datasets anotados: usar las detecciones con NMS 0,5 como preanotación automática de nuevas imágenes industriales, revisadas posteriormente por un humano, para acelerar el etiquetado.
- Control de stock en almacén: fotografiar cajas o bandejas de tornillería y obtener el número y la posición de las piezas visibles como paso previo a un sistema de inventario automatizado.

## Benchmarks y rendimiento

Validación sobre 200 imágenes y 464 cajas anotadas, con emparejamiento greedy a IoU 0,5:

| Inferencia | TP | FP | FN | Precision | Recall | F1@0.5 | F1@0.75 |
|---|---|---|---|---|---|---|---|
| Por pares en lote | 433 | 9 | 31 | 0,9796 | 0,9332 | 0,9558 | 0,9227 |
| Imagen a imagen | 432 | 12 | 32 | 0,9730 | 0,9310 | 0,9515 | 0,9183 |

Calidad de localización: IoU medio de 0,8860, mediana de 0,9013 y un 51,0 % de cajas con IoU igual o superior a 0,9. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7 GB solo para pesos, más el coste de activaciones y de la torre visual a resolución 1024; se recomienda un mínimo de 12-16 GB.
- GPU recomendadas: A100 o H100 para lotes grandes y throughput alto; RTX 4090 (24 GB) para desarrollo y producción en un solo nodo.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4090, RTX 4080, A6000); en 12 GB puede requerir reducir el tamaño de lote.
- Opciones de despliegue: transformers con trust_remote_code=True (arquitectura personalizada); el repositorio incluye generate_utils.py y batch_infer.py. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se realizó en una única GPU de 24 GB, lo que sugiere que la inferencia es viable en ese perfil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locateanything-3b-bolt | 3,5 B | No disponible | Grounding de pernos y tuercas (1 clase) | No disponible | Hugging Face (35 descargas) |
| nvidia/LocateAnything-3B | 3 B (aproximado) | No disponible | Grounding visual genérico | No disponible | Hugging Face (modelo base) |
| Otros modelos de grounding visual de propósito general | No disponible | No disponible | Grounding multi-clase | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Recall bajo en objetivos pequeños: con el lado largo reescalado a 1024, los pernos de menos de 40 píxeles y los situados en los bordes de la imagen se detectan con menor frecuencia; es la principal fuente de error.
- Fusiones de cajas: cuando dos pernos están muy próximos y pegados al borde, puede emitirse una única caja que cubre ambos objetivos.
- Falsos positivos en condiciones extremas: en fondos de textura fuerte (chapa estriada) el modelo fue entrenado para devolver cero cajas, pero con reflejos extremos pueden aparecer uno o dos falsos positivos.
- Una sola clase: no distingue tipo, especificación ni material de perno o tuerca; agrupa cabezas y tuercas en la misma categoría.
- Uso previsto limitado a localización y conteo: las cajas no deben interpretarse como medidas dimensionales.
- Decodificación restringida: debe usarse decodificación greedy (temperature=0) con NMS 0,5; activar muestreo reduce la recall entre 3 y 5 puntos.
- Idiomas limitados a chino e inglés en los prompts.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Riesgo de alucinación de cajas en escenas ambiguas o con oclusiones parciales no representadas en el conjunto de entrenamiento.
- Modelo de nicho con muy poca adopción (35 descargas, 0 likes): no hay validación independiente de las métricas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShikangWang/locateanything-3b-bolt
- Modelo base: https://huggingface.co/nvidia/LocateAnything-3B
