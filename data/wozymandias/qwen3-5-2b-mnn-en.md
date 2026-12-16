# wozymandias/Qwen3.5-2B-MNN-en

## Resumen

Qwen3.5-2B-MNN-en es un conjunto de ficheros complementarios (add-on) para el modelo taobao-mnn/Qwen3.5-2B-MNN, publicado por el usuario wozymandias. No es un modelo entrenado desde cero, sino una modificación de la cabeza de salida (output head) del modelo base Qwen/Qwen3.5-2B, recortada al vocabulario inglés (115.456 tokens de un vocabulario total no especificado) mediante la técnica VocabTrim (arXiv 2506.22694). El objetivo es acelerar la decodificación en dispositivos móviles Android dentro de la aplicación VIdim, una app offline que describe el entorno a personas ciegas o con baja visión.

La relevancia de este repositorio es práctica y muy específica: demuestra que recortar la capa de logits a un subconjunto de tokens reduce el coste computacional en hardware móvil de gama baja. Según el autor, en un Galaxy Note 8 (GPU Mali-G71, MNN 3.6.2 con parches de VIdim) la velocidad de decodificación pasó de 11,0 a 12,6 tokens por segundo y el proceso consumió 140 MB menos de RAM, manteniendo una salida greedy idéntica a la del modelo completo en sus pruebas.

