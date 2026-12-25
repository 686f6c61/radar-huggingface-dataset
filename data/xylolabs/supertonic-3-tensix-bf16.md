# Xylolabs/supertonic-3-Tensix-BF16

## Resumen

Supertonic 3 Tensix BF16 es una redistribución de los pesos ONNX de Supertone/supertonic-3, un sistema de síntesis de voz (text-to-speech) publicado por Supertone y empaquetado por Xylolabs en formato safetensors para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un LLM ni un modelo de lenguaje: el repositorio contiene componentes de un pipeline TTS (predictor de duración, codificador de texto, estimador de vectores y vocoder) preparados para su despliegue en NPUs de Tenstorrent mediante la librería ttnn.

El paquete incluye dos variantes cuantizadas: una en BF16/FP32 (0,20 GB) que reproduce fielmente los grafos originales, y otra en BFP8/BF16 (0,69 GB) con un codificador de texto de ventana de 64 tokens y grupos de estimador de vectores/vocoder para 32, 48 y 64 fotogramas latentes. La relevancia de esta ficha es práctica: permite ejecutar síntesis de voz sobre hardware Tenstorrent con un flujo documentado de descarga, restauración de grafos ONNX y conversión, evitando la dependencia de GPUs de NVIDIA.

El modelo base mantiene la licencia Open RAIL-M de BigScience, con restricciones de uso en el anexo A que deben propagarse aguas abajo. El tamaño del repositorio completo es de 0,9 GB y el número de parámetros no está declarado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS ONNX (predictor de duración, codificador de texto, estimador de vectores, vocoder); no es un transformer de lenguaje |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (codificador de texto con ventana de 64 tokens en la variante components-bfp8) |
| Tipos de cuantizacion | BF16, FP32, BFP8 (bfloat8_b) |
| Idiomas soportados | No disponible |
| Licencia | Open RAIL-M (BigScience); script de conversión Apache-2.0 |
| Formato de pesos | safetensors (bundle que materializa grafos ONNX); ONNX restaurado en disco |
| Tamaño del repositorio | 0,9 GB (bf16: 0,20 GB; components-bfp8: 0,69 GB) |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) con ttnn |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La arquitectura es la de Supertone/supertonic-3, un sistema de síntesis de voz por etapas compuesto por cuatro subgrafos ONNX: un predictor de duración que decide cuánto dura cada fragmento de texto, un codificador de texto que proyecta la entrada lingüística, un estimador de vectores que produce la representación latente del habla y un vocoder que la convierte en audio. Xylolabs no modifica el entrenamiento: redistribuye los pesos originales en safetensors con el layout de grafo original y aporta un script (`convert_supertonic.py`, Apache-2.0) que restaura los ficheros ONNX con sus interfaces de entrada y salida originales, de modo que el bucle de síntesis ONNX del repositorio base puede seguir utilizándolos.

Los datos de entrenamiento, número de tokens, composición del dataset y si hubo alineamiento (RLHF/DPO) no están disponibles en la información proporcionada. La cuantización aplicada es numérica: BF16/FP32 en la carpeta `bf16/` y BFP8/BF16 en `components-bfp8/`, esta última con un codificador de texto de 64 tokens y grupos de estimador de vectores y vocoder precompilados para 32, 48 y 64 fotogramas latentes. La comparación numérica declarada en el README frente a los grafos originales en CPU es: error relativo L2 (SNR) de 0 para el predictor de duración, 0,00975 (40,22 dB) para el codificador de texto, 0,00848 (41,43 dB) para el estimador de vectores y 0,04679 (26,60 dB) para el vocoder.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, mediante el pipeline ONNX de cuatro etapas del modelo base.
- Control de duración por fragmento a través del predictor de duración integrado.
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) con la librería ttnn, además de CPU mediante ONNX Runtime tras la restauración de grafos.
- Suministro de dos configuraciones numéricas: BF16/FP32 de alta fidelidad y BFP8/BF16 optimizada para el acelerador.
- Soporte de voces y front-end de texto: el README indica que el repositorio original de Supertone aporta el front-end de texto, las voces y el bucle de síntesis.
- No se declaran capacidades de razonamiento, generación de código, matemáticas, visión, tool calling ni agentes: es un modelo de voz, no un modelo de lenguaje.
- Modo de pensamiento o etiquetas think: no disponible; no procede en un pipeline TTS.

## Casos de uso

