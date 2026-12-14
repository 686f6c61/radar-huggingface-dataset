# Xylolabs/supertonic-3-Tensix-BF16

## Resumen

Supertonic 3 para Tenstorrent Tensix es una redistribución del modelo de síntesis de voz Supertone/supertonic-3, adaptada por Xylolabs para su ejecución sobre aceleradores Tensix (Wormhole y Blackhole) mediante la pila TTNN. No se trata de un modelo nuevo ni de un reentrenamiento: el repositorio empaqueta los grafos ONNX originales del sistema TTS como bundles de safetensors, con pesos en BF16/FP32 y variantes BFP8, listos para materializarse de vuelta a ONNX con las interfaces originales.

El problema que resuelve es de despliegue: el modelo base se distribuye como ONNX, formato poco amigable para NPUs, y este bundle facilita su carga en hardware Tenstorrent preservando los grafos y las firmas de entrada/salida originales. Incluye cuatro componentes separados (predictor de duración, codificador de texto, estimador de vectores y vocoder), lo que permite orquestar el pipeline TTS por etapas.

La relevancia es acotada pero clara para quien trabaje con aceleradores Tenstorrent: es una de las pocas adaptaciones públicas de un TTS moderno a Tensix con métricas de fidelidad numérica declaradas. El repo ocupa 0,9 GB y la licencia es OpenRAIL-M heredada del modelo base, con restricciones de uso que se propagan a los derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS neuronal en cuatro grafos ONNX (predictor de duracion, codificador de texto, estimador de vectores, vocoder); arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | no disponible (el recuento sin verificar no debe usarse para inferir tamano) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible; el bundle components-bfp8 incluye variantes para 32, 48 y 64 frames latentes |
| Tipos de cuantizacion | BF16, FP32 y BFP8 (bfloat8_b) |
| Idiomas soportados | no disponible |
| Licencia | OpenRAIL-M (BigScience Open RAIL-M, heredada de Supertone/supertonic-3); el codigo convert_supertonic.py es Apache-2.0 |
| Formato de pesos | safetensors (bundles de grafos ONNX en BF16/FP32 y BFP8) |

## Arquitectura y entrenamiento

El modelo base Supertone/supertonic-3 es un sistema de síntesis de voz organizado en cuatro etapas encadenadas: un predictor de duración que estima la longitud de cada fonema, un codificador de texto que proyecta la entrada lingüística, un estimador de vectores que genera los frames latentes y un vocoder que convierte esos latentes en audio. Xylolabs no reentrena nada: exporta los grafos ONNX originales a safetensors y ofrece un script (`convert_supertonic.py`) que reconstruye los ONNX con sus layouts y firmas originales, fijando la revisión `724fb5abbf5502583fb520898d45929e62f02c0b` del repo base.

La innovación técnica del bundle es la fidelidad numérica declarada frente a los grafos originales en CPU, medida como L2 relativa y SNR: el predictor de duración es idéntico (0), el codificador de texto alcanza 0,00975 (40,22 dB), el estimador de vectores 0,00848 (41,43 dB) y el vocoder 0,04679 (26,60 dB). El vocoder es, por tanto, el componente con mayor deriva numérica. La carpeta `components-bfp8` añade grupos precompilados para 32, 48 y 64 frames latentes con un codificador de texto de 64 tokens, pensados para formas de entrada fijas en NPU. No se documentan datos de entrenamiento, tokens ni etapas de RLHF en la información disponible.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) mediante pipeline de cuatro etapas.
- Predicción de duración de fonemas para control del ritmo.
- Codificación de texto con ventana fija de 64 tokens en la variante BFP8.
- Generación de latentes en lotes de 32, 48 o 64 frames para el vocoder.
- Conversión de audio en el vocoder con deriva numérica controlada.
- Ejecución sobre NPUs Tenstorrent Wormhole y Blackhole vía TTNN.
- Materialización a ONNX para usar el bucle de síntesis original.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no aplica.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio de entrada: no disponible.

