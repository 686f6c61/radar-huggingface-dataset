# thkzt/lyra-studio-models

## Resumen

Lyra Studio alignment models es un repositorio de dos conversiones a ONNX con cuantización int8 de modelos wav2vec2 CTC, publicadas por el usuario thkzt. No se trata de un modelo entrenado desde cero, sino de artefactos de inferencia derivados de `facebook/wav2vec2-large-960h-lv60-self` (ingles) y `jonatasgrosman/wav2vec2-large-xlsr-53-german` (aleman). Su proposito concreto es el alineamiento forzado de letras de canciones: dado un audio vocal y una transcripcion, el modelo produce probabilidades por fotograma de cada caracter, y un algoritmo de alineamiento CTC las convierte en marcas de tiempo.

El caso de uso declarado es Lyra Studio, un editor de video karaoke que necesita sincronizar la letra con la pista vocal de forma automatica. Cada fotograma cubre 20 ms de audio, lo que da una resolucion temporal suficiente para el resaltado de silabas en karaoke. Los pesos son int8 en las matrices del transformer, mientras que el codificador convolucional de caracteristicas permanece en float.

La relevancia practica es doble: por un lado, ofrece una via de despliegue ligera (339 MB por modelo, unos 1,7-2 GB de pico de memoria en CPU) sin dependencia de PyTorch; por otro, la evaluacion del autor indica que la cuantizacion int8 no degrada de forma medible la precision respecto a los pesos float. La licencia Apache-2.0 permite uso comercial manteniendo la atribucion a los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer CTC sobre extractor convolucional de caracteristicas) |
| Parametros totales | no disponible (los modelos base wav2vec2-large rondan los 300 M, pero el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada de longitud variable; salida a 50 fotogramas por segundo, un fotograma cada 20 ms) |
| Tipos de cuantizacion | int8 dinamica en pesos MatMul del transformer; codificador convolucional en float |
| Idiomas soportados | ingles (modelo 960h), aleman (modelo XLSR-53 aleman) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), con `vocab.json` por carpeta |
| Tamano por modelo | 339 MB |
| Tamano del repo | 0,7 GB |
| Entrada | `input_values`: float32 `[batch, samples]`, 16 kHz mono, normalizado a media cero y varianza unitaria |
| Salida | `logits`: float32 `[batch, frames, vocab]` |

## Arquitectura y entrenamiento

Los modelos subyacentes son wav2vec2-large en configuracion CTC. El extractor convolucional convierte la onda de audio a una secuencia de representaciones latentes; el transformer contextualiza esas representaciones y una cabeza lineal produce logits por fotograma sobre el vocabulario de caracteres. El blank de CTC es `<pad>` y el caracter `|` separa palabras. La conversion a ONNX se realizo con torch 2.4.1 y transformers 4.46.3, y la cuantizacion dinamica con onnxruntime 1.23.2; solo los pesos MatMul del transformer pasan a int8.

No hay entrenamiento propio en este repositorio: los pesos provienen de los modelos originales en revisiones fijadas (`54074b1c...` para el ingles y `4b8a0295...` para el aleman). El modelo ingles fue entrenado por Meta AI sobre 960 horas de LibriSpeech con autoentrenamiento (lv60-self); el aleman es un fine-tuning de XLSR-53 realizado por Jonatas Grosman. No se documentan en la model card detalles adicionales sobre datos de entrenamiento, RLHF ni innovaciones de decodificacion.

## Capacidades

- Reconocimiento de voz CTC en ingles y aleman, con salida de probabilidades por fotograma.
- Alineamiento forzado de transcripciones contra audio: la funcion principal del repositorio.
- Generacion de marcas de tiempo a resolucion de 20 ms, adecuada para sincronizacion de letras.
- Funcionamiento sobre stems vocales aislados, segun el flujo de evaluacion del autor.
- Inferencia en CPU sin PyTorch, mediante ONNX Runtime.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No soporta vision, audio generativo ni modo de razonamiento explicito.
- Capacidades multilingues limitadas a los dos idiomas de los modelos base.

## Casos de uso

- Sincronizacion de letras en karaoke: el flujo natural del repositorio. Se pasa el stem vocal y la letra, se obtienen los logits por fotograma y se aplica alineamiento CTC para obtener el inicio de cada silaba.
- Generacion de subtitulos con tiempos por palabra: a partir de una transcripcion existente, el alineamiento forzado produce marcas temporales mas precisas que un ASR convencional con segmentos largos.
- Edicion de video musical: integracion en pipelines de postproduccion para marcar cortes o efectos sobre las silabas detectadas.
- Verificacion de calidad de transcripciones: comparar la transcripcion con la alineacion obtenida permite detectar lineas mal transcritas o desincronizadas.
- Herramientas de aprendizaje de idiomas: resaltado en tiempo real de la palabra cantada o hablada en ingles o aleman.
- Procesamiento por lotes en servidor sin GPU: con 1,7-2 GB de pico de memoria y unos 18 s por cancion de cuatro minutos en CPU de escritorio, es viable ejecutar lotes en maquinas modestas.
- Analisis de diccion en grabaciones: la resolucion de 20 ms permite estudiar duraciones de silaba y pausas.

## Benchmarks y rendimiento

El autor evalua sobre 38 canciones cronometradas a mano (26 alemanas, 12 inglesas) alineadas sobre sus stems vocales. La metrica es el porcentaje de inicios de silaba dentro de 300 ms respecto al cronometraje manual.

| Modelo | Canciones inglesas | Canciones alemanas |
|---|---|---|
| Ingles large, int8 | 92 % | 63 % |
| Ingles large, float | 92 % | 64 % |
| Aleman XLSR-53, int8 | 83 % | 81 % |
| Aleman XLSR-53, float | 83 % | 81 % |

No se han publicado resultados de benchmarks estandar (WER en LibriSpeech, Common Voice u otros) en la informacion disponible. La evaluacion es interna, con muestra pequena y sin intervalo de confianza declarado.

## Requisitos de hardware

- VRAM: no aplica en el flujo declarado; el autor mide inferencia en CPU.
- Memoria pico en CPU: aproximadamente 1,7-2 GB por modelo.
- GPU: no se documentan requisitos ni pruebas en GPU; al ser ONNX, puede ejecutarse con ONNX Runtime GPU si se configura el proveedor correspondiente, pero no hay datos de rendimiento.
- Consumer GPU: no hay datos publicados; el tamano de 339 MB por modelo sugiere que cabria en cualquier GPU consumer moderna, pero es una inferencia no verificada.
- Despliegue: ONNX Runtime (CPU o GPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: unos 18 s por cancion de cuatro minutos en CPU de escritorio, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Lyra Studio English int8 (este repo) | no disponible | 20 ms por fotograma | en | Apache-2.0 | ONNX int8 |
| Lyra Studio German int8 (este repo) | no disponible | 20 ms por fotograma | de | Apache-2.0 | ONNX int8 |
| `facebook/wav2vec2-large-960h-lv60-self` | no disponible | 20 ms por fotograma | en | Apache-2.0 | safetensors / PyTorch |
| `jonatasgrosman/wav2vec2-large-xlsr-53-german` | no disponible | 20 ms por fotograma | de | Apache-2.0 | safetensors / PyTorch |

La comparativa relevante es contra los modelos originales en float: misma arquitectura y mismos pesos, con la diferencia de formato y cuantizacion. El autor reporta que la cuantizacion no altera de forma medible la precision en su evaluacion. No se aportan comparaciones con otras herramientas de alineamiento forzado (Montreal Forced Aligner, WhisperX, etc.) en la informacion disponible.

## Limitaciones y advertencias

- El modelo ingles rinde claramente peor en aleman (63-64 % frente a 92 % en ingles) y el aleman rinde peor en ingles (83 % frente a 81 % en aleman); no son intercambiables.
- La evaluacion se basa en 38 canciones de una coleccion privada; el tamano muestral es reducido y no se publican intervalos de confianza.
- El rendimiento sobre voz cantada puede diferir del de habla; el autor evalua sobre stems vocales, no sobre mezclas completas.
- No se documentan sesgos demograficos ni de acento; al derivar de LibriSpeech y XLSR-53, heredan las limitaciones de esos corpus.
- Riesgo de alineamiento incorrecto en pasajes con letra ambigua, repeticiones o silencios largos; el alineamiento forzado depende de que la transcripcion sea correcta.
- La licencia Apache-2.0 permite uso comercial, pero exige mantener la atribucion a Meta AI y a Jonatas Grosman, y conservar el aviso de licencia.
- El repositorio no incluye scripts de exportacion ni de cuantizacion; solo los artefactos ONNX y los vocabularios.
- No hay garantia de mantenimiento ni de soporte; el repositorio tiene cero descargas y cero likes en el momento de la consulta.
- Para produccion conviene validar la alineacion sobre el dominio concreto (idioma, genero musical, calidad de grabacion) antes de confiar en las marcas temporales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thkzt/lyra-studio-models
- Modelo base ingles: https://huggingface.co/facebook/wav2vec2-large-960h-lv60-self
- Modelo base aleman: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-german
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
