# silver-22/hanuman-hi-42m-hindi-gec-v8

## Resumen

hanuman-hi-42m-hindi-gec-v8 es un modelo de lenguaje causal de 42 millones de parámetros especializado en corrección gramatical de hindi (GEC, grammatical error correction). Lo desarrolla el usuario silver-22 a partir del modelo base ashishpatel26/hanuman-hi-42m, un pequeño modelo de hindi con arquitectura Llama, mediante un ajuste fino completo (full fine-tuning) sobre datos reales y sintéticos de errores gramaticales.

El modelo resuelve una tarea concreta: dado un texto en hindi con errores, devuelve la versión corregida. Para ello utiliza un formato de prompt fijo con un encabezado en hindi ("हिंदी व्याकरण सुधारें।"), seguido de la frase errónea y la marca de generación. Emplea un tokenizador SentencePiece propio (spm.model) en lugar de un tokenizador de Hugging Face, y el token de fin de secuencia es el id 3.

Es relevante por su tamaño reducido (0,8 GB de repositorio, 42 M de parámetros), que permite ejecutarlo en CPU o en GPUs de consumo, y porque incluye una puerta opcional de ganancia de verosimilitud (LM-gain gate) que decide si se aplica una edición o se copia la entrada. Está publicado con licencia Apache 2.0 y solo soporta hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (LlamaForCausalLM) |
| Parametros totales | 42.082.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en fp32; no se documentan cuantizaciones publicadas (posible fp16/GGUF por conversion propia) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB); tokenizador SentencePiece (spm.model) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo Llama con 42 M de parámetros, heredado del base ashishpatel26/hanuman-hi-42m (commit f998d86b0d). El ajuste fino fue completo, con pesos finales en fp32 (la precisión mixta se usó solo en el paso forward/backward). La pérdida es entropía cruzada sobre la frase corregida más el token de fin de secuencia, con un peso x3 para los tokens objetivo que difieren de la fuente. El optimizador fue AdamW con lr 8e-06, warm-up de 150 pasos, decaimiento coseno hasta 0,1x, batch 64, weight decay 0,01, grad-clip 1,0, autocast fp16 y semilla 42.

Los datos combinan pares reales y sintéticos. Los reales proceden del release Hindi GEC, tier "all": 5.255 pares de entrenamiento (HiWikiEdits, derivados de revisiones de Wikipedia), deduplicados y eliminando pares que comparten frase con valid/dev/test. En cada paso se genera un lote nuevo compuesto por un 30 % de pares reales y un 70 % de pares sintéticos, creados corrompiendo 84.966 frases limpias (80.000 de Wikipedia en hindi, CC BY-SA) con 1-3 errores de concordancia, ortografía/matra, confusiones aprendidas de las ediciones reales, palabras funcionales eliminadas/duplicadas/insertadas y swaps adyacentes; aproximadamente el 12 % queda sin cambios. La selección de checkpoints se hizo por métricas de generación (F0.5 de edición sobre 400 frases de valid y 300 de IndiGEC-dev, penalizando ediciones sobre 120 frases ya correctas), no por pérdida de validación. El entrenamiento se detuvo por early stopping a los 3.800 pasos (12 minutos); el modelo publicado es el del paso 2.600 (score +0,0257; copiar la entrada puntúa +0,0000).

## Capacidades

- Generación de texto causal en hindi, orientada a la corrección gramatical.
- Corrección de errores de concordancia, ortografía, matras y palabras funcionales.
- Modo de copia implícito: puede devolver la entrada sin cambios cuando no detecta errores.
- Puerta opcional de ganancia de verosimilitud (LM-gain gate) documentada en gate.json: solo se aplican ediciones si log p(edit) - log p(copy) > 1,0 nats.
- Decodificación determinista (do_sample=False) recomendada por el autor.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta visión ni audio.
- Multilingüismo: únicamente hindi.

## Casos de uso

- Corrección de textos de Wikipedia en hindi: el modelo se entrenó con HiWikiEdits y puede usarse para revisar ediciones antes de publicarlas, aplicando la puerta de ganancia para evitar cambios innecesarios.
- Preprocesado de corpus en hindi: limpiar errores gramaticales y ortográficos en datasets antes de usarlos para entrenar otros modelos, con revisión manual posterior.
- Asistencia a correctores humanos: integrar el modelo en una herramienta de escritorio que sugiera correcciones y deje al humano aceptar o rechazar cada edición.
- Filtrado de calidad en pipelines de datos: puntuar pares de frases original/corregida y descartar los que no superan la puerta de verosimilitud.
- Aplicaciones educativas de hindi: generar ejercicios de corrección a partir de frases erróneas y mostrar la versión correcta como referencia.
- Procesamiento por lotes en CPU: al tener 42 M de parámetros y pesos de 0,8 GB, puede ejecutarse en servidores sin GPU para volúmenes moderados de texto.
- Normalización de entradas en sistemas de búsqueda o chatbots en hindi: reducir variantes ortográficas antes de indexar o responder.

## Benchmarks y rendimiento

Resultados en conjuntos retenidos (nunca usados para ninguna decisión; referencia única, a nivel de palabra):

| Conjunto | Copiar la entrada | Modelo | Modelo con puerta |
|---|---|---|---|
| HiWikiEdits valid remainder (n=409) | GLEU 72,1 / F0.5 0,000 | GLEU 71,9 / F0.5 0,227 | GLEU 73,5 / F0.5 0,267 |
| IndiGEC dev remainder (n=791) | GLEU 25,9 / F0.5 0,000 | GLEU 31,5 / F0.5 0,120 | GLEU 28,9 / F0.5 0,088 |

Porcentaje de las 120 frases de sonda ya correctas que el modelo modificó: 40,8 %.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (0,8 GB de pesos); en fp16 aproximadamente 0,1 GB, más overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna, e incluso en CPU.
- Opciones de despliegue: transformers (LlamaForCausalLM) con SentencePiece; text-generation-inference y endpoints compatibles según los tags; no se documenta soporte de vLLM, llama.cpp u Ollama, aunque la conversión a GGUF es viable por el tamaño.
- Latencia y throughput: no disponibles; el entrenamiento completo tardó 12 minutos en el hardware del autor, lo que sugiere inferencia muy rápida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanuman-hi-42m-hindi-gec-v8 | 42 M | no disponible | GEC hindi | Apache 2.0 | Hugging Face |
| ashishpatel26/hanuman-hi-42m (base) | 42 M | no disponible | LM hindi general | no disponible | Hugging Face |
| Modelos GEC hindi de mayor tamano | no disponible | no disponible | GEC hindi | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño (42 M): puede sobrecorregir, no detectar errores o cambiar el significado de la frase.
- Entrenado en parte con errores sintéticos: el dominio sintético puede no reflejar la distribución real de errores.
- Modifica el 40,8 % de las frases que ya eran correctas, lo que genera falsos positivos.
- Las métricas basadas en referencia única subestiman correcciones alternativas válidas.
- Solo soporta hindi; no es multilingüe.
- No dispone de tokenizador de Hugging Face: hay que usar spm.model y pasar el token de fin como id 3, no como texto.
- Requiere revisión humana antes de usar las salidas en producción.
- Licencia Apache 2.0: permite uso comercial, pero los datos de Wikipedia en hindi están bajo CC BY-SA y los términos upstream aplican a los datos de entrenamiento.
- No se documentan sesgos específicos; al entrenarse con Wikipedia, puede heredar sesgos de esa fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silver-22/hanuman-hi-42m-hindi-gec-v8
- Modelo base: https://huggingface.co/ashishpatel26/hanuman-hi-42m
