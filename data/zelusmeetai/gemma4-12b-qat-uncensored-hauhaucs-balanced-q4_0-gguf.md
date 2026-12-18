# zelusmeetai/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-Q4_0-GGUF

## Resumen

Este repositorio contiene una cuantización en formato GGUF Q4_0 del modelo Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced, una variante afinada y sin censura del modelo Gemma 4 de 12B parámetros de Google, adaptada por el usuario HauhauCS. La publicación corre a cargo de zelusmeetai y su propósito es ofrecer una versión con todos los bloques de pesos en Q4_0 puro, un requisito técnico específico del backend Qualcomm Hexagon (NPU) de llama.cpp y de las pruebas de autodiagnóstico en GPU de ese proyecto.

El modelo base cuenta con 11.907.350.576 parámetros (~11,9B) y se distribuye como un único archivo GGUF de 6.716.368.576 bytes (~6,7 GB). La cuantización Q4_0 reduce el peso a unos 4 bits por parámetro, lo que permite ejecutar el modelo en dispositivos con recursos limitados, incluyendo portátiles con GPU de consumo y aceleradores NPU. El repositorio registra 159 descargas y 0 likes en el momento de la consulta.

La relevancia de esta ficha radica en que documenta una variante de nicho: un modelo cuantizado de forma "pura" para compatibilidad estricta con backends que exigen Q4_0, algo poco común en el ecosistema GGUF, donde las mezclas Q4_K_M y similares son la norma. La licencia declarada es "gemma", aunque la model card del repositorio incluye el texto canónico de Apache-2.0, lo que introduce una discrepancia relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4, familia transformer; detalles no especificados en la información proporcionada) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (puro, todos los bloques de pesos) |
| Idiomas soportados | no disponible |
| Licencia | gemma (declarada en tags y model card); el repo incluye texto Apache-2.0, con discrepancia respecto al base google/gemma-4-12B-it |
| Formato de pesos | GGUF (archivo único de 6.716.368.576 bytes) |
| Modelo base | HauhauCS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced |
| Biblioteca | gguf (llama.cpp) |
| SHA-256 del archivo | 4f133c8ec9cc04334c44e62198164febf068ffe7e0b8aa6b0eca66a40ea82183 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Por el nombre y la familia (Gemma 4, 12B), se trata presumiblemente de un transformer denso de aproximadamente 11,9B parámetros, pero la model card no especifica número de capas, dimensión de atención, tipo de atención ni mecanismos de innovación (decodificación especulativa, atención lineal, etc.). Tampoco se detallan los datos de entrenamiento del modelo original ni del afinado posterior.

