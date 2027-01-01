# SayedShaun/bangla-zipformer-onnx

## Resumen

Bangla Zipformer ONNX es un modelo de reconocimiento automático del habla (ASR) para bengalí, desarrollado por SayedShaun y distribuido en formato ONNX para su uso con sherpa-onnx sin necesidad de PyTorch ni código personalizado. Se trata de un transductor Zipformer2 no en streaming, con 65,5 millones de parámetros, obtenido mediante ajuste fino de un modelo en inglés sobre voz en bengalí.

El modelo resuelve la transcripción de audio en bengalí en entornos de producción donde se prioriza la simplicidad de despliegue: se instala con un único `pip install sherpa-onnx` y funciona tanto en CPU como en GPU, con artefactos de 71 MB (int8), 129 MB (fp16) y 254 MB (fp32). Su relevancia radica en que ofrece WER de 14,4 % y CER de 4,3 % en el conjunto de test (fp32 con beam search) manteniendo una latencia de 62 ms por clip en CPU con int8, lo que lo hace viable para transcripción en tiempo casi real sobre hardware modesto.

La versión int8 con búsqueda beam es la configuración recomendada por defecto en CPU (71 MB, 62 ms por clip, dentro de 0,12 puntos de WER respecto a fp32), mientras que en GPU conviene usar fp32 (`provider="cuda"`, 29 ms por clip). El modelo acepta audio mono de cualquier frecuencia de muestreo, hasta unos 20 s por llamada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor Zipformer2 (non-streaming), encoder-decoder-joiner ONNX |
| Parametros totales | 65,5 M (media de las épocas 23-25) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio de hasta ~20 s por llamada; audio más largo debe dividirse) |
| Tipos de cuantizacion | fp32 (254 MB), fp16 (129 MB), int8 (71 MB) |
| Idiomas soportados | bengalí (bn) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, joiner.onnx) con tokens.txt y config.json |

## Arquitectura y entrenamiento

El modelo es un transductor Zipformer2 en configuración non-streaming, con encoder, decoder y joiner exportados a ONNX según la disposición estándar de transductores de sherpa-onnx. Parte de un modelo base entrenado en inglés y se ajusta con datos de voz en bengalí; el repositorio de código asociado (sayedshaun/bangla-zipformer) incluye código de entrenamiento, tokenizador, registros de entrenamiento y pesos en PyTorch. La documentación disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

La model card indica que el modelo se obtiene como media de las épocas 23 a 25. Las referencias bibliográficas citadas apuntan a la familia Zipformer y al ecosistema icefall/k2/sherpa-onnx, además de trabajos sobre reconocimiento de voz en bengalí. No se describe ninguna innovación específica adicional más allá del ajuste fino y la exportación a ONNX con cuantización a fp16 e int8, que conserva prácticamente la precisión de fp32 (diferencia de 0,04 puntos de WER en test con beam search).

## Capacidades

- Reconocimiento automático del habla en bengalí, en modo offline (no en streaming), con audio mono de cualquier frecuencia de muestreo (sherpa-onnx remuestrea automáticamente).
- Entrada de clips de hasta aproximadamente 20 s por llamada; el audio más largo debe dividirse previamente.
- Dos modos de decodificación: `modified_beam_search` (con `max_active_paths=4`) y `greedy_search`, con una diferencia de 0,2-0,3 puntos de WER y 6-16 ms por clip.
- Ejecución en CPU o GPU (`provider="cuda"` con CUDA 12 y cuDNN 9 mediante el wheel específico de sherpa-onnx).
- API disponible en Python, C++, Java, C#, Go, Swift, Android, iOS y WebAssembly (aunque en la model card solo se probó la API de Python).
- No se documentan capacidades de puntuación, diarización, detección de idioma, tool calling ni agentes.

## Casos de uso

