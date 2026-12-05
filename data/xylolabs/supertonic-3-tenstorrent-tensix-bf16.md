# Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16

## Resumen
Supertonic 3 para Tenstorrent Tensix es una conversión del modelo de síntesis de voz Supertone/supertonic-3, publicada por Xylolabs, orientada a su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de un paquete de pesos ONNX empaquetados como safetensors y reorganizados para aprovechar las unidades Tensix mediante la librería TTNN, con variantes en BF16/FP32 y en BFP8.

El pipeline original de supertonic-3 es un sistema TTS completo compuesto por varios submodelos: un predictor de duración, un codificador de texto, un estimador de vectores (modelo de difusión o flujo para generar latentes acústicos) y un vocoder que convierte latentes en audio. Esta release reproduce esos componentes en dos carpetas, una con los grafos ONNX restaurables en BF16 y otra con grupos precompilados en BFP8 para distintas longitudes de frames latentes (32, 48 y 64).

La relevancia es de nicho pero clara: permite ejecutar TTS de calidad en hardware Tenstorrent sin GPU convencional, algo poco habitual en el ecosistema. El modelo ocupa unos 0,9 GB de repositorio y cuenta con aproximadamente 99,2 millones de parámetros, lo que lo sitúa en la gama ligera de modelos TTS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline TTS multi-componente (predictor de duración, codificador de texto, estimador de vectores y vocoder) exportado a ONNX y reempaquetado para Tensix |
| Parámetros totales | 99.218.647 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa texto y genera latentes por frames; sin ventana de contexto declarada) |
| Tipos de cuantización | BF16, FP32 (carpeta bf16) y BFP8 con BF16 (carpeta components-bfp8) |
| Idiomas soportados | no disponible |
| Licencia | OpenRAIL-M (heredada de BigScience Open RAIL-M del modelo base) |
| Formato de pesos | safetensors (empaquetando grafos ONNX); conversión restaurable a ONNX |

## Arquitectura y entrenamiento
El modelo base Supertone/supertonic-3 es un sistema de texto a voz por etapas. El predictor de duración estima la longitud de cada fragmento fonético; el codificador de texto transforma la entrada lingüística en representaciones; el estimador de vectores genera los latentes acústicos (probablemente mediante un esquema de difusión o flow matching, aunque la model card no lo detalla); y el vocoder sintetiza la forma de onda final. Esta release no reentrena nada: convierte los grafos ONNX originales a safetensors y los adapta a Tensix, preservando la semántica numérica.

La innovación técnica está en la portabilidad a NPU. La carpeta `bf16/` incluye los cuatro componentes con comparación numérica frente a los grafos originales en CPU: el predictor de duración es idéntico (L2 relativo 0), el codificador de texto presenta 0,00975 (SNR 40,22 dB), el estimador de vectores 0,00848 (SNR 41,43 dB) y el vocoder 0,04679 (SNR 26,60 dB). La carpeta `components-bfp8/` ofrece grupos precompilados para 32, 48 y 64 frames latentes, además de un codificador de texto de 64 tokens, con cuantización de bloque BFP8. El script `convert_supertonic.py` (Apache-2.0) permite restaurar los ONNX con las interfaces originales para reutilizar el bucle de síntesis del repositorio base. No se documentan detalles de dataset, tokens de entrenamiento ni etapas de RLHF/DPO, ya que corresponden al modelo original y no se reproducen aquí.

## Capacidades
- Síntesis de voz (text-to-speech) a partir de texto, con control de duración mediante el predictor dedicado.
- Generación de audio en formato de frames latentes de 32, 48 y 64 unidades en la variante BFP8.
- Ejecución sobre NPU Tenstorrent (Wormhole, Blackhole) mediante TTNN, además de la ruta ONNX Runtime en CPU.
- Restauración a ONNX con interfaces de entrada/salida originales para integrarse en el bucle de síntesis del modelo base.
- Soporte de voces y front-end de texto a través del repositorio original de Supertone.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es un modelo exclusivamente TTS.