El proceso de creación de esta variante sí está documentado: se parte del archivo `Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-Q4_K_M.gguf` del repositorio de HauhauCS (commit `ae8045ac2bd216293ca49a3065da2c942dde4b68`), y mediante `llama-quantize` de llama.cpp release b13368, con los flags `--allow-requantize --pure` y destino `Q4_0`, se re-cuantiza a Q4_0 puro. El objetivo declarado es satisfacer los requisitos de bloques Q4_0 del backend Qualcomm Hexagon (NPU) de llama.cpp y de las pruebas de autodiagnóstico en GPU. El sufijo "QAT" del nombre sugiere que el modelo base fue entrenado con quantisation-aware training, aunque no se aportan detalles del procedimiento.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el Hub).
- Razonamiento y generación de código: capacidades heredadas del modelo base Gemma 4, no verificadas en la información disponible.
- Soporte multilingüe: no disponible (el Hub no lista idiomas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "uncensored": el nombre indica que el afinado elimina o reduce las restricciones de contenido del modelo original; no se documenta el alcance exacto.
- Ejecución on-device: tag `on-device` y formato GGUF pensado para llama.cpp, incluido el backend NPU Qualcomm Hexagon.
- Compatibilidad con endpoints: tag `endpoints_compatible` en el Hub.

## Casos de uso

- Inferencia en portátiles con GPU de consumo: el archivo Q4_0 de 6,7 GB cabe en GPUs con 8 GB de VRAM o más, permitiendo ejecutar un modelo de ~12B en local con llama.cpp y cuantización de 4 bits.
- Despliegue en dispositivos con NPU Qualcomm Hexagon: el requisito de bloques Q4_0 puro hace de este archivo un candidato directo para el backend Hexagon de llama.cpp en plataformas Snapdragon, donde las mezclas Q4_K_M no son compatibles.
- Pruebas de autodiagnóstico y validación de GPU: el autor indica que sus pruebas de self-test en GPU exigen Q4_0 puro, por lo que este archivo sirve como referencia reproducible con SHA-256 publicado para validar pipelines de cuantización e inferencia.
- Prototipado de asistentes conversacionales sin filtros: el afinado "uncensored" permite explorar respuestas sin las restricciones de seguridad del modelo original en entornos de investigación controlados, siempre que se respete la licencia y la legislación aplicable.
- Evaluación comparativa de cuantizaciones: al ser una re-cuantización pura de un Q4_K_M conocido, permite medir la pérdida de calidad entre Q4_K_M y Q4_0 puro sobre el mismo modelo base en tareas de generación.
- Integración en pipelines locales de CI/CD para pruebas de modelos: el tamaño reducido y el formato GGUF permiten incluirlo en imágenes de contenedor o runners de pruebas de regresión de inferencia en CPU/GPU sin acceso a la nube.
- Investigación sobre efectos del QAT y del afinado sin censura: el repositorio documenta el commit exacto y el hash del archivo fuente, lo que facilita reproducir el proceso y comparar comportamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 6,7 GB; con overhead de contexto y KV cache, se estiman entre 7 y 9 GB de VRAM para ventanas de contexto moderadas (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible en la documentación; por tamaño, GPUs con 8-12 GB de VRAM (RTX 3060 12GB, RTX 4070, RTX 4080) son candidatas razonables; A100/H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más de VRAM; no se confirma oficialmente.
- Opciones de despliegue: llama.cpp (incluido backend Qualcomm Hexagon NPU), y por compatibilidad GGUF, Ollama y otros runners basados en llama.cpp; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-Q4_0-GGUF | ~11,9B | no disponible | GGUF Q4_0 puro | gemma (con texto Apache-2.0 en el repo) | Re-cuantización pura para NPU Hexagon y self-test GPU |
| HauhauCS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced | ~11,9B | no disponible | GGUF (Q4_K_M y otras) | gemma | Modelo fuente; cuantizaciones mixtas |
| google/gemma-4-12B-it | ~12B | no disponible | safetensors (presumible) | Apache-2.0 (según la model card citada) | Modelo original de Google, con filtros de seguridad |
| Otros GGUF Q4_0 de modelos ~12B | ~12B | variable | GGUF Q4_0 | variable | Alternativas genéricas; no se dispone de datos concretos en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de licencia: los tags y la model card declaran `gemma`, pero el repositorio incluye el texto de Apache-2.0 y la model card afirma que el base google/gemma-4-12B-it es Apache-2.0. Esta inconsistencia debe resolverse antes de cualquier uso comercial; la licencia Gemma de Google impone restricciones de uso aceptable.
- Modelo "uncensored": el afinado reduce o elimina las salvaguardas del modelo original, lo que incrementa el riesgo de generar contenido dañino, sesgado o ilegal. No es apto para producción orientada al público sin moderación adicional.
- Riesgo de alucinación: inherente a los modelos de ~12B cuantizados a 4 bits; la cuantización Q4_0 pura puede degradar la calidad respecto a Q4_K_M y al modelo en precisión completa.
- Sin datos de benchmarks ni de idiomas: no hay evidencia publicada del rendimiento en tareas concretas ni de la cobertura multilingüe.
- Contexto desconocido: no se especifica la longitud de contexto soportada, lo que impide planificar usos con ventanas largas.
- Repositorio de terceros con pocas descargas (159) y 0 likes: no hay validación comunitaria ni mantenimiento garantizado; el autor no es el desarrollador original del modelo.
- Fecha de creación futura en los metadatos del Hub (2026-12-18): posible inconsistencia en los datos del repositorio que conviene verificar.
- Uso en NPU Hexagon: la compatibilidad declarada es con el backend de llama.cpp release b13368; versiones distintas pueden requerir ajustes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-Q4_0-GGUF
- Modelo base (HauhauCS): https://huggingface.co/HauhauCS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced
- Modelo original de Google (referenciado en la model card): google/gemma-4-12B-it (sin URL directa en la información proporcionada)
- llama.cpp (herramienta de cuantización, release b13368): no se proporciona URL en la información disponible
- Texto de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0 (referenciado en la model card)