El repositorio ocupa 0,3 GB e incluye tres ficheros: el grafo `llm.mnn`, la cabeza recortada `lmhead_en.bin` (cuantizada a 4 bits con HQQ, grupo 64 y escalas fp16) y el mapa de vocabulario `vocab_map.bin`. La licencia es Apache 2.0, heredada del modelo base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B); este repositorio solo aporta la cabeza de salida recortada y el grafo MNN |
| Parametros totales | 2B (modelo base Qwen3.5-2B); parametros de la cabeza recortada: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cabeza de salida en 4 bits (HQQ, group 64, escalas fp16); cuantizacion del resto del modelo: no disponible |
| Idiomas soportados | Ingles (vocabulario recortado a 115.456 tokens de texto en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (`llm.mnn`, `llm.mnn.weight`, `lmhead_en.bin`, `vocab_map.bin`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un transformer de 2.000 millones de parámetros desarrollado por el equipo Qwen. Este repositorio no reentrena el modelo: sustituye la proyección final a vocabulario por una cabeza recortada que calcula logits únicamente para los 115.456 tokens que cubren texto en inglés, siguiendo el método VocabTrim descrito en arXiv 2506.22694. La cabeza recortada está cuantizada a 4 bits con HQQ (grupo 64, escalas en fp16) y se concatena al fichero de pesos del modelo base mediante `cat lmhead_en.bin >> llm.mnn.weight`.

El grafo `llm.mnn` está adaptado para leer esa cabeza recortada y el fichero `vocab_map.bin` contiene el identificador int32 de cada token recortado en orden, de modo que el muestreador pueda mapear los logits reducidos a tokens reales. El autor advierte que los ficheros solo encajan con la revisión concreta del modelo base indicada en la tabla de compatibilidad (commit `77cc78a9ec864f0a7067a4458c181a9c7c0f0378` de taobao-mnn/Qwen3.5-2B-MNN, repack de noviembre de 2026 con `tokenizer.mtok`, sobre MNN 3.6.2 `b0239771` con parches de VIdim). El muestreador basado en `vocab_map` requiere esos parches de MNN de VIdim. No se dispone de información sobre datos de entrenamiento, RLHF o DPO adicionales, ya que este repositorio no realiza entrenamiento.

## Capacidades

- Generación de texto en inglés mediante el modelo base Qwen3.5-2B, con decodificación greedy idéntica al modelo completo según las pruebas del autor.
- Descripción de escenas y del entorno para personas ciegas o con baja visión, a través de la aplicación VIdim (etiqueta vision-language en el repositorio).
- Inferencia offline en dispositivos Android mediante el runtime MNN.
- Decodificación acelerada en hardware móvil de gama baja gracias al recorte de vocabulario y a la cabeza cuantizada a 4 bits.
- Capacidades de tool calling, agentes, razonamiento multi-paso o multilingüismo: no disponibles en la información proporcionada (el recorte de vocabulario limita la salida a inglés).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Descripción de escenas para accesibilidad: la aplicación VIdim usa este modelo para convertir la salida de la cámara en descripciones habladas para personas ciegas o con baja visión, funcionando completamente offline en Android.
- Inferencia en dispositivos móviles de gama baja: el recorte de vocabulario y la cuantización 4-bit de la cabeza permiten ejecutar un modelo de 2B en un Galaxy Note 8 (Mali-G71) a 12,6 tokens por segundo con 140 MB menos de RAM que el modelo completo.
- Asistentes de voz offline en inglés: integración en apps Android que necesiten generación de texto sin conexión y con presupuesto de memoria reducido.
- Prototipado de optimizaciones de vocabulario: el repositorio sirve como referencia reproducible (el script `tools/vocab_trim.py` del autor reproduce los ficheros de marzo byte a byte) para investigar técnicas de recorte de vocabulario en modelos pequeños.
- Evaluación de runtimes móviles: útil para comparar el rendimiento de MNN 3.6.2 con parches frente a otras configuraciones en tareas de decodificación de texto.
- Aplicaciones de lectura de texto en inglés en tiempo real: el modelo puede transcribir y describir texto visible en el entorno dentro de la misma app de accesibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado por el autor es la velocidad de decodificación en un Galaxy Note 8 (Mali-G71, MNN 3.6.2 con parches de VIdim): 11,0 tokens por segundo con el modelo completo frente a 12,6 tokens por segundo con la cabeza recortada, con 140 MB menos de RAM y salida greedy idéntica en sus pruebas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB y el autor reporta un ahorro de 140 MB de RAM respecto al modelo completo en un Galaxy Note 8.
- GPU recomendadas: el caso de uso principal es hardware móvil Android con GPU Mali-G71 (Galaxy Note 8); no se especifican GPU de escritorio.
- Compatibilidad con GPU de consumo: el modelo está empaquetado para MNN (móvil), no para CUDA; no hay datos sobre ejecución en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: runtime MNN 3.6.2 (commit `b0239771`) con parches de VIdim; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,6 tokens por segundo en Galaxy Note 8 con la cabeza recortada (11,0 tok/s con el modelo completo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-MNN-en (este repo) | 2B (base) | No disponible | 12,6 tok/s en Galaxy Note 8; salida greedy identica al completo | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| taobao-mnn/Qwen3.5-2B-MNN | 2B | No disponible | 11,0 tok/s en Galaxy Note 8 | No disponible en la informacion | Hugging Face (modelo base de este repo) |
| Qwen/Qwen3.5-2B | 2B | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo original de Qwen) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario está recortado a inglés (115.456 tokens): la salida en otros idiomas no está soportada y puede degradarse o fallar.
- Los ficheros solo son compatibles con la revisión concreta del modelo base indicada (commit `77cc78a9ec864f0a7067a4458c181a9c7c0f0378` de taobao-mnn/Qwen3.5-2B-MNN); usar otra revisión puede producir resultados incorrectos.
- El muestreador basado en `vocab_map.bin` requiere los parches de MNN de VIdim; sin ellos no funciona.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni mantenimiento demostrado.
- Riesgo de alucinación inherente al modelo base Qwen3.5-2B; no se han publicado evaluaciones de sesgo ni de seguridad para este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los parches de MNN de VIdim deben verificarse por separado antes de producción.
- No hay información sobre longitud de contexto, datos de entrenamiento ni cuantizaciones alternativas del modelo completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wozymandias/Qwen3.5-2B-MNN-en
- Modelo base MNN: https://huggingface.co/taobao-mnn/Qwen3.5-2B-MNN
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper VocabTrim: arXiv 2506.22694
