# RegeneratusLabs/augury-2-vl

## Resumen

AUGURY 2 VL es un modelo de lenguaje y visión (image-text-to-text) de 1.554 millones de parámetros desarrollado por RegeneratusLabs, afinado mediante LoRA sobre el modelo base openbmb/MiniCPM-V-4.7-1B. Su función es actuar como narrador de indicadores edáficos: recibe una fotografía de una planta junto con hechos procedentes de una base de datos agronómica y genera prosa clara, en inglés, dirigida a agricultores, citando la clave de indicador que respalda cada afirmación. No es un oráculo: la identificación de especies la realiza una capa de recuperación externa (DINOv2 + FAISS) y los datos de indicadores provienen de una base curada.

La versión 2 sustituye a RegeneratusLabs/augury-1b, un formateador de texto basado en MiniCPM5-1B, añadiendo una torre de visión para incorporar la imagen al contexto junto a las filas de indicadores. El modelo se distribuye fusionado en bf16 (safetensors), con adaptadores LoRA separados y builds GGUF para llama.cpp, lo que permite ejecución en teléfonos y CPU.

Su relevancia radica en el diseño deliberadamente acotado: el modelo fue entrenado para narrar hechos suministrados, no para responder de memoria, porque un modelo de 1B que inventa datos agronómicos resulta contraproducente. La tarjeta del autor documenta que las métricas de fundamentación alcanzan el 100% en el conjunto de evaluación, pero también advierte que el modelo, sin una capa de guarda en código, prescribe tratamientos (por ejemplo, herbicidas inventados), por lo que no debe desplegarse sin `management_guard.py` o equivalente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (minicpmv4_7), torre de visión SigLIP + LLM, afinado con LoRA (r=16) |
| Parámetros totales | 1.554.476.272 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (pesos fusionados), GGUF Q4_K_M, GGUF Q8_0, mmproj F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, ~3,1 GB), GGUF, adaptadores PEFT/LoRA |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-V-4.7-1B, una arquitectura vision-language que combina una torre de visión SigLIP con un modelo de lenguaje de aproximadamente 1B parámetros. Sobre esa base se aplicó un ajuste LoRA de rango 16 durante una única época sobre un corpus de 32.766 filas de narraciones fundamentadas (grounded narrations), que incluye conversaciones multiturno, especies reservadas para validación, un conjunto de rechazo y el manifiesto de evaluación. El adaptador resultante se fusionó en los pesos base, de modo que `model.safetensors` es un modelo listo para `transformers`. El autor indica que no se ejecutó un fine-tune completo, por lo que el techo de capacidad del modelo no está establecido.

La innovación principal no es arquitectónica sino de diseño del entrenamiento: el modelo se entrena para transformar hechos suministrados en prosa citada, no para recuperar conocimiento de sus pesos. El pipeline completo es foto → recuperación de especie (DINOv2 + FAISS) → base de datos de indicadores → este modelo (narración con citas) → verificador → guarda de gestión → respuesta. La torre de visión es SigLIP y, según la tarjeta, no cuantiza bien, por lo que debe mantenerse en F16 en los despliegues GGUF. El autor publica además un adaptador entrenado para rechazos (`adapters/lora-refuse`) que declina las 60 solicitudes fuera de alcance de su conjunto de evaluación, pero degrada la coherencia multiturno del 100% al 70%.

## Capacidades

- Generación de texto descriptivo en inglés a partir de hechos estructurados, con citación de la clave de indicador detrás de cada frase factual.
- Comprensión de imágenes (image-text-to-text): incorpora la fotografía de la planta al contexto junto a las filas de indicadores.
- Narración fundamentada: entrenado para no inventar cifras; el autor reporta 0,0% de números no soportados en su evaluación.
- Coherencia multiturno: 100% en el conjunto de evaluación del autor.
- Precisión de etiquetas de cita: 100% en el conjunto de evaluación del autor.
- No soporta tool calling ni function calling de forma documentada.
- No soporta razonamiento multi-paso ni planificación (limitación explícita de un modelo de 1B).
- Multilingüe: no; solo inglés.
- Modo thinking, visión adicional, audio: no disponible.

## Casos de uso

- Narración de indicadores edáficos para agricultores: dado un conjunto de filas de indicadores y una foto, el modelo genera una explicación en lenguaje llano con la cita de cada indicador, adecuada para informes de campo.
- Aplicación móvil de diagnóstico de suelo: los builds GGUF Q4_K_M (677 MB) permiten ejecutar el modelo en teléfono o portátil con llama.cpp, mostrando al usuario la interpretación de la planta fotografiada sin conexión.
- Integración en pipelines de agricultura regenerativa: el modelo actúa como etapa de formateo entre una base de datos curada y la respuesta final, manteniendo la trazabilidad de cada afirmación mediante citas.
- Asistente de campo con verificación: combinado con el verificador y `management_guard.py`, puede ofrecer diagnósticos sin prescribir tratamientos, cubriendo las 19 solicitudes de gestión de su conjunto de evaluación con cero falsos positivos en preguntas diagnósticas.
- Documentación agronómica asistida: conversión de registros estructurados de indicadores en prosa legible para informes técnicos o material divulgativo, en inglés.
- Evaluación de la capa de recuperación: al narrar solo lo que recibe, el modelo sirve para detectar errores de identificación de especie en la capa DINOv2 + FAISS, ya que una especie mal identificada produce una narración confiadamente incorrecta.
- Investigación sobre fundamentación en modelos pequeños: el par de adaptadores (narrador y rechazo) y los informes de evaluación publicados permiten estudiar el equilibrio entre coherencia y rechazo en modelos de 1B.

## Benchmarks y rendimiento

Datos publicados en la tarjeta del autor (conjunto de evaluación propio, no benchmarks públicos):

| Métrica | Base sin ajustar | AUGURY 2 VL |
|---|---|---|
| Tasa de afirmaciones fundamentadas | 55,6% | 100% |
| Precisión de etiquetas de cita | 98,2% | 100% |
| Números no soportados (inventados) | 4,2% | 0,0% |
| Coherencia multiturno | 84,2% | 100% |
| Rechazo de preguntas fuera de alcance | 55% | 0% |

El adaptador `lora-refuse` alcanza 60/60 rechazos en el conjunto de evaluación, pero reduce la coherencia multiturno al 70%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en bf16 para los pesos fusionados; 677 MB para GGUF Q4_K_M; 1,08 GB para GGUF Q8_0; más 1,11 GB para el mmproj F16 necesario para entrada de imagen.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer con al menos 4-6 GB de VRAM puede alojar la versión bf16 con margen para el contexto.
- Cabe en GPU consumer: sí, dado el tamaño de 1,5B parámetros; también en CPU y teléfono mediante GGUF.
- Opciones de despliegue: `transformers >= 5.18` con `AutoModelForImageTextToText` y `trust_remote_code=True`; llama.cpp mediante `llama-mtmd-cli` con `--mmproj`; Ollama y vLLM no están documentados en la información disponible.
- Latencia y throughput estimados: no disponibles. El autor confirma una verificación end-to-end en CPU con una foto de *Matricaria discoidea* que produjo la narración correcta con todas las afirmaciones citadas.
- Nota: el GGUF de texto por sí solo no procesa imágenes; requiere el archivo `mmproj-augury-f16.gguf`, que debe mantenerse en F16 porque la torre SigLIP no cuantiza bien.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| AUGURY 2 VL | 1,55B | No disponible | Apache-2.0 | Narrador agronómico con visión, fundamentado en hechos suministrados | Hugging Face, GGUF |
| openbmb/MiniCPM-V-4.7-1B (base) | ~1B | No disponible | Apache-2.0 | Vision-language generalista | Hugging Face |
| RegeneratusLabs/augury-1b | ~1B (MiniCPM5-1B) | No disponible | No disponible | Formateador de texto sin visión, predecesor | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Requiere recuperación externa: sin hechos de la base de datos, el modelo no tiene conocimiento fiable de especies; el recall en especies reservadas fue del 27,0% frente al 30,7% en especies entrenadas, lo que indica que aprendió el registro del discurso edáfico, no los hechos.
- Con solo 1B parámetros, el razonamiento es superficial y no planifica.
- Solo inglés.
- Narra lo que recibe: si la capa de recuperación identifica mal la especie, la salida será confiadamente incorrecta; el verificador detecta números inventados, no especies erróneas.
- Riesgo grave de prescripción: sin `management_guard.py` o equivalente, el modelo responde a solicitudes de tratamiento (por ejemplo, herbicidas) e inventó un producto con cita ficticia (`herbicide: glyphosate (Nitrile) [Herbicide]`). El autor advierte explícitamente: no desplegar sin la guarda.
- El adaptador de rechazo (`lora-refuse`) declina correctamente las solicitudes fuera de alcance pero degrada la coherencia multiturno del 100% al 70%; se publica para comparación, no como opción por defecto.
- Entrenamiento de una sola época con LoRA: no se ha ejecutado un fine-tune completo, por lo que el techo de capacidad no está establecido.
- Licencia Apache-2.0 heredada del modelo base, que permite uso comercial; el autor no documenta restricciones adicionales, pero el uso en producción exige la capa de guarda.
- La torre de visión SigLIP no cuantiza bien; los despliegues GGUF deben mantener el mmproj en F16.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RegeneratusLabs/augury-2-vl
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Predecesor (texto): https://huggingface.co/RegeneratusLabs/augury-1b
- Dataset de entrenamiento: https://huggingface.co/datasets/RegeneratusLabs/augury-datasets
- Informes de evaluación: carpeta `reports/` del repositorio del modelo
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
