# Xylolabs/supertonic-3-Tenstorrent-Tensix

## Resumen

Supertonic 3 para Tenstorrent Tensix es una conversión de pesos del modelo text-to-speech Supertone/supertonic-3, publicada por Xylolabs, preparada para ejecutarse en las NPU Tensix de Tenstorrent (generaciones Wormhole y Blackhole). No es un modelo nuevo: el repositorio redistribuye los grafos y pesos originales en formato ONNX empaquetados como safetensors, con carpetas separadas por precisión (BF16/FP32 y BFP8/BF16) y por componentes del pipeline de síntesis.

El repositorio incluye cuatro submodelos —predictor de duración, encoder de texto, estimador de vectores y vocoder— más un paquete de componentes optimizado para secuencias de 64 tokens de texto y 32, 48 o 64 tramas latentes. La conversión es numéricamente fiel a los grafos originales de CPU, con errores relativos L2 inferiores a 0,05 en todos los componentes.

Su relevancia es de nicho: permite a desarrolladores con hardware Tenstorrent ejecutar un modelo de síntesis de voz en aceleradores NPU sin GPU tradicional, aunque requiere materializar los ficheros ONNX mediante el script incluido antes de poder usarlo. El tamaño del repositorio es de 0,9 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline TTS multi-componente (predictor de duración, encoder de texto, estimador de vectores, vocoder); importado como grafos ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS; se mencionan componentes para secuencias de 64 tokens de texto) |
| Tipos de cuantización | BF16, FP32, BFP8 (bfloat8_b, formato nativo de Tensix) |
| Idiomas soportados | no disponible |
| Licencia | BigScience Open RAIL-M (modelo y grafos derivados); script `convert_supertonic.py` bajo Apache-2.0 |
| Formato de pesos | safetensors con grafos ONNX embebidos (se materializan a ONNX con `convert_supertonic.py`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Supertone/supertonic-3 (tipo de backbone, número de capas o dimensión de los embeddings). Lo que se documenta es la estructura del pipeline de síntesis, que se descompone en cuatro etapas ejecutables de forma independiente: un predictor de duración (estima la longitud de cada fonema o token), un encoder de texto, un estimador de vectores (genera las representaciones latentes) y un vocoder que convierte esas latentes en audio.

Xylolabs ha descrito este repositorio como una conversión de pesos, no como un modelo entrenado desde cero: no se realizó fine-tuning ni entrenamiento adicional. Los grafos se restauran con las disposiciones originales de entrada y salida del repositorio de Supertone, de modo que pueden usarse con el bucle de síntesis ONNX original. La carpeta `components-bfp8/` agrupa variantes precompiladas para 32, 48 y 64 tramas latentes, lo que evita recompilar el grafo en cada cambio de duración de audio.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, ejecutando el pipeline completo de duración, encoding, estimación de vectores y vocoder.
- Ejecución en NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante las variantes BFP8 y BF16.
- Reconstrucción reproducible de los grafos ONNX originales a partir de los pesos en safetensors mediante el script `convert_supertonic.py`.
- Uso de los componentes por separado (duration predictor, text encoder, vector estimator, vocoder) en pipelines personalizados.
- Voques y front-end de texto heredados del repositorio original de Supertone; el repositorio no los redistribuye.
- Soporte multiidioma: no disponible (no se especifica en la información proporcionada).

## Casos de uso

- Integración de TTS en aplicaciones que ya usan hardware Tenstorrent: el modelo se ejecuta sobre NPUs Wormhole o Blackhole en lugar de GPU, lo que permite añadir síntesis de voz en entornos con aceleradores Tensix y sin CUDA.
- Prototipado de pipelines de voz en CPU con ONNX Runtime: tras ejecutar `convert_supertonic.py` se obtienen grafos ONNX estándar ejecutables en CPU, útiles para validar voces y parámetros antes de portar a NPU.
- Servicios de lectura de texto (noticias, documentación, accesibilidad) con latencias bajas en hardware de borde equipado con Tensix, aprovechando las variantes BFP8 precompiladas para 32/48/64 tramas latentes.
- Generación de audio por lotes en investigación sobre TTS: el pipeline multi-componente permite instrumentar cada etapa (duración, latentes, vocoder) y analizar su contribución al resultado.
- Evaluación comparativa de precisión: las métricas de error relativo L2 frente a los grafos originales permiten cuantificar la degradación introducida por BFP8 y BF16 en cada etapa.
- Entrenamiento de estudiantes o modelos auxiliares sobre TTS: el pipeline desacoplado facilita sustituir una etapa (p. ej., vocoder) manteniendo el resto del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card proporciona únicamente métricas de fidelidad numérica de la conversión respecto a los grafos originales en CPU:

| Componente | Error relativo L2 | SNR (dB) |
|---|---|---|
| Predictor de duración | 0 | — |
| Encoder de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

## Requisitos de hardware

- VRAM/RAM: el repositorio pesa 0,9 GB; la carpeta `bf16/` ocupa 0,20 GB y `components-bfp8/` 0,69 GB. No se publica el pico de memoria en ejecución.
- GPU recomendadas: no aplica al objetivo principal; el modelo está orientado a NPU Tenstorrent Tensix (Wormhole y Blackhole).
- GPU de consumo: no se documenta; para ejecución en CPU se puede usar ONNX Runtime tras materializar los grafos.
- Opciones de despliegue: `tensix-runner` (repositorio de Xylolabs), runbook de Model Zoo, ONNX Runtime e infraestructura TTNN.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Supertone/supertonic-3 | TTS ONNX original | no disponible | Open RAIL-M | Hugging Face | Modelo base; este repositorio es una conversión de pesos |
| Xylolabs/supertonic-3-Tenstorrent-Tensix | TTS para Tenstorrent | no disponible | Open RAIL-M | Hugging Face (38 descargas) | Variantes BFP8 y BF16, con métricas de fidelidad numérica |
| Otras alternativas TTS para NPU Tenstorrent | — | — | — | no disponible | No se documentan en la información proporcionada |

## Limitaciones y advertencias

- **Restricciones de licencia**: el modelo y los grafos derivados están sujetos a BigScience Open RAIL-M, incluidas todas las restricciones de uso del Anexo A. Cualquier redistribución posterior debe preservar y hacer cumplir esas restricciones. El uso comercial está permitido con las condiciones de RAIL-M, pero no es una licencia permisiva sin condiciones.
- **Dependencia del modelo base**: el front-end de texto, las voces y el bucle de síntesis no se incluyen en este repositorio; hay que descargarlos del repositorio original de Supertone.
- **Reproducibilidad de la conversión**: el script requiere fijar la revisión concreta (`724fb5abbf5502583fb520898d45929e62f02c0b`); usar otra revisión puede romper la restauración.
- **Precisión numérica**: la variante BFP8 introduce una degradación no cuantificada explícitamente en la model card (solo se publican métricas para BF16/FP32). El vocoder es la etapa con mayor error relativo (0,04679).
- **Idiomas**: no se documenta la cobertura lingüística; no asumir multilingüismo sin verificar el modelo base.
- **Hardware**: la ejecución en NPU Tensix requiere soporte de TTNN y el runner de Xylolabs; no es un modelo portable a GPUs convencionales sin pasar por ONNX Runtime en CPU.
- **Marca**: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- **Madurez**: 38 descargas y 0 «likes»; no hay evidencia de uso en producción ni benchmarking independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/supertonic-3-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq (activos y logos): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
