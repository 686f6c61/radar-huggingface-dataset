# prathamgupta06/whisper-large-v3-hi-disfluency-v2

## Resumen

whisper-large-v3-hi-disfluency-v2 es un ajuste fino del modelo de reconocimiento automatico del habla openai/whisper-large-v3, publicado por el usuario prathamgupta06 en Hugging Face. El modelo resuelve una tarea muy concreta: la restauracion de disfluencias en hindi. Dado un audio y su transcripcion limpia (introducida como prompt de Whisper), el modelo genera la transcripcion verbatim, es decir, con las muletillas y vacilaciones (hamma, umma, ah) que el transcriptor limpio habria eliminado.

El ajuste se realizo con LoRA (r=32, alpha=64) fusionado en los pesos finales, con un learning rate de 2e-4, 5 epocas y un sobremuestreo de 3x de los clips con tres o menos palabras limpias. El modelo se entreno exclusivamente con los datos de entrenamiento de la competicion DLP 26T3 NPPE-2, lo que limita su generalizacion fuera de ese dominio.

Con 1.543.490.560 parametros y un repositorio de 3,1 GB en formato safetensors, es relevante para equipos que trabajen en transcripcion verbatim de hindi, evaluacion de disfluencias o pipelines de anotacion linguistica, y como ejemplo de adaptacion LoRA de bajo coste sobre Whisper large-v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) con ajuste LoRA fusionado |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper large-v3 usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precision original) |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper large-v3, un transformer encoder-decoder disenado para reconocimiento automatico del habla con ventanas de audio de 30 segundos y un tokenizador multilingue. Sobre esa base se aplico un ajuste fino con LoRA de rango 32 y alpha 64, con learning rate 2e-4 durante 5 epocas; las matrices LoRA se fusionaron en los pesos finales, por lo que el checkpoint resultante se carga como un modelo Whisper estandar con `WhisperForConditionalGeneration.from_pretrained`.

El entrenamiento se realizo unicamente con los datos de entrenamiento de la competicion DLP 26T3 NPPE-2, orientada a la restauracion de disfluencias en hindi. Se aplico un sobremuestreo de 3x a los clips con tres o menos palabras limpias, una tecnica para compensar el desbalance hacia fragmentos cortos. La tarea es condicional: el modelo recibe el audio y la transcripcion limpia como prompt, y debe producir la version verbatim con muletillas. No se documentan en la informacion disponible el volumen de tokens, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en hindi con salida verbatim.
- Restauracion de disfluencias: inserta muletillas como hamma, umma y ah en la transcripcion a partir del audio y de un transcript limpio proporcionado como prompt.
- Generacion de transcripciones condicionadas por prompt de texto (la transcripcion limpia guia la salida).
- Procesamiento de audio en ventanas de 30 segundos, heredado de Whisper large-v3.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al hindi; el resto de idiomas de Whisper large-v3 no se ha validado tras el ajuste.
- No se documentan modos especiales como thinking, vision o audio adicional mas alla de la entrada de voz.

## Casos de uso

- Anotacion linguistica de corpus orales en hindi: el modelo permite generar transcripciones verbatim a partir de transcripciones limpias ya existentes, lo que acelera la creacion de datasets con disfluencias etiquetadas para estudios de linguistica de corpus.
- Evaluacion de sistemas de limpieza de transcripciones: sirve como referencia para medir cuanto elimina un transcriptor limpio respecto al habla real, comparando la salida verbatim del modelo con la salida limpia.
- Investigacion en reconocimiento de habla disfluente: al estar especializado en muletillas del hindi, es util para analizar fenomenos de vacilacion, reparaciones y pausas llenas en habla espontanea.
- Preprocesado para sintesis de voz expresiva: las transcripciones verbatim con muletillas permiten alinear audio y texto para entrenar modelos TTS que reproduzcan habla natural con vacilaciones.
- Prototipado de subtitulado verbatim en hindi: en entornos donde se requiere fidelidad al habla original (por ejemplo, subtitulos para accesibilidad o transcripcion judicial), el modelo aporta la capa de disfluencias que un ASR limpio omite.
- Formacion y evaluacion de modelos de lenguaje sobre habla: las transcripciones verbatim generadas pueden usarse para estudiar como los LLM manejan texto oral no normalizado en hindi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, mas memoria para activaciones y cache; en la practica se recomienda al menos 8 GB de VRAM.
- En fp32 la huella de pesos ronda los 6,2 GB, por lo que se necesitan al menos 12 GB de VRAM.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues por lotes; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16 (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070).
- Opciones de despliegue: transformers con `WhisperForConditionalGeneration`, vLLM (soporte de Whisper), Hugging Face TGI, o conversion a otros formatos para llama.cpp/Ollama no documentada en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-hi-disfluency-v2 | 1.543.490.560 | ventanas de 30 s | hindi | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 millones | ventanas de 30 s | multilingue (99 idiomas) | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 809 millones | ventanas de 30 s | multilingue | MIT | Hugging Face |
| whisper-small | 244 millones | ventanas de 30 s | multilingue | MIT | Hugging Face |

Frente a whisper-large-v3, este ajuste sacrifica cobertura multilingue y capacidad de transcripcion limpia general para especializarse en la restauracion de disfluencias en hindi. Frente a whisper-large-v3-turbo, ofrece mayor numero de parametros y una tarea mas especifica, pero sin las optimizaciones de velocidad del turbo. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- El modelo se entreno solo con los datos de la competicion DLP 26T3 NPPE-2, por lo que su generalizacion a otros dominios, acentos o registros del hindi no esta validada.
- Requiere que se le proporcione la transcripcion limpia como prompt; no funciona como un ASR verbatim autonomo sin esa entrada.
- Riesgo de alucinacion: como todo modelo generativo de Whisper, puede producir texto no presente en el audio, especialmente en segmentos ruidosos o con silencios.
- El ajuste LoRA puede degradar la capacidad multilingue original de Whisper large-v3; solo el hindi esta declarado como idioma soportado.
- No se documentan sesgos especificos, pero al entrenarse con un corpus de competicion puede heredar los sesgos de dominio, genero o registro de esos datos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el comportamiento en produccion antes de desplegarlo.
- El repositorio tiene solo 23 descargas y 0 likes, por lo que la validacion comunitaria es practicamente nula.
- No se publican resultados de benchmarks, lo que impide comparar su calidad de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prathamgupta06/whisper-large-v3-hi-disfluency-v2
- Modelo base: https://huggingface.co/openai/whisper-large-v3
