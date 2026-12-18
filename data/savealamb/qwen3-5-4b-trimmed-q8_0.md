# savealamb/Qwen3.5-4B-Trimmed-Q8_0

## Resumen

Qwen3.5-4B-Trimmed-Q8_0 es una conversión cuantizada a Q8_0 en formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por el usuario savealamb. Se trata de una derivada independiente del modelo base de Qwen que elimina componentes auxiliares para dejar únicamente el modelo de lenguaje en texto, lo que permite ejecutarlo de forma autónoma con llama.cpp o cualquier aplicación compatible. El archivo GGUF pesa 4,48 GB y contiene 4.205.751.296 parámetros.

La relevancia de esta ficha radica en que ofrece una versión ligera y ejecutable en local de un modelo de 4B con cuantización Q8_0, pensada para inferencia en CPU o GPU de consumo. El autor indica que no se ha realizado entrenamiento adicional ni edición de comportamiento: el modelo conserva el tokenizador y la plantilla de chat del original, y se ha verificado la integridad de los 378 tensores tras la limpieza de metadatos.

El contexto recomendado para empezar es de 2.048 tokens, y el modelo puede ejecutarse con razonamiento desactivado mediante la opción `--reasoning off` de llama.cpp. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de lenguaje, sin encoder de visión ni capa auxiliar de predicción multi-token) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens recomendados como punto de partida; no disponible el máximo del modelo base |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversión Q8_0 del modelo Qwen/Qwen3.5-4B. El autor describe el proceso: se omitieron el encoder de visión y la capa auxiliar de predicción multi-token, se convirtió el modelo de lenguaje a F16 y después se cuantizó a Q8_0. El GGUF resultante contiene únicamente el modelo de lenguaje y puede ejecutarse de forma independiente. No se añadió entrenamiento adicional ni ediciones de comportamiento; el tokenizador y la plantilla de chat se conservan byte a byte del original.

La verificación realizada por el autor incluye la carga del archivo final con validación de tensores en llama.cpp build 12870 sobre CPU Linux, la comprobación del formato de chat con y sin mensaje de sistema, y dos pruebas cortas (una aritmética y otra de capitales) que pasaron. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que esos datos pertenecen al modelo base y no se detallan en la model card de esta derivada.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla embebida y soporte de mensaje de sistema.
- Razonamiento desactivable mediante la opción `--reasoning off` de llama.cpp (etiquetas think gestionadas por el runtime).
- Capacidad aritmética básica y conocimiento factual elemental, verificados en pruebas cortas del autor.
- Ejecución autónoma en llama.cpp y aplicaciones compatibles con GGUF.
- No incluye visión: el encoder de visión fue omitido en esta build.
- No incluye la capa auxiliar de predicción multi-token del modelo base.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en CPU: el archivo Q8_0 de 4,48 GB puede cargarse con llama.cpp en equipos sin GPU dedicada, usando un contexto inicial de 2.048 tokens y reservando memoria adicional para el runtime y la caché.
- Prototipado de chatbots conversacionales: la plantilla de chat embebida y el soporte de mensaje de sistema permiten montar un asistente multi-turno básico sin depender de servicios en la nube.
- Evaluación de cuantizaciones: el autor indica que esta conversión Q8_0 se usó para recopilar estadísticas de cuantización para builds más pequeñas, por lo que sirve como referencia de calidad frente a cuantizaciones de menor precisión.
- Pruebas de integración con llama.cpp: el archivo permite validar versiones del runtime (el autor verificó con build 12870) y comprobar el formato de chat con y sin system prompt.
- Tareas de razonamiento ligero con modo thinking desactivado: útil cuando se prioriza latencia y respuestas directas en lugar de cadenas de razonamiento extendidas.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin restricciones de licencia copyleft.
- Verificación de integridad en pipelines: el autor publica el SHA-256 del GGUF, lo que permite automatizar comprobaciones de integridad tras la descarga en entornos de CI.

## Benchmarks y rendimiento

El autor reporta una única evaluación breve: 4/5 respuestas correctas en las primeras cinco preguntas de cuatro opciones del split de test de ARC-Challenge, ejecutada en llama.cpp sobre CPU con thinking desactivado y respuestas restringidas a una sola letra. El propio autor advierte que cinco preguntas son insuficientes para una comparación fiable y que la cuantización puede alterar las respuestas.

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ARC-Challenge (primeras 5 preguntas, 4 opciones) | 4/5 | llama.cpp en CPU, thinking desactivado, respuesta de una letra |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo GGUF ocupa 4,48 GB en disco; en memoria se necesita espacio para los pesos más el runtime y la caché de contexto (el autor recomienda reservar memoria adicional).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el autor solo verificó la ejecución en CPU Linux con llama.cpp build 12870.
- Opciones de despliegue: llama.cpp (verificado), y aplicaciones compatibles con GGUF; el autor menciona que el tokenizador y la plantilla de chat están embebidos.
- Latencia y throughput: no disponibles; el autor indica que no tiene mediciones de velocidad ni de consumo de batería en teléfono.
- Contexto de arranque recomendado: 2.048 tokens (`-c 2048`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Trimmed-Q8_0 | 4.205.751.296 | 2.048 recomendados | GGUF Q8_0 | Apache 2.0 | Sin encoder de visión ni capa MTP; solo texto |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | no disponible | Apache 2.0 | Modelo original del que deriva; incluye visión y capa auxiliar |
| Otras cuantizaciones del mismo base | no disponible | no disponible | GGUF | Apache 2.0 | El autor menciona builds más pequeñas para las que se recopilaron estadísticas |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La evaluación publicada se limita a 5 preguntas de ARC-Challenge, insuficiente para estimar el rendimiento real del modelo.
- La cuantización Q8_0 puede modificar las respuestas respecto al modelo base en F16.
- Se han omitido el encoder de visión y la capa auxiliar de predicción multi-token: el modelo no procesa imágenes y no dispone de esa capacidad auxiliar.
- No hay información sobre idiomas soportados, sesgos conocidos ni riesgo de alucinación medido.
- No hay mediciones de velocidad, throughput ni consumo en dispositivos móviles.
- El contexto recomendado de partida es de 2.048 tokens; se desconoce el máximo soportado por el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero la derivada es una conversión independiente y el autor remite a los avisos del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.
- Para producción conviene verificar el SHA-256 publicado antes de desplegar el archivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/savealamb/Qwen3.5-4B-Trimmed-Q8_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- llama.cpp: https://github.com/ggml-org/llama.cpp