## Casos de uso

- Síntesis de voz en producción sobre NPU Tenstorrent: se despliega el bundle BF16 en Wormhole o Blackhole y se orquesta el pipeline de cuatro grafos con el bucle de síntesis original, evitando depender de GPUs para la inferencia TTS.
- Servicio de lectura de artículos o documentación: el predictor de duración y el codificador de texto permiten generar audio narrado por lotes; la ventana fija de 64 tokens del codificador BFP8 encaja con fragmentos cortos de texto.
- Generación de avisos y locuciones cortas: con los grupos de 32 frames latentes de `components-bfp8` se cubren frases breves con formas de entrada estáticas, lo que simplifica la compilación en NPU.
- Integración en pipelines de accesibilidad: conversión de contenido textual a audio para lectores de pantalla o interfaces por voz, aprovechando que el vocoder opera con latentes de tamaño fijo.
- Evaluación comparativa de hardware: el repositorio sirve para medir el comportamiento de un TTS real sobre Tensix frente a CPU, usando las métricas SNR publicadas como referencia de fidelidad.
- Investigación en cuantización para NPU: las variantes BFP8 y BF16 del mismo pipeline permiten estudiar el impacto de bfloat8_b en la calidad final de audio componente a componente.
- Reproducción de resultados: el script de restauración permite regenerar los ONNX originales y validar que las interfaces de entrada/salida coinciden con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de audio (MOS, WER, etc.) en la informacion disponible. La única métrica objetiva publicada es la fidelidad numérica de los grafos exportados frente a los originales en CPU:

| Componente | L2 relativa | SNR (dB) |
|---|---|---|
| Predictor de duracion | 0 | no disponible |
| Codificador de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

## Requisitos de hardware

- VRAM estimada: no disponible; el repo pesa 0,9 GB y el bundle BF16 ocupa 0,20 GB, pero no se detalla el consumo en ejecución.
- Aceleradores objetivo: NPUs Tenstorrent Wormhole y Blackhole mediante TTNN.
- GPU consumer: no aplica como destino principal; la inferencia de referencia se ejecuta en CPU con ONNX Runtime.
- Despliegue: pila TTNN para NPU; ONNX Runtime en CPU para el bucle de síntesis original; el script `convert_supertonic.py` requiere torch, numpy, safetensors, ONNX y ONNX Runtime.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / forma de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/supertonic-3-Tensix-BF16 | TTS empaquetado para NPU Tensix | ventana de 64 tokens; 32/48/64 frames latentes | OpenRAIL-M | Hugging Face, 116 descargas |
| Supertone/supertonic-3 | TTS original en ONNX | no disponible | OpenRAIL-M | Hugging Face |
| Alternativas TTS open source (p. ej. Kokoro, Piper) | TTS | no disponible | variable | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el front-end de texto, las voces y el bucle de síntesis del repositorio original de Supertone.
- El vocoder presenta la mayor deriva numérica (SNR 26,60 dB), lo que puede afectar a la calidad de audio frente al original.
- La variante BFP8 usa formas de entrada fijas (64 tokens de texto; 32, 48 o 64 frames latentes), lo que limita la flexibilidad con textos largos o variables.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Licencia OpenRAIL-M con restricciones de uso de la Attachment A que deben preservarse y hacerse cumplir en cualquier redistribución.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un TTS, el riesgo se traslada a pronunciación errónea y artefactos de audio.
- Dependencia de hardware Tenstorrent para el caso de uso principal; fuera de esa pila, el valor se reduce al bundle ONNX restaurable.
- Repositorio con 0 likes y 116 descargas: ecosistema pequeño, poca validación comunitaria.
- El aviso de la model card indica que las etiquetas de razonamiento no aplican aquí; no hay modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tensix-BF16
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Repositorio de código de conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
- Revisión del modelo base referenciada: `724fb5abbf5502583fb520898d45929e62f02c0b`
