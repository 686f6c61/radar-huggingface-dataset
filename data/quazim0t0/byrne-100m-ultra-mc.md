# Quazim0t0/Byrne-100M-Ultra-MC

## Resumen

Byrne-100M-Ultra-MC es un modelo de lenguaje de 113,9 millones de parámetros desarrollado por Quazim0t0, entrenado desde cero sobre una mezcla de texto web, código y matemáticas. Se enmarca en la familia SpikeWhale v2 / Byrne y su rasgo diferencial es una arquitectura de transformer con bucles (looped transformer) que incorpora una rama paralela de Memory Cache (MC), un mecanismo que complementa la atención para retener información de contexto lejano.

El modelo se distribuye con tres etapas de entrenamiento en el mismo repositorio: preentrenamiento, SFT y DPO. Está pensado como un modelo pequeño de generación de texto en inglés, con formato de chat sencillo, y el autor lo describe explícitamente como un modelo sin base de conocimiento, flojo en código y en razonamiento de múltiples pasos. Su interés técnico reside en la experimentación con memoria externa a la atención y en la publicación de auditorías de código y mediciones de recall a larga distancia.

La relevancia actual del modelo es principalmente de investigación: documenta con detalle el efecto de Memory Cache sobre el recall de pasajes repetidos a distancias de hasta 760 tokens y publica los resultados de auditoría de máscaras causales. No obstante, el propio autor advierte de que las correcciones de septiembre de 2026 son solo de código y no mejoran el seguimiento de instrucciones ni la recuperación de información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer, SpikeWhale v2 / Byrne) con rama paralela de Memory Cache y atención MLA |
| Parametros totales | 113.916.322 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en el checkpoint base; 2.048 tokens en la variante On-Fly-Jev-v2 |
| Tipos de cuantizacion | no disponible (el repositorio incluye safetensors y GGUF, sin detallar los tipos) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF; checkpoints en PyTorch (.pt) para base, SFT y DPO |
| Tamano del repositorio | 3,9 GB |
| Libreria | PyTorch |
| Pipeline | text-generation |
| Descargas / likes | 166 / 8 |

## Arquitectura y entrenamiento

El modelo es un transformer con bucles de aproximadamente 114 millones de parámetros, identificado por el autor como SpikeWhale v2 / Byrne. La innovación principal es la Memory Cache, una rama paralela a la atención que mantiene y actualiza resúmenes de segmentos de 256 tokens, de modo que la atención se encarga del texto reciente y la MC del contexto más antiguo. La atención emplea MLA (multi-head latent attention). El entrenamiento se realizó desde cero sobre una mezcla de web, código y matemáticas, seguido de una fase de SFT y otra de DPO; los tres checkpoints están en el repositorio.

La model card documenta una auditoría de código de septiembre de 2026 que corrigió varios fallos de ejecución sin reentrenar los pesos: la MC conserva su memoria al decodificar varios tokens a la vez, los tokens enmascarados se excluyen de las actualizaciones de memoria, las máscaras de padding binarias ya no permiten ver tokens futuros y los objetivos supervisados vacíos dejan de producir NaN en la entropía cruzada. En la medición de recall de octubre de 2026, con contexto de 1.024 tokens y 8 muestras por distancia, la MC mejora la predicción de un pasaje de 128 tokens de wikitext-103 repetido tras D tokens de otro texto: la ganancia crece de +0,068 nats a D=64 hasta +0,194 nats a D=760, y además reduce la entropía cruzada de texto ordinario en 0,099 nats (aproximadamente un 4 %). Ampliar las compuertas de la MC por 1,25 o 1,5 no aporta nada a larga distancia y empeora ligeramente la entropía cruzada.

## Capacidades

- Generación de texto en inglés con fluidez, orientada a conversación y formato de chat sencillo.
- Formato de chat con tokens de rol atómicos (`<|im_start|><|user|>`, `<|im_end|>`, `<|im_start|><|assistant|>`), aunque los helpers de chat distribuidos usan nombres de rol literales `user` y `assistant`, una discrepancia que el autor señala como independiente de los cambios en la MC.
- Memoria de contexto largo mediante Memory Cache: retención de pasajes repetidos a distancias de hasta 760 tokens dentro de una ventana de 1.024 tokens.
- Razonamiento de múltiples pasos: limitado; el autor documenta fallos en aritmética encadenada (un problema de autobuses que llega a 29 pasajeros en lugar de 44).
- Código y matemáticas: capacidades débiles según la propia model card.
- Tool calling / function calling: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación sobre memoria en transformers: la MC y sus mediciones de recall a distintas distancias permiten estudiar cómo complementar la atención con resúmenes de segmentos antiguos, reproduciendo los resultados con `recall_mc_byrne.py` sobre `checkpoints/base_62k.pt`.
- Experimentación con arquitecturas looped: el modelo sirve como banco de pruebas a pequeña escala (114 M de parámetros) para comparar transformers con bucles frente a transformers convencionales en tareas de modelado de lenguaje.
- Generación de texto conversacional en inglés: con SFT y DPO incluidos, puede emplearse para prototipos de chat simple donde no se requiera conocimiento factual ni razonamiento complejo.
- Evaluación de técnicas de alineación: los checkpoints base, SFT y DPO del mismo repositorio permiten comparar el efecto de cada etapa sobre las respuestas con las mismas semillas y ajustes de muestreo.
- Reproducción de auditorías de máscaras: los scripts `audit_mc_adaptation.py` y `audit_architecture_paths.py` permiten verificar el comportamiento de máscaras causales y de padding en un modelo con memoria segmentada.
- Docencia y divulgación: su tamaño reducido y su licencia Apache 2.0 lo hacen adecuado para explicar el funcionamiento interno de un transformer con memoria y para ejecutarlo en hardware modesto.
- Pruebas de regresión de inferencia: la comparación entre decodificación con caché y recálculo completo en el checkpoint DPO (cuatro tokens) sirve para validar implementaciones de decodificación incremental.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar comparables. Los únicos datos numéricos disponibles son las mediciones internas de recall de Memory Cache y de entropía cruzada:

| Metrica | Valor |
|---|---|
| Recall MC activada, D=64 | 1,869 nats |
| Recall MC activada, D=256 | 1,787 nats |
| Recall MC activada, D=512 | 1,669 nats |
| Recall MC activada, D=760 | 1,408 nats |
| Recall MC desactivada, D=64 | 1,801 nats |
| Recall MC desactivada, D=760 | 1,214 nats |
| Ganancia de MC a D=760 | +0,194 nats (+16 %) |
| Entropía cruzada de texto con MC | 2,192 nats |
| Entropía cruzada de texto sin MC | 2,292 nats |
| Recall en On-Fly-Jev-v2 sin MC (1.400-1.760 tokens) | 0,002-0,004 |
| Recall en On-Fly-Jev-v2 con MC (1.400-1.760 tokens) | 0,057-0,059 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 113,9 M de parámetros, en fp16 ocupa aproximadamente 0,23 GB de pesos y en cuantización de 8 bits alrededor de 0,11 GB; el repositorio completo pesa 3,9 GB por incluir varios checkpoints.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite ejecutarlo con holgura. No requiere A100 ni H100.
- Cabe en GPU consumer y también en CPU para inferencia en lotes pequeños.
- Opciones de despliegue: PyTorch nativo con los scripts del repositorio (`model_v2.py`), llama.cpp u Ollama a través de los pesos GGUF incluidos, y servidores compatibles con endpoints según la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles. Solo se conoce un microbenchmark de la rama MC que pasó de 2,20 ms a 0,64 ms en una prueba de 16 tokens con prefijo corto, que el autor aclara que no equivale a una aceleración de 3,4x del modelo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Byrne-100M-Ultra-MC | 113,9 M | 1.024 | Apache 2.0 | Transformer con bucles y Memory Cache; solo inglés; sin benchmarks estándar publicados |
| Modelos de ~100-150 M tipo GPT-2 small / distilgpt2 | ~117-124 M | 1.024 | MIT / Apache 2.0 | Transformers convencionales sin memoria segmentada; ampliamente evaluados en benchmarks estándar |
| Modelos pequeños tipo Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Multilingües, con tool calling y benchmarks publicados; requieren más recursos |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada, ya que el autor no publica resultados en benchmarks comunes que permitan situar el modelo frente a otros de su categoría.

## Limitaciones y advertencias

- El autor describe el modelo como pequeño, sin base de conocimiento, flojo en código y en razonamiento de múltiples pasos; no debe usarse como fuente de datos factuales.
- Riesgo elevado de alucinación y de cálculos inconsistentes: en las pruebas de generación con 512 tokens, el problema de los autobuses llega a 29 pasajeros en lugar de 44 y continúa con cálculos incoherentes.
- El autor no reclama que las correcciones de septiembre de 2026 hayan mejorado el seguimiento de instrucciones ni la recuperación de información.
- El scorer automático de generaciones solo comprueba unas pocas palabras clave y puede dar por válidas respuestas incorrectas; el autor recomienda tratar el texto guardado como evidencia, no los recuentos de aciertos.
- Contexto limitado a 1.024 tokens en el checkpoint base, lo que restringe casos de uso con documentos largos.
- Solo soporta inglés.
- Discrepancia entre la plantilla de chat usada en las pruebas (tokens de rol atómicos) y los helpers de chat distribuidos (nombres de rol literales), que puede afectar a la reproducibilidad.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones de calidad y la falta de benchmarks estándar desaconsejan su uso en producción sin evaluación previa.
- Los datos de rendimiento publicados son mediciones internas del autor, no comparables con benchmarks de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quazim0t0/Byrne-100M-Ultra-MC
- Demo de chat: https://huggingface.co/spaces/Quazim0t0/Byrne-100M-UltraX-MC-Chat
- Paper citado (arXiv:2511.20849): https://arxiv.org/abs/2511.20849
- Paper citado (arXiv:2602.24281): https://arxiv.org/abs/2602.24281
