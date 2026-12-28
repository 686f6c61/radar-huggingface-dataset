# turkishai/magibu-melez-304m

## Resumen

MagibuMelez 304M es un modelo de lenguaje causal de 304 millones de parámetros desarrollado por el usuario turkishai (reempaquetado de los pesos originales de alibayram/magibu-melez-304m), orientado principalmente al turco con soporte parcial de inglés. Su rasgo distintivo es una arquitectura híbrida que combina 15 capas Mamba-3 con 3 capas de atención global (posiciones 5, 11 y 17) sobre un total de 18 capas, lo que permite mantener un estado recurrente de tamaño fijo en las capas Mamba y limitar el crecimiento de la caché KV a solo tres capas.

El modelo está pensado como pieza de investigación y experimentación educativa: la model card lo presenta explícitamente como un modelo pequeño para observar fenómenos como la repetición en la generación de narrativa, no como un asistente de propósito general. Se entrenó con 53,5 millones de tokens de datos mayoritariamente en turco (incluyendo datasets conversacionales, historias sintéticas y textos legales), seguido de un ajuste fino conversacional con el mismo objetivo de cross-entropy.

Es relevante ahora por su combinación poco común de Mamba-3 con atención global en un modelo de escala reducida, por su tokenizador Magibu4 de 204.800 tokens y por su licencia Apache 2.0, que permite uso comercial sin restricciones. Su despliegue requiere `trust_remote_code=True` porque la arquitectura `MagibuMelezForCausalLM` aún no está integrada en la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-3 / atención global (18 capas: 15 Mamba-3 + 3 global attention en capas 5, 11 y 17) |
| Parametros totales | 304.379.316 (embeddings: 157.286.400 con cabeza de salida atada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; las capas Mamba-3 mantienen estado fijo (4 × 256 × 256) y solo las 3 capas de atención acumulan caché KV |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; también hay exportación ONNX en los tags) |
| Idiomas soportados | Turco (principal) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también ONNX según tags del Hub); repo de 1,3 GB |

## Arquitectura y entrenamiento

El modelo usa `MagibuMelezForCausalLM`, una arquitectura híbrida de 18 capas: 15 bloques Mamba-3 (4 cabezas × 256, estado de dimensión 256, regla trapezoidal y estado rotatorio complejo, 3.746.828 parámetros por capa) y 3 bloques de atención global (4 cabezas de query, 1 cabeza KV, dimensión de cabeza 256, RoPE con θ = 1M, 1.966.592 parámetros por capa) situados en las posiciones 5, 11 y 17. La dimensión oculta es 768 con MLP de 2.048 (GeLU con compuerta). El tokenizador es Magibu4, con un vocabulario de 204.800 tokens.

El entrenamiento se hizo con pérdida estándar de next-token cross-entropy, con SGD plano para los embeddings (norma de gradiente por fila ≤ 1) y AdamW con calentamiento y decaimiento coseno para el resto. Se completaron los 1.635/1.635 pasos. Los datos sumaron 53.575.681 tokens con esta composición aproximada: bilge 47,5%, historias 10,3%, no_robots 6,4%, repetición 5,0%, doctor 4,3%, diálogo 3,5%, sintético turco 1,1%, legal 0,8%, sintético inglés 0,6%, identidad 0,2%. Tras el preentrenamiento se realizó un ajuste fino conversacional con la misma pérdida, en el que el cálculo de loss se restringe a las respuestas del modelo. El código de entrenamiento y preparación de datos está en el repositorio (`magibu_melez/`).

En inferencia, `generate()` usa caché: las capas Mamba mantienen un estado de tamaño constante y solo las 3 capas de atención global crecen. El prefill de las capas Mamba se calcula con su forma paralela O(L²). Se soporta batching con padding por la izquierda. El chat template es `<|turn>user\n…<turn|>\n<|turn>model\n`, con plantilla de sistema turca por defecto ("Sen Magibu'sun: …") insertada al inicio del primer turno del usuario salvo que se desactive o se sobrescriba.

## Capacidades

- Generación de texto conversacional en turco, con soporte limitado de inglés.
- Seguimiento de instrucciones básico mediante el chat template y el ajuste fino conversacional.
- Generación de historias breves y narrativa (la model card propone usarlo para estudiar la repetición en la continuación de narrativa).
- Capacidad de mantener contexto mediante el estado recurrente Mamba-3 combinado con atención global en tres capas.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (thinking), visión, audio ni capacidades multimodales.
- No se documenta uso multilingüe más allá de turco e inglés.

## Casos de uso

- Análisis de repetición en generación de texto: usar las primeras frases de historias del dataset BILGEM-AI/BILGE-Synthetic-Stories como prefijo y contar cuántas veces se repite una misma expresión en la continuación, tal como propone la model card.
- Experimentación educativa con arquitecturas híbridas: comparar el comportamiento de las capas Mamba-3 con las capas de atención global en tareas de memoria a corto plazo, dado que solo tres capas acumulan caché KV.
- Prototipado de chat en turco en entornos con presupuesto de cómputo mínimo: la ventana recurrente de Mamba-3 mantiene un estado fijo de 4×256×256, lo que reduce el coste de memoria frente a un transformer puro de tamaño similar.
- Investigación de tokenizadores de vocabulario grande: con 204.800 tokens en Magibu4, es útil para estudiar el efecto de un vocabulario amplio en modelos de ~300M de parámetros en turco.
- Generación de continuaciones narrativas breves en turco para demostraciones de blog o docencia, siempre con revisión humana por el riesgo de repetición y alucinación.
- Ajuste fino experimental sobre datos propios en turco (por ejemplo, dominio legal o sanitario, presentes en el corpus con 0,8% y 4,3% respectivamente), aprovechando la licencia Apache 2.0 y la disponibilidad del código de entrenamiento.

