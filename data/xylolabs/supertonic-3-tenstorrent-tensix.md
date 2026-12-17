# Xylolabs/supertonic-3-Tenstorrent-Tensix

## Resumen

Supertonic 3 for Tenstorrent Tensix es una exportación comunitaria del modelo de síntesis de voz Supertone/supertonic-3, adaptada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent (Wormhole y Blackhole) mediante el stack TTNN. El repositorio no contiene el modelo en su formato nativo, sino un paquete de pesos ONNX convertidos a safetensors, organizado en dos carpetas: una versión en BF16/FP32 con los grafos completos (predictor de duración, codificador de texto, estimador de vectores y vocoder) y un conjunto de componentes cuantizados en BFP8 con grupos específicos para 32, 48 y 64 frames latentes.

El modelo resuelve el problema de desplegar TTS de calidad en hardware que no es GPU convencional, permitiendo que los NPU Tensix ejecuten la inferencia sin depender de CUDA. Es relevante porque amplía el ecosistema de inferencia de voz más allá de NVIDIA y demuestra que los grafos ONNX de un TTS moderno pueden portarse a TTNN con pérdidas numéricas controladas: la comparación relativa L2 frente a los grafos originales en CPU reporta valores de 0 en el predictor de duración, 0,00975 (40,22 dB SNR) en el codificador de texto, 0,00848 (41,43 dB SNR) en el estimador de vectores y 0,04679 (26,60 dB SNR) en el vocoder.

El repositorio ocupa 0,9 GB y se distribuye bajo licencia OpenRAIL-M heredada del modelo base. No se proporcionan datos sobre arquitectura interna, número de parámetros ni longitud de contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz con predictor de duración, codificador de texto, estimador de vectores y vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP32 y BFP8 (bfloat8_b) |
| Idiomas soportados | no disponible |
| Licencia | OpenRAIL-M (BigScience Open RAIL-M) para pesos y derivados; Apache-2.0 para el código `convert_supertonic.py` |
| Formato de pesos | safetensors que empaquetan grafos ONNX; conversión a ONNX restaurado mediante script |

## Arquitectura y entrenamiento

La información disponible describe la estructura de componentes del pipeline TTS, no la arquitectura interna de la red. El sistema se descompone en cuatro módulos: un predictor de duración, un codificador de texto, un estimador de vectores y un vocoder. La carpeta `bf16/` contiene los grafos ONNX completos en BF16/FP32 (0,20 GB), mientras que `components-bfp8/` (0,69 GB) incluye un codificador de texto de 64 tokens y grupos de estimador de vectores y vocoder para 32, 48 y 64 frames latentes, cuantizados en BFP8.

No se detallan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO. La innovación técnica destacable es la portabilidad a NPU Tensix mediante TTNN, con métricas de fidelidad numérica publicadas frente a los grafos originales en CPU. El script `convert_supertonic.py` permite materializar los archivos ONNX con los pesos guardados y los layouts originales de grafo, restaurando las interfaces de entrada y salida para su uso en el bucle de síntesis ONNX original.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con pipeline de duración, codificación, estimación de vectores y vocoder.
- Ejecución en NPU Tenstorrent Wormhole y Blackhole mediante TTNN.
- Dos modos de cuantización: BF16/FP32 para máxima fidelidad y BFP8 para menor huella de memoria.
- Soporte de frames latentes de 32, 48 y 64 en el paquete de componentes.
- Restauración a ONNX con interfaces originales para integrarse en el bucle de síntesis del repositorio base.
- Multiidioma: no disponible en la información proporcionada.
- Tool calling, agentes, visión, audio de entrada o modo de razonamiento: no disponibles (no aplica a un TTS).

## Casos de uso

- Narración de contenidos en dispositivos con NPU Tenstorrent: el modelo permite generar voz sintética en hardware Wormhole o Blackhole sin GPU NVIDIA, usando la carpeta `bf16/` para máxima calidad o `components-bfp8/` cuando la memoria del NPU es limitada.
- Integración en pipelines de accesibilidad: conversión de texto a voz para lectores de pantalla o asistentes embebidos en entornos donde el cómputo se desplaza a aceleradores Tensix.
- Generación de audio en producción con requisitos de huella reducida: la versión BFP8 con grupos de 32, 48 y 64 frames permite elegir el compromiso entre latencia y calidad según la duración del segmento a sintetizar.
- Prototipado e investigación en TTS sobre hardware no convencional: el script de restauración a ONNX facilita comparar la salida del modelo portado con el original en CPU usando las métricas SNR publicadas.
- Servicios de locución automatizada en el borde: al no depender de CUDA, el modelo puede desplegarse en servidores con tarjetas Tensix para generar avisos, podcasts o contenido hablado bajo demanda.
- Evaluación de cuantización BFP8 frente a BF16: los grupos de frames permiten medir el impacto de la cuantización en distintos horizontes temporales de síntesis, útil para calibrar despliegues en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico de rendimiento es la comparación de fidelidad frente a los grafos originales en CPU, expresada como error relativo L2 y SNR:

| Componente | Error relativo L2 | SNR (dB) |
|---|---|---|
| Predictor de duración | 0 | no disponible |
| Codificador de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 0,9 GB; la carpeta `bf16/` pesa 0,20 GB y `components-bfp8/` 0,69 GB. La memoria de trabajo en NPU depende del grafo y del número de frames latentes (32, 48 o 64).
- GPU recomendadas: no aplica; el modelo está preparado para NPU Tenstorrent Wormhole y Blackhole mediante TTNN.
- Cabe en GPU de consumo: no disponible (el objetivo es NPU Tensix, no GPU).
- Opciones de despliegue: TTNN sobre Wormhole y Blackhole; restauración a ONNX para ejecución en CPU con ONNX Runtime; el repositorio base Supertone/supertonic-3 aporta el front-end de texto, las voces y el bucle de síntesis.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni benchmarks de este modelo ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/supertonic-3-Tenstorrent-Tensix | no disponible | no disponible | OpenRAIL-M | Hugging Face (99 descargas) |
| Supertone/supertonic-3 (base) | no disponible | no disponible | OpenRAIL-M | Hugging Face |
| Alternativas TTS de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un TTS, pueden existir sesgos de voz y pronunciación heredados del modelo base.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero un TTS puede producir artefactos acústicos o pronunciaciones incorrectas; la cuantización BFP8 introduce un error adicional medible (SNR de 26,60 dB en el vocoder).
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud máxima de texto de entrada.
- Restricciones de licencia: los pesos y derivados están sujetos a BigScience Open RAIL-M, incluidas todas las restricciones de uso del Anexo A; la redistribución aguas abajo debe preservar y hacer cumplir dichas restricciones. El código `convert_supertonic.py` es Apache-2.0.
- Caveats para producción: el repositorio es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; requiere restaurar los ONNX con el script incluido antes de usarlos; el bucle de síntesis, las voces y el front-end de texto provienen del repositorio original Supertone/supertonic-3.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Repositorio de código de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