- Transcripción de audio en bengalí en servidores sin GPU: la versión int8 ocupa 71 MB y procesa un clip en 62 ms con 4 hilos en CPU, con un RTF de 0,0104 (unas 100 veces más rápido que tiempo real), lo que permite transcribir grandes volúmenes en máquinas de 32 núcleos con 733 MB de RAM.
- Subtitulado o transcripción de notas de voz cortas: el modelo acepta clips de 1 a 15 s con latencia media de 46-62 ms en CPU, adecuado para aplicaciones móviles o de escritorio que procesan mensajes de voz.
- Transcripción offline en dispositivos con recursos limitados: al distribuirse como ONNX de 71 MB y contar con APIs Android, iOS y WebAssembly de sherpa-onnx, puede integrarse en aplicaciones locales que no envían audio a la nube por privacidad.
- Procesamiento por lotes de archivos de audio ya grabados: al no ser un modelo en streaming, es apropiado para pipelines que trocean grabaciones largas en segmentos de hasta 20 s y los transcriben en paralelo con beam search para maximizar la precisión (WER 14,44 % en test con int8).
- Servicio de ASR con aceleración GPU: en entornos con GPU y CUDA 12 se puede usar fp32 con `provider="cuda"` para bajar a 29 ms por clip, útil en servicios de transcripción con muchos usuarios concurrentes.
- Investigación y ajuste adicional: el repositorio de código incluye código de entrenamiento, tokenizador y registros de entrenamiento, de modo que el modelo puede servir de punto de partida para trabajar con icefall/k2 o para experimentar con otras técnicas de decodificación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto dev completo (5.282 enunciados) y test completo (10.485 enunciados), medidos con sherpa-onnx 1.13.8 en CPU.

Búsqueda beam (`modified_beam_search`, 4 rutas):

| Version | Tamano | Test WER | Test CER | Dev WER | Dev CER |
|---|---:|---:|---:|---:|---:|
| sherpa-onnx fp32 | 254 MB | 14,40 | 4,32 | 14,18 | 4,30 |
| sherpa-onnx fp16 | 129 MB | 14,39 | 4,32 | 14,19 | 4,30 |
| sherpa-onnx int8 | 71 MB | 14,44 | 4,32 | 14,30 | 4,31 |
| PyTorch fp32 (referencia) | 262 MB | 14,37 | 4,30 | 14,17 | 4,29 |

Búsqueda voraz (`greedy_search`):

| Version | Tamano | Test WER | Test CER | Dev WER | Dev CER |
|---|---:|---:|---:|---:|---:|
| sherpa-onnx fp32 | 254 MB | 14,70 | 4,47 | 14,47 | 14,41 |
| sherpa-onnx fp16 | 129 MB | 14,70 | 4,47 | 14,48 | 4,41 |
| sherpa-onnx int8 | 71 MB | 14,73 | 4,49 | 14,52 | 4,43 |
| PyTorch fp32 (referencia) | 262 MB | 14,67 | 4,46 | 14,42 | 4,40 |

WER sin puntuación eliminada (beam / greedy, test y dev):

| Version | Test beam | Dev beam | Test greedy | Dev greedy |
|---|---:|---:|---:|---:|
| fp32 | 13,85 | 13,69 | 14,13 | 13,99 |
| fp16 | 13,84 | 13,70 | 14,13 | 14,00 |
| int8 | 13,89 | 13,81 | 14,17 | 14,02 |

Velocidad y memoria en CPU con 4 hilos (máquina de 32 núcleos, 60 clips de dev de 1 a 15 s; RTF = tiempo de procesamiento / duración del audio):

| Version | Beam: ms por clip | Greedy: ms por clip | Beam: RTF | RAM |
|---|---:|---:|---:|---:|
| fp32 | 77 ms | 62 ms | 0,0129 | 1121 MB |
| fp16 | 69 ms | 63 ms | 0,0116 | 1181 MB |
| int8 | 62 ms | 46 ms | 0,0104 | 733 MB |

En GPU con fp32 el modelo tarda 29 ms por clip; la model card señala que fp16 e int8 son más lentos en GPU que fp32.

## Requisitos de hardware

