# ScienceOne-AI/SeisAct

## Resumen

SeisAct-1.7B es un modelo multimodal especializado en sismología desarrollado por ScienceOne-AI (Zicheng Gai, Jiahao Zhao, Jingyi Wang, Jiale Tang, Nan Xu y Daniel Dajun Zeng). Mapea un sismograma de tres componentes muestreado a 100 Hz (orden ENZ) junto con una petición de medición a salidas cuantitativas para siete tareas sismológicas principales (ocho salidas puntuadas), todo con un único conjunto de pesos.

El modelo combina un frontend convolucional multiescala para formas de onda con un backbone Qwen3-1.7B-Base adaptado mediante LoRA (rank 32, alpha 64) y cabezales de medición dedicados. Resuelve el problema de unificar la instrumentación sísmica en una sola arquitectura: detección de eventos, identificación de fases P/S, picking de llegadas, polaridad del primer movimiento, azimut de espalda, distancia epicentral y magnitud.

Es relevante porque demuestra "plasticidad computacional" al reutilizar un Transformer causal de propósito general (1.759.852.760 parámetros) para tareas de series temporales sísmicas sin reentrenar desde cero, y porque se distribuye como checkpoint autocontenido (un único `model.safetensors` de ~3,35 GiB) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: frontend CNN convolucional multiescala + Transformer causal (Qwen3-1.7B-Base) con LoRA + decodificador de 3 cabezales |
| Parametros totales | 1.759.852.760 (~1,76 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (backbone Qwen3-1.7B-Base; router NL de 1–256 tokens; ventana de polaridad de 4 s / 400 muestras a 100 Hz) |
| Tipos de cuantizacion | No disponible (pesos en F32 y BF16; inferencia con autocast BF16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (824 tensores: 627 F32, 197 BF16) |

## Arquitectura y entrenamiento

El checkpoint integra en un único archivo el frontend CNN de formas de onda, el backbone Transformer Qwen3-1.7B-Base adaptado, adaptadores LoRA (rank 32, alpha 64, dropout 0,05), un selector de tarea por instrucción, una capa de fusión por skip convolucional y tres cabezales de medición. El frontend es un encoder convolucional multiescala de 4 etapas (canales [16, 48, 96, 96], stride combinado 8 → 12,5 Hz, frames de 96 dimensiones) con LayerNorm por canal en cada paso temporal. Los frames se agrupan en patches latentes de 8 frames consecutivos (768 dimensiones, stride 64 muestras / 0,64 s a 100 Hz) proyectados a 2048 dimensiones.

El backbone es un Transformer causal de 28 capas adaptado con LoRA y actualizaciones de RMSNorm. El decodificador combina una cabeza global con mean-pooling enmascarado (detección de eventos, azimut de espalda, distancia epicentral y magnitud con restauración de amplitud log₁₀ A) y una fusión por skip a nivel de frame hacia cabezales independientes de clasificación local y picking local, ambos de 3 etapas (de 12,5 Hz a 100 Hz). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Detección de eventos sísmicos con probabilidad y etiqueta (umbral por defecto 0,95).
- Identificación de fases P/S sobre ventanas de fase única.
- Picking de llegadas P y S con tiempos, confianzas y flags de emisión (umbrales por defecto P 0,45, S 0,40).
- Clasificación de polaridad del primer movimiento de P (requiere 200 muestras a cada lado de la llegada P, ventana centrada de 4 s a 100 Hz).
- Estimación de azimut de espalda (grados, sentido horario desde el norte).
- Estimación de distancia epicentral en kilómetros.
- Estimación de magnitud con escala explícita (ML, MD o MW; evaluada sobre ML de catálogo).
- Selección de tarea determinista mediante `tasks=[...]` o router opcional en lenguaje natural (1–256 tokens, umbral sigmoide 0,5 con fallback argmax; entrenado principalmente en chino).
- Soporte multilingüe limitado a inglés y chino.
- Salida de tensores crudos de diagnóstico mediante `return_raw=True`.

## Casos de uso

- Detección automática de terremotos en estaciones remotas: procesa sismogramas ENZ a 100 Hz y devuelve probabilidad de evento y etiqueta, lo que permite filtrado temprano en redes de vigilancia sísmica.
- Picking automático de llegadas P y S en flujos de localización: los tiempos de llegada, confianzas y flags de emisión alimentan algoritmos de localización epicentral reduciendo el trabajo manual de analistas.
- Estimación de magnitud en tiempo casi real: con amplitud absoluta sin normalizar (o `log_amplitude_scale`), el modelo entrega magnitud y escala para alertas tempranas.
- Determinación de azimut de espalda con una sola estación: útil en despliegues de estaciones aisladas o temporales sin red de tres o más sensores.
- Caracterización de mecanismo focal: la polaridad del primer movimiento P combinada con el azimut estimado permite restringir el plano nodal cuando no hay estación cercana.
- Análisis retrospectivo de catálogos: banner automatizado de miles de sismogramas archivados para reextraer picks y magnitudes y detectar eventos ausentes en el catálogo original.
- Integración en pipelines de investigación reproducibles: el checkpoint autocontenido y las versiones fijadas (`torch==2.6.0`, `transformers==4.51.3`, `peft==0.15.2`, `accelerate==1.5.2`, `safetensors==0.5.3`, `numpy==2.2.4`) permiten reproducibilidad numérica exacta en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa ~3,35 GiB en `model.safetensors`; en BF16 la inferencia ronda los 4–5 GiB de VRAM incluyendo activaciones, y en F32 (si se usa completos) en torno a 7 GiB. No se han publicado cifras oficiales.
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080 en BF16. GPUs de centro de datos (A100, H100) ofrecen margen amplio por debajo de los 25 GiB.
- Cabe en consumer GPU: sí, en la mayoría de GPUs con 8 GiB o más en BF16.
- Opciones de despliegue: la model card solo documenta el código de inferencia propio (ScienceOne-AI/SeisAct en GitHub) con PyTorch y autocast BF16. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; el backbone Qwen3-1.7B-Base subyacente permitiría herramientas derivadas, pero el modelo completo (con frontend CNN y cabezales) no es compatible directamente con esos motores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tarea | Disponibilidad |
|---|---|---|---|---|---|
| SeisAct-1.7B | 1,76B | no disponible | Apache 2.0 | Siete tareas sísmicas unificadas | Hugging Face + GitHub |
| Qwen3-1.7B-Base | ~1,7B | no disponible | Apache 2.0 | LLM de propósito general | Hugging Face |
| Otros modelos sísmicos especializados | no disponible | no disponible | no disponible | picking / detección | no disponible |

La información disponible no permite comparar SeisAct-1.7B con detectores sísmicos especializados publicados (PhaseNet, EQTransformer u otros) en parámetros, contexto o rendimiento. Cualquier comparativa cuantitativa quedaría fuera de los datos proporcionados.

## Limitaciones y advertencias

- El router opcional en lenguaje natural se entrenó principalmente con prompts en chino; con prompts en inglés puede seleccionar tareas incorrectamente. Se recomienda usar `tasks=[...]` explícito y revisar `selected_tasks`.
- La estimación de magnitud requiere especificar explícitamente la escala (ML, MD o MW) y no normalizar las amplitudes; omitir la escala provoca fallo y normalizar los datos degrada la precisión.
- La clasificación de polaridad exige 200 muestras a cada lado de la llegada P; si falta el pick de P o el contexto es insuficiente, el modelo devuelve polaridad nula.
- La identificación de fases P/S está pensada para ventanas de fase única; pasarle ventanas mixtas puede degradar el resultado.
- Solo se declaran inglés y chino como idiomas; no hay garantía para otros idiomas en el router.
- El checkpoint es autocontenido y de 3,35 GiB con 824 tensores; es necesaria la versión fijada de dependencias para reproducibilidad exacta, y las derivas de versión pueden afectar el resultado numérico.
- No se han publicado benchmarks cuantitativos en la información disponible, por lo que la evaluación real sobre datos propios es imprescindible antes de uso en producción.
- Aunque la licencia Apache 2.0 permite uso comercial, los sesgos específicos no están documentados y las alucinaciones/nulls en tareas numéricas deben controlarse con umbrales adecuados (`thresholds` en `config.json`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScienceOne-AI/SeisAct
- Código de inferencia (GitHub): https://github.com/ScienceOne-AI/SeisAct
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Artículo referenciado (arXiv:2612.44155): https://arxiv.org/abs/2612.44155
