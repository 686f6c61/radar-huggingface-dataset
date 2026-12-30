# Ninnix96/NemoChonk-Nano-95B-A7B-Preview-MTP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MTP-GGUF es un repositorio de cabezas de predicción multi-token (MTP) en formato GGUF, publicadas por el usuario Ninnix96, destinadas a acelerar la decodificación especulativa del modelo objetivo NemoChonk Nano 95B-A7B Preview de Mistral. El modelo base es un Mixture-of-Experts de 95.000 millones de parámetros totales con 7.000 millones activos (A7B), del que este repositorio no contiene los pesos completos, sino únicamente el bloque borrador de 27 tensores que propone tokens y delega la verificación en el modelo objetivo.

La relevancia de esta publicación radica en que ofrece tres variantes de cabeza MTP cuantizadas a IQ2_XXS (350M, 500M y 800M, con presupuestos aproximados de 342,0 MB, 497,7 MB y 796,5 MB en disco) que permiten ejecutar decodificación especulativa en hardware modesto, incluida una placa AMD BC-250 con streaming desde SSD. Las cabezas se derivan del GGUF BF16 de Unsloth y requieren una compilación de QuarkStar con soporte Vulkan y MTP para funcionar junto al objetivo UD-IQ2_XXS.

El repositorio tiene un tamaño total de 1,6 GB, no registra descargas ni likes en el momento de la consulta y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque borrador MTP (27 tensores) para un modelo objetivo Mixture-of-Experts; 512 expertos enrutados, router top-10 |
| Parametros totales | No disponible para la cabeza MTP (los sufijos 350M, 500M y 800M son presupuestos aproximados de archivo en MB decimales, no recuentos de parametros). El modelo objetivo se denomina 95B-A7B, dato no verificado |
| Parametros activos | 7B en el modelo objetivo segun su denominacion (no verificado) |
| Longitud de contexto | 262.144 tokens (valor usado en el ejemplo de ejecucion de la model card) |
| Tipos de cuantizacion | IQ2_XXS (bancos de expertos cuantizados a IQ2_XXS); el borrador fuente es BF16 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino cabezas de predicción multi-token (MTP) que actúan como borradores en un esquema de decodificación especulativa. Cada archivo incluye solo los 27 tensores del bloque borrador y depende del modelo objetivo para el tokenizador, los embeddings de tokens y la matriz de salida. QuarkStar comprimió el GGUF BF16 de borrador publicado por Unsloth, derivado a su vez de Mistral NemoChonk Nano Preview. Las tres variantes conservan los 512 expertos y el router top-10; el conversor poda canales de forma independiente en cada experto enrutado y cuantiza ambos bancos de expertos a IQ2_XXS. La versión de 350M además reajusta las proyecciones DOWN tras la poda.

Las variantes se diferencian por el número de canales por experto enrutado: 1.280 en la de 350M, 2.048 en la de 500M y 3.584 en la de 800M. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO para el modelo objetivo ni para las cabezas.

## Capacidades

- Decodificación especulativa: las cabezas proponen tokens que el modelo objetivo verifica, acelerando la generación autoregresiva.
- Predicción multi-token (MTP): cada cabeza genera propuestas de varios tokens por paso de borrador.
- Compatibilidad con el modelo objetivo NemoChonk Nano 95B-A7B Preview en cuantización UD-IQ2_XXS.
- Ejecución con streaming desde SSD y reparto entre dos placas (un coordinador con la cabeza MTP y un worker solo con el objetivo).
- Soporte de contexto largo: el ejemplo de la model card emplea `--ctx 262144`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas de estas cabezas.

## Casos de uso

- Aceleración de inferencia en hardware de gama baja: usar la cabeza de 350M junto al objetivo UD-IQ2_XXS con streaming desde SSD permite ejecutar un modelo MoE de gran tamaño en una única placa AMD BC-250, reservando más memoria para el objetivo.
- Despliegue distribuido en dos placas: repartir las capas 0-18 en el coordinador (con la cabeza MTP y `--mtp-draft 8`) y las capas 19 hasta la salida en el worker (solo con el objetivo) permite servir el modelo en clústeres de dos nodos modestos.
- Generación de código asistida: el ejemplo de la model card ejecuta una petición de función Python para fusionar dos listas ordenadas con `--temp 0` y 128 tokens de salida, escenario típico de autocompletado determinista.
- Ajuste de compromiso memoria/aceptación: elegir la cabeza de 500M mejora la aceptación en 1,48 puntos porcentuales respecto a la de 350M a cambio de unos 156 MB adicionales, útil cuando hay margen de memoria.
- Máxima aceptación en replay: la cabeza de 800M obtuvo la mayor tasa de aceptación (69,17%) en la evaluación con 28 prompts y 3.007 posiciones puntuadas, adecuada para entornos con memoria suficiente.
- Evaluación de técnicas de decodificación especulativa: el repositorio permite reproducir experimentos de aceptación y tiempo de borrador por fila (2,251-2,309 ms) sobre secuencias objetivo greedy.

