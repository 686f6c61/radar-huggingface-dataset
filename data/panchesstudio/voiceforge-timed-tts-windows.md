# PanchesStudio/voiceforge-timed-tts-windows

## Resumen
VoiceForge Timed TTS es un sistema de síntesis de voz orientado al doblaje de diálogos para videojuegos y vídeo, publicado por PanchesStudio en Hugging Face. Su rasgo diferencial es que la síntesis se guía por una duración objetivo extraída de las marcas de tiempo de un fichero de subtítulos SRT: el modelo genera la locución ajustándose a la ventana temporal disponible para cada línea, de modo que el ritmo del intercambio entre personajes se conserve.

El repositorio combina un modelo de texto a voz con una aplicación de escritorio para Windows que lee subtítulos, asigna voces por personaje y exporta el audio resultante en WAV, ya sea como pista única o como ficheros separados. Los idiomas declarados en la model card son inglés y ruso.

No se dispone de información sobre arquitectura, número de parámetros, contexto, licencia ni resultados de benchmarks: la información publicada se limita a la descripción funcional de la aplicación y a las instrucciones de uso, por lo que la evaluación técnica del modelo subyacente queda pendiente de datos del autor.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (distribucion mediante instalador .exe para Windows) |

## Arquitectura y entrenamiento
La model card no publica detalles sobre la arquitectura del modelo (tipo de red, tamaño, mecanismo de condicionamiento por duración) ni sobre el proceso de entrenamiento: no se indica volumen de datos, composición del corpus, ni si se emplearon técnicas de ajuste como RLHF o DPO.

El único dato técnico funcional es la tarea declarada, texto a voz con duración objetivo, y que la aplicación permite marcar la vocal tónica en palabras rusas ambiguas (por ejemplo, за́мок frente a замо́к) mediante anotación de acentuación. La aplicación de escritorio asigna a cada línea del SRT su rango de tiempo y exporta el audio como WAV, y la síntesis se ejecuta localmente una vez instalado el modelo (la conexión a internet puede ser necesaria durante la configuración, según cómo se entreguen los pesos).

## Capacidades
- Síntesis de voz (text-to-speech) condicionada a una duración objetivo obtenida de las marcas de inicio y fin de cada línea de subtítulo.
- Asignación de voces por personaje, reutilizables entre escenas.
- Control de pronunciación mediante marcado de la sílaba tónica en nombres, términos técnicos y palabras ambiguas en ruso.
- Control de entrega ('delivery'): comparación de tomas con distinto tono (calma frente a tensión) manteniendo la misma voz y ventana temporal.
- Importación de subtítulos en formato SRT en el idioma que se desea escuchar.
- Exportación de audio en WAV, como pista única para editor de vídeo o como ficheros separados para integración en un juego.
- Regeneración selectiva de líneas individuales y ajuste de pausas entre réplicas.
- Idiomas: inglés y ruso.
- No se describen capacidades de clonación de voz arbitraria, tool calling ni razonamiento; el uso de voces está sujeto a permiso del usuario.

## Casos de uso
- Doblaje de escenas de videojuego con guion cronometrado: se importa el SRT, se asigna una voz a cada personaje y el modelo sintetiza cada réplica dentro de su ventana de tiempo, lo que permite iterar escena por escena sin salir de la aplicación.
- Localización de juegos indies (EN/RU): los ficheros SRT de diálogo se convierten en WAV separados por línea, listos para ser cargados como assets de audio en el motor del juego.
- Posproducción de vídeo de bajo coste: se genera una pista WAV única para montar sobre la línea de tiempo del editor, respetando las pausas de 0,4 s u otras entre réplicas definidas en los subtítulos.
- Prototipado rápido de guiones: antes de contratar actores de voz, se escucha la escena completa con las voces elegidas y se detectan líneas demasiado largas para su ventana temporal.
- Contenido formativo bilingüe: se producen versiones en inglés y ruso de un mismo material a partir de subtítulos paralelos, con control de acentuación en términos rusos.
- Accesibilidad audiovisual: se generan locuciones para vídeos con subtítulos ya sincronizados, reutilizando directamente sus marcas de tiempo sin un proceso adicional de alineamiento.
- Producción de audio para escenas cortas de trailers o intros: con réplicas de 2-3 segundos, el ajuste de duración objetivo evita cortes o solapes entre personajes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Sistema operativo: Windows x64 exclusivamente (la aplicación de escritorio y el instalador .exe están orientados a Windows; no se declara soporte para Linux ni macOS).
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: instalador .exe para Windows que configura la aplicación y el modelo, con síntesis local tras la instalación. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Tamaño del instalador: 220 (versión 0.1; la unidad no se especifica en la model card).
- Latencia y throughput: no disponibles. La model card advierte de que la duración solicitada es un objetivo, no una garantía: una frase larga en una ventana corta puede sonar acelerada.

## Comparativa con modelos similares
No se dispone de datos técnicos (arquitectura, parámetros, benchmarks) del modelo, por lo que no es posible realizar una comparativa fundamentada con alternativas de la misma categoría.

| Aspecto | VoiceForge Timed TTS | Alternativas |
|---|---|---|
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | no disponible | no disponible |
| Licencia | no disponible | no disponible |
| Disponibilidad | Instalador Windows (.exe) | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinación o de pronunciación errónea: la model card recomienda revisar de oído nombres, abreviaturas y cambios de idioma a mitad de frase.
- La duración solicitada es una guía: una frase larga en una ventana corta puede resultar apresurada; la recomendación del autor es acortar la línea y revisar terminaciones de palabra y pausas.
- El modelo no ajusta movimientos de boca: el alineamiento labial requiere un paso de procesamiento de vídeo separado.
- Para diálogo traducido, la traducción debe prepararse antes de importar el SRT.
- Restricciones de licencia: la licencia no está declarada en la información disponible, por lo que no puede confirmarse el uso comercial sin consultar al autor. El propio autor indica que deben usarse voces con permiso.
- Plataforma: solo Windows x64; la síntesis se ejecuta en local tras la instalación, aunque la configuración puede requerir conexión a internet según la entrega de pesos.
- Dependencia de la precisión de los subtítulos: el modelo orienta el ritmo a las marcas del SRT, de modo que una temporalización incorrecta del subtítulo se traslada al audio.
- Idiomas limitados a inglés y ruso; no se declara soporte de otros idiomas.
- Estado del repositorio: 0 descargas y 1 like en el momento de la consulta, en un espacio de nombre de usuario (PanchesStudio) sin otro respaldo documentado; conviene tratar los resultados en producción con precaución hasta contar con evaluaciones independientes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/PanchesStudio/voiceforge-timed-tts-windows
- README en ruso: ./README.md (referenciado desde la model card del repositorio)
- Ejemplo de escena en inglés (SRT): ./examples/key.en.srt
- Ejemplo de escena en ruso (SRT): ./examples/key.ru.srt
