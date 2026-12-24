# optimainetwork/OptimAI-Sound-Edge

## Resumen

OptimAI Sound Edge es un modelo pequeño de generacion de efectos de sonido (foley) a partir de texto, orientado a ejecucion en el dispositivo (on-device) y en navegador. Lo desarrolla OptimAI (optimai.studio) como parte de la familia OptimAI Edge de modelos reducidos para creadores. El modelo resuelve la generacion de efectos de sonido estéreo a 48 kHz sin GPU ni servidor: el repositorio ocupa unos 0,1 GB y el paquete completo con dependencias ronda los 118 MB.

Tecnicamente, es un ajuste fino de dos modelos base de OpenMOSS y Sentence Transformers: el tokenizador/decoder de audio MOSS-Audio-Tokenizer-Nano y el codificador de texto multilingüe paraphrase-multilingual-MiniLM-L12-v2, ambos reducidos y adaptados. El modelo se distribuye en formato ONNX y se ejecuta con `onnxruntime` o `onnxruntime-web` sobre WebAssembly, lo que permite generar efectos de sonido directamente en una pagina web o en aplicaciones sin conexion.

Su relevancia actual radica en que propone una alternativa local y ligera a los modelos de text-to-audio en la nube, con licencia Apache 2.0 y uso comercial permitido, y con un pipeline documentado de cuatro grafos ONNX (lector, student y cuatro decoders) que los desarrolladores pueden integrar en flujos de produccion creativa sin infraestructura de servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline ONNX de grafos encadenados: codificador de texto (`reader.onnx`), modelo `student.onnx` de difusion por pasos sobre ruido (8 pasos) y decoder de audio en cuatro piezas (`decoder-0.onnx` a `decoder-3.onnx`), derivado de MOSS-Audio-Tokenizer-Nano |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limitado por duracion: 1 a 10 segundos de audio por peticion) |
| Tipos de cuantizacion | no disponible (formato ONNX; el tamaño del repo es de 0,1 GB) |
| Idiomas soportados | Ingles (en) y multilingüe: entrenado con descripciones en 17 idiomas, aunque solo el ingles esta medido |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`reader.onnx`, `student.onnx`, `decoder-0.onnx` a `decoder-3.onnx`) y metadatos en `sound.json` |

## Arquitectura y entrenamiento

El modelo es un pipeline de generacion de audio condicionada por texto. La descripcion textual se codifica mediante un modelo derivado de `paraphrase-multilingual-MiniLM-L12-v2` (que ademas fue reentrenado). A continuacion, el modulo `student.onnx` convierte ruido en codigos de audio en 8 pasos, y cuatro grafos `decoder-0.onnx` a `decoder-3.onnx` sintetizan el audio estéreo a 48 kHz a partir de esos codigos. En navegador, para ahorrar memoria, los dos ultimos decoders se ejecutan en fragmentos superpuestos segun el plan definido en `sound.json` (lead-in y pieza). La salida es audio estéreo a 48 kHz con duraciones de entre 1 y 10 segundos.

El componente de audio deriva de `MOSS-Audio-Tokenizer-Nano` de OpenMOSS, reducido y reentrenado por OptimAI. El modelo maestro fue `MOSS-SoundEffect-v2.0` (OpenMOSS, Apache 2.0), y el ajuste se realizo mediante destilacion hacia el modelo `student`. El autor indica que el modelo fue entrenado con peticiones en 17 idiomas y evaluado con 1.100 peticiones reservadas fuera de entrenamiento, mediante un comprobante automatico (no silencioso, no cortado y coherente con la descripcion), no una prueba de escucha humana.

## Capacidades

- Generacion de efectos de sonido (foley) a partir de descripciones en texto, con salida estéreo a 48 kHz.
- Control de duracion: entre 1 y 10 segundos por sonido.
- Reproducibilidad y variacion de tomas mediante semilla (`seed`) para generar varias versiones de un mismo efecto.
- Entrenado para aceptar descripciones en 17 idiomas, aunque las mediciones se realizaron sobre todo en ingles.
- Ejecucion on-device: en Python con `onnxruntime` y en navegador con `onnxruntime-web` sobre WebAssembly, sin GPU ni servidor.
- Recomendacion de prompt: describir uno o dos eventos en orden, indicando objeto y lugar (por ejemplo, "glass bottle rolls on a concrete floor").
- No genera voz, canto ni musica; su dominio son los efectos de sonido y ambientes.

## Casos de uso

- Produccion audiovisual y trailers: generar efectos concretos (puerta chirriando y cerrándose de golpe, lluvia sobre techo de hojalata) sin banco de efectos ni licencias adicionales, gracias a la salida estéreo a 48 kHz y al control de duracion de 1 a 10 segundos.
- Videojuegos indie y prototipado rapido: crear tomas de foley de forma iterativa cambiando la semilla para obtener variaciones de pasos, punteros o impactos, integrándolo en el pipeline de assets sin depender de servicios externos.
- Redes sociales y videos cortos: generar ambientes de fondo (lluvia, calle, aula, multitud, naturaleza) on-device para editoriales que trabajan en local y necesitan efectos breves de 1 a 10 segundos.
- Aplicaciones web offline o con privacidad por diseño: ejecutar el pipeline ONNX/WASM en el navegador del usuario, manteniendo las descripciones en el dispositivo y evitando el coste de servidores de text-to-audio.
- Edicion en dispositivos sin GPU: portatiles, furgonetas de rodaje o puestos sin acelerador grafico pueden usar el modelo porque funciona sobre CPU con `onnxruntime`, en un paquete de unos 118 MB.
- Herramientas de accesibilidad y educativas: sintetizar sonidos descriptivos (pasos, lluvia, pájaros) a partir de texto para explicaciones o actividades interactivas en local.
- Integracion en SDKs de terceros: al estar los grafos ONNX y el plan de decoders documentados en `sound.json`, un desarrollador puede integrar el modelo en su propio runtime o en una app nativa con ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor informa de dos metricas propias de calidad y velocidad, sin comparativa frente a otros modelos:

| Metrica | Resultado | Notas |
|---|---|---|
| Tasa de resultados utiles | ~91 de 100 (91,7 / 91,2 / 91,1 en tres arranques aleatorios) | Sobre 1.100 peticiones fuera de entrenamiento; comprobacion automatica, no escucha humana |
| Tasa en sonidos con tono (campanas, timbres, bocinas, silbatos) | ~77 de 100 utiles | Peor caso documentado; tambien los vehiculos en paso |
| Velocidad en escritorio (Apple M1 Pro, navegador) | 5 s de audio en ~2,6 s la primera vez y ~2,1 s despues | Memoria maxima de la pagina: 738 MB |
| Rendimiento en movil | no disponible | Segun el autor, aun no medido |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo ejecuta sobre CPU con `onnxruntime` o `onnxruntime-web`. El paquete completo ocupa unos 118 MB y el repo 0,1 GB.
- GPU recomendadas: no requiere GPU. El autor no documenta requisitos de GPU.
- Cabe en hardware consumer: si; funciona en escritorio y se ejecuta en navegador via WebAssembly. En un Apple M1 Pro (CPU) sintetiza 5 s de audio en ~2,1-2,6 s. No hay datos publicados para telefonos.
- Opciones de despliegue: `onnxruntime` en Python (el repo incluye `example.py`), `onnxruntime-web` en navegador con WebAssembly. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este pipeline ONNX.
- Latencia y throughput estimados: ~2,1-2,6 s por cada 5 s de audio en Apple M1 Pro en navegador; pico de memoria medido de 738 MB. No hay mediciones en otros equipos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OptimAI Sound Edge | Text-to-audio ONNX on-device (student + decoder) | no disponible (repo de 0,1 GB) | 1 a 10 s por efecto | Apache 2.0 | Hugging Face, ONNX + WASM |
| MOSS-SoundEffect-v2.0 (OpenMOSS) | Text-to-audio; modelo maestro de este | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Hugging Face |
| MOSS-Audio-Tokenizer-Nano (OpenMOSS) | Tokenizador/decoder de audio (base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| paraphrase-multilingual-MiniLM-L12-v2 (Sentence Transformers) | Codificador de texto multilingüe (base) | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |

El resto de datos comparativos (tamaños exactos, evaluaciones cuantitativas, latencias) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance limitado a efectos de sonido y ambientes: no genera voz, canto ni musica, por lo que no debe emplearse como modelo de text-to-speech ni de generacion musical.
- Debilidad conocida en sonidos con tono: campanas, timbres, bip, bocinas, silbatos y sting musicales cortos salen apagados o ruidosos (~77 de 100 utiles). Tambien empeora en vehiculos pasando.
- Duracion restringida: 1 a 10 segundos por sonido, lo que limita ambientes o secuencias largas sin concatencion externa.
- Eventos compuestos: con dos eventos en una misma peticion es posible que uno se pierda.
- Multilingüismo poco verificado: aunque se entreno con descripciones en 17 idiomas, las mediciones se hicieron en ingles y el rendimiento en otros idiomas es menos seguro.
- La tasa de ~91/100 se obtuvo con comprobaciones automaticas (no silencioso, no cortado, coherente con la descripcion), no con pruebas de escucha humana; puede sobreestimar la utilidad percibida.
- Riesgo de alucinacion sonora y de desviaciones respecto a la descripcion: si una toma no encaja, el autor recomienda probar otra semilla, lo que exige un bucle de seleccion en produccion.
- Sin mediciones en movil: no hay datos de rendimiento ni de memoria en telefonos.
- Licencia Apache 2.0 con credenciales a terceros (MOSS-Audio-Tokenizer-Nano y MiniLM-L12-v2); el uso comercial esta permitido, pero conviene revisar `NOTICE.txt` para cumplir con las obligaciones de atribucion.
- Modelo recien publicado (creado el 2026-12-24, 0 descargas y 0 likes en el momento de la ficha): sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/optimainetwork/OptimAI-Sound-Edge
- Muestras de audio del autor: https://huggingface.co/optimainetwork/OptimAI-Sound-Edge/resolve/main/samples/door.mp3 (y `rain.mp3`, `footsteps.mp3`, `waves.mp3`, `keyboard.mp3`, `crowd.mp3` en la misma carpeta)
- Licencia: https://huggingface.co/optimainetwork/OptimAI-Sound-Edge/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/optimainetwork/OptimAI-Sound-Edge/blob/main/NOTICE.txt
- Sitio del autor: https://optimai.studio
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- Modelo base de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano
- Modelo base de texto: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
