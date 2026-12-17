# Tileward-Inc/Tileward-sarvam-105b-1711-TWX3

## Resumen

Tileward-sarvam-105b-1711-TWX3 es una versión cuantizada y comprimida del modelo Sarvam-105B (sarvamai/sarvam-105b-1711-bf16), desarrollado originalmente por Sarvam AI. Tileward aplica su esquema de compresión propietario TWX3 para reducir el peso en disco de 212,1 GB (bf16 original) a 52,2 GB, lo que supone un 75 % menos que el original y un 19 % menos que la cuantización de 4 bits publicada por el propio Sarvam AI.

El modelo está orientado a generación de texto y mantiene un rendimiento cercano al original: 77,7 en MMLU (5-shot) frente a 78,3 del bf16 y 78,1 de la versión 4-bit de Sarvam, y 60,0 en MMLU-Indic (10 idiomas) frente a 60,3 y 59,7 respectivamente. La reducción de tamaño permite cargar 12,4 GiB por tarjeta en una configuración de cuatro RTX PRO 6000 y amplía la caché de tokens a 4.059.584 en esa misma configuración.

Es relevante porque demuestra que es posible comprimir un modelo de 105B parámetros por debajo de los 53 GB manteniendo precisión dentro de un punto porcentual en MMLU y medio punto en idiomas indios, con implicaciones directas para el despliegue en infraestructura de gama alta pero no de centro de datos masivo. Los pesos no están publicados en Hugging Face: se distribuyen bajo petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Sarvam-105B; detalles no disponibles) |
| Parametros totales | 105B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona evaluación a 126.976 tokens) |
| Tipos de cuantizacion | TWX3 (esquema propietario de Tileward); modelo base en bf16 |
| Idiomas soportados | no disponible en la ficha; la model card reporta evaluación en 10 idiomas indios |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos no publicados en Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base sarvamai/sarvam-105b-1711-bf16 de Sarvam AI, del que esta ficha no proporciona detalles estructurales (tipo de atención, número de capas, composición del dataset de entrenamiento ni si hubo RLHF/DPO). Tileward no ha reentrenado el modelo: aplica una compresión cuantizada sobre los pesos bf16 originales mediante su método TWX3, que reduce el tamaño en disco a 52,2 GB.

Los datos comparativos publicados por Tileward indican que la compresión preserva el comportamiento funcional del modelo base: en 600 llamadas a herramientas con el modo de razonamiento desactivado, TWX3 acierta 600 (igual que el original y que la versión 4-bit de Sarvam); con razonamiento activado acierta 581 frente a 590 del original y 591 de la versión 4-bit. En la tarea de recuperación de passkeys a 126.976 tokens encuentra 20 de 20, igual que las otras dos versiones. La tasa de hechos inventados al redactar documentos es del 1,1 % frente al 1,9 % del original y el 1,0 % de la versión 4-bit. La divergencia respecto a las respuestas del original en 220 prompts es del 10,2 %, prácticamente idéntica al 10,3 % de la versión 4-bit de Sarvam.

## Capacidades

- Generación de texto en el dominio general, con MMLU (5-shot) de 77,7.
- Soporte multilingüe evaluado en 10 idiomas indios (MMLU-Indic de 60,0).
- Llamada a herramientas (tool calling / function calling): 600 aciertos de 600 con razonamiento desactivado y 581 de 600 con razonamiento activado.
- Modo de razonamiento (thinking) activable y desactivable, según las métricas comparativas publicadas.
- Manejo de contextos largos: recuperación verificada de 20 de 20 passkeys a 126.976 tokens.
- Redacción de documentos con baja tasa de fabricación de hechos (1,1 %).
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explícita en la información proporcionada.

## Casos de uso

