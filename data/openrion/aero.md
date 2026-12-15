# OpenRion/Aero

## Resumen

RionSilicon Aero (4B) es un modelo de lenguaje de 4.022.468.096 parámetros (aproximadamente 4B) desarrollado por Erik Ripoll dentro de OpenRion, la división de inteligencia artificial open source de RionAI. Se distribuye en formato GGUF y está orientado a inferencia local rápida, con baja latencia y huella de memoria reducida, pensado para portátiles, dispositivos edge y equipos de sobremesa con recursos limitados.

El modelo deriva de OpenRion Basic, un modelo base de la misma familia que, según el autor, captura comprensión lingüística fundamental pero no está alineado para mantener conversaciones ni responder preguntas como asistente. Aero es el resultado de un proceso de entrenamiento y alineación sobre esa base para convertirlo en un asistente conversacional directo y limpio. Soporta inglés y español, y se publica bajo licencia Apache 2.0.

La relevancia actual reside en su combinación de tamaño contenido (4B), distribución en cuantizaciones Q8_0 y Q4_K_M y compatibilidad con motores de inferencia locales como Ollama, llama.cpp y LM Studio. El repositorio ocupa 6,8 GB e incluye un Modelfile para registro directo en Ollama. No se han publicado datos sobre arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador interno `general.architecture` del GGUF es `qwen`/`qwen3`, mantenido por compatibilidad técnica) |
| Parametros totales | 4.022.468.096 (aprox. 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits, ~4,3 GB) y Q4_K_M (4 bits, ~2,5 GB) |
| Idiomas soportados | inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna. La model card únicamente indica que el identificador `general.architecture` del encabezado GGUF conserva el valor `qwen` (`qwen3`) por compatibilidad con motores locales como Ollama, llama.cpp y LM Studio, de modo que estos puedan interpretar los tensores y el tokenizador. No se especifica si se trata de un transformer denso, MoE u otra variante, ni el número de capas, cabezas de atención o dimensión del modelo.

En cuanto al entrenamiento, el autor describe un proceso de entrenamiento y alineación sobre OpenRion Basic para convertir la base en un asistente conversacional. No se indican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto en inglés y español, con enfoque conversacional y respuestas directas.
- Asistente conversacional alineado: el modelo está entrenado para responder preguntas y mantener diálogos, a diferencia de su base OpenRion Basic.
- Inferencia local de baja latencia y bajo consumo de memoria, optimizada para portátiles, dispositivos edge y Raspberry Pi (según el autor).
- Compatibilidad con motores de inferencia locales mediante GGUF: Ollama, llama.cpp y LM Studio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (thinking mode): no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistente conversacional local en portátil: con la cuantización Q4_K_M (~2,5 GB) el modelo puede ejecutarse en equipos con 4-8 GB de RAM mediante Ollama, ofreciendo respuestas rápidas sin conexión a internet.
- Chatbot de atención al cliente en español e inglés: el modelo está alineado para respuestas directas y limpias, adecuado para despliegues en dispositivos con recursos limitados donde no se requiere un modelo de mayor tamaño.
- Generación de texto en dispositivos edge: la versión Q4_K_M permite ejecutar el modelo en Raspberry Pi o dispositivos embebidos para tareas de generación de texto y resúmenes locales.
- Prototipado rápido de aplicaciones de IA generativa: el Modelfile incluido permite registrar el modelo en Ollama con un solo comando (`ollama create`), facilitando pruebas de concepto en entornos de desarrollo.
- Asistencia de escritura bilingüe: redacción y reescritura de textos en inglés y español en aplicaciones de escritorio con inferencia local.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente y no requerir conexión externa, el modelo puede usarse en escenarios donde los datos no deben salir del dispositivo.
- Integración en pipelines de generación de texto por lotes: la cuantización Q8_0 (~4,3 GB) ofrece mayor precisión en sistemas con 8 GB o más de RAM/VRAM para tareas de generación de texto en producción local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~2,5 GB para Q4_K_M y ~4,3 GB para Q8_0, según los tamaños de fichero indicados por el autor.
- GPU recomendadas: no disponible. El autor no especifica GPU concretas; el enfoque declarado es local y de bajo consumo.
- Cabe en GPU de consumo: no se confirma explícitamente, pero los tamaños de las cuantizaciones (2,5 GB y 4,3 GB) son compatibles con GPU de consumo con 8 GB o más de VRAM, como RTX 3060, RTX 4060 o RTX 4090, siempre que el motor de inferencia soporte el formato GGUF.
- Opciones de despliegue: Ollama (con el Modelfile incluido), llama.cpp y LM Studio, según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, arquitectura) que permitan una comparación rigurosa con alternativas de la misma categoría. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se ha publicado información sobre sesgos del modelo.
- Riesgo de alucinación: no disponible; no hay evaluaciones publicadas sobre fiabilidad factual.
- Limitaciones de contexto o idioma: solo se declaran inglés y español; la longitud de contexto no está documentada, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats para producción: la model card no documenta arquitectura, datos de entrenamiento ni benchmarks; el identificador interno `qwen`/`qwen3` en el GGUF se mantiene por compatibilidad técnica y no implica que el modelo sea un Qwen oficial. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no existe validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRion/Aero
- OpenRion Portal: https://open.rionai.xyz
- RionAI: https://rionai.xyz