## Benchmarks y rendimiento

La model card no reporta benchmarks estándar (MMLU, HumanEval, GSM8K). Reporta pérdida en bits/byte sobre textos no vistos (100 por conjunto) y NLL por token en conversación:

| | tr_vikipedi | tr_tatoeba | tr_haber | en_vikipedi | sohbet_nll | sohbet_tr_nll | sohbet_sentetik_nll | sohbet_kimlik_nll |
|---|---|---|---|---|---|---|---|---|
| Inicio | 0.755 | 1.222 | 1.142 | 0.975 | 2.755 | 2.848 | 2.764 | 2.011 |
| Este modelo (paso 1.635) | 0.800 | 1.220 | 1.188 | 1.021 | 2.752 | 2.493 | 2.538 | 2.125 |

Como dato adicional, la model card muestra una generación cualitativa con el prefijo "Türkiye'nin başkenti" en decodificación greedy, donde el modelo produce una continuación incorrecta ("Ankara'da 1971 yılında..."). No hay comparación sistemática con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 304M de parámetros, en bfloat16 son unos 0,6 GB de pesos más la caché (estado fijo Mamba y caché KV de solo 3 capas). En todos los casos cabe holgadamente en GPUs de consumo actuales.
- GPU recomendadas: cualquier GPU de consumo con >2 GB de VRAM debería bastar en bfloat16; también es plausible ejecutar en CPU para pruebas de investigación, aunque no se publican tasas de rendimiento.
- Despliegue: la vía documentada es transformers 5.x con `trust_remote_code=True`. No se documenta soporte en vLLM, llama.cpp, Ollama o TGI; los tags del Hub mencionan exportación ONNX, pero no hay guía de despliegue publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Comentario |
|---|---|---|---|---|---|
| MagibuMelez 304M | 304M | Híbrida Mamba-3 + atención global | No disponible | Apache 2.0 | Modelo de investigación en turco/inglés |
| alibayram/magibu-melez-304m | 304M | Igual (origen de los pesos) | No disponible | Apache 2.0 | Versión original de referencia |
| Otros modelos turcos de escala ~300M | No disponible | No disponible | No disponible | No disponible | No hay datos en la información proporcionada |
| Modelos Mamba puros (p. ej., Mamba-130M/370M) | ~300M | Mamba selectivo | No disponible | Apache 2.0 (según origen) | Referencia conceptual; no hay métricas comparables publicadas aquí |

No se dispone de resultados de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- La model card lo describe como modelo pequeño de investigación; no está pensado para uso de producción como asistente general.
- Riesgo de repetición en generaciones largas (el propio autor propone medirla como experimento); en el ejemplo cualitativo la respuesta a "Türkiye'nin başkenti" no es correcta ni fiel.
- Riesgo de alucinación alto a esta escala de parámetros y con solo 53,5M de tokens de entrenamiento.
- Cobertura de idiomas muy limitada: turco como idioma principal e inglés parcial; no se documenta rendimiento en castellano ni otros idiomas.
- El modelo no tiene un benchmark público que valide su calidad frente a alternativas; las métricas publicadas son pérdida en bits/byte y NLL, no tareas estandarizadas.
- Requiere `trust_remote_code=True`, lo que ejecuta código personalizado del repositorio (`modeling_magibu_melez.py`); auditar ese código antes de desplegarlo en entornos sensibles.
- La plantilla de chat inserta por defecto un mensaje de sistema en turco; si tu aplicación requiere control total del prompt, desactívalo o sustitúyelo explícitamente.
- Licencia Apache 2.0 permite uso comercial, pero la model card solicita citar el trabajo original (alibayram/magibu-melez-304m) en lugar de esta copia.
- La longitud máxima de contexto no está documentada; no asumir ventanas largas sin probar.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/turkishai/magibu-melez-304m
- Modelo original: https://huggingface.co/alibayram/magibu-melez-304m
- Revisión de origen de los pesos: https://huggingface.co/alibayram/magibu-melez-304m/tree/de8c6240f5965e703abbef3962860f9fc24313f9
- Tarjeta de experimento (blog): https://turkishai-blog.static.hf.space/kartlar/magibu-melez-304m.html
- Tarjeta de experimento, sección de prueba: https://turkishai-blog.static.hf.space/kartlar/magibu-melez-304m.html#dene
- Entrada de blog relacionada: https://turkishai-blog.static.hf.space/posts/turkish-ai-topluluk.html
- Lista de modelos del autor: https://turkishai-blog.static.hf.space/modeller.html
- Dataset de historias sintéticas: https://huggingface.co/datasets/BILGEM-AI/BILGE-Synthetic-Stories
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
