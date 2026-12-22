# tarruda/kitten-tts-2-gguf

## Resumen

KittenTTS 2 en formato GGUF es una conversión del modelo de síntesis de voz KittenTTS 2 de KittenML, empaquetada por el usuario tarruda para su uso con el motor de inferencia llamp.cpp (perfil de voz speech). El modelo combina los componentes de lenguaje y hablante de KittenTTS 2 con componentes acústicos derivados de Chatterbox Turbo de ResembleAI, e incorpora un codificador y un denoiser de tipo "student" en cuantización W4 o W8.

Se distribuye como un repositorio de 2,5 GB con 115 pares de voces predefinidas (ficheros `voice-*.wav` de referencia y GGUFs con el acondicionamiento de hablante) y tablas gramaticales para el procesamiento de texto de Kitten. Está pensado para despliegue local de text-to-speech en el ecosistema llamp.cpp, con la licencia comunitaria Stellon Labs, que exige registro comercial y condiciones de ingresos.

La relevancia actual radica en que ofrece una alternativa de TTS cuantizada (W4/W8) ejecutable en hardware modesto, con voces múltiples incluidas y un pipeline de conversión abierto, aunque la información pública disponible sobre arquitectura, rendimiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de síntesis de voz con componentes de lenguaje, hablante, codificador y denoiser "student") |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4 y W8 (codificador y denoiser student; mantener cada par a la misma precisión) |
| Idiomas soportados | No disponible |
| Licencia | stellon-labs-community-license (con registro comercial y condiciones de ingresos) |
| Formato de pesos | GGUF |
| Tamano del repo | 2,5 GB |
| Modelo base | KittenML/kitten-tts-2 y ResembleAI/chatterbox-turbo |
| Pipeline | text-to-speech |
| Voces incluidas | 115 pares de voces (`voice-*.wav` + GGUF con acondicionamiento de hablante) |
| Motor de inferencia | llamp.cpp (perfil speech) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna completa. La model card indica que el perfil de voz de llamp.cpp utiliza los modelos de lenguaje y de hablante de KittenTTS 2, componentes acústicos convertidos de Chatterbox Turbo, y un codificador y un denoiser "student" en precisión W4 o W8. Se trata, por tanto, de un pipeline híbrido que combina un modelo de lenguaje de TTS con un componente acústico y un módulo de denoising, cuantizado en dos niveles de precisión.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas concretas más allá de la propia cuantización W4/W8 y la integración con llamp.cpp. La conversión incluye tablas gramaticales para el procesamiento de texto de Kitten y recursos de SacreMoses, que sugieren un pipeline de normalización y tokenización de texto orientado a TTS.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada.
- 115 voces predefinidas incluidas como pares de ficheros de referencia y GGUFs con acondicionamiento de hablante.
- Cuantización W4 y W8 para reducir requisitos de memoria, con la restricción de mantener codificador y denoiser a la misma precisión.
- Procesamiento de texto mediante tablas gramaticales de Kitten y recursos de SacreMoses.
- Integración con el motor llamp.cpp en su perfil de voz speech.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento (thinking).

## Casos de uso

- **Locución de contenido para vídeo y podcast**: el modelo permite generar narración a partir de guiones de texto usando cualquiera de las 115 voces incluidas, lo que facilita producir varias pistas de audio con voces distintas sin depender de servicios en la nube.
- **Sistemas de accesibilidad**: integración en lectores de pantalla o aplicaciones de asistencia para convertir texto en voz en local, aprovechando la cuantización W4/W8 para ejecutar en equipos sin GPU dedicada.
- **Avisos y notificaciones en aplicaciones**: generación dinámica de mensajes de voz para alertas, recordatorios o confirmaciones en aplicaciones de escritorio o móviles, con el modelo ejecutándose en el propio dispositivo.
- **Prototipado de asistentes conversacionales**: uso del modelo como capa de salida de voz en prototipos de asistentes, combinado con un LLM que genere las respuestas de texto y llamp.cpp para la síntesis.
- **Generación de audiolibros y contenido educativo**: conversión de textos largos en audio con voces consistentes, aprovechando los pares de voz predefinidos para mantener la misma voz a lo largo de un documento.
- **Pruebas de integración en pipelines de CI**: validación de la síntesis de voz en entornos de integración continua usando el formato GGUF y llamp.cpp, verificando que las voces y la cuantización producen audio válido antes de desplegar cambios.
- **Investigación en TTS cuantizado**: comparación de la calidad de salida entre W4 y W8 y estudio del impacto de la cuantización en el pipeline de codificador y denoiser.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. El repositorio ocupa 2,5 GB e incluye 115 pares de voces y pesos en W4/W8, pero no se especifica el tamaño de los pesos ni la VRAM necesaria.
- **GPU recomendadas**: no disponible.
- **Compatibilidad con GPU de consumo**: no confirmada; la cuantización W4/W8 sugiere que el modelo está orientado a hardware modesto, pero no hay datos que lo confirmen.
- **Opciones de despliegue**: llamp.cpp (perfil speech) es el motor indicado en la model card. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tarruda/kitten-tts-2-gguf | No disponible | No disponible | stellon-labs-community-license | GGUF | Conversión para llamp.cpp, 115 voces, W4/W8 |
| KittenML/kitten-tts-2 | No disponible | No disponible | No disponible | No disponible | Modelo base original de KittenML |
| ResembleAI/chatterbox-turbo | No disponible | No disponible | No disponible | No disponible | Fuente de los componentes acústicos |

No se dispone de datos suficientes para comparar parámetros, contexto, rendimiento o disponibilidad con alternativas de la misma categoría.

## Limitaciones y advertencias

- **Licencia**: la stellon-labs-community-license exige registro comercial y establece condiciones de ingresos; es necesario revisar `LICENSE.md` y `Notice` antes de cualquier uso comercial.
- **Términos separados**: los componentes de hablante, acústicos, tablas gramaticales y recursos de SacreMoses tienen licencias independientes (`SPEAKER-LICENSE`, `LICENSE-ACOUSTIC`, `LICENSE`, `LICENSE-SACREMOSES`); hay que cumplir todas ellas.
- **Idiomas**: no se especifican los idiomas soportados, por lo que no se puede garantizar la calidad en castellano ni en otros idiomas.
- **Dependencia del motor**: el modelo está empaquetado específicamente para llamp.cpp; no se documenta compatibilidad con otros motores de inferencia.
- **Consistencia de precisión**: el codificador y el denoiser deben mantenerse en la misma precisión (W4 o W8); mezclar precisiones puede degradar la calidad.
- **Estructura de ficheros**: es necesario mantener los 115 pares de voces junto a `voices.json` y apuntar la raíz de gramática al directorio para el procesamiento de texto de Kitten.
- **Riesgo de alucinación y sesgos**: no se documentan sesgos conocidos ni evaluación de alucinaciones; al ser un modelo de TTS, el riesgo principal es la generación de audio incorrecto o ininteligible, no de contenido factual.
- **Datos de rendimiento**: no hay benchmarks publicados, por lo que no se puede evaluar la calidad subjetiva ni objetiva de la síntesis frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tarruda/kitten-tts-2-gguf
- Modelo base KittenTTS 2: https://huggingface.co/KittenML/kitten-tts-2
- Modelo base Chatterbox Turbo: https://huggingface.co/ResembleAI/chatterbox-turbo
- Procesamiento de texto de Kitten: https://github.com/KittenML/kitten-text-processing
