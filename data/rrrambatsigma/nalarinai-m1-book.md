# rrrambatsigma/nalarinai-m1-book

## Resumen

nalarinai-m1-book es un experimento multimodal de código abierto publicado por el usuario rrrambatsigma en Hugging Face. Combina un codificador de texto basado en IndoBERT con un codificador de audio basado en wav2vec2, fusionando ambos mediante concatenación tardía (late concat) sobre dos ramas BiLSTM independientes. El objetivo declarado es evaluar si las representaciones de "chunks de libro" (fragmentos de texto de referencia) aportan señal útil para una tarea de transcripción y clasificación de audio, partiendo de un sistema base denominado M1.

El modelo se etiqueta explícitamente como `negative-result`: el autor documenta que la fusión de características del libro aporta una mejora marginal de +0,0072 en macro-F1 (intervalo de confianza del 95 % entre +0,0019 y +0,0143), por debajo del umbral de adopción de 0,01 fijado, y por tanto **no se adoptó**. El experimento es relevante no por su rendimiento, sino como ejemplo de documentación rigurosa de resultados negativos y de metodología de validación cruzada por vídeo.

El repositorio ocupa 0,1 GB y contiene únicamente artefactos de evaluación (ficheros `.npz`, `.pt` y `.csv`), no pesos de un modelo entrenado listo para inferencia. No hay pipeline declarado, no se especifican idiomas soportados y la licencia figura como "other" sin detalle adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal con dos ramas BiLSTM (texto y audio) y fusión por concatenación tardía; codificadores subyacentes IndoBERT (texto) y wav2vec2 (audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los tags y la model card están en indonesio; el codificador de texto es IndoBERT, lo que sugiere indonesio) |
| Licencia | other (sin especificar) |
| Formato de pesos | artefactos PyTorch (`.pt`) y NumPy (`.npz`); no se publican pesos del modelo en safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card consiste en dos ramas BiLSTM paralelas: una que procesa características de texto (embeddings de transcripción emparejados con embeddings de chunks de libro procedentes de `Nalarin/nalarin-book-reference`, release `v2_clean`) y otra que procesa características de audio. Ambas ramas se combinan mediante concatenación tardía. El experimento evalúa además una variante A con rama de libro concatenada y una fusión por puntuación con peso w=0,2.

El entrenamiento se evalúa con validación cruzada de 4 folds por vídeo, generando predicciones out-of-fold (`oof_m1_baseline.pt`, `oof_b5.npz`) y log-probabilidades de validación por semilla (`val_lp_*.pt`). No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El conjunto de test no se utilizó en este repositorio, según indica el autor.

Los resultados clave documentados son: el espacio de embeddings de transcripción y de libro es idéntico (top-1 igual a 1,0000 respecto a la alineación v2); el rendimiento zero-shot solo con libro alcanza una precisión top-1 de 0,409 en train+val, y la corrección del prior de clase del libro (la clase "agama" supone el 37 % de los chunks) eleva el macro-F1 de validación de 0,459 a 0,508. La fusión con peso w=0,2 aporta +0,0072 (4 de 4 folds positivos), insuficiente para adoptarse. La variante A de concatenación empeora el resultado en validación (−0,009).

## Capacidades

- No se documenta ninguna capacidad de generación de texto, razonamiento, código o matemáticas.
- El sistema se orienta a clasificación multimodal audio-texto sobre segmentos, no a generación.
- No hay evidencia de soporte de tool calling ni de function calling.
- No hay soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingües no documentadas; el uso de IndoBERT sugiere orientación al indonesio.
- No se documenta modo thinking, visión ni otras capacidades especiales.
- El repositorio contiene artefactos de evaluación, no un modelo listo para inferencia.

## Casos de uso

- Investigación sobre fusión multimodal audio-texto: el repositorio sirve como referencia metodológica para evaluar si características de un corpus de referencia aportan señal a un clasificador de audio, con validación cruzada por vídeo y cálculo de intervalos de confianza.
- Documentación de resultados negativos: útil como plantilla para publicar experimentos descartados con umbral de adopción explícito y análisis por fold.
- Reproducción de pipelines de evaluación out-of-fold: los ficheros `oof_*.pt` y `oof_b5.npz` permiten reproducir el análisis estadístico sin reentrenar.
- Análisis de sesgo de prior de clase: el ajuste del prior del libro (clase "agama" al 37 %) ejemplifica cómo corregir desequilibrios en corpus de referencia.
- Estudio de alineación de embeddings: el resultado de top-1 = 1,0000 entre transcripción y libro es un caso concreto para analizar colapso de representaciones.
- Evaluación de estrategias de fusión (late concat frente a fusión por puntuación): el repositorio compara ambas con métricas cuantitativas.
- No es adecuado para despliegue en producción: no hay pesos de modelo publicados ni pipeline declarado.

## Benchmarks y rendimiento

Los únicos datos publicados son los del propio experimento, no comparables con benchmarks estándar (MMLU, HumanEval, GSM8K).

| Metrica | Valor |
|---|---|
| Top-1 zero-shot solo libro (train+val) | 0,409 |
| Macro-F1 validación solo libro (sin corrección de prior) | 0,459 |
| Macro-F1 validación solo libro (con corrección de prior) | 0,508 |
| Ganancia de fusión w=0,2 (CV 4 folds, ventana ±5) | +0,0072 (IC95 % [+0,0019, +0,0143]) |
| Folds con ganancia positiva | 4 de 4 |
| Variante A concatenación (val ±5) | −0,009 |
| Top-1 de coincidencia transcripción-libro | 1,0000 |

## Requisitos de hardware

- No se publican pesos del modelo, por lo que no procede estimar VRAM de inferencia.
- El repositorio ocupa 0,1 GB, lo que sugiere artefactos ligeros (predicciones y features), no un modelo de gran tamaño.
- No se especifican GPU recomendadas ni si cabe en GPU de consumo.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI); al no haber pesos ni pipeline, estas herramientas no son aplicables.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (fusión audio-texto con IndoBERT y wav2vec2 para clasificación de segmentos), ni se dispone de datos de rendimiento en benchmarks estándar que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Resultado negativo declarado: la fusión de características del libro no supera el umbral de adopción de 0,01 y no se adoptó.
- El conjunto de test no se utilizó; todas las métricas son de validación cruzada, lo que limita la generalización de las conclusiones.
- El espacio de embeddings de transcripción y libro es idéntico (top-1 = 1,0000), lo que indica posible colapso de representaciones y resta valor a la señal del libro.
- Fuerte desequilibrio de prior de clase en el corpus de referencia (clase "agama" al 37 %), que requiere corrección explícita.
- No se publican pesos del modelo; el repositorio contiene solo artefactos de evaluación, por lo que no es desplegable.
- Licencia "other" sin texto legal adjunto: uso comercial indeterminado y potencialmente restringido.
- Idiomas soportados no declarados; el codificador IndoBERT sugiere limitación al indonesio.
- No hay información sobre sesgos, alucinación (no es un modelo generativo) ni latencia.
- No apto para producción: sin pipeline, sin model card de uso y sin métricas de test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rrrambatsigma/nalarinai-m1-book
- Corpus de referencia citado: Nalarin/nalarin-book-reference (release v2_clean), referenciado en la model card; no se proporciona URL directa.
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
