# tts-hub/wavlm-large

## Resumen

WavLM-Large es un modelo de extraccion de caracteristicas del habla basado en transformers, desarrollado originalmente por Microsoft Research y publicado en el articulo "WavLM: Large-Scale Self-Supervised Pre-Training for Full Stack Speech Processing". El repositorio `tts-hub/wavlm-large` contiene una conversion del checkpoint original `WavLM-Large.pt` al formato `transformers` con pesos en safetensors, manteniendo una fidelidad numerica verificada (diferencia absoluta maxima inferior a 1e-4 por capa respecto a la implementacion original).

El modelo resuelve el problema de obtener representaciones genericas y transferibles del audio sin necesidad de etiquetas, mediante preentrenamiento auto-supervisado sobre 94.000 horas de audio en ingles. Es relevante porque sirve como extractor de caracteristicas de proposito general para tareas posteriores de reconocimiento de voz, diarizacion, verificacion de hablante y separacion de fuentes, entre otras.

A diferencia de `microsoft/wavlm-large`, este repositorio reproduce exactamente los pesos del checkpoint original: todos los tensores difieren y ambos modelos generan caracteristicas distintas para la misma entrada. Debe usarse cuando se requiera compatibilidad con pipelines que consumen las caracteristicas del `WavLM-Large.pt` original. La arquitectura es un transformer con 24 capas y unos 317 millones de parametros, que opera sobre audio mono a 16 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder) para senal de voz, preentrenado de forma auto-supervisada |
| Parametros totales | Aproximadamente 317 millones (WavLM-Large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa segmentos de audio a 16 kHz; sin ventana fija publicada) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Ingles (entrenado sobre corpus en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (conversion desde `WavLM-Large.pt`) |

## Arquitectura y entrenamiento

WavLM es un encoder transformer de 24 capas que procesa la forma de onda directamente, sin espectrogramas explicitos. Se preentreno de forma auto-supervisada con una tarea de prediccion enmascarada sobre el habla, con enmascaramiento de la entrada y prediccion de las unidades objetivo, incorporando tecnicas de denoising y prediccion de hablantes que mejoran la robustez frente a ruido y solapamiento de voces. El modelo consume audio mono muestreado a 16 kHz; el extractor de caracteristicas normaliza cada enunciado a media cero y varianza unitaria, siguiendo el esquema de preentrenamiento original.

El corpus de preentrenamiento comprende 94.000 horas de audio en ingles: 60.000 horas de Libri-Light, 10.000 horas de GigaSpeech y 24.000 horas de VoxPopuli. El proceso de conversion a `transformers` incluye una verificacion (`--verify`) que compara los estados ocultos de las 24 capas contra la implementacion original de WavLM, con una diferencia absoluta maxima relativa a la magnitud de activacion inferior a 1e-4 en todas las capas. No se documenta en la informacion disponible si hubo etapas de ajuste fino con RLHF o DPO, algo que en un extractor de caracteristicas no resulta aplicable.

## Capacidades

- Extraccion de caracteristicas del habla: genera estados ocultos por capa a partir de audio en bruto, utilizables como entrada para modelos posteriores.
- Representaciones por capa: permite acceder a la salida de cada una de las 24 capas mediante `output_hidden_states=True`, util para tareas que requieren caracteristicas de distinta profundidad.
- Base para reconocimiento automatico del habla (ASR): sus representaciones se han empleado como front-end en sistemas de transcripcion.
- Diarizacion y verificacion de hablante: el preentrenamiento incorpora senal de identidad del hablante, lo que favorece tareas de separacion y reconocimiento de locutor.
- Procesamiento robusto a ruido y solapamiento: el esquema de denoising del preentrenamiento mejora el comportamiento en condiciones no limpias.
- No incluye generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales mas alla del audio.
- Soporte multilingue limitado: el modelo esta entrenado unicamente sobre corpus en ingles.

## Casos de uso

- Reconocimiento automatico del habla en produccion: usar las representaciones del modelo como extractor congelado o ajustado finamente sobre un decodificador CTC o attention para transcribir audio en ingles a 16 kHz.
- Diarizacion de reuniones: extraer embeddings por segmento y agrupar por hablante para separar interlocutores en grabaciones multiusuario, aprovechando la senal de hablante del preentrenamiento.
- Verificacion de locutor: calcular embeddings de audio de referencia y de consulta para decidir si corresponden a la misma persona, en sistemas de autenticacion por voz.
- Preprocesamiento para pipelines de texto-a-voz: obtener caracteristicas acusticas que alimenten modelos TTS como representacion intermedia del audio de referencia.
- Deteccion de eventos y calidad de audio: usar las caracteristicas para clasificar condiciones acusticas (ruido, solapamiento) antes de etapas de transcripcion.
- Investigacion en aprendizaje auto-supervisado del habla: servir como baseline reproducible al coincidir exactamente con el checkpoint original de Microsoft.
- Sistemas de subtitulado en ingles: integrar el extractor en un servicio de transcripcion con contexto de audio largo procesado por segmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en FP16 para los pesos (317 M de parametros) y alrededor de 2,5 GB en FP32; el consumo adicional depende de la longitud del audio de entrada y del almacenamiento de los estados ocultos de las 24 capas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para audio corto; A100, H100 o RTX 4090 para procesamiento por lotes de audio largo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 6 GB o mas de VRAM.
- Opciones de despliegue: `transformers` con PyTorch (uso documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que es un extractor de caracteristicas y no un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tts-hub/wavlm-large | Aprox. 317 M | No disponible | Ingles | MIT | Hugging Face (este repositorio) |
| microsoft/wavlm-large | Aprox. 317 M | No disponible | Ingles | MIT | Hugging Face (checkpoint oficial de Microsoft) |
| wav2vec 2.0 Large | Aprox. 317 M | No disponible | Ingles (variantes multilingues) | MIT | Hugging Face |

La diferencia clave entre `tts-hub/wavlm-large` y `microsoft/wavlm-large` es que los tensores no coinciden y producen caracteristicas distintas para la misma entrada; este repositorio replica el checkpoint original `WavLM-Large.pt`. Frente a wav2vec 2.0, WavLM incorpora enmascaramiento y prediccion de hablantes que mejoran la robustez en tareas con multiples locutores. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse solo con corpus en ingles (Libri-Light, GigaSpeech, VoxPopuli), el rendimiento puede degradarse en otros idiomas y en variedades no representadas.
- Riesgo de alucinacion: no aplica directamente al ser un extractor de caracteristicas, pero los modelos posteriores que consuman sus representaciones pueden introducir errores.
- Limitaciones de contexto o idioma: soporte unicamente en ingles; no se documenta una ventana de contexto fija y el procesamiento es por segmentos de audio.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; debe conservarse el aviso de copyright.
- Normalizacion de entrada: el extractor normaliza cada enunciado a media cero y varianza unitaria; si el modelo posterior se entreno con audio sin normalizar, debe pasarse la onda en bruto o cargar el extractor con `do_normalize=False`.
- Compatibilidad de pesos: no es intercambiable con `microsoft/wavlm-large`; usar el repositorio adecuado segun el pipeline.
- No es un modelo generativo: no soporta tool calling, agentes ni generacion de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tts-hub/wavlm-large
- Checkpoint oficial de Microsoft en Hugging Face: https://huggingface.co/microsoft/wavlm-large
- Repositorio original de WavLM: https://github.com/microsoft/unilm/tree/master/wavlm
- Articulo WavLM: https://arxiv.org/abs/2110.13900
- Libri-Light: https://arxiv.org/abs/1912.07875
- GigaSpeech: https://arxiv.org/abs/2106.06909
- VoxPopuli: https://arxiv.org/abs/2101.00390
- Licencia MIT original: https://github.com/microsoft/unilm/blob/master/LICENSE
