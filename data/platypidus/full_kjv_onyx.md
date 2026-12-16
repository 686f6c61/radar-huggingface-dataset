# Platypidus/Full_KJV_Onyx

## Resumen

Full_KJV_Onyx no es un modelo de lenguaje, sino un conjunto de datos de audio publicado en Hugging Face por el usuario Platypidus. Contiene 1.377 archivos MP3 a 32 kbps que reproducen la Biblia King James Version (KJV) completa, una grabación por capítulo o sección, numeradas en el orden de la aplicación para la que fueron producidas (Prefacio 1-15, Génesis 1 = 16, hasta Apocalipsis 22 = 1377). El nombre "Onyx" corresponde a la voz sintética `am_onyx` utilizada para generar las locuciones, descrita en la model card como "realistic voice".

El repositorio incluye la carpeta `mp3_32k/` con los archivos individuales, un archivo `mp3_32k.zip` con el mismo contenido y un listado `chapters.txt` con las secciones. El tamaño total del repositorio es de 4,7 GB. No se proporciona información sobre el modelo TTS que generó el audio, ni sobre parámetros, arquitectura o proceso de entrenamiento.

Su relevancia es limitada para desarrolladores e investigadores de IA: se trata de un recurso de audio listo para usar en aplicaciones de lectura o escucha de la Biblia, no de un modelo entrenado. La licencia MIT permite reutilización, pero no se documentan detalles técnicos del sistema de síntesis empleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de datos de audio, no modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el contenido es en inglés, KJV) |
| Licencia | MIT |
| Formato de pesos | no disponible (archivos MP3 a 32 kbps y ZIP) |

## Arquitectura y entrenamiento

No disponible. El repositorio no contiene un modelo entrenado ni documenta la arquitectura del sistema de síntesis de voz que generó las grabaciones. La model card únicamente indica que la voz empleada es `am_onyx`, etiquetada como "realistic voice", y que el audio se organiza en 1.377 archivos MP3 a 32 kbps.

Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset, ni si hubo ajuste por refuerzo o preferencias. El único dato técnico verificable es el formato de salida (MP3, 32 kbps) y la estructura de numeración de secciones (Prefacio 1-15, Génesis 1 = 16, ..., Apocalipsis 22 = 1377).

## Capacidades

- Reproducción de audio de la Biblia KJV completa, una grabación por capítulo o sección.
- Organización secuencial mediante numeración alineada con la aplicación de destino.
- Listado de secciones en `chapters.txt` para mapear índices a nombres.
- Descarga directa mediante la CLI de Hugging Face con filtro `mp3_32k/*`.
- Uso offline: la model card indica que la aplicación guarda la carpeta `mp3_32k` localmente para reproducción sin conexión.
- No incluye generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Aplicaciones de lectura o escucha de la Biblia: el conjunto ofrece las 1.377 secciones ya numeradas en el orden de la app, de modo que el reproductor puede mapear cada capítulo a un archivo sin procesamiento adicional.
- Reproducción offline en dispositivos móviles: la model card describe que la app guarda la carpeta `mp3_32k` en el almacenamiento del teléfono, permitiendo escuchar sin conexión.
- Descarga automatizada en pipelines: el comando `hf download Platypidus/Full_KJV_Onyx --include "mp3_32k/*" --local-dir "KJV Bible"` permite integrar la descarga en scripts de despliegue o empaquetado.
- Distribución de audio en formato compacto: los MP3 a 32 kbps reducen el tamaño frente a formatos sin pérdida, adecuado para apps con almacenamiento limitado.
- Sincronización con texto bíblico: al estar numeradas las secciones, es posible alinear cada archivo con el capítulo correspondiente en una interfaz de lectura y audio simultáneos.
- Archivado y espejo del recurso: el ZIP `mp3_32k.zip` facilita la copia íntegra del conjunto para respaldo o redistribución bajo licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica inferencia de modelo: el recurso son archivos MP3, no un modelo que requiera GPU.
- Almacenamiento: el repositorio ocupa 4,7 GB; la carpeta `mp3_32k/` y el ZIP `mp3_32k.zip` contienen el mismo audio (los MP3 no se comprimen de forma significativa).
- Reproducción: cualquier dispositivo con decodificador MP3 (móviles, navegadores, reproductores de escritorio).
- Despliegue: descarga mediante la CLI de Hugging Face (`hf download`) o mediante la propia aplicación, que guarda la carpeta localmente.
- VRAM y GPU recomendadas: no disponibles, al no existir inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Recurso | Tipo | Contenido | Tamano | Licencia |
|---|---|---|---|---|
| Platypidus/Full_KJV_Onyx | Conjunto de audio | Biblia KJV, 1.377 MP3 a 32 kbps | 4,7 GB | MIT |
| Modelos TTS (p. ej. Piper, Coqui) | Modelo de síntesis | Generación de voz a partir de texto | Variable | Variable |
| Otros datasets de audio bíblico | Conjunto de audio | Lecturas de la Biblia | no disponible | no disponible |

No se dispone de datos verificables sobre alternativas concretas en la información proporcionada; la comparativa anterior es orientativa y no debe interpretarse como una evaluación de rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- No se documenta el sistema TTS utilizado ni su arquitectura, por lo que no es posible reproducir la generación del audio.
- El contenido es exclusivamente en inglés (KJV); no hay versiones en otros idiomas.
- La calidad del audio está limitada por la tasa de 32 kbps, adecuada para voz pero no para música o audio de alta fidelidad.
- La numeración de secciones está ligada al orden de una aplicación concreta; reutilizarla en otro contexto requiere remapear índices.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre el texto bíblico ni sobre la voz sintética.
- No se han publicado métricas de calidad subjetiva (MOS) ni evaluaciones de naturalidad de la voz.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Platypidus/Full_KJV_Onyx
- Descarga mediante CLI: `hf download Platypidus/Full_KJV_Onyx --include "mp3_32k/*" --local-dir "KJV Bible"`
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
