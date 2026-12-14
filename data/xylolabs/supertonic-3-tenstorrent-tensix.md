# Xylolabs/supertonic-3-Tenstorrent-Tensix

## Resumen

Supertonic 3 para Tenstorrent Tensix es una exportación del modelo de síntesis de voz Supertone/supertonic-3, preparada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante la pila TTNN. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de los grafos ONNX originales a pesos en safetensors, con cuantización parcial en BFP8, destinada a desplegar TTS en hardware no convencional. El paquete incluye los cuatro componentes del pipeline (predictor de duración, codificador de texto, estimador de vectores y vocoder) y ocupa 0,9 GB en el repositorio.

La relevancia de esta ficha es práctica: demuestra una ruta de portabilidad desde ONNX/PyTorch hacia NPUs de Tenstorrent para un modelo de voz, un caso poco frecuente en el ecosistema open source, donde la mayoría de los despliegues de TTS se limitan a GPU NVIDIA o CPU. El modelo base Supertone/supertonic-3 es un sistema TTS de la compañía surcoreana Supertone, y esta conversión mantiene la licencia original OpenRAIL-M.

Los datos disponibles sobre el modelo base son limitados en esta información: no se especifican el número de parámetros, la longitud de contexto textual ni el inventario de idiomas. La ficha refleja lo que la model card documenta explícitamente y marca como "no disponible" el resto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline TTS por componentes: predictor de duración, codificador de texto, estimador de vectores y vocoder (grafos ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesa texto; el codificador de texto de la variante BFP8 está limitado a 64 tokens) |
| Tipos de cuantización | BF16, FP32 y BFP8 (block floating point de 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | openrail (BigScience Open RAIL-M, con restricciones de uso del anexo A) |
| Formato de pesos | safetensors (bundle de grafos ONNX materializables) |
| Tamaño del repositorio | 0,9 GB |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole (Tensix NPU) vía TTNN |
| Descargas / likes | 116 / 0 |

## Arquitectura y entrenamiento

El modelo base Supertone/supertonic-3 es un sistema de texto a voz organizado en cuatro etapas: un predictor de duración que estima la longitud de cada fonema o unidad, un codificador de texto que transforma la entrada lingüística en representaciones latentes, un estimador de vectores que genera los marcos latentes de audio y un vocoder que convierte esos latentes en la forma de onda final. Esta descomposición permite exportar cada etapa como un grafo ONNX independiente, lo que facilita su portabilidad a hardware especializado.

Xylolabs no reentrena el modelo: convierte los pesos originales a safetensors y genera dos carpetas. La carpeta `bf16/` contiene los pesos ONNX de los cuatro componentes en BF16/FP32 (0,20 GB) y conserva las interfaces de entrada/salida originales, de modo que el bucle de síntesis ONNX del repositorio de Supertone puede consumirlos directamente. La carpeta `components-bfp8/` (0,69 GB) incluye un codificador de texto de 64 tokens y grupos de estimador de vectores y vocoder para 32, 48 y 64 marcos latentes, cuantizados en BFP8, un formato de coma flotante por bloques adecuado para las unidades Tensix. La comparación numérica frente a los grafos originales en CPU reporta una SNR de 40,22 dB en el codificador de texto, 41,43 dB en el estimador de vectores y 26,60 dB en el vocoder; el predictor de duración es idéntico (diferencia 0). El vocoder es, por tanto, el componente con mayor degradación numérica.

No se documentan en la información disponible el volumen de datos de entrenamiento, la composición del corpus ni si el modelo base empleó RLHF o ajuste por preferencias.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) mediante un pipeline de cuatro etapas.
- Generación de audio con control de duración por fonema a través del predictor de duración.
- Inferencia en NPUs Tenstorrent Wormhole y Blackhole mediante TTNN, además de ejecución en CPU con ONNX Runtime.
- Ejecución con pesos en BF16/FP32 (máxima fidelidad) o en BFP8 (menor huella, con SNR de 26,60 dB en el vocoder).
- Soporte de lotes de marcos latentes de 32, 48 y 64 en la variante BFP8.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en servidores con aceleradores Tenstorrent: el paquete permite ejecutar el pipeline TTS completo sobre Wormhole o Blackhole sin GPU NVIDIA, usando los grafos restaurados con `convert_supertonic.py` y el bucle de síntesis original.
- Generación de audiolibros y narración por lotes: el predictor de duración y el vocoder permiten producir audio de forma determinista a partir de texto largo, procesando fragmentos sucesivos con el codificador de 64 tokens.
- Integración en pipelines de accesibilidad: conversión de texto a voz para lectores de pantalla o asistentes, ejecutando la variante BFP8 en NPU para liberar CPU y GPU del sistema anfitrión.
- Evaluación de hardware Tenstorrent para cargas de audio: sirve como banco de pruebas para medir la fidelidad numérica (SNR) y el rendimiento de TTNN en un modelo de voz real frente a la referencia en CPU.
- Investigación en cuantización BFP8: los grupos de 32/48/64 marcos permiten estudiar el compromiso entre huella de memoria y calidad de audio en un vocoder concreto.
- Prototipado de asistentes de voz embebidos: la variante BF16 (0,20 GB) cabe en entornos con memoria limitada y puede combinarse con un front-end de texto propio.
- Reproducibilidad de conversiones ONNX: el script de restauración con revisión fijada permite regenerar los grafos originales y auditar la conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye comparaciones numéricas de fidelidad de la conversión frente a los grafos originales en CPU:

| Componente | L2 relativa vs. original | SNR (dB) |
|---|---|---|
| Predictor de duración | 0 | no aplica |
| Codificador de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

No se aportan datos de latencia, throughput ni métricas de calidad perceptual (MOS) para el hardware Tensix.

## Requisitos de hardware

- VRAM/RAM estimada: 0,20 GB para la carpeta `bf16/` y 0,69 GB para `components-bfp8/`; el repositorio completo ocupa 0,9 GB.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole con la pila TTNN.
- Ejecución alternativa en CPU mediante ONNX Runtime, con torch, numpy, safetensors, ONNX y ONNX Runtime instalados.
- No se documenta compatibilidad con GPU consumer (RTX 4090, etc.) para esta conversión concreta; el modelo base podría ejecutarse en GPU, pero esta información no está disponible.
- Opciones de despliegue: restauración de grafos con `convert_supertonic.py` y el bucle de síntesis ONNX del repositorio original; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de TTS con soporte para Tenstorrent ni datos de rendimiento del modelo base que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia OpenRAIL-M impone restricciones de uso del anexo A; cualquier redistribución debe preservar y hacer cumplir dichas restricciones.
- El vocoder presenta la mayor degradación numérica de la conversión (SNR de 26,60 dB), lo que puede afectar a la calidad del audio en la variante BFP8.
- El codificador de texto de la variante BFP8 está limitado a 64 tokens, lo que restringe la longitud de texto por pasada.
- No se documentan los idiomas soportados; no debe asumirse cobertura multilingüe.
- No hay datos sobre sesgos, tasas de alucinación ni comportamiento en dominios específicos.
- El modelo está orientado a hardware Tenstorrent; su uso en GPU o CPU requiere la ruta ONNX y no está validado en esta ficha.
- El paquete es una conversión de pesos, no un modelo reentrenado: hereda todas las limitaciones del modelo base Supertone/supertonic-3.
- Las fechas de creación y actualización del repositorio (noviembre y diciembre de 2026) figuran tal cual en los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Repositorio de código de la conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
