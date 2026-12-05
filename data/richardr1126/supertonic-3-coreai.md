# richardr1126/Supertonic-3-CoreAI

## Resumen

Supertonic-3-CoreAI es una conversión del modelo de síntesis de voz Supertone/supertonic-3 al formato Core AI, pensada para su ejecución local en dispositivos iOS (iPhone e iPad) dentro de la aplicación OpenReader. El autor de la conversión es richardr1126, mientras que el modelo original pertenece a Supertone. El repositorio empaqueta las cuatro etapas de inferencia del pipeline TTS original junto con el tokenizador, la configuración y diez estilos de voz sin modificar.

La relevancia de esta ficha radica en que ejemplifica el patrón de portabilidad de modelos TTS multilingües a entornos de borde (edge computing) con aceleración nativa en Apple. No se trata de un modelo nuevo entrenado desde cero, sino de una exportación con restricciones de forma fija: 512 puntos de código de texto y 512 fotogramas latentes, lo que condiciona la longitud máxima de audio generable por invocación. El repositorio ocupa 1,2 GB y emplea la licencia BigScience Open RAIL-M heredada del modelo base.

La información publicada no detalla la arquitectura interna del modelo original ni los datos de entrenamiento, por lo que las secciones técnicas se limitan a lo verificable en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline TTS de cuatro etapas de inferencia; arquitectura interna del modelo base no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica; limites fijos de 512 puntos de codigo de texto y 512 fotogramas latentes |
| Tipos de cuantizacion | no disponible (formato Core AI propietario de Apple; el repositorio indica modelo base cuantizado) |
| Idiomas soportados | multilingue (sin listado explicito de idiomas) |
| Licencia | bigscience-openrail-m |
| Formato de pesos | Core AI (libreria coreai); incluye tokenizador, configuracion y diez estilos de voz |
| Tamano del repositorio | 1,2 GB |
| Revision del modelo base | 724fb5abbf5502583fb520898d45929e62f02c0b |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo Supertone/supertonic-3; únicamente documenta que se han convertido sus cuatro etapas de inferencia al formato Core AI. Se trata, por tanto, de un artefacto de despliegue y no de un modelo entrenado de nuevo: no hay información sobre número de tokens de entrenamiento, composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable es la exportación a Core AI con formas fijas: 512 puntos de código de texto y 512 fotogramas latentes. Esta decisión simplifica la ejecución en el hardware de Apple y permite verificar la integridad de los archivos antes de la instalación, pero introduce una diferencia conocida frente al pipeline oficial de longitud variable del modelo original. El repositorio incluye `PROVENANCE.md` con la descripción de la conversión, `SHA256SUMS` con los hashes de los archivos, `LICENSE.txt` con la licencia original y `validation.json` con la puerta de validación específica de la conversión y el alcance telefónico. El código fuente de la conversión y las instrucciones de validación están en el directorio `tools/supertonic` de OpenReader.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe a partir de texto.
- Diez estilos de voz incluidos y sin modificar respecto al modelo base.
- Ejecución local en iPhone e iPad mediante Core AI, sin dependencia de servidores externos.
- Verificación de integridad de archivos antes de la instalación (hashes SHA256).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso

- Lectura por voz en la aplicación OpenReader: el modelo se integra en el flujo de lectura de la app para narrar contenido textual en iPhone e iPad, aprovechando la inferencia local y la ausencia de latencia de red.
- Accesibilidad para personas con discapacidad visual: la síntesis local permite convertir artículos y documentos en audio sin enviar el texto a servicios externos, lo que preserva la privacidad del contenido leído.
- Aprendizaje de idiomas: los diez estilos de voz y el soporte multilingüe permiten practicar pronunciación y comprensión auditiva con distintas voces dentro de la app.
- Narración de contenido largo por fragmentos: dado el límite fijo de 512 puntos de código por invocación, el texto se segmenta en bloques y se encadenan síntesis sucesivas para documentos extensos.
- Distribución de una app TTS sin backend: al empaquetar el modelo, el tokenizador y las voces en 1,2 GB, la app puede funcionar completamente offline tras la instalación y verificación de archivos.
- Prototipado de interfaces de voz en iOS: desarrolladores que necesiten evaluar un pipeline TTS multilingüe sobre Core AI pueden reutilizar esta conversión como referencia, junto con el código de `tools/supertonic`.
- Generación de audio para contenido editorial en dispositivos Apple: la verificación SHA256 y la licencia Open RAIL-M permiten integrar el modelo en flujos de publicación con controles de procedencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU de escritorio; el modelo está pensado para ejecución en el hardware unificado de iPhone e iPad mediante Core AI.
- GPU recomendadas: no disponible; el destino es el SoC de Apple en dispositivos iOS, no GPU de servidor como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no se documenta soporte para GPU de consumo tipo RTX; el formato Core AI es específico de Apple.
- Opciones de despliegue: Core AI dentro de la app OpenReader en iOS/iPadOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El repositorio ocupa 1,2 GB y la app descarga y verifica cada archivo antes de instalar el modelo completo.
- Almacenamiento: se requiere espacio para 1,2 GB de artefactos en el dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Supertonic-3-CoreAI (esta ficha) | no disponible | 512 puntos de codigo de texto / 512 fotogramas latentes | bigscience-openrail-m | Core AI en iOS/iPadOS | Conversion con formas fijas; 10 estilos de voz |
| Supertone/supertonic-3 | no disponible | longitud variable (pipeline oficial) | no disponible en la informacion | no disponible | Modelo base del que deriva esta conversion |
| Otros modelos TTS multilingues | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El padding fijo de 512 puntos de código y 512 fotogramas latentes introduce una diferencia conocida respecto al pipeline oficial de longitud variable; el autor remite a `PROVENANCE.md` y `validation.json` para el alcance exacto de la validación.
- La validación documentada se limita al ámbito telefónico y a la puerta de conversión, no a una evaluación exhaustiva de calidad de voz.
- No hay información pública sobre sesgos, riesgo de alucinación acústica ni calidad por idioma dentro del soporte multilingüe.
- La licencia BigScience Open RAIL-M impone restricciones de uso: incluye cláusulas de uso responsable que pueden limitar aplicaciones comerciales o de alto riesgo; debe revisarse `LICENSE.txt` antes de un despliegue en producción.
- El formato Core AI ata el modelo al ecosistema de Apple; no es portable a otros entornos de inferencia sin una nueva conversión.
- El modelo base está cuantizado, pero no se detalla el esquema de cuantización ni su impacto en la calidad.
- No se documentan mecanismos de tool calling ni de integración con agentes, por lo que no debe asumirse su uso fuera de la síntesis de voz.
- El repositorio tiene 0 likes y 1364 descargas en el momento de la consulta, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardr1126/Supertonic-3-CoreAI
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Revisión del modelo base: 724fb5abbf5502583fb520898d45929e62f02c0b
- Código de conversión y validación: directorio `tools/supertonic` del proyecto OpenReader (no se proporciona URL directa en la información disponible)
- Documentación de procedencia: `PROVENANCE.md` dentro del repositorio
- Hashes de integridad: `SHA256SUMS` dentro del repositorio
- Licencia original: `LICENSE.txt` dentro del repositorio
- Validación de la conversión: `validation.json` dentro del repositorio
