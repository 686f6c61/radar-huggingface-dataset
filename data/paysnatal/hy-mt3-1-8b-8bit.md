# Paysnatal/Hy-MT3-1.8B-8bit

## Resumen

Hy-MT3-1.8B-8bit es una conversión comunitaria a MLX en cuantización de 8 bits del modelo de traducción tencent/Hy-MT3-1.8B, publicada por el usuario Paysnatal para su uso en SaidIn, una aplicación de traducción en dispositivo para Mac con Apple silicon. El modelo base pertenece a Tencent y está especializado en traducción automática, con un tamaño de 1.800 millones de parámetros y arquitectura densa HunYuanDenseV1.

La relevancia de esta ficha radica en que permite ejecutar localmente en hardware Apple un modelo de traducción de 1,8B en 8 bits, con un repositorio de 1,9 GB, sin depender de servicios en la nube. La conversión no introduce entrenamiento adicional: cuantiza las 225 matrices bidimensionales de los pesos BF16 originales con cuantización afín de grupo 64 y conserva los parámetros de normalización en BF16.

Se trata de una publicación independiente con licencia Apache 2.0, sin respaldo ni aval de Tencent. El alcance de parámetros del recuento de Hugging Face no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HunYuanDenseV1 (transformer denso), convertido a MLX |
| Parámetros totales | 1,8B según el nombre del modelo base (alcance no verificado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (cuantización afín, group size 64); normalización en BF16 |
| Idiomas soportados | No disponible (modelo de traducción; idiomas concretos no especificados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 1,9 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura HunYuanDenseV1 de Tencent, un transformer denso de 1,8B parámetros orientado a traducción automática. La versión aquí descrita es una conversión de formato, no un modelo entrenado desde cero: Paysnatal toma el checkpoint original de tencent/Hy-MT3-1.8B (revisión 57bf8ed7fc31768b33da091fdfe0bd018d94567e) y lo convierte a MLX 0.30.6 aplicando cuantización afín de 8 bits con grupo de tamaño 64 sobre las 225 matrices bidimensionales, preservando los parámetros de normalización en BF16.

No se realizó ajuste fino ni entrenamiento adicional, y el autor no declara mejoras de calidad. Se añadieron los ajustes de cuantización a config.json y se adaptó tokenizer_config.json para el backend de tokenizers; el tokenizador, la plantilla de chat y la configuración de generación permanecen sin cambios. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El archivo model.safetensors tiene SHA-256 9acddb93f8917de524138985c71d879bad8e58c98a87a58aebf098dd1aab507d, idéntico byte a byte al de la conversión comunitaria de NetProjects.

## Capacidades

- Traducción automática: tarea principal declarada (pipeline translation), con la especificación de prompt de Hy-MT3 para indicar el idioma de destino.
- Ejecución local en Apple silicon mediante MLX, pensada para inferencia en dispositivo.
- Conversión cuantizada a 8 bits que reduce el tamaño del repositorio a 1,9 GB.
- Plantilla de chat y configuración de generación heredadas del modelo base.
- No hay información disponible sobre razonamiento, generación de código, matemáticas, visión, tool calling, capacidades de agente o multilingüismo detallado más allá de la tarea de traducción.

## Casos de uso

- Traducción en dispositivo en Mac: integrar el modelo en una aplicación de escritorio con MLX para traducir texto sin enviar datos a servicios externos, aprovechando la cuantización de 8 bits y el tamaño de 1,9 GB.
- Aplicaciones de privacidad sensible: traducir documentos o comunicaciones que no pueden salir del equipo, al ejecutarse completamente en local sobre Apple silicon.
- Traducción integrada en editores o herramientas de productividad para macOS: usar el modelo como componente local de traducción de párrafos o selecciones dentro de una app nativa.
- Funcionalidad sin conexión: ofrecer traducción en entornos sin acceso a red, gracias a que el peso completo ocupa 1,9 GB.
- Prototipado e investigación en traducción automática: evaluar el modelo base de Tencent en 8 bits sobre hardware Apple sin necesidad de GPU dedicada.
- Despliegue reproducible: fijar una revisión del repositorio y verificar el SHA-256 del archivo de pesos para garantizar que la build desplegada es la esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1,9 GB en disco por la cuantización a 8 bits; no debe inferirse VRAM a partir del recuento de parámetros no verificado.
- Requiere hardware Apple silicon y un runtime MLX compatible con HunYuanDenseV1 (MLX 0.30.6 para la conversión).
- No hay información disponible sobre GPU concretas (A100, H100, RTX 4090) ni sobre si cabe en GPUs de consumo.
- Opciones de despliegue: MLX en macOS con Apple silicon; no hay información disponible sobre vLLM, llama.cpp, Ollama o TGI para este formato.
- No hay datos publicados de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paysnatal/Hy-MT3-1.8B-8bit | 1,8B (base, no verificado) | No disponible | MLX safetensors 8 bits | Apache 2.0 | Comunitaria, 0 descargas |
| tencent/Hy-MT3-1.8B | 1,8B | No disponible | No disponible | Apache 2.0 (según el repositorio derivado) | Modelo base oficial |
| netprojects/Hy-MT3-1.8B-MLX-8bit | 1,8B (base) | No disponible | MLX 8 bits | No disponible en la información | Conversión comunitaria, pesos idénticos byte a byte |

No se dispone de información sobre otros modelos comparables en la misma categoría.

## Limitaciones y advertencias

- Es una conversión comunitaria independiente: no representa una publicación oficial de Tencent ni cuenta con su aval.
- No se ha realizado ajuste fino ni entrenamiento adicional; la cuantización a 8 bits puede introducir pérdida de calidad frente al modelo original en BF16, aunque el autor no la cuantifica.
- No hay datos sobre sesgos, riesgo de alucinación ni idiomas concretos soportados.
- La longitud de contexto es desconocida, lo que limita planificar usos con entradas largas.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse LICENSE.txt y NOTICE del repositorio.
- El recuento de parámetros de Hugging Face no está verificado; no debe usarse para estimar memoria.
- Todas las descargas y likes son cero en el momento de la consulta, y la versión está pensada para SaidIn y Apple silicon, no para despliegue en servidores con GPU.
- Se recomienda fijar una revisión del repositorio y verificar el SHA-256 del archivo de pesos antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Paysnatal/Hy-MT3-1.8B-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Revisión del modelo base usada: https://huggingface.co/tencent/Hy-MT3-1.8B/tree/57bf8ed7fc31768b33da091fdfe0bd018d94567e
- Conversión comunitaria de referencia: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit/tree/c473c03cc2ab395232c94a0838e79ed50b4f6ce3
