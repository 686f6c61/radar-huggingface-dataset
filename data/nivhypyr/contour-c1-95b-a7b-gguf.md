# nivhypyr/Contour-C1-95B-A7B-GGUF

## Resumen
Contour C1-95B-A7B-GGUF es una recuantización GGUF de precisión mixta, no oficial, del modelo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI (desarrollado en colaboración con NVIDIA mediante la Nemotron Coalition), publicada por Nived Rajendran (@nivhypyr) como Research Preview v0.1. El modelo base almacena 98,49 mil millones de parámetros con 6,76 mil millones activos por token, y esta recuantización lo comprime a 37,5 GB, lo que permite ejecutarlo completamente residente en memoria en un Mac Apple Silicon de 64 GB sin uso masivo de SSD ni swap.

La aportación técnica es una cuantización guiada por sensibilidad e informada por activaciones: los pesos de los expertos enrutados (routed experts) se comprimen de forma agresiva a unos 2,7 bits por peso, mientras que las componentes medidas como más sensibles (atención, expertos compartidos, embeddings, routers) mantienen precisión de 8 bits o 32 bits. Según el autor, la capa de predicción multitécnica MTP se incluye en el mismo archivo GGUF, lo que evita una descarga separada.

Es relevante ahora porque demuestra que un MoE de escala 95B puede caber y ejecutarse localmente en hardware de consumo de gama alta, con 66,3 tokens/s de generación reportados en Apple M5 Max, y porque incluye dos ficheros compatibles con motores concretos (llama.cpp y ds4) con pesos cuantizados byte-idénticos entre ambos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capa de predicción multitécnica (MTP) y atención lineal en parte de las capas |
| Parametros totales | 98.492.739.295 (98,49B) |
| Parametros activos | 6,76B |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K (~2 bits), MXFP4 (4 bits), Q8_0 (8 bits), F32 (32 bits); media global de 3,05 bits/peso y 2,74 bits/peso en expertos enrutados |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`, con `LICENSE.md` en el repo) |
| Formato de pesos | GGUF (dos variantes: llama.cpp y ds4) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de Mistral AI con 28 capas expertas enrutadas, capas densas adicionales, expertos compartidos, componentes de atención tradicional y de atención lineal, y una capa MTP de predicción multitécnica. Los 98,49B de parámetros almacenados activan 6,76B por token. El modelo fue preentrenado conjuntamente con NVIDIA a través de la Nemotron Coalition; no se dispone en la información proporcionada de número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

La cuantización de Contour C1 emplea requantización de precisión mixta guiada por sensibilidad: la importancia se mide sobre las activaciones reales del propio modelo, y esa información decide qué componentes conservan más bits. La distribución resultante es de 28,54 GB en Q2_K (92,9% de los expertos enrutados: proyecciones up en las 28 capas y down en 24), 3,42 GB en MXFP4 (7,1%, proyecciones down de las capas 10, 12, 13 y 14 en numeración llama.cpp, que conservan el formato de experto nativo del modelo original), 5,34 GB en Q8_0 (embeddings de tokens y salida, atención, expertos compartidos, las 4 capas densas, proyecciones hacia y desde expertos y casi toda la MTP) y 0,19 GB en F32 (norms, router y tablas pequeñas). El código de construcción y el texto de calibración exacto no se publican, por lo que el archivo no se puede reconstruir bit a bit; el layout tensorial sí es abierto y está documentado en la tarjeta. Los dos ficheros GGUF (llama.cpp y ds4) son equivalentes funcionalmente: KL de divergencia de 0,0075 (wiki) y 0,0026 (código) sobre 1.024 posiciones retenidas, y coincidencia en la predicción top-1 del 98,7% y 99,7%.

## Capacidades
- Generación de texto con LLM de escala 95B y 6,76B de parámetros activos por token, lo que reduce el coste de inferencia frente a un modelo denso equivalente.
- Razonamiento y generación de código: el autor reporta evaluaciones sobre conjuntos wiki y de código, aunque de tamaño reducido y con estatus preliminar.
- Soporte de predicción multitécnica mediante la capa MTP incluida en el mismo archivo, sin descarga separada.
- Capacidades multilingües: no documentadas en la información disponible.
- Tool calling, function calling y flujos de agentes: no documentados en la información disponible.
- Capacidades de visión o audio: no disponibles.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible` en las etiquetas del Hub).

