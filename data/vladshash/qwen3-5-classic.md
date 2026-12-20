# VladShash/Qwen3.5-classic

## Resumen

Qwen3.5-classic es un ajuste fino (fine-tuning completo) del modelo Qwen/Qwen3.5-4B, publicado por el usuario VladShash en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, entrenado mediante Llama Factory sobre un conjunto de datos de instrucciones (SFT) no especificado en la model card. El repositorio tiene un tamano de 10,4 GB y contiene 5.174.964.736 parametros segun los metadatos del Hub.

El modelo hereda la arquitectura y las capacidades del Qwen3.5-4B original, pero el autor no ha documentado que mejora concreta aporta el ajuste ni que datos se utilizaron. La model card es la generada automaticamente por el Trainer de Transformers, con secciones marcadas como "More information needed", lo que limita enormemente la evaluabilidad del modelo.

Su relevancia actual es limitada: se trata de un experimento de ajuste fino con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica adicional. Resulta util unicamente como referencia de configuracion de entrenamiento (learning rate, batch size, scheduler) para quienes quieran reproducir un SFT completo sobre Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 5.174.964.736 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; terminos no detallados en la model card) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de la familia Qwen3.5 que procesa imagenes y texto. El ajuste se realizo con Llama Factory en modalidad "full" (todos los pesos actualizados, no LoRA ni QLoRA), sobre un dataset SFT del que no se da nombre, tamano ni composicion. El pipeline declarado en el Hub es image-text-to-text, por lo que se asume que el dataset incluye pares imagen-texto, aunque no hay confirmacion explicita.

Los hiperparametros documentados son: learning rate de 1e-05, batch size de entrenamiento 1 por dispositivo con 8 dispositivos (batch total 8), batch de evaluacion 8 por dispositivo (total 64), 3 epocas, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler coseno con warmup del 5 %, semilla 42 y entrenamiento distribuido multi-GPU. El entorno fue Transformers 5.24.1, PyTorch 2.9.0+cu130, Datasets 4.0.0 y Tokenizers 0.23.3. No se reportan resultados de evaluacion ni curvas de perdida.

## Capacidades

- Generacion de texto conversacional (el tag "conversational" esta presente en el Hub).
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Capacidad de seguir instrucciones, presumiblemente reforzada por el ajuste SFT.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible.
- Modo de razonamiento con etiquetas think: no disponible (no documentado para este ajuste).
- Vision, audio u otras modalidades: vision por imagen-texto; audio no disponible.

## Casos de uso

- Experimentacion academica con SFT completo: el modelo sirve como ejemplo reproducible de ajuste fino con Llama Factory sobre un modelo multimodal de ~5.000 millones de parametros, gracias a los hiperparametros documentados en la model card.
- Evaluacion comparativa de ajustes finos: investigadores pueden comparar el comportamiento de Qwen3.5-4B base frente a esta version ajustada para medir el efecto del SFT sobre tareas de vision-lenguaje.
- Generacion de descripciones de imagenes en entornos de prueba: el pipeline image-text-to-text permite generar texto a partir de imagenes, aunque sin garantias de calidad al no haber benchmarks publicados.
- Prototipado de asistentes conversacionales multimodales: el tag "conversational" y el formato transformers facilitan integrarlo en demos con la libreria Transformers y endpoints compatibles.
- Base para nuevos ajustes: al ser un modelo derivado con licencia "other", puede servir como punto de partida para experimentos propios, siempre que se respeten los terminos del modelo base Qwen3.5-4B.
- Docencia y formacion: util como caso practico de configuracion de entrenamiento distribuido (8 GPUs, AdamW fused, scheduler coseno) en cursos de ajuste fino de modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara el nombre "qwen35-classic" con una lista de resultados vacia (`results: []`), por lo que no existen metricas oficiales que permitan comparar su rendimiento con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo multimodal de ~5.170 millones de parametros en precision completa (fp16/bf16), se requeririan del orden de 10-12 GB solo para pesos, mas memoria para el procesador de vision y el KV cache; en cuantizacion de 8 bits rondaria los 5-6 GB y en 4 bits los 3-4 GB, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de gama alta de consumo (RTX 4090 de 24 GB) y en GPUs de datacenter (A100, H100) para inferencia en precision completa.
- Cabe en consumer GPU: probablemente si en RTX 4090 (24 GB) en fp16/bf16; en GPUs de 12-16 GB requeriria cuantizacion, no confirmada.
- Opciones de despliegue: Transformers (libreria declarada) y endpoints compatibles (tag endpoints_compatible). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-classic (este) | 5.174.964.736 | no disponible | no publicados | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B (segun nombre) | no disponible en la informacion | no disponibles en la informacion | no disponible en la informacion | Hugging Face |
| Alternativas multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificable en la informacion proporcionada es el modelo base Qwen/Qwen3.5-4B, del que este ajuste deriva. No se dispone de datos de rendimiento de ninguno de los dos en la informacion disponible, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card es la generada automaticamente por el Trainer y contiene secciones sin completar ("More information needed"), por lo que no hay documentacion sobre usos previstos, datos de entrenamiento ni limitaciones declaradas por el autor.
- No existen benchmarks publicados ni resultados de evaluacion, lo que impide verificar si el ajuste mejora o degrada el rendimiento respecto al modelo base.
- El dataset SFT no esta identificado: se desconoce su composicion, tamano, idiomas y posibles sesgos, lo que supone un riesgo de sesgo no cuantificable.
- Riesgo de alucinacion: no evaluado; al ser un ajuste sobre un modelo conversacional multimodal, el riesgo existe pero no esta medido.
- Licencia "other": los terminos concretos no estan detallados en la model card; deben consultarse los del modelo base Qwen/Qwen3.5-4B antes de cualquier uso comercial.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos de los que herede el modelo base.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas sin consultar la documentacion del modelo base.
- Modelo con 0 descargas y 0 likes: no ha sido validado por la comunidad, por lo que no se recomienda su uso en produccion sin una evaluacion propia exhaustiva.
- El repositorio ocupa 10,4 GB, lo que implica un coste de almacenamiento y descarga considerable para un modelo de este tamano.

## Enlaces

- Hugging Face: https://huggingface.co/VladShash/Qwen3.5-classic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