## Casos de uso
- Síntesis de voz en servidores con aceleradores Tenstorrent: desplegar el pipeline en Wormhole o Blackhole para generar audio sin depender de GPU NVIDIA, aprovechando la carpeta `bf16/` y el bucle ONNX original.
- Generación de audiolibros y contenido narrado por lotes: el predictor de duración y los frames de 64 latentes permiten producir fragmentos largos de forma estable en un pipeline offline.
- Asistentes de voz embebidos en appliances: el tamaño de 99 M de parámetros y 0,9 GB de repositorio facilitan su inclusión en dispositivos con NPU dedicada.
- Prototipado de TTS en investigación de hardware: comparar la fidelidad numérica (SNR entre 26,60 y 41,43 dB según componente) frente a la ejecución en CPU para evaluar el impacto de BFP8.
- Integración en sistemas de accesibilidad: lectura de texto a voz en aplicaciones de asistencia, con la variante BFP8 para reducir huella de memoria.
- Evaluación de cuantización de bloques: usar los grupos de 32, 48 y 64 frames como banco de pruebas para estudiar el equilibrio entre precisión y velocidad en NPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta comparaciones numéricas de fidelidad frente a los grafos originales en CPU:

| Componente | L2 relativo | SNR (dB) |
|---|---|---|
| Predictor de duración | 0 | no aplica |
| Codificador de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

## Requisitos de hardware
- VRAM/RAM estimada: el repositorio completo ocupa 0,9 GB; la carpeta `bf16/` pesa 0,20 GB y `components-bfp8/` 0,69 GB. La inferencia requiere además memoria para activaciones y buffers ONNX, no cuantificada en la información disponible.
- GPU recomendadas: no aplica en la ruta principal; el destino son NPU Tenstorrent Wormhole y Blackhole. La ruta ONNX Runtime puede ejecutarse en CPU.
- ¿Cabe en GPU de consumo? Sí, por tamaño (99 M de parámetros) cabría en cualquier GPU de consumo, pero esta release no está optimizada para CUDA.
- Opciones de despliegue: TTNN sobre Tenstorrent, ONNX Runtime para la restauración ONNX, y el bucle de síntesis del repositorio Supertone/supertonic-3. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16 | 99,2 M | no disponible | OpenRAIL-M | NPU Tenstorrent (Wormhole, Blackhole) | Hugging Face |
| Supertone/supertonic-3 (base) | no disponible en la información | no disponible | OpenRAIL-M | CPU/GPU vía ONNX | Hugging Face |
| Otros TTS ligeros (p. ej. Piper, Kokoro) | no disponible | no disponible | variable | CPU/GPU | no disponible |

La comparación con alternativas TTS ligeras no puede completarse con datos verificados en la información proporcionada; se indica "no disponible" para evitar cifras inventadas.

## Limitaciones y advertencias
- Es una conversión de hardware, no un modelo nuevo: cualquier limitación del TTS base (calidad, cobertura lingüística, sesgos) se hereda.
- Idiomas soportados no declarados; no asumir multilingüismo sin verificar el modelo base.
- Riesgo de alucinación acústica y artefactos en el vocoder, especialmente con BFP8 (SNR de 26,60 dB frente a la referencia).
- La licencia OpenRAIL-M impone restricciones de uso de Attachment A; la distribución derivada debe preservar y hacer cumplir esas restricciones.
- El código de conversión es Apache-2.0, pero los pesos y grafos derivados quedan bajo OpenRAIL-M.
- Requiere hardware Tenstorrent para la ruta optimizada; en otras plataformas hay que restaurar los ONNX y ejecutar con ONNX Runtime, con el coste asociado.
- No hay datos publicados de latencia, throughput ni evaluación perceptual (MOS) en esta release.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Repositorio de conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix/blob/main/LICENSE
- Código de conversión: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix/blob/main/bf16/convert_supertonic.py
