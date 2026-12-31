# oneiron-dev/Qwen3-32B-DFlash-EXL3

## Resumen

Qwen3-32B-DFlash-EXL3 es un modelo borrador (*drafter*) para decodificación especulativa, desarrollado por oneiron-dev a partir de Qwen/Qwen3-32B. Se trata de una versión cuantizada en EXL3 a 3,0 bits por parámetro (bpw) de un drafter DFlash en BF16, publicada para su uso con ExLlamaV3 1.7.6 o superior. Su función no es generar respuestas finales, sino proponer hasta 7 tokens por paso que el modelo objetivo (Qwen3 32B en EXL3) verifica en una única pasada.

La relevancia del modelo radica en su eficiencia: en una NVIDIA GeForce RTX 5090 y sobre 80 prompts de IFEval con decodificación voraz, eleva la tasa de Qwen3 32B en EXL3 de 63,91 a 116,57 tokens por segundo (factor 1,824), con un pico de 18.005,9 MiB de memoria GPU asignada entre objetivo, drafter y cachés. Además, supera al drafter BF16 original en velocidad (1,160x) con menor memoria pico.

El modelo está orientado a despliegues de un único usuario en ExLlamaV3 y no está pensado para servir en lote (*batched serving*). Su licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors para la librería exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de decodificación especulativa (drafter DFlash) derivado de Qwen/Qwen3-32B |
| Parametros totales | 482.438.400 (metadatos del Hub para el drafter; el modelo objetivo Qwen3 32B tiene 32B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (la prueba de referencia usó un contexto de caché de 4096 tokens con `-cs 4096` y hasta 128 tokens nuevos) |
| Tipos de cuantizacion | EXL3 a 3,0 bpw |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería exllamav3) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash para decodificación especulativa, convertido de BF16 a EXL3 a 3,0 bpw y derivado de Qwen/Qwen3-32B (`base_model_relation: drafter`). Opera proponiendo hasta 7 tokens por paso (`-ndt 7`), que el modelo objetivo verifica en una sola pasada conservando únicamente los tokens aceptados. La longitud media de aceptación (tau) medida es de 2,214 tokens por paso de verificación con el drafter EXL3 y 2,223 con el drafter BF16.

No se dispone de información detallada sobre la composición del dataset de entrenamiento, el número de tokens utilizados ni sobre el uso de técnicas de alineamiento como RLHF o DPO. El autor indica únicamente que se trata de una conversión de un drafter DFlash preexistente en BF16, sin describir el proceso de entrenamiento original. La única innovación técnica documentada es la cuantización EXL3 a 3,0 bpw con soporte nativo en ExLlamaV3 1.7.6, que reduce el consumo de memoria frente al drafter BF16 mejorando además la velocidad.

## Capacidades

- Decodificación especulativa como drafter de Qwen/Qwen3-32B en ExLlamaV3 1.7.6 o superior.
- Propuesta de hasta 7 tokens por paso de verificación, con aceptación media de 2,214 tokens por paso.
- Generación de texto en inglés (pipeline `text-generation`).
- Integración con el objetivo EXL3 turboderp/Qwen3-32B-exl3 (rama `4.0bpw`) documentado por el autor; otras builds no están probadas.
- Soporte de muestreo greedy (top-k 1) y parámetros de control como `-ndt` (profundidad del draft), `-cs` (contexto de caché) y `-maxr` (tokens nuevos máximos).
- No es un modelo autónomo: requiere el modelo objetivo Qwen3 32B para producir texto final.
- No incorpora capacidades de visión, audio, tool calling ni agentes documentadas en la información disponible.

## Casos de uso

- Inferencia interactiva de un solo usuario con Qwen3 32B en EXL3: el drafter acelera la decodificación de 63,91 a 116,57 tok/s en una RTX 5090, por lo que resulta adecuado para asistentes de chat locales con prompts individuales.
- Despliegue local en GPU de gama alta para experimentación: con un pico de 18.005,9 MiB entre objetivo, drafter y cachés, encaja en tarjetas de 24 GB o más, como la RTX 5090, para pruebas de latencia en escritorio.
- Evaluación de instrucciones (*instruction following*): el autor validó el modelo con los 80 prompts de IFEval, por lo que es útil para medir el rendimiento de generación con restricciones formales en un servidor local.
- Escenarios de contexto moderado (hasta 4096 tokens de caché): la configuración de referencia (`-cs 4096 -maxr 128`) sirve para explicaciones técnicas y respuestas de hasta 128 tokens en un chat con historial corto.
- Comparación de drafters en pipelines de ingeniería: el repositorio permite reproducir la comparación frente al drafter BF16 (1,160x de velocidad y menor memoria pico) para elegir la configuración de decodificación especulativa.
- Investigación sobre cuantización de drafters: el modelo es un caso de estudio de conversión BF16 a EXL3 a 3,0 bpw con impacto medido en aceptación (144/160 filas greedy idénticas a decodificación simple frente a 140/160 del BF16), útil para estudiar el compromiso entre compresión y fidelidad.
- Prototipos de generación de código o texto técnico en local con Qwen3 32B: el ejemplo incluido resuelve una explicación sobre *coalescing* de memoria GPU y *bank conflicts*, un escenario típico de consultas técnicas individuales donde la latencia importa.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados independientemente), decodificación voraz en una NVIDIA GeForce RTX 5090 con ExLlamaV3 1.7.6, 80 prompts de IFEval, profundidad de draft 7 y hasta 128 tokens nuevos:

| Metrica | Valor |
|---|---|
| Tasa de decodificación agrupada con drafter EXL3 3,0 bpw | 116,57 tok/s |
| Tasa con EXL3 Qwen3 32B sin drafter | 63,91 tok/s |
| Aceleración frente a EXL3 simple | 1,824x (IC 95 % emparejado [1,731, 1,927]) |
| Aceleración frente a drafter BF16 | 1,160x |
| Memoria GPU pico (objetivo + drafter + cachés) | 18.005,9 MiB |
| Longitud de aceptación tau (EXL3 drafter) | 2,214 tokens/paso |
| Longitud de aceptación tau (drafter BF16) | 2,223 tokens/paso |
| Filas greedy idénticas a decodificación EXL3 simple | 144/160 (drafter EXL3) frente a 140/160 (BF16) |
| Filas greedy idénticas al drafter BF16 | 146/160 |

## Requisitos de hardware

- VRAM estimada: 18.005,9 MiB de memoria GPU asignada en pico (objetivo EXL3, drafter EXL3 3,0 bpw y cachés), más el espacio adicional para el contexto propio del usuario.
- GPU recomendada: NVIDIA GeForce RTX 5090 (configuración medida por el autor); se requiere una tarjeta con al menos 18005,9 MiB libres más el contexto.
- Cabe en GPU de consumo con 24 GB o más (RTX 4090, RTX 5090); no se dispone de datos para tarjetas de menor VRAM.
- Opciones de despliegue: ExLlamaV3 1.7.6 o superior, con el ejemplo `exllamav3/examples/chat.py` y el archivo `requirements_examples.txt`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 116,57 tok/s agrupados sin prefill en decodificación greedy con un solo usuario; el autor advierte que no es adecuado para *batched serving*.
- Configuración de referencia: objetivo en `./Qwen3-32B-exl3` y drafter en `./Qwen3-32B-DFlash-EXL3`, con `-ndt 7 -cs 4096 -mode qwen35 -topk 1 -maxr 128 -tps`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-DFlash-EXL3 | 482,4 M (drafter) | No disponible | 116,57 tok/s con Qwen3 32B EXL3 en RTX 5090 | Apache 2.0 | Hugging Face (repo del autor) |
| Drafter DFlash en BF16 | No disponible | No disponible | 1,160x más lento que el EXL3; 140/160 filas idénticas | No disponible | No disponible (origen de la conversión) |
| Qwen/Qwen3-32B (objetivo) | 32B | No disponible | 63,91 tok/s en EXL3 sin drafter (configuración del autor) | Apache 2.0 (según el base_model) | Hugging Face |
| turboderp/Qwen3-32B-exl3 (rama 4.0bpw) | 32B (cuantizado 4,0 bpw) | No disponible | Objetivo de la medición, no drafter | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es un drafter, no un modelo autónomo: necesita Qwen/Qwen3-32B y ExLlamaV3 1.7.6 o superior con soporte DFlash nativo; no funciona en otros motores documentados.
- Solo se ha probado con la build EXL3 turboderp/Qwen3-32B-exl3 (rama `4.0bpw`); otras builds de Qwen3 32B no están validadas.
- Diseñado para un único usuario: el autor recomienda no usarlo en *batched serving*, donde la decodificación simple puede ser más rápida.
- La salida puede diferir de la decodificación simple del mismo objetivo: el lanzamiento se aceptó con una regla relativa frente al drafter BF16 (144/160 filas greedy idénticas a EXL3 simple, 16 filas distintas), no con una prueba de exactitud.
- Idiomas: solo inglés (`en`) declarado, aunque el objetivo Qwen3 32B es multilingüe; el drafter puede degradar el rendimiento en otros idiomas.
- Longitud de contexto no especificada; las mediciones se hicieron con caché de 4096 tokens y hasta 128 tokens nuevos.
- Riesgo de alucinación no evaluado en los datos disponibles; los benchmarks se limitan a tasa de decodificación y aceptación, no a calidad de las respuestas.
- Licencia Apache 2.0: permite uso comercial del drafter, pero las licencias y condiciones del objetivo (Qwen3 32B y la build EXL3) deben verificarse por separado.
- Los resultados son declarados por el autor, marcados como no verificados en el model-index, y la tasa de aceptación depende del muestreo (top-k 1 en las pruebas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-32B-DFlash-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Objetivo EXL3 emparejado: https://huggingface.co/turboderp/Qwen3-32B-exl3/tree/4.0bpw
- Datos de lanzamiento: https://huggingface.co/oneiron-dev/Qwen3-32B-DFlash-EXL3/resolve/main/oneiron-release.json
- Dataset de evaluación: https://huggingface.co/datasets/google/IFEval
