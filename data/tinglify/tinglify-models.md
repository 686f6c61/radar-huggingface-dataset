# tinglify/tinglify-models

## Resumen

TINGLIFY Models es un repositorio de pesos publicado por el usuario `tinglify` que agrupa los ficheros necesarios para una aplicación de texto a voz (TTS) y clonación de voz. No es un modelo entrenado por el autor del repositorio: el propio README atribuye los pesos a terceros, concretamente a Pocket TTS de Kyutai (directorio `fast/`, licencia CC-BY-4.0) y a ZONOS3-Mini de Zyphra (directorio `quality/`, licencia Apache 2.0). La aplicación descarga estos ficheros en el primer uso de cada idioma o modo.

El repositorio suma 886.172.520 parámetros en pesos completos según los metadatos del Hub y ocupa 2,7 GB. Se distribuye en formatos safetensors y GGUF, con etiqueta `endpoints_compatible`, lo que sugiere compatibilidad con los endpoints de inferencia de Hugging Face. La licencia declarada del repositorio es CC-BY-4.0.

Su relevancia es acotada: se trata de un paquete de distribución para una app concreta, no de un modelo con model card técnica propia. No hay información pública sobre arquitectura, datos de entrenamiento, benchmarks ni idiomas soportados más allá de la atribución a los modelos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos de Pocket TTS de Kyutai y ZONOS3-Mini de Zyphra) |
| Parametros totales | 886.172.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y GGUF) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 (repositorio); componentes: CC-BY-4.0 (Pocket TTS) y Apache 2.0 (ZONOS3-Mini) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card del repositorio. El README únicamente indica que los ficheros corresponden a dos componentes: `fast/`, con pesos de Pocket TTS de Kyutai, y `quality/`, con ficheros de ZONOS3-Mini de Zyphra. Ambos son modelos de texto a voz según la descripción del autor, pero no se detallan tipo de red, mecanismo de atención, códec de audio, número de tokens de entrenamiento ni si hubo ajuste por refuerzo o preferencias.

Tampoco hay datos sobre el proceso de entrenamiento, la composición del dataset ni innovaciones técnicas. Cualquier detalle arquitectónico habría que consultarlo en las model cards de los modelos originales enlazados en la sección de atribución.

## Capacidades

- Síntesis de voz (texto a voz) mediante los pesos de Pocket TTS y ZONOS3-Mini.
- Clonación de voz, según la descripción de la aplicación TINGLIFY.
- Descarga bajo demanda por idioma y modo (`fast/` frente a `quality/`).
- Compatibilidad con endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- No disponible: soporte de tool calling, razonamiento multi-paso, visión, audio de entrada, modo thinking o capacidades multilingües detalladas.

## Casos de uso

- Narración de contenido en una aplicación móvil o web: la app descarga el componente `fast/` en el primer uso para generar voz con baja latencia y el componente `quality/` cuando el usuario prioriza fidelidad.
- Clonación de voz con consentimiento: el usuario aporta una muestra de su propia voz o de una voz con permiso explícito y la aplicación genera locuciones nuevas con ese timbre.
- Accesibilidad: lectura en voz alta de textos para personas con discapacidad visual, integrada en la app TINGLIFY mediante los ficheros GGUF o safetensors descargados localmente.
- Generación de audiolibros o pódcast: uso del modo `quality/` (ZONOS3-Mini) para locuciones largas donde prima la naturalidad sobre la velocidad.
- Prototipado de asistentes de voz: integración de los pesos en un pipeline de TTS dentro de una aplicación de atención al cliente, siempre que se respete la licencia de cada componente.
- Evaluación comparativa de dos backends TTS: el repositorio permite probar Pocket TTS y ZONOS3-Mini con la misma interfaz de la app y comparar calidad y consumo de recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 2,7 GB en disco, repartidos entre los directorios `fast/` y `quality/`.
- VRAM estimada: no disponible. Con 886 millones de parámetros totales, la inferencia en fp16 rondaría los 1,8 GB de pesos, pero no se confirma el tipo de precisión ni el desglose por componente.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable en tarjetas con 4-8 GB de VRAM si se usa cuantización GGUF, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: endpoints de Hugging Face (etiqueta `endpoints_compatible`), carga local de safetensors o GGUF mediante el runtime de la app TINGLIFY. No se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TINGLIFY Models (repositorio) | 886.172.520 | no disponible | CC-BY-4.0 (repo) | Hugging Face |
| Pocket TTS (Kyutai) | no disponible | no disponible | CC-BY-4.0 | Hugging Face (`kyutai/pocket-tts`) |
| ZONOS3-Mini (Zyphra) | no disponible | no disponible | Apache 2.0 | Hugging Face (`Zyphra/ZONOS3-Mini`) |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos originales en la información proporcionada, por lo que la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- El repositorio no es un modelo propio: agrupa pesos de terceros con licencias distintas (CC-BY-4.0 para Pocket TTS y Apache 2.0 para ZONOS3-Mini). El uso comercial debe verificar el cumplimiento de ambas.
- El README incluye un aviso de consentimiento: solo se debe clonar una voz propia o con permiso claro, y no usar la clonación para fraude, suplantación o desinformación.
- No hay model card técnica del repositorio: faltan datos de arquitectura, idiomas, contexto y benchmarks.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; en TTS el riesgo se traslada a pronunciación incorrecta y artefactos de audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- La fecha de creación y actualización indicada en el Hub es 2026-12-17, lo que conviene contrastar antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tinglify/tinglify-models
- Pocket TTS (Kyutai): https://huggingface.co/kyutai/pocket-tts
- ZONOS3-Mini (Zyphra): https://huggingface.co/Zyphra/ZONOS3-Mini
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