## Benchmarks y rendimiento

| Cabeza | Tamano en disco | Canales por experto enrutado | Propuestas aceptadas | Tiempo de borrador por fila |
|---|---:|---:|---:|---:|
| 350M | 342,0 MB | 1.280 | 1.203 / 1.814 (66,32%) | 2,261 ms |
| 500M | 497,7 MB | 2.048 | 1.219 / 1.798 (67,80%) | 2,309 ms |
| 800M | 796,5 MB | 3.584 | 1.234 / 1.784 (69,17%) | 2,251 ms |

La comparación se realizó con una AMD BC-250, 28 prompts y 3.007 posiciones puntuadas de las mismas secuencias objetivo greedy. Una propuesta correcta de un token avanza el replay dos posiciones, por lo que el número de propuestas varía. Los tiempos de borrador incluyen la proyección de vocabulario y la selección de token, y excluyen la verificación del objetivo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para la cabeza MTP: 342,0 MB (350M), 497,7 MB (500M) u 796,5 MB (800M) en disco; la memoria residente depende de la implementación.
- VRAM del objetivo: no disponible en la información proporcionada; el ejemplo usa la cuantización UD-IQ2_XXS con streaming desde SSD.
- GPU recomendadas: el único hardware documentado es la AMD BC-250; no se especifican A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en una AMD BC-250 con streaming desde SSD y en configuraciones de dos placas.
- Opciones de despliegue: QuarkStar (`./q36 --vulkan --ssd-streaming`) con soporte MTP; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo de borrador por fila de 2,251-2,309 ms; la velocidad real de decodificación depende del prompt, la memoria disponible y las lecturas de SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MTP-GGUF (350M/500M/800M) | Cabeza MTP de 27 tensores; objetivo 95B-A7B | 262.144 tokens (ejemplo) | Aceptación 66,32-69,17% en replay | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Ninnix96) |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | Objetivo 95B-A7B (no verificado) | No disponible | No disponible | No disponible | Hugging Face (Unsloth) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Objetivo 95B-A7B (no verificado) | No disponible | No disponible | No disponible | Hugging Face (Mistral) |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría fuera de la familia NemoChonk.

## Limitaciones y advertencias

- Las cabezas MTP no son autónomas: requieren el modelo objetivo UD-IQ2_XXS y una compilación de QuarkStar con soporte Vulkan y MTP.
- Los sufijos 350M, 500M y 800M son presupuestos aproximados de archivo en MB decimales, no recuentos de parámetros; no deben usarse para inferir tamaño de pesos ni VRAM del objetivo.
- El alcance del recuento de parámetros del modelo objetivo no está verificado.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de idioma.
- La licencia es "other" (Mistral 5 Ecosystem Open-Weight License); las restricciones de uso comercial deben consultarse en el archivo LICENSE.md del repositorio.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el 30 de diciembre de 2026; no hay evidencia de uso en producción.
- Las variantes de 500M y 800M solo se evaluaron en replay de borrador y requieren más memoria.
- El rendimiento de decodificación depende del prompt, la memoria disponible y las lecturas de SSD; los tiempos de borrador excluyen la verificación del objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ninnix96/NemoChonk-Nano-95B-A7B-Preview-MTP-GGUF
- Modelo objetivo (Unsloth): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- GGUF BF16 de borrador fuente: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/230bd63684ec5070de38c6feecec8ce2767de429/mtp/mtp-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf
- Modelo original (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- QuarkStar: https://github.com/Ninnix/q36
- Checksums SHA-256: https://huggingface.co/Ninnix96/NemoChonk-Nano-95B-A7B-Preview-MTP-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/Ninnix96/NemoChonk-Nano-95B-A7B-Preview-MTP-GGUF/blob/main/LICENSE.md
