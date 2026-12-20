# wintas01/whisper-small-yoruba-web

## Resumen

`wintas01/whisper-small-yoruba-web` es una conversión a ONNX y transformers.js del modelo de reconocimiento automático del habla `LyngualLabs/whisper-small-yoruba`, pensada para ejecutarse íntegramente en el navegador. El autor, wintas01, lo publica como componente de la aplicación Smart Secretary Assistant, de modo que la transcripción de audio de reuniones ocurra en el dispositivo del usuario sin subir datos a ningún servidor.

El modelo deriva de la familia Whisper small de OpenAI (arquitectura transformer encoder-decoder para ASR) y está especializado en yoruba, un idioma de bajos recursos. La conversión aplica cuantización de pesos a 8 bits en el decodificador (y, según el nombre del fichero, también en el encoder en algunos artefactos), lo que reduce el tamaño del repositorio a unos 0,2 GB y permite la inferencia en WebAssembly o WebGPU mediante transformers.js.

Su relevancia actual es práctica: demuestra un flujo de privacidad por diseño (procesamiento local en el navegador) para ASR en un idioma africano poco cubierto por los modelos comerciales, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (transformer encoder-decoder para ASR) |
| Parametros totales | No disponible (Whisper small tiene ~244 M en su versión original; la conversión cuantizada no declara el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper small original: ventana de audio de 30 segundos) |
| Tipos de cuantizacion | Pesos de 8 bits en el decodificador (y en el encoder en los ficheros indicados por nombre) |
| Idiomas soportados | Yoruba (especialización del modelo base); no se declara lista oficial de idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper small: un encoder que procesa espectrogramas log-mel de audio y un decoder autorregresivo que genera tokens de texto, con atención encoder-decoder. El modelo base `LyngualLabs/whisper-small-yoruba` fue ajustado para yoruba a partir de un checkpoint Whisper small; no se dispone de detalles del dataset de ajuste, número de tokens de audio ni si hubo etapas de RLHF o DPO.

La innovación de esta publicación no está en el entrenamiento, sino en el empaquetado: conversión a ONNX con cuantización de 8 bits para ejecución en navegador con transformers.js. Esto habilita inferencia local sin backend, a costa de una posible pérdida de precisión frente a los pesos originales en float16/float32. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en yoruba, con salida de texto a partir de audio.
- Ejecución en navegador mediante transformers.js sobre ONNX, en WebAssembly o WebGPU.
- Procesamiento local: el audio no se envía a servidores externos.
- No se documenta soporte de traducción, detección de idioma, marcas de tiempo, tool calling ni capacidades multimodales más allá de audio a texto.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones en el navegador: la aplicación Smart Secretary Assistant captura audio y lo transcribe en el dispositivo del usuario con el modelo ONNX, evitando subir grabaciones confidenciales a la nube.
- Herramientas de accesibilidad para hablantes de yoruba: subtitulado en tiempo casi real de vídeos o charlas en el navegador sin instalar software.
- Aplicaciones web sin backend de ASR: cualquier página que necesite transcripción puntual puede cargar el modelo (~0,2 GB) y ejecutarlo en cliente con transformers.js.
- Investigación en ASR de bajos recursos: punto de partida reproducible y ligero para comparar el efecto de la cuantización 8-bit en yoruba frente al modelo base.
- Prototipado de asistentes de voz locales: integración en extensiones o PWA que requieran privacidad por diseño sin infraestructura de servidor.
- Educación y documentación de idiomas: transcripción de material oral en yoruba para generar apuntes o corpus textuales en entornos con conectividad limitada.
- Evaluación de despliegue edge: referencia para medir latencia y consumo de memoria de Whisper small cuantizado en navegadores con WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,2 GB, por lo que la inferencia en navegador requiere del orden de unos cientos de MB de memoria; no se publica una cifra exacta.
- GPU recomendadas: no disponible; al ejecutarse en navegador, depende de WebGPU (Chrome/Edge con GPU integrada o dedicada) o de WebAssembly en CPU.
- Compatibilidad con GPU de consumo: sí, por el tamaño reducido y la cuantización 8-bit; no se detallan modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: transformers.js en navegador (WebAssembly/WebGPU); el formato ONNX también puede servirse con ONNX Runtime en otros entornos, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wintas01/whisper-small-yoruba-web | No disponible (~244 M en Whisper small) | No disponible (30 s en Whisper small) | Yoruba | Apache-2.0 | Hugging Face, ONNX/transformers.js |
| LyngualLabs/whisper-small-yoruba | No disponible (~244 M) | No disponible (30 s en Whisper small) | Yoruba | Apache-2.0 | Hugging Face (modelo base) |
| openai/whisper-small | ~244 M | 30 s | Multilingüe (99 idiomas) | MIT | Hugging Face |

El modelo aquí descrito es una versión cuantizada y orientada a navegador del segundo; frente a `openai/whisper-small`, sacrifica cobertura multilingüe general a cambio de especialización en yoruba y despliegue local en cliente.

## Limitaciones y advertencias

- La cuantización a 8 bits puede degradar la precisión de transcripción respecto al modelo base en float16/float32; no se publican métricas (WER) que lo cuantifiquen.
- Especializado en yoruba: el rendimiento en otros idiomas no está garantizado ni documentado.
- Ventana de audio limitada (heredada de Whisper small, 30 s por segmento); audios largos requieren troceado y ensamblado externo.
- Riesgo de alucinación típico de Whisper en audio ruidoso, silencios o música, con posibles repeticiones o texto inventado.
- Sesgos del modelo base desconocidos; no se documenta composición del dataset de ajuste.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación de avisos; el autor indica que todo el crédito corresponde a los autores del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y mantenimiento no verificables.
- No se documentan requisitos mínimos de navegador ni compatibilidad WebGPU/WebAssembly.

## Enlaces

- Hugging Face: https://huggingface.co/wintas01/whisper-small-yoruba-web
- Modelo base: https://huggingface.co/LyngualLabs/whisper-small-yoruba
- Whisper small original: https://huggingface.co/openai/whisper-small
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