- Atención al cliente multilingüe en India: el modelo mantiene 60,0 en MMLU-Indic sobre 10 idiomas indios, lo que permite atender consultas en lenguas regionales con una única instancia y sin modelos auxiliares de traducción.
- Despliegue en infraestructura de cuatro GPU de gama alta: con 12,4 GiB por tarjeta en cuatro RTX PRO 6000 y una caché de 4.059.584 tokens, es adecuado para servir cargas concurrentes de contexto largo en un nodo único.
- Procesamiento de documentos extensos: la recuperación verificada de 20 de 20 passkeys a 126.976 tokens y una tasa de fabricación de hechos del 1,1 % lo hacen apto para extracción y resumen de contratos, informes o expedientes largos.
- Pipelines de agentes con herramientas: los 600 aciertos de 600 en tool calling con razonamiento desactivado permiten integrarlo en flujos de automatización que invocan APIs externas de forma fiable.
- Asistentes con modo de razonamiento conmutable: la diferencia entre 600/600 (sin razonamiento) y 581/600 (con razonamiento) permite elegir entre latencia baja y mayor profundidad según la tarea.
- Evaluación comparativa de técnicas de cuantización: al estar disponible bajo petición y con métricas publicadas frente al bf16 y al 4-bit de Sarvam, sirve como referencia para investigar el impacto de la compresión en modelos de 105B.
- Sustitución de la versión 4-bit de Sarvam en entornos con VRAM limitada: 52,2 GB frente a 64,6 GB libera 12,4 GB de disco y reduce la carga por tarjeta de 15,3 GiB a 12,4 GiB.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Modelo | Tamano en disco | MMLU (5-shot) | MMLU-Indic (10 idiomas) |
|---|---|---|---|
| Sarvam-105B (bf16 original) | 212,1 GB | 78,3 | 60,3 |
| Sarvam 4-bit | 64,6 GB | 78,1 | 59,7 |
| Tileward Sarvam-105B TWX3 | 52,2 GB | 77,7 | 60,0 |

Métricas funcionales comparativas (una sesión en cuatro RTX PRO 6000):

| Metrica | Sarvam-105B | Sarvam 4-bit | TWX3 |
|---|---|---|---|
| Hechos inventados al redactar (menor es mejor) | 1,9 % | 1,0 % | 1,1 % |
| Tool calls correctos de 600, sin razonamiento | 600 | 600 | 600 |
| Tool calls correctos de 600, con razonamiento | 590 | 591 | 581 |
| Passkeys recuperados a 126.976 tokens, de 20 | 20 | 20 | 20 |
| Siguiente palabra del original cambiada (220 prompts) | 6,8 % (repetido) | 10,3 % | 10,2 % |
| Cargado por tarjeta | 49,5 GiB | 15,3 GiB | 12,4 GiB |
| Tokens en caché en cuatro tarjetas | 1.867.776 | 3.826.560 | 4.059.584 |

## Requisitos de hardware

- VRAM estimada: 12,4 GiB por tarjeta en una configuración de cuatro RTX PRO 6000 (49,6 GiB en total para los pesos).
- GPU recomendadas: RTX PRO 6000 en configuración de cuatro unidades, según las mediciones publicadas por el autor.
- Cabe en GPU de consumo: no disponible; el tamaño total de 52,2 GB excede la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: no disponible (no se especifican vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.
- Capacidad de caché: 4.059.584 tokens en cuatro tarjetas, frente a 3.826.560 de la versión 4-bit de Sarvam y 1.867.776 del original.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | MMLU (5-shot) | MMLU-Indic | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sarvam-105B (bf16) | 105B | 212,1 GB | 78,3 | 60,3 | Apache-2.0 | Público en Hugging Face |
| Sarvam 4-bit | 105B | 64,6 GB | 78,1 | 59,7 | Apache-2.0 | Público en Hugging Face |
| Tileward Sarvam-105B TWX3 | 105B | 52,2 GB | 77,7 | 60,0 | Apache-2.0 | Bajo petición |

## Limitaciones y advertencias

- Los pesos no están publicados en Hugging Face: el acceso requiere solicitar una reunión con un ingeniero de Tileward, lo que impide su uso inmediato y su auditoría directa.
- El esquema TWX3 es propietario y no se documenta en la ficha cómo se descuantiza ni qué herramientas lo soportan; el formato de pesos no está disponible.
- El resultado de MMLU (77,7) está marcado como no verificado en el model-index.
- La tasa de tool calls correctos con razonamiento activado baja a 581 de 600, frente a 590 del original y 591 de la versión 4-bit de Sarvam.
- La divergencia del 10,2 % respecto a las respuestas del original en 220 prompts indica que las salidas no son idénticas al modelo bf16, aunque la métrica sea comparable a la de la versión 4-bit oficial.
- No se dispone de información sobre sesgos, idiomas soportados fuera de los 10 idiomas indios evaluados, ni sobre restricciones adicionales de uso comercial más allá de la licencia Apache-2.0 heredada.
- La información sobre arquitectura, longitud de contexto oficial y datos de entrenamiento no está disponible en la ficha, lo que limita la evaluación técnica independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-sarvam-105b-1711-TWX3
- Modelo base: https://huggingface.co/sarvamai/sarvam-105b-1711-bf16
- Versión 4-bit de Sarvam: https://huggingface.co/sarvamai/sarvam-105b-1711
- Investigación de Tileward: https://tileward.com/research/a-smaller-sarvam-105b/
- Todas las investigaciones de Tileward: https://tileward.com/research/
- Sitio de Tileward: https://tileward.com
- Reserva de reunión con ingeniero: https://calendar.app.google/hg2DzFTxKJgwFWm19
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