- Síntesis de voz en servidores con NPUs Tenstorrent: desplegar el pipeline en Wormhole o Blackhole usando `components-bfp8/` para inferencia y `bf16/` como referencia de fidelidad; adecuado cuando el centro de datos ya dispone de aceleradores Tensix y se busca evitar GPUs de NVIDIA.
- Generación de locuciones para audiolibros: dividir el texto en fragmentos, dejar que el predictor de duración ajuste los tiempos y encadenar el vocoder para producir audio continuo; la variante BF16 con SNR de 40,22 dB en el codificador de texto reduce artefactos frente a la cuantizada.
- Interfaces de voz para asistentes o IVR: integrar el pipeline ONNX restaurado en un servicio que recibe texto y devuelve WAV; el bucle de síntesis del repositorio base ya está preparado para este uso.
- Accesibilidad y lectura de contenidos: convertir artículos o notificaciones a audio en local, aprovechando que el paquete completo ocupa 0,9 GB y puede residir en un nodo sin GPU.
- Prototipado de front-ends y comparativas numéricas: usar las métricas declaradas (SNR de 26,60 dB en el vocoder, 41,43 dB en el estimador) como base para validar cuantizaciones propias o cambios en el grafo.
- Investigación en aceleradores: emplear `components-bfp8/` con grupos precompilados para 32, 48 y 64 fotogramas latentes como banco de pruebas de kernels ttnn en formatos bfloat8_b.
- Evaluación comparativa de conversión OFFN: restaurar los grafos con `--revision 724fb5abbf5502583fb520898d45929e62f02c0b` y contrastar la salida frente a los ONNX originales en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información proporcionada. El único dato cuantitativo son las comparaciones numéricas frente a los grafos originales en CPU:

| Componente | Error relativo L2 | SNR (dB) |
|---|---|---|
| Predictor de duración | 0 | No disponible |
| Codificador de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el paquete ocupa 0,20 GB (bf16) y 0,69 GB (components-bfp8), por lo que el consumo de memoria del pipeline completo es reducido, pero no se especifica cuantitativamente.
- GPU recomendadas: no aplica como requisito principal; el destino es NPU Tenstorrent Tensix (Wormhole, Blackhole). En CPU puede ejecutarse con ONNX Runtime una vez restaurados los grafos.
- Cabe en GPU consumer: no hay datos específicos; por tamaño de ficheros es compatible en principio con equipos de memoria modesta, pero no se aporta medición.
- Opciones de despliegue: Tenstorrent ttnn a través de XylolabsInc/tensix-runner; ONNX Runtime sobre CPU tras ejecutar `convert_supertonic.py --restore`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un TTS ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Hardware objetivo | Licencia | Observaciones |
|---|---|---|---|---|---|
| Supertonic 3 Tensix BF16 (este) | TTS por etapas ONNX | safetensors + ONNX restaurado | Tenstorrent Tensix, CPU | Open RAIL-M | Incluye variante BFP8 y comparativa SNR |
| Supertone/supertonic-3 | TTS por etapas ONNX | ONNX | CPU/GPU genérica | Open RAIL-M | Modelo base; aporta front-end, voces y bucle de síntesis |
| Otros TTS open source (no disponibles en la información) | No disponible | No disponible | No disponible | No disponible | No se han facilitado alternativas comparables |

## Limitaciones y advertencias

- Es un modelo de síntesis de voz: no debe evaluarse ni usarse como modelo de lenguaje, razonamiento o generación de código.
- Licencia Open RAIL-M de BigScience: incluye restricciones de uso del anexo A que deben conservarse y hacerse cumplir en cualquier redistribución aguas abajo; no es una licencia permisiva sin condiciones.
- El script de conversión tiene licencia Apache-2.0 distinta de la de los pesos; hay que respetar ambas por separado.
- Calidad tras cuantización: el vocoder BFP8/BF16 presenta una SNR de 26,60 dB frente al grafo original, inferior a la del codificador (40,22 dB) y el estimador (41,43 dB); puede haber degradación audible en la variante cuantizada.
- El repositorio es un bundle de componentes ("model-components"), no un checkpoint único: requiere ejecutar el script de restauración con una revisión concreta (`724fb5abbf5502583fb520898d45929e62f02c0b`) y contar con el front-end de texto, las voces y el bucle de síntesis del repositorio de Supertone.
- Idiomas soportados, sesgos y riesgos de alucinación: no disponibles en la información proporcionada; al tratarse de TTS, los riesgos habituales son de pronunciación, prosodia y posible uso indebido de voces sintéticas, que las restricciones RAIL cubren parcialmente.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a dicha empresa.
- Número de descargas (38) y likes (0) muy bajos: poca validación comunitaria y escasas pruebas en producción.
- No se declara el número de parámetros ni el contexto lingüístico más allá de los 64 tokens del codificador de texto de la variante BFP8.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tensix-BF16
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/supertonic-3-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de la conversión (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia de descarga alternativa mencionada en la model card: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix
