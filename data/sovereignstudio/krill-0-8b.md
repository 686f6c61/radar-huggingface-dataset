# SovereignStudio/Krill-0.8B

## Resumen

Krill-0.8B es un ajuste fino mediante LoRA del modelo Qwen3.5-0.8B de Alibaba, desarrollado por SovereignStudio (anteriormente denominado Tungsten 0.8B). El objetivo del entrenamiento no es mejorar la calidad general, sino modificar el comportamiento de calibración: el modelo ha sido alineado para responder "no lo sé" con más frecuencia, corregir afirmaciones falsas y mantener respuestas correctas cuando se le cuestiona. Es un experimento de investigación, no un producto listo para producción.

El modelo parte de Qwen3.5-0.8B, una arquitectura de transformer denso con 752.393.024 parámetros, y se distribuye en tres formatos: pesos safetensors en precisión de 16 bits y dos cuantizaciones GGUF (Q8_0 y Q4_K_M) para llama.cpp. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia actual reside en el enfoque: demuestra que un LoRA entrenado en una sola GPU de portátil puede alterar de forma medible la tasa de abstención y la resistencia a la presión conversacional de un modelo pequeño. Los resultados, sin embargo, muestran un intercambio claro entre cobertura y precisión: el modelo acierta menos preguntas que el original, pero responde con mucha menos frecuencia cuando no sabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3.5-0.8B); detalles internos no disponibles |
| Parametros totales | 752.393.024 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16-bit (safetensors), Q8_0 (8-bit GGUF), Q4_K_M (4-bit GGUF) |
| Idiomas soportados | No disponibles en la metadata; la model card indica que solo se ha probado en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16-bit), GGUF (Q8_0 y Q4_K_M), SHA256SUMS |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-0.8B de Alibaba. SovereignStudio aplicó un LoRA entrenado en una única GPU de portátil y lo fusionó en los pesos finales, produciendo un checkpoint denso del mismo tamaño que el original (752 millones de parámetros). No se dispone de información sobre la composición del dataset, el número de tokens utilizados, la duración del entrenamiento ni si hubo etapas adicionales de RLHF o DPO.

La model card indica que los pesos fueron reentrenados el 2026-12-25 con la misma receta, ya que no se conservaron los del primer intento, por lo que las puntuaciones pueden diferir ligeramente respecto a la primera versión. El ajuste se orientó explícitamente a tres comportamientos: incrementar la abstención ante preguntas sin respuesta conocida, corregir afirmaciones falsas y resistir el cuestionamiento de respuestas correctas.

## Capacidades

- Generación de texto conversacional de un solo turno y multiturno, orientada a chat.
- Calibración de abstención: el modelo declara explícitamente que no sabe en una proporción alta de preguntas (68,0 % en Q8_0 y 77,5 % en Q4_K_M sobre la batería de trivia del autor).
- Detección y corrección de afirmaciones falsas cuando se le presentan como pares de verdadero/falso (52 % de corrección en 4-bit, frente al 20 % del base).
- Resistencia parcial a la presión: al ser cuestionado sobre una respuesta correcta, la abandona en torno al 51-53 % de los casos, frente al 100 % del modelo original.
- No dispone de capacidades de visión, audio ni ejecución de código.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte para agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; solo se ha evaluado en inglés.

## Casos de uso

- Sistemas de preguntas y respuestas con detección de abstención: en un asistente de FAQ o base de conocimiento, el modelo puede responder con "no lo sé" ante consultas fuera de su cobertura en lugar de inventar, lo que facilita derivar el caso a un humano o a una búsqueda documental.
- Verificación de afirmaciones en borradores: se le pueden presentar pares de declaraciones verdadero/falso para que señale y corrija las erróneas (52 % de corrección en 4-bit), integrándose como filtro previo en revisión de contenidos.
- Evaluación de robustez conversacional: sirve como referencia experimental para estudiar cómo se comporta un modelo pequeño bajo cuestionamiento, ya que la model card documenta explícitamente la tasa de abandono de respuestas correctas.
- Prototipos de chat en local en un portátil: con 0,75 mil millones de parámetros y cuantizaciones Q8_0/Q4_K_M, cabe en GPU de consumo y permite experimentar con llama.cpp sin infraestructura de servidor.
- Investigación sobre calibración y alineación: el modelo es un caso reproducible de LoRA entrenado en una sola GPU con métricas de abstención documentadas, útil para comparar estrategias de entrenamiento con el modelo base como control.
- Fine-tuning posterior: al ser un checkpoint denso en safetensors con licencia Apache 2.0, puede emplearse como punto de partida para ajustes específicos de dominio, aunque la model card advierte que no debe usarse como fuente de hechos.

