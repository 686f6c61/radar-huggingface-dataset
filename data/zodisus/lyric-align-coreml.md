# zodisus/lyric-align-coreml

## Resumen

Lyric Align Core ML es un paquete Core ML de 199,96 MB derivado de Cohere Transcribe 2 Nano (CohereLabs/cohere-transcribe-2.0-nano) que realiza alineamiento forzado de letras de canciones a nivel de palabra y sílaba sobre audio cantado. El autor, zodisus, lo ha ajustado (fine-tuning) para voz cantada, podado a los bloques del encoder utilizados por las cabezas de temporización, cuantizado a pesos mixtos de 4, 6 y 8 bits y exportado a Core ML para su uso en iOS 18+ y macOS 15+.

El modelo no genera transcripciones ni texto libre: devuelve logits de alineamiento y de fronteras temporales que la aplicación anfitriona debe convertir en marcas de tiempo implementando el preprocesado log-mel de Cohere, la tokenización de alineamiento y la decodificación de referencia. Su relevancia radica en que ofrece una alternativa compacta y ejecutable en dispositivo (on-device) para sincronizar letras con audio, un problema habitual en karaoke, aplicaciones de letras y herramientas de producción musical, sin depender de servicios en la nube.

El repositorio es pequeño (0,2 GB) y no registra descargas ni valoraciones en el momento de la consulta. La evaluación publicada se limita a 250 unidades de sílaba anotadas en cuatro canciones en inglés, con un error absoluto medio de frontera de 75,96 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (derivado de Cohere Transcribe 2 Nano), podado a los bloques del encoder usados por las cabezas de temporizacion, con cabezas de alineamiento y de fronteras |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 3000 frames de 10 ms, es decir, 30 s de audio; salida de 375 frames a 80 ms) |
| Tipos de cuantizacion | Pesos mixtos de 4, 6 y 8 bits (cuantizacion integrada en el paquete Core ML) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage) |

## Arquitectura y entrenamiento

El modelo parte de Cohere Transcribe 2 Nano y conserva unicamente los bloques del encoder que alimentan las cabezas de temporizacion, lo que reduce el tamano del paquete a 199,96 MB. Sobre esa base se aplico un ajuste fino orientado a voz cantada (singing) y posteriormente una cuantizacion de pesos mixta en 4, 6 y 8 bits antes de la exportacion a Core ML. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

La interfaz del paquete expone cuatro tensores: `mel` (1 x 3000 x 128, caracteristicas log-mel de Cohere a partir de audio mono de 16 kHz rellenado con ceros a la derecha), `valid` (1 x 3000, mascara float32 de frames reales), `token_scores` (1 x 375 x 14965, logits del vocabulario de alineamiento a 80 ms por frame) y `boundary_scores` (1 x 3000 x 2, logits de inicio y fin a 10 ms por frame). El modelo no incluye el preprocesado ni la decodificacion: la aplicacion anfitriona debe implementar el preprocesado log-mel de Cohere, la tokenizacion de alineamiento y la decodificacion de referencia. Para temporizar silabas individualmente, las letras deben suministrarse con espacios entre silabas.

## Capacidades

- Alineamiento forzado de letras suministradas por el usuario sobre audio de canciones, a nivel de palabra y de silaba.
- Prediccion de logits de fronteras de inicio y fin con resolucion de 10 ms por frame.
- Prediccion de logits de vocabulario de alineamiento con resolucion de 80 ms por frame (375 frames para 30 s de audio).
- Procesamiento de audio mono a 16 kHz mediante caracteristicas log-mel compatibles con Cohere.
- Ejecucion en dispositivo en iOS 18+ y macOS 15+ mediante Core ML.
- No realiza generacion de texto, transcripcion libre ni traduccion; tampoco se documenta soporte de tool calling, agentes o razonamiento multi-paso.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Karaoke y letras sincronizadas en aplicaciones moviles: el modelo devuelve `boundary_scores` a 10 ms por frame, lo que permite resaltar la silaba activa en tiempo real en una app iOS o macOS sin conexion a red.
- Edicion de video y subtitulado musical: integrado en un pipeline de postproduccion, permite generar marcas de tiempo por palabra para letras de canciones y exportarlas a formatos de subtitulos, con la ventaja de ejecutarse localmente y evitar el envio de audio a terceros.
- Herramientas de practica vocal y aprendizaje de idiomas: al alinear letras con audio cantado, la aplicacion puede medir desviaciones de tempo y mostrar al usuario en que punto de la letra se encuentra, usando la resolucion de 10 ms de las fronteras.
- Analisis musicologico y de interpretacion: investigadores pueden extraer tiempos de inicio y fin por silaba en grabaciones para estudiar fraseo, rubato o articulacion, dado que el paquete es pequeno y reproducible en un portatil Apple Silicon.
- Sincronizacion de letras en reproductores de musica: un reproductor puede cargar el paquete y alinear letras aportadas por el usuario con la pista de audio en el dispositivo, sin depender de bases de datos de letras sincronizadas de terceros.
- Prototipado rapido en Xcode: el ejemplo en Swift incluido en la model card carga el modelo compilado y devuelve los logits, lo que sirve como base para construir funciones de temporizacion en apps existentes para iOS 18+ o macOS 15+.
- Verificacion de calidad de grabaciones: comparar las fronteras predichas con las anotadas permite detectar tomas con errores de pronunciacion o desalineaciones en sesiones de grabacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion propia del autor, realizada con el paquete compilado en Xcode y probada en un Mac con chip M4:

| Metrica | Valor | Condiciones |
|---|---|---|
| Error absoluto medio de frontera | 75,96 ms | 250 unidades de silaba anotadas en cuatro canciones en ingles |
| Unidades con ambas fronteras dentro de 100 ms | 62,0 % | Mismo conjunto |
| Rendimiento en iPhone | no medido | Pendiente de evaluacion |

El autor advierte que estos clips formaron parte del desarrollo, por lo que no constituyen una evaluacion independiente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete ocupa 199,96 MB en disco con pesos mixtos de 4, 6 y 8 bits, por lo que la huella en memoria es del orden de unos cientos de MB, incluidos los tensores de entrada y salida.
- GPU recomendadas: el autor lo probo en un Mac con chip M4; no se documentan pruebas en A100, H100 ni RTX 4090, y el formato Core ML esta orientado a hardware Apple (Neural Engine y GPU integrada).
- Cabe en hardware de consumo: si, en equipos Apple con iOS 18+ o macOS 15+; no hay soporte documentado para GPU NVIDIA ni para CPU x86.
- Opciones de despliegue: Core ML mediante Xcode (anadir `LyricAlign.mlpackage` a un target de iOS 18+ o macOS 15+) y el ejemplo en Swift incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles; el rendimiento en iPhone esta pendiente de medir.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card solo referencia el modelo base Cohere Transcribe 2 Nano, del que este paquete es un derivado podado, cuantizado y ajustado para alineamiento de letras cantadas, sin cifras comparativas publicadas.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lyric Align Core ML | no disponible | 30 s de audio por inferencia (3000 frames de 10 ms) | Alineamiento forzado de letras en audio cantado | Apache 2.0 | Paquete Core ML en Hugging Face |
| Cohere Transcribe 2 Nano | no disponible | no disponible | Modelo base de transcripcion | no disponible | Hugging Face (CohereLabs) |
| Alternativas de alineamiento forzado | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura linguistica limitada al ingles; no hay soporte documentado para otros idiomas.
- Evaluacion muy reducida (250 unidades de silaba en cuatro canciones) y realizada por el propio autor sobre clips que formaron parte del desarrollo, con riesgo de sesgo de evaluacion.
- El rendimiento en iPhone no se ha medido; solo hay datos de un Mac con M4.
- El modelo no es autocontenido: requiere que la aplicacion anfitriona implemente el preprocesado log-mel de Cohere, la tokenizacion de alineamiento y la decodificacion de referencia, lo que anade complejidad de integracion y superficie de error.
- La entrada esta fija a 30 s de audio (3000 frames de 10 ms) con relleno de ceros; audios mas largos deben segmentarse.
- Para temporizar silabas individualmente es obligatorio suministrar las letras con espacios entre silabas; un formato incorrecto degrada el alineamiento.
- Dependencia de plataforma: el paquete Core ML esta orientado a iOS 18+ y macOS 15+; no es portable a entornos Linux o GPU NVIDIA sin conversion.
- Riesgo de alucinacion de fronteras en pasajes sin voz, coros superpuestos o audio con ruido, dado que el modelo fue ajustado para voz cantada y no se documentan analisis de robustez.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del modelo base Cohere Transcribe 2 Nano, cuya licencia no se detalla en la informacion disponible.
- Repositorio sin descargas ni valoraciones en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zodisus/lyric-align-coreml
- Modelo base Cohere Transcribe 2 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Resultado de busqueda web (sin relacion directa con el modelo): https://www.reddit.com/r/accelerate/
