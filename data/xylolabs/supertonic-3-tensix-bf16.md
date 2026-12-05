# Xylolabs/supertonic-3-Tensix-BF16

## Resumen

Supertonic 3 for Tenstorrent Tensix es una conversión del modelo de síntesis de voz Supertone/supertonic-3, publicada por Xylolabs, que empaqueta los pesos ONNX originales como bundles de safetensors listos para ejecutarse en aceleradores Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo: es un artefacto de despliegue que preserva la topología de grafos del modelo base y añade variantes cuantizadas en BFP8/BF16 optimizadas para el hardware.

El modelo base es un sistema TTS de 99,2 millones de parámetros organizado en cuatro componentes: un predictor de duración, un codificador de texto, un estimador de vectores (modelo acústico) y un vocoder. La conversión mantiene las interfaces de entrada/salida originales, de modo que el bucle de síntesis ONNX del repositorio de Supertone puede seguir utilizándose tras restaurar los ficheros.

La relevancia de esta ficha es doble: por un lado documenta una alternativa de inferencia TTS en NPUs de Tenstorrent, un hardware emergente en el espacio open source; por otro, ilustra un patrón de publicación de "componentes de modelo" con métricas de fidelidad numérica explícitas (L2 relativo y SNR frente a los grafos originales en CPU), algo poco habitual en conversiones de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en cuatro etapas: predictor de duración, codificador de texto, estimador de vectores y vocoder (grafos ONNX) |
| Parametros totales | 99.218.647 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; el codificador de texto se exporta en variantes de 64 tokens y de 32/48/64 frames latentes) |
| Tipos de cuantizacion | BF16, FP32 y BFP8 (bfloat8_b) |
| Idiomas soportados | no disponible |
| Licencia | OpenRAIL-M (heredada del modelo base BigScience Open RAIL-M) |
| Formato de pesos | safetensors (bundle que materializa grafos ONNX); código de conversión en Python |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Supertone/supertonic-3, un sistema TTS modular compuesto por cuatro redes diferenciadas que se ejecutan secuencialmente: el predictor de duración estima la longitud de la secuencia acústica, el codificador de texto transforma la entrada lingüística, el estimador de vectores genera los frames latentes y el vocoder los convierte en forma de onda. Esta descomposición permite exportar cada etapa como un grafo ONNX independiente y cuantizarla por separado.

Xylolabs no ha reentrenado el modelo: el repositorio contiene únicamente pesos convertidos y utilidades de materialización. La carpeta `bf16/` incluye los pesos ONNX en BF16/FP32 con fidelidad numérica medida frente a los grafos originales en CPU (L2 relativo de 0 en el predictor de duración, 0,00975 con SNR de 40,22 dB en el codificador de texto, 0,00848 con 41,43 dB en el estimador de vectores y 0,04679 con 26,60 dB en el vocoder). La carpeta `components-bfp8/` contiene un codificador de texto de 64 tokens y grupos de estimador de vectores/vocoder para 32, 48 y 64 frames latentes en BFP8/BF16, pensados para el formato nativo bfloat8_b de los tensores Tensix.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La innovación técnica de esta publicación es el empaquetado para NPU y la conservación de las interfaces originales, no cambios algorítmicos.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, mediante el pipeline de cuatro etapas del modelo base.
- Control de duración explícito gracias al predictor de duración separado.
- Generación de latentes acústicos en ventanas de 32, 48 o 64 frames en la variante de componentes BFP8.
- Ejecución en aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante el stack TTNN.
- Restauración de los grafos ONNX originales con `convert_supertonic.py --restore`, preservando las interfaces de entrada/salida.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni visión: es un modelo exclusivamente TTS.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Síntesis de voz en infraestructura Tenstorrent: desplegar el pipeline TTS en tarjetas Wormhole o Blackhole aprovechando los bundles BFP8 para reducir el consumo de memoria frente a FP32.
- Generación de audiolibros y narración por lotes: el predictor de duración permite controlar la longitud de cada fragmento, útil para alinear la narración con marcas de tiempo.
- Asistentes de voz embebidos en servidores con NPU dedicada: al ser un modelo de 99 M de parámetros, cabe en memoria on-chip del acelerador y libera la GPU para otras tareas.
- Prototipado de pipelines TTS en CPU: la carpeta `bf16/` restaura los grafos ONNX originales y puede ejecutarse con ONNX Runtime sin hardware Tenstorrent, sirviendo como referencia de fidelidad.
- Evaluación comparativa de cuantización: las métricas SNR publicadas por componente permiten medir el impacto de BFP8 frente a BF16 en cada etapa del pipeline.
- Investigación en despliegue de TTS sobre NPUs: el repositorio documenta el flujo completo de conversión y restauración, reutilizable para otros modelos ONNX.
- Integración en sistemas de accesibilidad: lectura de texto a voz en aplicaciones de asistencia, con la ventaja de un modelo pequeño y de licencia OpenRAIL-M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad TTS (MOS, WER, similitud de hablante) en la información disponible. La model card únicamente aporta métricas de fidelidad numérica de la conversión frente a los grafos originales en CPU:

| Componente | L2 relativo | SNR (dB) |
|---|---|---|
| Predictor de duración | 0 | no aplica |
| Codificador de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

El vocoder es el componente con mayor desviación numérica; conviene validar la calidad perceptual de la salida antes de usarlo en producción.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 0,9 GB; la carpeta `bf16/` pesa 0,20 GB y `components-bfp8/` 0,69 GB. Con 99,2 M de parámetros, la inferencia en FP32 requiere del orden de 0,4 GB de memoria, y en BF16 aproximadamente la mitad.
- GPU recomendadas: no se especifican; el destino principal son NPUs Tenstorrent Tensix (Wormhole, Blackhole). Para la restauración y ejecución en CPU basta con ONNX Runtime.
- Cabe en GPU de consumo: sí, por tamaño (cualquier GPU con 2 GB o más de VRAM puede alojar el modelo en BF16), aunque el objetivo declarado es la NPU.
- Opciones de despliegue: ONNX Runtime (CPU), stack TTNN de Tenstorrent para Wormhole/Blackhole, y el bucle de síntesis del repositorio original de Supertone.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/supertonic-3-Tensix-BF16 | 99,2 M | no disponible | OpenRAIL-M | Hugging Face, 173 descargas | Conversión para NPU Tensix |
| Supertone/supertonic-3 | no disponible | no disponible | OpenRAIL-M | Hugging Face | Modelo base original en ONNX |
| Alternativas TTS open source (p. ej. Piper, VITS) | no disponible | no disponible | variable | Hugging Face / GitHub | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento o calidad con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un artefacto de conversión, no un modelo nuevo: la calidad de la voz depende enteramente del modelo base Supertone/supertonic-3.
- El vocoder presenta la mayor desviación numérica (SNR de 26,60 dB); puede haber diferencias perceptuales audibles frente a la salida original.
- La licencia OpenRAIL-M incluye restricciones de uso de la Attachment A que deben conservarse y hacerse cumplir en cualquier redistribución derivada.
- El código de conversión (`convert_supertonic.py`) tiene licencia Apache-2.0, distinta de la de los pesos.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinación léxica o prosódica inherente a los sistemas TTS, no evaluado en esta publicación.
- Dependencia del stack TTNN y del hardware Tensix para el caso de uso principal; fuera de esa plataforma solo se garantiza la restauración ONNX en CPU.
- El repositorio se creó en noviembre de 2026 y se actualizó en diciembre de 2026; la fusión de las carpetas BF16 y Components en un único repo puede afectar a scripts que apunten a los nombres antiguos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tensix-BF16
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Repositorio de código de conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia OpenRAIL-M: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix/blob/main/LICENSE
- Código de conversión: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix/blob/main/bf16/convert_supertonic.py
