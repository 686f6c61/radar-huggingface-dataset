# shubhampatle/ParallelInstanceDecoding-LocateAnything-3B

## Resumen

ParallelInstanceDecoding-LocateAnything-3B es un checkpoint de LocateAnything-3B (NVIDIA) ajustado completamente mediante Parallel Instance Decoding (PID), un metodo propuesto en el articulo "Parallel Instance Decoding for Language-Guided Localization in Aerial Images" (ICLR 2027, arXiv:2612.11701). El modelo resuelve la localizacion guiada por lenguaje en imagenes aereas: dada una categoria o una expresion textual, predice las cajas horizontales de todas las instancias coincidentes.

La innovacion clave es la decodificacion en dos rondas: primero genera una direccion de punto por cada instancia coincidente y despues predice las cajas de todas las direcciones en una unica pasada paralela, usando una mascara de atencion aislada por instancia que impide que unas cajas dependan de otras. El modelo base combina un codificador visual MoonViT-SO-400M con el modelo de lenguaje Qwen2.5-3B, con 3.517.975.280 parametros totales y coordenadas discretas en el rango [0, 1000].

Es relevante porque unifica en un solo checkpoint tres tareas de teledeteccion (deteccion condicionada por categoria, grounding de expresiones referenciales y pointing) con una inferencia paralela mas eficiente que la decodificacion autoregresiva secuencial de cajas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language multimodal: MoonViT-SO-400M (codificador visual) + Qwen2.5-3B (modelo de lenguaje) + proyector + cabeza de salida; decodificacion paralela PID con mascara de atencion aislada por instancia |
| Parametros totales | 3.517.975.280 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la evaluacion usa image_token_limit=6000 parches pre-merge y max_new_tokens=16384) |
| Tipos de cuantizacion | No disponible (checkpoint en BF16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | nvidia-license (licencia "other" con nombre nvidia-license) |
| Formato de pesos | Safetensors BF16 con codigo del modelo LocateAnything (requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte de LocateAnything-3B, que acopla el codificador visual MoonViT-SO-400M al modelo de lenguaje Qwen2.5-3B mediante un proyector. Sobre esa base se aplica Parallel Instance Decoding: en la primera ronda se generan direcciones de punto para cada instancia que coincide con la referencia textual; en la segunda, una pasada paralela predice las cajas horizontales de todas las direcciones. La mascara de atencion aislada por instancia permite que cada caja atienda a la imagen completa, a su referencia y a su propia direccion, pero no a las demas cajas, de modo que todas pueden predecirse simultaneamente sin dependencias entre ellas. Las coordenadas se representan con tokens discretos de LocateAnything en el rango [0, 1000] normalizado a la imagen.

El ajuste fino es completo sobre los 3.517.975.280 parametros (MoonViT, proyector, modelo Qwen y cabeza de salida), sin adaptadores, en dos etapas curriculares de dos epocas cada una: Stage 1 (gruesa) con 116.386 episodios y 7.276 actualizaciones del optimizador; Stage 2 (densa, con replay) con 39.851 episodios y 2.492 actualizaciones, inicializada desde el mejor checkpoint de Stage 1. Cada episodio entrena ambas rondas (referencia a direcciones de punto y direccion a una caja) con las dos perdidas ponderadas por igual. El entrenamiento uso ocho GPU, un episodio por GPU y cuatro pasos de acumulacion (lote efectivo 32), pesos en FP32 con autocast BF16, AdamW con weight decay 0.01, warm-up del 3 %, esquema coseno y semilla 20260908. Las tasas de aprendizaje fueron 2e-6/1e-6 (Qwen, Stage 1/2), 1e-6/5e-7 (cabeza de salida), 1e-6/1e-6 (MoonViT) y 1e-5/1e-5 (proyector). El checkpoint seleccionado es la actualizacion 2.400 de Stage 2, elegido por perdida de validacion (SHA-256 del checkpoint fuente: a1f8da46db0b3447b59900a848b035a11aeefa5b465f7a5faf6e2e64f52aedf3).

## Capacidades

- Deteccion condicionada por categoria en imagenes aereas: dada una categoria, devuelve direcciones de punto y cajas horizontales de todas las instancias coincidentes.
- Grounding de expresiones referenciales: localiza el objeto descrito por una frase en lenguaje natural.
- Pointing: devuelve directamente las direcciones de punto de la referencia, sin la pasada de cajas.
- Decodificacion paralela de instancias mediante mascara de atencion aislada, que evita dependencias entre cajas.
- Formato de salida estructurado con etiquetas de referencia y cajas: direcciones como `<ref>{reference}</ref>` seguidas de un `<box><u><v></box>` por instancia; cajas como `<box><x1><y1><x2><y2></box>`; ausencia como `<box>None</box>`.
- Coordenadas enteras normalizadas en [0, 1000].
- Modo de generacion hibrido con parametros de evaluacion documentados (temperature=0.7, top_p=0.9, repetition_penalty=1.1).
- Soporte multilingue limitado al ingles.
- Tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inventario de infraestructura en imagenes de satelite: el modelo recibe una categoria (por ejemplo, un tipo de edificio o instalacion) y devuelve las cajas de todas las instancias en una sola pasada paralela, lo que acelera el recuento y la cartografia sobre escenas con muchos objetos.
- Grounding de expresiones referenciales para analisis geoespacial: un analista describe un objeto con una frase y el modelo devuelve su caja horizontal, util para localizar elementos concretos en imagenes de teledeteccion sin etiquetas previas.
- Pointing rapido para anotacion asistida: el modelo devuelve direcciones de punto directamente (sin pasada de cajas), adecuado para generar puntos de interes que luego se revisan o refinan manualmente.
- Deteccion en escenas densas: la mascara de atencion aislada por instancia permite predecir muchas cajas simultaneamente sin dependencias entre ellas, lo que resulta adecuado para imagenes aereas con gran numero de objetos.
- Evaluacion comparativa de metodos de localizacion: el checkpoint se integra con el repositorio PID y su guia de evaluacion para reproducir los resultados del articulo en DIOR, DOTAv2, DIOR-RSVG y VRSBench-VG.
- Monitorizacion de cambios en observacion de la Tierra: al combinar deteccion por categoria y grounding de expresiones, se pueden localizar instancias concretas en imagenes sucesivas para seguimiento de cambios.
- Integracion en pipelines de vision por computador: el modelo se carga con transformers y trust_remote_code, y la inferencia en dos rondas se ejecuta desde el codigo PID, lo que permite incorporarlo a flujos de procesamiento por lotes de imagenes aereas.

## Benchmarks y rendimiento

| Tarea | Benchmark | Metrica | PID |
|---|---|---|---:|
| Deteccion | DIOR | F1@0.50 / mF1 | 82.24 / 65.91 |
| Deteccion | DOTAv2 | F1@0.50 / mF1 | 66.90 / 42.68 |
| Grounding | DIOR-RSVG | Acc@0.5 / mIoU | 78.99 / 70.59 |
| Grounding | VRSBench-VG | Acc@0.5 / mIoU | 76.25 / 65.11 |
| Pointing | DIOR / DOTAv2 | F1@Point | 85.31 / 68.28 |
| Pointing | DIOR-RSVG / VRSBench-VG | No disponible | No disponible |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con modelos similares ni metricas de pointing para DIOR-RSVG y VRSBench-VG.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.517.975.280 parametros en BF16 (aproximadamente 7 GB de pesos, coherente con el tamano del repo de 7,0 GB) se requiere memoria adicional para activaciones, el codificador visual y el limite de 6000 parches de imagen pre-merge.
- GPU recomendadas: no disponible; el entrenamiento uso ocho GPU con FP32 y autocast BF16, pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: no disponible; el checkpoint en BF16 y el limite de 6000 parches de imagen hacen probable que no quepa en GPU de consumo de gama media, pero no hay datos confirmados.
- Opciones de despliegue: transformers 4.57.1 con trust_remote_code y el codigo PID (Python 3.10, PyTorch 2.5.1, CUDA 12.1); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParallelInstanceDecoding-LocateAnything-3B | 3.517.975.280 | No disponible | DIOR F1@0.50 82.24; DOTAv2 F1@0.50 66.90; DIOR-RSVG Acc@0.5 78.99 | nvidia-license | Hugging Face (79 descargas, 1 like) |
| nvidia/LocateAnything-3B (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de grounding en teledeteccion | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el modelo puede devolver `<box>None</box>` cuando la referencia no esta presente, pero no se documentan tasas de falsos positivos ni de alucinacion.
- Limitaciones de contexto o idioma: solo soporta ingles; el contexto maximo no esta documentado (la evaluacion usa image_token_limit=6000 parches pre-merge y max_new_tokens=16384).
- Restricciones de licencia: la licencia es nvidia-license (etiquetada como "other"), por lo que el uso comercial esta sujeto a los terminos de dicha licencia, que no se detallan en la informacion disponible.
- El checkpoint requiere el codigo PID del repositorio mbzuai-oryx/PID para la inferencia en dos rondas; cargarlo solo con transformers y trust_remote_code no implementa la decodificacion paralela completa.
- El checkpoint seleccionado es la actualizacion 2.400 de Stage 2, elegido por perdida de validacion; no se documenta su comportamiento fuera de los dominios de teledeteccion evaluados.
- Las coordenadas se limitan al rango discreto [0, 1000] normalizado a la imagen, lo que puede limitar la precision en imagenes de muy alta resolucion.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/shubhampatle/ParallelInstanceDecoding-LocateAnything-3B
- Modelo base: https://huggingface.co/nvidia/LocateAnything-3B
- Paper (arXiv): https://arxiv.org/abs/2612.11701
- Codigo: https://github.com/mbzuai-oryx/PID
- Pagina del proyecto: https://mbzuai-oryx.github.io/PID/
- Guia de evaluacion: https://github.com/mbzuai-oryx/PID/blob/main/docs/EVALUATION.md
- Evaluacion del paper: https://github.com/mbzuai-oryx/PID/blob/main/paper_evaluation/README.md
