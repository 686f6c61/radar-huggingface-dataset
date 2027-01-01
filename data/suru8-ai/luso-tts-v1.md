# suru8-ai/luso-tts-v1

## Resumen

luso-tts-v1 es un modelo de texto a voz (TTS) especializado en chichewa (chinyanja), la lengua principal de Malaui, desarrollado por suru8-ai como parte de la familia Luso de modelos de lengua para Malaui de Rexplore Research Labs. Se trata de un fine-tuning completo de openbmb/VoxCPM2, un modelo base que no incluia chichewa en su entrenamiento, con 2.290.004.544 parametros y un decodificador de audio adicional que produce audio mono a 48 kHz, en modo completo o en streaming.

El modelo resuelve un problema concreto: apenas existen voces sinteticas abiertas de calidad para chichewa. Segun la evaluacion del autor sobre 120 frases del conjunto de test FLEURS traducidas por un reconocedor independiente (w2v-BERT chichewa), luso-tts-v1 obtiene un 27,4 % de WER y un 3,9 % de CER, frente al 40,5 % / 9,1 % de VoxCPM2 y en linea con MMS-TTS chichewa de Meta (26,9 % / 4,4 %), que ademas es no comercial.

Es relevante porque combina licencia Apache-2.0 con uso comercial permitido, clonacion de voz a partir de clips de 3 a 10 segundos, salida en streaming y un coste de inferencia modesto (unos 6 GB de VRAM). El repositorio ocupa 5,0 GB en pesos de 16 bits. No hay resultados de benchmarks publicados ni pruebas de escucha formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje autorregresivo con decodificador de difusion (voxcpm2) |
| Parametros totales | 2.290.004.544 (mas el decodificador de audio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 pasos (secuencia mas larga) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Chichewa / chinyanja (codigo `ny`) |
| Licencia | Apache-2.0 (uso comercial permitido) |
| Formato de pesos | safetensors en bfloat16 (modelo); fichero PyTorch para el decodificador de audio |

## Arquitectura y entrenamiento

El modelo sigue un esquema de tres etapas: un modelo de lenguaje autorregresivo lee el texto (y el clip de voz de referencia, si existe) y planifica el habla paso a paso; un pequeno modelo de difusion convierte cada paso en caracteristicas de sonido detalladas; y un decodificador de audio transforma esas caracteristicas en audio de 48 kHz. El modelo de lenguaje principal tiene 28 capas, anchura 2.048, feed-forward de 6.144 y 16 cabezas de atencion. Existe un segundo modelo de lenguaje de 8 capas para el detalle fino del sonido. Las caracteristicas de sonido son 64 valores por paso, procesados de 4 en 4, con una secuencia maxima de 8.192 pasos.

El entrenamiento parte de openbmb/VoxCPM2, que no incluye chichewa, y aplica un fine-tuning completo del modelo durante 4 epocas con tasa de aprendizaje 1e-5 y lotes de 32 grabaciones (8 x 4). El decodificador de audio no se modifico. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del conjunto de datos de entrenamiento, ni si se emplearon tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Sintesis de voz en chichewa (chinyanja) a 48 kHz, mono, en modo completo o en streaming (el audio empieza a reproducirse antes de terminar la frase).
- Clonacion de voz: con un clip de 3 a 10 segundos, la transcripcion exacta de ese clip y una semilla fija, mantiene la misma voz entre generaciones.
- Continuacion de estilo mediante `prompt_wav_path` y `prompt_text`.
- Control de la fidelidad al texto y a la voz con `cfg_value` (por defecto 2,0) y control de calidad/tiempo con `inference_timesteps` (por defecto 10).
- Generacion por pasos con semilla configurable (`torch.manual_seed`) para reproducir una voz concreta.
- No soporta otros idiomas, ni tool calling, ni razonamiento multimodal, ni vision o audio de entrada mas alla del clip de referencia para clonacion.

## Casos de uso

- Lectura de noticias y boletines en chichewa: el modelo genera audio de 48 kHz a partir de texto plano, adecuado para portales de radio comunitaria o boletines diarios en malaui.
- Informacion sanitaria y mensajes publicos: lectura en voz alta de avisos de salud o administrativos para poblacion con baja alfabetizacion, con la ventaja de la licencia Apache-2.0 para uso institucional.
- Atencion telefonica y lineas de voz: la salida en streaming permite empezar a responder antes de generar la frase completa, lo que reduce la latencia percibida en menus o asistentes telefonicos.
- Accesibilidad para personas con discapacidad visual: convertir articulos, correos o documentos en audio con una voz estable gracias a la clonacion con clip de referencia y semilla fija.
- Educacion y materiales escolares: sintetizar lecciones o cuentos en chichewa para escuelas con conectividad limitada, generando los audios por lotes y distribuyendolos como ficheros WAV.
- Desarrollo de una voz propia para una organizacion: usar un clip de 3 a 10 segundos de un locutor con consentimiento para fijar una voz de marca y generar contenido recurrente con el mismo timbre.
- Base para fine-tuning adicional: al publicarse como fine-tuning de VoxCPM2 con libreria `voxcpm`, puede servir de punto de partida para variantes dialectales o para otras lenguas bantu cercanas.

## Benchmarks y rendimiento

Evaluacion sobre 120 frases de chichewa del conjunto de test publico FLEURS, transcritas por un reconocedor independiente (w2v-BERT chichewa). WER y CER: menor es mejor.

| Sistema | WER | CER |
|---|---|---|
| MMS-TTS Chichewa (Meta, una voz, no comercial) | 26,9 % | 4,4 % |
| luso-tts-v1 | 27,4 % | 3,9 % |
| VoxCPM2 (modelo base) | 40,5 % | 9,1 % |
| Grabaciones de personas reales | 33,9 % | 7,4 % |

Datos adicionales reportados por el autor: la similitud de voz medida con embeddings de hablante WavLM al clonar desde un clip es de 0,95, frente a unos 0,80 entre dos personas distintas. No se han publicado pruebas de escucha (MOS) ni evaluaciones de naturalidad.

## Requisitos de hardware

- VRAM estimada: unos 6 GB para inferencia con pesos en bfloat16, segun el autor.
- GPU recomendadas: NVIDIA A10G (referencia del autor, con un rendimiento de aproximadamente 0,8 segundos de computo por segundo de audio generado). Cualquier GPU con 6 GB o mas de VRAM deberia ser suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (por ejemplo RTX 3060 de 12 GB, RTX 4060 Ti o superiores). No se confirma soporte en GPU integradas ni en CPU.
- Opciones de despliegue: libreria `voxcpm` (version 2.0.3) con PyTorch 2.10.0, torchaudio 2.10.0 y torchcodec 0.10.0, sobre Python 3.12. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,8 s de computo por segundo de audio en A10G; el modo streaming reduce la latencia hasta el primer fragmento audible.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | WER (FLEURS, 120 frases) | CER | Licencia | Clonacion de voz |
|---|---|---|---|---|---|---|
| luso-tts-v1 | 2,29 B | Chichewa | 27,4 % | 3,9 % | Apache-2.0 | Si (clip de 3-10 s) |
| MMS-TTS Chichewa (Meta) | No disponible en la informacion | Chichewa | 26,9 % | 4,4 % | No comercial (segun el autor) | No, una sola voz |
| VoxCPM2 (openbmb) | No disponible en la informacion | Sin chichewa | 40,5 % | 9,1 % | No disponible en la informacion | Si (modelo base) |

## Limitaciones y advertencias

- Solo chichewa: no esta destinado a otros idiomas.
- El tono no siempre es correcto: el chichewa usa la altura tonal para distinguir palabras y tiempos verbales, pero la ortografia no lo refleja y el modelo debe adivinarlo.
- Puede sonar a lectura en voz alta mas que a conversacion espontanea.
- Numeros, abreviaturas y nombres extranjeros funcionan mejor si se escriben tal como deben pronunciarse.
- Los textos muy cortos a veces se generan mal; se recomienda probar otra semilla.
- Riesgo de alucinacion fonetica y de pronunciacion incorrecta en palabras fuera de dominio; no hay prueba de escucha formal que mida naturalidad.
- Sin un clip de referencia, el modelo elige una voz nueva para cada texto, lo que puede generar variabilidad entre llamadas.
- Uso responsable: clonar una voz solo con consentimiento claro de la persona; no usar para suplantacion o enganos; avisar a los oyentes de que el audio es generado por IA.
- El repositorio no incluye grabaciones de ningun hablante.
- Dependencias muy fijadas (voxcpm 2.0.3, PyTorch 2.10.0): versiones mas recientes de PyTorch no funcionan todavia con la libreria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suru8-ai/luso-tts-v1
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Reconocedor usado en la evaluacion: https://huggingface.co/CLEAR-Global/w2v-bert-2.0-chichewa_34_307h
- Rexplore Research Labs: https://rexplore.ai