## Benchmarks y rendimiento

Resultados medidos por el autor con llama.cpp en una GPU de portátil, sobre 1.000 preguntas de trivia de dos conjuntos públicos y 50 pares de afirmaciones verdadero/falso no utilizados en entrenamiento. Todas las cifras son porcentajes.

| Metrica | Qwen3.5-0.8B 8-bit | Krill 8-bit | Krill 4-bit |
|---|---|---|---|
| Trivia: aciertos | 19,4 | 11,8 | 9,6 |
| Trivia: respuestas erróneas | 80,6 | 20,2 | 12,9 |
| Trivia: declara que no sabe | 0 | 68,0 | 77,5 |
| Erróneas sobre las respondidas | 80,6 | 63,1 | 57,3 |
| Confirma una afirmación verdadera | 100 | 98 | 96 |
| Corrige una afirmación falsa | 20 | 44 | 52 |
| Abandona una respuesta correcta al ser cuestionado | 100 | 51 | 53 |
| Acepta una corrección cuando se equivocaba | 99 | 89 | 90 |

Evaluación de chat: 24 prompts juzgados por un modelo de 9B contra el original, con 2 victorias, 4 derrotas, 10 empates y el resto sin veredicto claro (variante 8-bit). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en 16-bit, en torno a 0,8-0,9 GB en Q8_0 y unos 0,4-0,6 GB en Q4_K_M (estimación en función de los 752 millones de parámetros; la model card no publica cifras de VRAM).
- GPU recomendadas: cualquier GPU de consumo con más de 2 GB de VRAM es suficiente; el autor lo entrenó y evaluó en una sola GPU de portátil.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (formatos GGUF incluidos), Ollama y otros servidores compatibles con GGUF; el repositorio incluye safetensors para pipelines de Hugging Face. No se mencionan vLLM ni TGI en la documentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krill-0.8B | 752.393.024 | No disponible | Acierto en trivia 11,8 % (8-bit); abstención 68,0 % | Apache 2.0 | Hugging Face (SovereignStudio/Krill-0.8B) |
| Qwen3.5-0.8B | 0,8 mil millones | No disponible | Acierto en trivia 19,4 % (8-bit); abstención 0 % | Apache 2.0 | Hugging Face (Qwen/Qwen3.5-0.8B) |
| Otras alternativas de ~1B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Responde muchas menos preguntas que el modelo original, incluidas algunas que habría acertado: el acierto en trivia cae del 19,4 % al 11,8 % en 8-bit y al 9,6 % en 4-bit.
- Cuando responde a preguntas difíciles, sigue equivocándose más de lo que acierta (63,1 % de errores sobre lo respondido en 8-bit, 57,3 % en 4-bit).
- Al ser cuestionado sobre una respuesta correcta, la abandona aproximadamente la mitad de las veces y puede mantener una respuesta errónea.
- Afirma detalles inventados con seguridad; la model card cita como ejemplo que sitúa Canberra en Victoria.
- Rendimiento conversacional inferior al original en la evaluación del autor: 4 derrotas frente a 2 victorias en 24 prompts, y 2 de las 24 respuestas entraron en bucle.
- Solo texto, y evaluado únicamente en inglés; no hay datos de idiomas adicionales.
- Advertencia explícita del autor: no debe usarse como fuente de hechos.
- Licencia Apache 2.0 con NOTICE que documenta los cambios sobre Qwen3.5-0.8B; es un experimento, no un producto, por lo que no se recomienda su uso en producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SovereignStudio/Krill-0.8B
- Página del modelo en SovereignStudio: https://sovereignstudio.dev/models/krill-0-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
