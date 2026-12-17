# Xylolabs/supertonic-3-Tensix-BF16

## Resumen

Supertonic 3 para Tenstorrent Tensix es un paquete de pesos y grafos ONNX derivado de Supertone/supertonic-3, un modelo de síntesis de voz (text-to-speech) publicado originalmente por Supertone. Xylolabs redistribuye esos grafos en formato safetensors, reorganizados para su despliegue en NPU de Tenstorrent (arquitecturas Wormhole y Blackhole), con dos variantes: una en BF16/FP32 con los grafos originales y otra en BFP8 con componentes precompilados para longitudes fijas de 64 tokens de texto y grupos de 32, 48 y 64 frames latentes.

El interés de esta ficha radica en que no es un modelo entrenado desde cero, sino un componente de despliegue: permite ejecutar la cadena completa de TTS de Supertonic 3 (predictor de duración, codificador de texto, estimador de vectores y vocoder) sobre aceleradores Tensix, y también restaurar los ficheros ONNX originales para ejecutarlos en CPU con ONNX Runtime. El repositorio ocupa 0,9 GB y combina los antiguos repositorios de BF16 y de componentes BFP8 en uno solo.

La información disponible no incluye el número de parámetros, la longitud de contexto, los idiomas soportados ni resultados de benchmarks del modelo base, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (cadena TTS compuesta por predictor de duración, codificador de texto, estimador de vectores y vocoder; grafos ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP32 y BFP8 (bfloat8_b); el paquete incluye una variante BF16/FP32 y otra BFP8/BF16 |
| Idiomas soportados | No disponible |
| Licencia | OpenRAIL (BigScience Open RAIL-M, con las restricciones de uso del Anexo A); el script `convert_supertonic.py` es Apache-2.0 |
| Formato de pesos | Safetensors que encapsulan grafos y pesos ONNX; los ficheros restaurados tienen interfaz ONNX original |
| Tamano del repositorio | 0,9 GB |
| Modelo base | Supertone/supertonic-3 |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indican número de tokens, composición del dataset, ni si hubo RLHF o DPO. Lo que sí se detalla es la descomposición del pipeline en cuatro grafos ONNX: un predictor de duración, un codificador de texto, un estimador de vectores y un vocoder. Cada exportación se guarda en su propia carpeta dentro del repositorio.

La carpeta `bf16/` contiene los grafos en BF16/FP32 (0,20 GB) y la carpeta `components-bfp8/` contiene un codificador de texto de 64 tokens y grupos de estimador de vectores y vocoder para 32, 48 y 64 frames latentes en BFP8/BF16 (0,69 GB). El README publica comparativas numéricas frente a los grafos originales en CPU: error L2 relativo 0 para el predictor de duración, 0,00975 (40,22 dB de SNR) para el codificador de texto, 0,00848 (41,43 dB) para el estimador de vectores y 0,04679 (26,60 dB) para el vocoder. El vocoder es, por tanto, el componente con mayor desviación numérica respecto al original.

La innovación técnica del paquete es de despliegue, no de modelado: los grafos se reorganizan y se empaquetan como safetensors para su carga en NPU Tensix mediante TTNN, y se incluye un script de conversión que permite restaurar los ONNX originales con sus interfaces de entrada y salida intactas.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, mediante la cadena de cuatro grafos descrita.
- Control de duración mediante un predictor de duración dedicado, lo que permite ajustar la temporización de la locución.
- Generación de audio en frames latentes con el vocoder, en configuraciones de 32, 48 y 64 frames en la variante BFP8.
- Ejecución en NPU de Tenstorrent (Wormhole y Blackhole) mediante TTNN, y en CPU mediante ONNX Runtime tras restaurar los grafos.
- Restauración de los grafos ONNX originales con el script incluido, para reutilizar el bucle de síntesis del repositorio base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Integración de TTS en aplicaciones de lectura en voz alta: el paquete permite ejecutar la cadena completa sobre NPU Tensix, liberando la CPU del servidor de inferencia y manteniendo el bucle de síntesis original.
- Despliegue en servidores con aceleradores Tenstorrent Wormhole o Blackhole: los grafos ya están reorganizados para TTNN, de modo que no hace falta portar los ONNX a mano ni reescribir los operadores.
- Evaluación de precisión numérica en producción: las métricas de L2 relativo y SNR publicadas (40,22 dB en el codificador de texto, 26,60 dB en el vocoder) permiten decidir si la variante BF16 o la BFP8 es aceptable para el caso de uso antes de desplegar.
- Prototipado en CPU con ONNX Runtime: restaurando los ficheros con `convert_supertonic.py --restore` se obtienen grafos con las interfaces originales, útiles para validar la cadena antes de pasar a hardware Tensix.
- Generación de audio por lotes con longitudes fijas: la carpeta `components-bfp8/` incluye grupos para 32, 48 y 64 frames latentes y un codificador de 64 tokens, adecuados para cargas de trabajo con entradas de longitud acotada.
- Reutilización de voces y front-end de texto: el repositorio base aporta el front-end de texto, las voces y el bucle de síntesis, por lo que este paquete se puede insertar como sustituto de los grafos de inferencia sin cambiar la capa de aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El README solo incluye comparativas numéricas de fidelidad de los grafos exportados frente a los originales en CPU:

| Componente | Error L2 relativo | SNR (dB) |
|---|---|---|
| Predictor de duración | 0 | No disponible |
| Codificador de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio (0,9 GB) incluye pesos y grafos en dos variantes, pero no se publica el desglose por componente ni el consumo en memoria de inferencia.
- GPU recomendadas: no aplica directamente; el destino declarado son NPU de Tenstorrent Tensix (Wormhole y Blackhole). Para ejecución en CPU se requiere ONNX Runtime junto con torch, numpy, safetensors y ONNX.
- Cabe en GPU de consumo: no disponible; no se documenta soporte para CUDA ni requisitos de VRAM en tarjetas de consumo.
- Opciones de despliegue: TTNN sobre Tenstorrent (Wormhole, Blackhole) para la variante empaquetada; ONNX Runtime en CPU tras restaurar los grafos con `convert_supertonic.py --restore`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni rendimiento de este paquete ni del modelo base, por lo que no es posible establecer una comparativa cuantitativa fiable con otras alternativas de TTS. La única comparación documentada es interna: la variante BF16/FP32 frente a la variante BFP8/BF16, con la segunda ofreciendo componentes precompilados para longitudes fijas (64 tokens de texto; 32, 48 y 64 frames latentes) a costa de una cuantización de menor precisión.

## Limitaciones y advertencias

- Licencia OpenRAIL-M: incluye las restricciones de uso del Anexo A del acuerdo de BigScience; cualquier redistribución aguas abajo debe conservar y hacer cumplir esas restricciones. No es una licencia permisiva al estilo Apache o MIT para el modelo y sus derivados.
- El script `convert_supertonic.py` tiene licencia Apache-2.0, distinta de la del modelo; hay que respetar ambas por separado.
- El vocoder presenta la mayor desviación numérica frente al original (L2 relativo 0,04679, SNR 26,60 dB), lo que puede traducirse en diferencias audibles o medibles en la calidad del audio respecto a la ejecución de referencia.
- La variante BFP8 está pensada para longitudes fijas (64 tokens de texto y 32, 48 o 64 frames latentes); no se documenta su comportamiento fuera de esas longitudes.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación o artefactos del modelo base.
- El paquete es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El comando de descarga del README apunta al repositorio `Xylolabs/supertonic-3-Tenstorrent-Tensix`, mientras que el identificador actual es `Xylolabs/supertonic-3-Tensix-BF16`; conviene verificar el nombre antes de automatizar descargas.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tensix-BF16
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Repositorio de código de Xylolabs para la conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
