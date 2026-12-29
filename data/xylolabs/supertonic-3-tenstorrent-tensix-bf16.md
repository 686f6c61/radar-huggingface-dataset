# Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16

## Resumen

Supertonic 3 para Tenstorrent Tensix es una exportación comunitaria del modelo de síntesis de voz Supertone/supertonic-3, preparada por Xylolabs para ejecutarse en NPUs Tenstorrent Tensix (Wormhole y Blackhole). El repositorio no contiene un modelo nuevo, sino pesos ONNX empaquetados en safetensors y reorganizados para su despliegue en hardware de Tenstorrent mediante la librería ttnn, con precisión BF16 y formatos BFP8 en algunos componentes.

La relevancia de esta publicación radica en que permite llevar un pipeline TTS completo (predictor de duración, encoder de texto, estimador de vectores y vocoder) a aceleradores Tenstorrent, un ecosistema alternativo a GPU que está ganando tracción en inferencia de bajo consumo. El repositorio ocupa 0,9 GB e incluye dos carpetas: una con pesos BF16/FP32 y otra con componentes cuantizados a BFP8 para ventanas de 32, 48 y 64 frames latentes.

Al tratarse de una exportación derivada, la arquitectura, el entrenamiento y las capacidades funcionales son las del modelo base Supertone/supertonic-3; esta ficha documenta lo que el repositorio aporta y marca como no disponible todo lo que no aparece en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline TTS con predictor de duración, encoder de texto, estimador de vectores y vocoder; detalles de la red no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP32 y BFP8 (bfloat8_b) |
| Idiomas soportados | no disponible |
| Licencia | openrail (BigScience Open RAIL-M, con restricciones de uso de Attachment A) |
| Formato de pesos | safetensors (empaquetado de grafos ONNX); el script de conversión materializa archivos ONNX |

Datos adicionales del repositorio: tamaño de 0,9 GB, pipeline `text-to-speech`, librería `supertonic`, modelo base `Supertone/supertonic-3`, 18 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El repositorio distribuye pesos ONNX de cuatro componentes del pipeline de síntesis de voz: predictor de duración, encoder de texto, estimador de vectores y vocoder. Cada exportación se guarda en su propia carpeta y puede restaurarse a su interfaz original de entrada/salida mediante el script `convert_supertonic.py`, de modo que el bucle de síntesis ONNX original del modelo base puede consumir los archivos restaurados sin cambios en la lógica.

La carpeta `bf16/` contiene pesos en BF16/FP32 (0,20 GB) con una comparación numérica frente a los grafos originales en CPU: error L2 relativo de 0 para el predictor de duración, 0,00975 (SNR 40,22 dB) para el encoder de texto, 0,00848 (SNR 41,43 dB) para el estimador de vectores y 0,04679 (SNR 26,60 dB) para el vocoder. La carpeta `components-bfp8/` (0,69 GB) incluye un encoder de texto de 64 tokens y grupos de estimador de vectores/vocoder para 32, 48 y 64 frames latentes en BFP8/BF16.

No se dispone de información sobre el entrenamiento del modelo base: número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones de entrenamiento. Tampoco se documenta en esta ficha si el modelo base emplea técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, mediante el pipeline de cuatro componentes exportado.
- Restauración de grafos ONNX con las interfaces originales de entrada/salida para integrarse en el bucle de síntesis del modelo base.
- Ejecución en NPUs Tenstorrent Tensix (Wormhole y Blackhole) a través de ttnn.
- Variantes cuantizadas a BFP8 para reducir huella de memoria en ventanas de 32, 48 y 64 frames latentes.
- El front-end de texto, las voces y el bucle de síntesis provienen del repositorio original Supertone/supertonic-3.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; al ser un modelo TTS, no son de esperar.

## Casos de uso

- Despliegue de TTS en hardware Tenstorrent: el repositorio permite ejecutar el pipeline completo en NPUs Wormhole o Blackhole sin GPU, usando los grafos restaurados con el bucle de síntesis ONNX original.
- Síntesis de voz en entornos de bajo consumo: la variante BFP8 reduce el peso a 0,69 GB, adecuada para dispositivos con memoria limitada donde el modelo BF16 completo no encaja.
- Integración en pipelines ONNX existentes: al restaurar las interfaces originales, cualquier aplicación que ya use el modelo base Supertone/supertonic-3 puede sustituir los pesos por esta exportación sin reescribir el código de inferencia.
- Evaluación de precisión numérica: la comparación L2/SNR publicada permite decidir entre BF16 y BFP8 según la tolerancia de calidad del caso de uso (el vocoder es el componente con mayor degradación, SNR 26,60 dB).
- Generación de voz por lotes con ventanas fijas: los grupos BFP8 para 32, 48 y 64 frames latentes facilitan la inferencia por lotes con longitudes predecibles.
- Prototipado con agentes de código: la model card incluye un prompt para que un agente descargue el repositorio y materialice los archivos ONNX siguiendo los pasos de inicio rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento numérico es la comparación de fidelidad frente a los grafos originales en CPU:

| Componente | Error L2 relativo | SNR (dB) |
|---|---|---|
| Predictor de duración | 0 | no disponible |
| Encoder de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

## Requisitos de hardware

- VRAM: no aplica directamente; el destino son NPUs Tenstorrent Tensix (Wormhole, Blackhole), no GPU.
- Tamaño en disco: 0,9 GB para el repositorio completo; 0,20 GB para la carpeta `bf16/` y 0,69 GB para `components-bfp8/`.
- GPU consumer: no se documenta soporte GPU en esta exportación; los grafos ONNX restaurados podrían ejecutarse en CPU con ONNX Runtime, pero no hay datos de rendimiento.
- Despliegue: ttnn sobre Tenstorrent, con el runner XylolabsInc/tensix-runner y la guía del Model Zoo de Xylolabs; ONNX Runtime para la restauración y verificación en CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La referencia natural es el modelo base Supertone/supertonic-3, del que esta publicación es una exportación para Tenstorrent; no se conocen sus parámetros, contexto ni benchmarks a partir de la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16 | no disponible | no disponible | openrail | Hugging Face, 18 descargas |
| Supertone/supertonic-3 (base) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas TTS | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una exportación derivada, no un modelo entrenado por Xylolabs; la calidad final depende del modelo base Supertone/supertonic-3.
- La licencia Open RAIL-M impone restricciones de uso de Attachment A; cualquier redistribución debe preservar y hacer cumplir esas restricciones.
- El vocoder presenta la mayor degradación numérica (SNR 26,60 dB frente a los grafos originales), lo que puede afectar a la calidad percibida de la voz.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base.
- El repositorio está orientado a NPUs Tenstorrent; no hay datos de rendimiento en GPU ni en CPU para producción.
- El script de conversión es Apache-2.0, pero los pesos y grafos derivados quedan bajo Open RAIL-M.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/supertonic-3-tenstorrent-tensix/
- Runner de Tenstorrent: https://github.com/XylolabsInc/tensix-runner
- Repositorio de herramientas BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
