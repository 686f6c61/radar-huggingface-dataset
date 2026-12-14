# Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16

## Resumen

Supertonic 3 para Tenstorrent Tensix es una redistribución del modelo de síntesis de voz Supertone/supertonic-3, adaptada por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de un paquete de pesos ONNX convertidos a un formato de safetensors con precisión BF16 y BFP8, pensado para integrarse en el stack ttnn de Tenstorrent. El repositorio incluye tanto los grafos completos en BF16 como componentes precompilados en BFP8 para distintas longitudes de latentes.

El modelo base resuelve el problema de la conversión de texto a voz (TTS) mediante una arquitectura por componentes: un predictor de duración, un codificador de texto, un estimador de vectores y un vocoder. Esta separación permite exportar cada subgrafo de forma independiente y ejecutarlo sobre aceleradores específicos, lo que facilita el despliegue en hardware no convencional como las NPU de Tenstorrent. La relevancia actual radica en la creciente demanda de inferencia de TTS en hardware de bajo consumo y en la maduración del ecosistema ttnn para modelos de audio.

El repositorio ocupa 0,9 GB e incluye dos carpetas principales: `bf16/` con los grafos ONNX restaurables y `components-bfp8/` con componentes cuantizados para 32, 48 y 64 frames latentes. La licencia es OpenRAIL-M heredada del modelo original, con restricciones de uso que deben preservarse en cualquier redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS por componentes: predictor de duracion, codificador de texto, estimador de vectores y vocoder (grafos ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el codificador de texto maneja ventanas de 64 tokens en la variante BFP8) |
| Tipos de cuantizacion | BF16, FP32 (en grafos BF16) y BFP8 (en componentes) |
| Idiomas soportados | no disponible |
| Licencia | OpenRAIL-M (BigScience Open RAIL-M, heredada de Supertone/supertonic-3) |
| Formato de pesos | safetensors (bundle de grafos ONNX restaurables) |

## Arquitectura y entrenamiento

La arquitectura subyacente de Supertonic 3 es un pipeline de TTS descompuesto en cuatro módulos: un predictor de duración que estima la longitud de cada fonema, un codificador de texto que transforma la secuencia de entrada en representaciones latentes, un estimador de vectores que genera los frames latentes y un vocoder que sintetiza la forma de onda final. Esta modularidad es la que permite a Xylolabs exportar cada grafo por separado y asignar distintos niveles de precisión según la sensibilidad numérica de cada componente.

El proceso de conversión realizado por Xylolabs no implica reentrenamiento: se parte de los pesos originales de Supertone/supertonic-3 y se materializan como safetensors con los layouts de grafo originales. La comparación numérica reportada frente a los grafos originales en CPU muestra una degradación mínima en BF16: el predictor de duración presenta una diferencia relativa L2 de 0 (SNR infinito), el codificador de texto 0,00975 (40,22 dB), el estimador de vectores 0,00848 (41,43 dB) y el vocoder 0,04679 (26,60 dB). El vocoder es, por tanto, el componente con mayor sensibilidad numérica a la conversión. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens utilizados ni si hubo etapas de RLHF o ajuste fino.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) mediante pipeline de cuatro componentes.
- Predicción de duración fonética para control del ritmo de habla.
- Codificación de texto en representaciones latentes para condicionamiento del vocoder.
- Generación de frames latentes en longitudes de 32, 48 y 64 frames (variante BFP8).
- Síntesis de forma de onda mediante vocoder neural.
- Ejecución sobre NPU Tensix de Tenstorrent (Wormhole, Blackhole) a través de ttnn.
- Restauración de grafos ONNX con interfaces de entrada/salida originales para su uso en el bucle de síntesis original.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en dispositivos con NPU Tenstorrent: el paquete permite ejecutar el pipeline TTS completo sobre Wormhole o Blackhole, aprovechando la aceleración por hardware en lugar de CPU, lo que resulta adecuado para entornos embebidos o servidores con aceleradores dedicados.
- Generación de audiolibros y contenido narrado: el predictor de duración y el vocoder permiten producir voz sintética a partir de texto largo, con control del ritmo mediante la duración estimada por fonema.
- Asistentes de voz en tiempo real: al descomponerse en grafos independientes, es posible paralelizar o pipelinear las etapas (codificador, estimador, vocoder) para reducir la latencia en aplicaciones conversacionales.
- Integración en pipelines de accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces de accesibilidad, ejecutándose en hardware de bajo consumo con NPU.
- Prototipado de TTS en investigación sobre hardware no convencional: el repositorio sirve como referencia para estudiar la degradación numérica de cada componente al pasar de FP32 a BF16 y BFP8, con métricas SNR documentadas.
- Generación de locuciones para vídeo y publicidad: el vocoder produce la forma de onda final a partir de latentes, adecuado para crear pistas de voz en producción de contenido.
- Evaluación de cuantización BFP8 en modelos de audio: los componentes precompilados para 32, 48 y 64 frames permiten comparar calidad y rendimiento frente a BF16 en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad numérica de la conversión (diferencia relativa L2 y SNR en dB) frente a los grafos originales en CPU:

| Componente | Diferencia relativa L2 | SNR (dB) |
|---|---|---|
| Predictor de duracion | 0 | no disponible (sin degradacion) |
| Codificador de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete está orientado a NPU Tensix, no a GPU convencional.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole con soporte ttnn.
- No se documenta compatibilidad con GPU de consumo (RTX 4090, etc.) ni con GPU de datacenter (A100, H100).
- Opciones de despliegue: ttnn sobre Tensix; restauración de grafos ONNX para su uso con ONNX Runtime en CPU (torch, numpy, safetensors, ONNX y ONNX Runtime).
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 0,9 GB; carpeta `bf16/` 0,20 GB y carpeta `components-bfp8/` 0,69 GB.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas de la misma categoría (TTS sobre NPU Tensix). El modelo base Supertone/supertonic-3 sería el referente directo, pero no se han proporcionado sus especificaciones completas ni las de otros modelos comparables en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16 | no disponible | no disponible | OpenRAIL-M | NPU Tensix (Wormhole, Blackhole) |
| Supertone/supertonic-3 | no disponible | no disponible | OpenRAIL-M | no disponible |
| Alternativas TTS comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia OpenRAIL-M incluye restricciones de uso recogidas en el Attachment A; cualquier redistribución debe preservar y hacer cumplir dichas restricciones.
- El vocoder presenta la mayor degradación numérica de la conversión (SNR de 26,60 dB), lo que puede afectar a la calidad perceptual del audio sintetizado frente al modelo original en FP32.
- No se documentan los idiomas soportados; la cobertura multilingüe es desconocida.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en dominios específicos.
- El riesgo de alucinación en TTS se manifiesta como prosodia incorrecta, artefactos o pronunciaciones erróneas; no se han publicado evaluaciones al respecto.
- El paquete está diseñado específicamente para NPU Tensix; no es directamente utilizable en GPU convencional sin restaurar los grafos ONNX y ejecutarlos en otro runtime.
- La restauración de los grafos requiere ejecutar `convert_supertonic.py` con la revisión concreta indicada (724fb5abbf5502583fb520898d45929e62f02c0b) y las dependencias torch, numpy, safetensors, ONNX y ONNX Runtime.
- El front-end de texto, las voces y el bucle de síntesis no se incluyen en este repositorio; deben obtenerse del repositorio original de Supertone.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Repositorio de código de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