- VRAM estimada: no disponible como dato explícito en la documentación. Con 65,5 M de parámetros, los pesos ocupan 254 MB en fp32, 129 MB en fp16 y 71 MB en int8, de modo que la VRAM necesaria será del orden de unos cientos de megabytes más el overhead del runtime de sherpa-onnx.
- RAM en CPU: 733 MB con int8, 1121 MB con fp32 y 1181 MB con fp16 (medido con 4 hilos).
- GPU recomendadas: no se especifican modelos concretos; la documentación indica cualquier GPU con CUDA 12 y cuDNN 9 usando el wheel `sherpa-onnx==1.13.4+cuda12.cudnn9` y `provider="cuda"`. En GPU conviene usar fp32, ya que fp16 e int8 resultan más lentos.
- Cabe en GPU de consumo: no disponible como confirmación explícita, aunque por tamaño de pesos el modelo es compatible con cualquier GPU de consumo con soporte CUDA 12; el autor no publica pruebas en tarjetas concretas.
- Opciones de despliegue: sherpa-onnx (recomendado por el autor; APIs en Python, C++, Java, C#, Go, Swift, Android, iOS y WebAssembly); también existe una referencia en PyTorch con pesos en el repositorio de código.
- Latencia y throughput: 62 ms por clip en CPU con int8 y beam search, 46 ms con greedy; 77 ms con fp32 y beam; 29 ms en GPU con fp32. RTF de 0,0104 (int8, beam) y 0,0129 (fp32, beam) en CPU con 4 hilos.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos de ASR en bengalí en la información disponible, por lo que la comparativa se limita a las variantes del propio modelo y su referencia en PyTorch.

| Modelo | Parametros | Contexto / entrada | Test WER (beam) | Tamano | Licencia | Formato |
|---|---:|---|---:|---:|---|---|
| Bangla Zipformer ONNX fp32 | 65,5 M | hasta ~20 s por llamada | 14,40 | 254 MB | CC BY-SA 4.0 | ONNX |
| Bangla Zipformer ONNX fp16 | 65,5 M | hasta ~20 s por llamada | 14,39 | 129 MB | CC BY-SA 4.0 | ONNX |
| Bangla Zipformer ONNX int8 | 65,5 M | hasta ~20 s por llamada | 14,44 | 71 MB | CC BY-SA 4.0 | ONNX |
| Bangla Zipformer PyTorch fp32 | 65,5 M | hasta ~20 s por llamada (misma arquitectura) | 14,37 | 262 MB | CC BY-SA 4.0 | PyTorch |

## Limitaciones y advertencias

- El modelo solo cubre bengalí; no se documenta soporte multilingüe ni detección de idioma.
- No funciona en modo streaming: procesa clips completos y no puede transcribir audio continuo sin trocearlo antes (límite de aproximadamente 20 s por llamada).
- En GPU, fp16 e int8 son más lentos que fp32; usar cuantización int8 o fp16 en GPU empeora la latencia.
- WER de referencia de 14,4 % en test: sigue habiendo un margen de error apreciable en la transcripción, y el modelo puede degradarse con audio ruidoso, acentos no representados en el conjunto de entrenamiento o vocabulario técnico fuera de dominio.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos demográficos o de dominio.
- La licencia CC BY-SA 4.0 permite uso comercial, pero exige atribución y compartir las obras derivadas bajo la misma licencia; cualquier modelo ajustado o derivado debe cumplir esa condición.
- Solo se ha probado la API de Python en la model card; las demás APIs de sherpa-onnx (C++, Java, Android, etc.) se anuncian disponibles pero no se verifican en este repositorio.
- En la card se indica que WER cuenta la puntuación asociada a las palabras, mientras que CER la ignora; las cifras no son directamente comparables entre métricas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SayedShaun/bangla-zipformer-onnx
- Código de entrenamiento, tokenizador y pesos PyTorch: https://github.com/sayedshaun/bangla-zipformer
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Instalación de sherpa-onnx con CUDA: https://k2-fsa.github.io/sherpa/onnx/cuda.html
- Paper Zipformer: https://arxiv.org/abs/2310.11230
- Referencias adicionales citadas en el modelo: arXiv:2206.13236, arXiv:2110.12561, arXiv:2403.01926, arXiv:2208.11761, arXiv:2208.12666, arXiv:2603.28714, arXiv:2205.12446, arXiv:1912.06670
