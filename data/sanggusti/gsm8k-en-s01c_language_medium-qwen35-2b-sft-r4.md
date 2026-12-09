# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

El modelo `sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r4` es un ajuste fino por supervisión (SFT) publicado en Hugging Face por el usuario sanggusti. Se construye sobre una base de la familia Qwen 3.5 de aproximadamente 2 000 millones de parámetros (1 881 825 088 parámetros reales según el archivo de safetensors), tal como indica el sufijo `qwen35-2b` del identificador y el tipo de modelo declarado `qwen3_5_text`. El entrenamiento se ha realizado con la librería TRL, aplicando SFT sobre un conjunto de datos derivado de GSM8K en inglés, según se deduce del prefijo `gsm8k-en` del nombre.

La relevancia de esta ficha es limitada: se trata de una publicación de investigación o experimento personal, sin model card completada (el README es la plantilla automática de Hugging Face sin datos rellenados), sin licencia declarada, sin idiomas declarados y sin resultados de evaluación publicados. En el momento de la consulta acumula 0 descargas y 0 likes, y el repositorio ocupa 3,9 GB.

Por tanto, esta ficha documenta lo que se puede verificar objetivamente (identificador, arquitectura base inferida, tamaño de parámetros y metodología de entrenamiento) y marca explícitamente como "no disponible" todo aquello que el autor no ha publicado. No debe considerarse un modelo listo para producción sin una evaluación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tipo `qwen3_5_text`) |
| Parametros totales | 1 881 825 088 (~1,88 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se incluyen GGUF) |
| Idiomas soportados | no disponible (el dataset de ajuste es GSM8K en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Metodo de ajuste | SFT con TRL |
| Tamano del repositorio | 3,9 GB |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer decoder-only de la familia Qwen 3.5, identificado en los tags como `qwen3_5_text`, lo que sugiere una variante exclusivamente de texto (sin torre de visión). El número exacto de capas, dimensión oculta, número de cabezas de atención y longitud de contexto no están publicados en la información disponible. El recuento real de parámetros (1 881 825 088) corresponde a un modelo de aproximadamente 1,9 B, coherente con la etiqueta "2b" del identificador.

El ajuste se ha realizado mediante SFT (supervised fine-tuning) con la librería TRL, sobre un dataset derivado de GSM8K en inglés, según el patrón del identificador (`gsm8k-en-s01c_language_medium`). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros (learning rate, batch size, épocas), ni si hubo etapas posteriores de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). El sufijo `r4` probablemente indica la cuarta repetición o semilla de un experimento, pero esto no está confirmado por el autor.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`).
- Razonamiento aritmético de varios pasos, presumiblemente orientado a problemas tipo GSM8K (el dataset de ajuste apunta en esa dirección), aunque no hay evaluación publicada que lo confirme.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite desplegarlo mediante la Inference API de Hugging Face o endpoints dedicados.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingües: no disponible (el ajuste se realizó sobre datos en inglés).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- **Investigación sobre SFT en dominios matemáticos**: el modelo sirve como punto de partida reproducible para estudiar cómo el ajuste supervisado sobre GSM8K afecta a un modelo base Qwen 3.5 de ~2 B. Adecuado por su pequeño tamaño y por el etiquetado explícito del dataset de entrenamiento en el nombre.
- **Prototipado rápido de asistentes de resolución de problemas aritméticos**: con 1,9 B de parámetros cabe en una GPU de consumo y permite iterar sobre prompts y formatos de respuesta sin coste elevado.
- **Generación de cadenas de razonamiento para destilación**: puede emplearse para producir trazas de razonamiento paso a paso que luego se filtren y utilicen para entrenar modelos más pequeños, dado que el ajuste se orienta a problemas de matemáticas de primaria/secundaria.
- **Evaluación comparativa de técnicas de SFT**: al ser un experimento con identificador que incluye `s01c`, `medium` y `r4`, encaja en pipelines de comparación de configuraciones de entrenamiento (semillas, tamaños de dataset, hiperparámetros).
- **Banco de pruebas de cuantización y despliegue**: su tamaño permite probar cuantizaciones (aunque el autor no las publique, el usuario puede generarlas con llama.cpp o similar) y medir latencia en GPU de consumo.
- **Generación de datos sintéticos para fine-tuning de modelos matemáticos**: puede utilizarse como generador de problemas resueltos en inglés que luego se validen con un verificador simbólico antes de incorporarlos a un dataset mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en FP16/BF16, aproximadamente 3,8 GB solo para pesos (1,88 B × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 5 y 7 GB según longitud de contexto. En cuantización de 8 bits, ~2 GB; en 4 bits, ~1,2 GB.
- **GPU recomendadas**: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). Para cuantización 4 bits, cabe en GPUs de 4-6 GB (GTX 1650, RTX 3050).
- **Cabe en GPU de consumo**: sí, en la mayoría de modelos recientes con 6 GB o más.
- **Opciones de despliegue**: transformers (nativo), vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión). El tag `endpoints_compatible` sugiere compatibilidad directa con la Inference API de Hugging Face.
- **Latencia y throughput estimados**: no disponibles (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r4 | ~1,88 B | no disponible | no disponible | Hugging Face (0 descargas) | Ajuste SFT sobre Qwen 3.5 2B con GSM8K en inglés; sin evaluación publicada |
| Qwen 2.5 1.5B Instruct | 1,54 B | 32 768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base de referencia de tamaño similar, con licencia permisiva y evaluación publicada |
| Qwen 2.5 Math 1.5B | 1,54 B | 32 768 tokens | Apache 2.0 | Hugging Face | Especializado en matemáticas, con benchmarks publicados (GSM8K, MATH) |
| SmolLM2 1.7B Instruct | 1,71 B | 8 192 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva y evaluación pública |

La comparación con Qwen 2.5 y SmolLM2 se ofrece como referencia de categoría (modelos de ~1,5-2 B), no como equivalencia exacta, ya que la información sobre el modelo objeto de esta ficha es insuficiente para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- **Model card incompleta**: el README es la plantilla automática de Hugging Face sin rellenar; no hay información sobre sesgos, riesgos, uso previsto ni uso fuera de alcance.
- **Licencia no declarada**: no se especifica licencia, lo que impide determinar si el uso comercial está permitido. En la práctica, esto bloquea su adopción en producción sin contactar con el autor.
- **Sin evaluación publicada**: no hay resultados de benchmarks, por lo que no se puede afirmar que el ajuste mejore al modelo base en GSM8K ni en ninguna otra tarea.
- **Idioma**: el ajuste se realizó sobre GSM8K en inglés; es probable que el rendimiento en castellano u otros idiomas sea inferior al del modelo base, aunque no hay datos que lo confirmen.
- **Riesgo de alucinación**: como todo modelo de ~2 B ajustado por SFT, es propenso a generar cadenas de razonamiento plausibles pero incorrectas, especialmente en problemas aritméticos de varios pasos.
- **Contexto desconocido**: al no publicarse la longitud de contexto, no se puede garantizar el comportamiento en conversaciones largas o documentos extensos.
- **Trazabilidad**: el autor no documenta el modelo base exacto (versión concreta de Qwen 3.5), los hiperparámetros de entrenamiento ni el dataset filtrado, lo que dificulta la reproducibilidad.
- **Madurez**: 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r4
- Paper de TRL (referencia del framework de entrenamiento): no disponible en la información proporcionada
- Paper de GSM8K: no disponible en la información proporcionada
- Repositorio del modelo base Qwen 3.5: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible
