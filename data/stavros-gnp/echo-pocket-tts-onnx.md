# stavros-gnp/echo-pocket-tts-onnx

## Resumen

Echo Pocket TTS ONNX es un paquete de modelos de síntesis de voz (text-to-speech) en formato ONNX cuantizado a INT8, derivado de la familia Pocket TTS de Kyutai y de su variante griega `myned-ai/pocket-tts-greek`. Lo publica el usuario `stavros-gnp` como parte de la aplicación Echo, una app de lengua de signos griega que necesita TTS ejecutable en dispositivo móvil. El paquete incluye dos subconjuntos: `el/` para griego y griego chipriota, y `en/` para inglés.

La propuesta técnica se basa en un decodificador de un solo paso (`max_decode_steps=1`) con cachés KV de voz precalculadas para el componente Flow-LM, lo que elimina el coste de inicialización de la voz en tiempo de inferencia y reduce la latencia en dispositivos con recursos limitados. El repositorio ocupa 0,4 GB e incluye voces predefinidas tanto para griego (seis voces) como para inglés (ocho voces procedentes de VCTK y Voice-Zero).

Su relevancia radica en que demuestra un patrón de despliegue de TTS neuronal en móvil: cuantización INT8, exportación ONNX y precomputación de estados para evitar recomputación, todo con licencias permisivas (CC BY 4.0 en el paquete, MIT y CC0 en los componentes de origen).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pocket TTS (decodificador de un solo paso, `max_decode_steps=1`) con Flow-LM y cachés KV de voz precalculadas; no se detalla la arquitectura interna completa |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantización | INT8 |
| Idiomas soportados | Griego (incluye griego chipriota) e inglés |
| Licencia | CC BY 4.0 (paquete); componentes: MIT (Kyutai Pocket TTS), CC BY 4.0 (myned-ai/pocket-tts-greek, VCTK), CC0 1.0 (Voice-Zero) |
| Formato de pesos | ONNX |
| Tamaño del repositorio | 0,4 GB |
| Pipeline | text-to-speech |
| Librería | pocket-tts |
| Voces incluidas (griego) | katerina, athina, sophia, nikos, spyros, giorgos |
| Voces incluidas (inglés) | jane, azelma, fantine, paul, michael (VCTK); caro_davy, peter_yearsley, bill_boerst (Voice-Zero) |

## Arquitectura y entrenamiento

El paquete se apoya en Pocket TTS, un modelo de síntesis de voz de Kyutai, y en la variante griega `myned-ai/pocket-tts-greek`, descrita en la model card como un modelo destilado de 6 capas. La exportación a ONNX con cuantización INT8 y la configuración de decodificación en un solo paso (`max_decode_steps=1`) apuntan a un diseño orientado a inferencia de baja latencia en dispositivo.

La innovación destacable es el uso de cachés KV de voz precalculadas para el componente Flow-LM: en lugar de calcular los estados de la voz en cada petición, se almacenan junto al modelo para cada una de las voces incluidas. Esto reduce el trabajo en tiempo de ejecución y hace viable el despliegue móvil. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en griego, griego chipriota e inglés.
- Selección de voz entre las predefinidas en cada paquete (`el/` y `en/`).
- Ejecución en dispositivo mediante ONNX Runtime, con pesos cuantizados a INT8.
- Decodificación en un solo paso optimizada para baja latencia.
- Uso de cachés KV de voz precalculadas para evitar recomputación por petición.
- No se documentan capacidades de clonación de voz, control de prosodia, emoción, tool calling ni razonamiento multi-paso.

## Casos de uso

- Accesibilidad en aplicaciones de lengua de signos: el paquete se diseñó para la app Echo, donde el TTS lee en voz alta el contenido en griego para usuarios sordos o con discapacidad auditiva, con latencia baja gracias a la decodificación de un paso.
- Lectura de texto en griego en aplicaciones móviles sin conexión: al ser ONNX cuantizado a INT8 y ocupar 0,4 GB, puede empaquetarse dentro de una app Android o iOS y funcionar sin red.
- Asistentes de voz locales en griego: integración en asistentes que necesitan respuestas habladas en griego o griego chipriota sin enviar texto a servicios en la nube.
- Sistemas de navegación o avisos por voz en vehículo: las voces predefinidas y la inferencia en dispositivo permiten generar avisos cortos con latencia reducida y sin dependencia de conectividad.
- Traducción y doblaje de contenido corto inglés-griego: el paquete `en/` cubre la síntesis en inglés y el paquete `el/` en griego, lo que permite construir un pipeline de lectura bilingüe.
- Prototipado de interfaces conversacionales en investigación: útil para evaluar TTS en griego con licencia CC BY 4.0 y sin restricciones comerciales, en entornos con recursos de GPU limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,4 GB, por lo que la huella en memoria de los pesos cuantizados a INT8 es del orden de cientos de MB.
- GPU recomendadas: no disponible; el objetivo declarado es ejecución en dispositivo móvil, no en GPU de servidor.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño reducido y la cuantización INT8, aunque no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (incluida su variante móvil); la librería declarada es `pocket-tts`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la configuración `max_decode_steps=1` y las cachés KV precalculadas están orientadas a minimizar la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Echo Pocket TTS ONNX (este) | no disponible | no aplica (TTS) | el, en | CC BY 4.0 | ONNX INT8 | Hugging Face |
| `myned-ai/pocket-tts-greek` | destilado de 6 capas (total no disponible) | no aplica (TTS) | el | CC BY 4.0 | no disponible | Hugging Face |
| `kyutai/pocket-tts` | no disponible | no aplica (TTS) | en | MIT | no disponible | Hugging Face |

La comparativa se limita a los modelos de origen citados en la model card; no se dispone de datos de rendimiento ni de parámetros totales para establecer una comparación cuantitativa con otras familias TTS.

## Limitaciones y advertencias

- No se publican métricas de calidad (MOS, WER, latencia) ni benchmarks, por lo que la calidad de la síntesis no está verificada en la información disponible.
- El paquete está orientado a un caso de uso concreto (app Echo) y a un conjunto cerrado de voces; no se documenta soporte para voces arbitrarias ni clonación.
- Solo cubre griego (incluido chipriota) e inglés; no hay soporte para otras lenguas.
- La licencia del paquete es CC BY 4.0, que exige atribución; además, las voces de VCTK son CC BY 4.0 y las de Voice-Zero CC0, por lo que hay que mantener la atribución de todos los componentes en productos derivados.
- El modelo base de Kyutai es MIT, pero el paquete redistribuye componentes con licencias distintas; conviene revisar el cumplimiento de cada una antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento continuado.
- Riesgo de alucinación no aplica en el sentido habitual de un LLM, pero sí existe riesgo de errores de pronunciación o prosodia en texto fuera del dominio de entrenamiento, no cuantificado.
- No se especifican requisitos mínimos de dispositivo móvil (RAM, versión de ONNX Runtime, tamaño de la caché KV) necesarios para garantizar el funcionamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/stavros-gnp/echo-pocket-tts-onnx
- Modelo de origen griego: https://huggingface.co/myned-ai/pocket-tts-greek
- Modelo de origen inglés: https://huggingface.co/kyutai/pocket-tts