## Casos de uso
- Inferencia local en estaciones Apple Silicon de 64 GB: el modelo se carga completo en memoria con 37,5 GB de pesos, sin streaming desde SSD ni crecimiento de swap, lo que permite ejecutar un MoE de escala 95B en un único equipo de sobremesa.
- Asistente de código en local: al estar optimizado para entornos con poca memoria y soportar Q2_K en los expertos mientras mantiene Q8_0 en atención y embeddings, es adecuado para autocompletado y generación de código en desarrollos donde no se puede enviar el código a un servicio externo.
- Prototipado de aplicaciones de texto con llama.cpp: la integración con PR #35028 de llama.cpp y la disponibilidad de GGUF estándar permiten embeberlo en pipelines existentes de inferencia local sin formatos propietarios.
- Evaluación comparativa de técnicas de compactación: investigadores que estudian cuantización guiada por sensibilidad pueden usar este release, junto con su paper técnico, como referencia reproducible y como punto de partida para comparar esquemas de precisión mixta.
- Despliegue en servidores sin GPUs dedicadas de gran VRAM: al ser un GGUF ejecutable en CPU con llama.cpp, sirve para entornos donde la memoria disponible se reparte entre el modelo y otras cargas del sistema.
- Experimentación con atención lineal combinada con MoE: el modelo base combina capas de atención lineal y tradicional con mezcla de expertos, lo que lo hace útil para medir el rendimiento de esquemas hibridos de atención en modelos de escala grande.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las cifras son preliminares, medidas en una sola máquina, y provienen de conjuntos pequeños o de ejecuciones únicas de benchmarks completos. Las únicas métricas cuantitativas publicadas en la información proporcionada son:

| Metrica | Valor |
|---|---|
| Velocidad de generacion (Apple M5 Max) | 66,3 tokens/s |
| Tamano del modelo en disco | 37,5 GB (37.516.114.496 bytes en llama.cpp; 37.502.508.224 bytes en ds4) |
| Bits por peso globales | 3,05 (expertos enrutados: 2,74) |
| KL entre llama.cpp y ds4, wiki | 0,0075 |
| KL entre llama.cpp y ds4, codigo | 0,0026 |
| Coincidencia top-1 entre ambos ficheros | 98,7% (wiki), 99,7% (codigo) |

## Requisitos de hardware
- Memoria: 37,5 GB de pesos, lo que exige al menos 64 GB de memoria unificada en Apple Silicon para ejecución totalmente residente sin swap, según las mediciones del propio autor.
- GPU recomendadas: el único dato de rendimiento publicado corresponde a Apple M5 Max con 66,3 tokens/s; no se han publicado mediciones en GPUs NVIDIA o AMD en la información disponible.
- Cabe en GPU de consumo en el límite: con 37,5 GB de pesos, solo entra en tarjetas con 48 GB o más de VRAM (por ejemplo, configuraciones profesionales o dobles con memoria unificada); no cabe en una RTX 4090 de 24 GB sin repartir la carga entre GPU y RAM del host.
- Opciones de despliegue: llama.cpp (recomendado, requiere un build con soporte NemoChonk, PR #35028) y ds4 (DwarfStar). No hay mención de vLLM, Ollama o TGI en la información proporcionada.
- Throughput y latencia: 66,3 tokens/s de generación en Apple M5 Max; el resto de métricas de latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Contour C1-95B-A7B (esta ficha) | 98,49B | 6,76B | No disponible | mistral-5-ecosystem-open-weight-license | GGUF (llama.cpp, ds4) |
| NemoChonk-Nano-95B-A7B-Preview (base) | No especificado en la informacion | No especificado | No disponible | No disponible en la informacion | Hugging Face (mistralai) |
| Alternativas de misma escala (otras recuantizaciones MoE de 95B) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la información proporcionada modelos equivalentes con los que comparar directamente; el único referente documentado es el modelo base NemoChonk-Nano-95B-A7B-Preview de Mistral AI, del que esta ficha es una recuantización.

## Limitaciones y advertencias
- Es un Research Preview v0.1: los resultados son preliminares, medidos en una sola máquina y con conjuntos pequeños o ejecuciones únicas de benchmarks; no deben tomarse como evaluaciones definitivas.
- No es un modelo oficial de Mistral AI ni de NVIDIA: es una recuantización no oficial, y el autor indica explícitamente que no está afiliado ni respaldado por ellos.
- Los pesos de los expertos enrutados están a unos 2,7 bits por peso; esta compresión agresiva implica un riesgo de degradación de la calidad que el propio autor no ha acotado con benchmarks completos.
- El código de construcción y el texto de calibración no se publican, por lo que no es posible reproducir los archivos bit a bit.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; dado que el modelo hereda el comportamiento del base, debe validarse en el dominio de uso antes de llevarlo a producción.
- Licencia: la etiqueta es `license: other` con `mistral-5-ecosystem-open-weight-license`; las restricciones exactas y el uso comercial deben consultarse en el archivo `LICENSE.md` del repositorio, no disponibles en la información proporcionada.
- Idiomas soportados: no documentados, por lo que no se puede asumir cobertura multilingüe fuera de lo que soporte el modelo base.
- Requisitos de versión: llama.cpp debe incluir un build con soporte NemoChonk (PR #35028 o posterior); versiones anteriores no cargarán el modelo.

## Enlaces
- Hogging Face, modelo: https://huggingface.co/nivhypyr/Contour-C1-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paper técnico (PDF): https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF/blob/main/papers/Contour-C1.pdf
- Paper técnico (LaTeX): https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF/blob/main/papers/Contour-C1.tex
- DOI: https://doi.org/10.5281/zenodo.25513484
- Repositorio ds4: https://github.com/devteapot/ds4
- Perfil del autor: https://huggingface.co/nivhypyr
