# UGREENDEV/RK182X-TTS-Qwen3-TTS-12Hz-0.6B-Base

## Resumen

UGREENDEV/RK182X-TTS-Qwen3-TTS-12Hz-0.6B-Base es una conversion a formato RKNN del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-0.6B-Base, orientada a la ejecucion en los aceleradores NPU RK1820 y RK1828 de Rockchip. El repositorio no contiene pesos originales en safetensors, sino artefactos cuantizados y compilados para el runtime RKNN v1.1.0, con una configuracion unica w4a16 para el Talker, el Speech Decoder y el Text Projector, y w8a16 para el Code Predictor.

El modelo resuelve la necesidad de generar voz en dispositivos de borde con NPU de bajo consumo, evitando depender de una GPU o de servicios en la nube. Es relevante porque traslada un TTS de 0,6B parametros a un entorno embebido con cuantizacion agresiva a 4 bits de pesos y 16 bits de activaciones, manteniendo una tasa de generacion de 12 Hz.

El repositorio ocupa 1,4 GB, tiene licencia Apache 2.0 y se distribuye bajo la etiqueta de revision v1.1.0. La informacion publicada no incluye datos de calidad de audio, idiomas soportados ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-TTS; modulos Talker, Code Predictor, Speech Decoder y Text Projector |
| Parametros totales | 0,6B (modelo base Qwen3-TTS-12Hz-0.6B-Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Talker: w4a16; Code Predictor: w8a16; Speech Decoder: w4a16; Text Projector: w4a16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (modelo base); se aplican tambien las licencias de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-Base es un sistema text-to-speech de 0,6B parametros que opera a una frecuencia de 12 Hz. La conversion de UGREENDEV preserva la estructura en cuatro componentes diferenciados: Talker, Code Predictor, Speech Decoder y Text Projector. Cada componente se cuantiza de forma independiente: el Talker, el Speech Decoder y el Text Projector usan w4a16, mientras que el Code Predictor usa w8a16, presumiblemente por su sensibilidad a la cuantizacion. El reparto de nucleos NPU asignado es de 8 nucleos para Talker, Code Predictor y Speech Decoder, y 1 nucleo para el Text Projector.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La unica innovacion tecnica documentada es el propio proceso de conversion y cuantizacion para NPU RK182X y el empaquetado reproducible con sumas SHA-256.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con salida a 12 Hz.
- Ejecucion en NPU Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- Cuantizacion mixta por componente (w4a16 y w8a16) para reducir huella de memoria.
- Verificacion de integridad mediante fichero SHA256SUMS.
- Soporte de descarga selectiva por configuracion mediante huggingface_hub.
- Capacidades multilingues: no disponibles en la informacion publicada.
- Soporte de tool calling, agentes o modos de razonamiento: no disponible; el modelo es exclusivamente TTS.

## Casos de uso

- Sintesis de voz en dispositivos IoT y asistentes de voz embebidos: el modelo se ejecuta sobre NPU RK1820/RK1828, lo que permite generar avisos hablados en equipos de bajo consumo sin conexion a la nube.
- Lectura de notificaciones en paneles industriales o electrodomesticos inteligentes: la salida a 12 Hz y la cuantizacion w4a16 reducen el coste computacional, adecuado para hardware con presupuesto termico limitado.
- Sistemas de megafonia y anuncios en transporte publico: la inferencia local evita latencia de red y dependencia de servicios externos en entornos con conectividad intermitente.
- Integracion en dispositivos de accesibilidad para personas con discapacidad visual: permite convertir texto de interfaz en voz en el propio terminal.
- Prototipado de productos de voz en placas Rockchip: el repositorio incluye checksums y manifiestos que facilitan la validacion y el despliegue reproducible en produccion.
- Evaluacion de cuantizacion w4a16 en TTS: util para investigadores que comparan calidad de audio frente al modelo base Qwen3-TTS-12Hz-0.6B-Base en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no disponible de forma explicita; el repositorio ocupa 1,4 GB en disco y la cuantizacion w4a16 reduce la huella en memoria respecto al modelo base de 0,6B.
- Aceleradores soportados: NPU Rockchip RK1820 y RK1828 exclusivamente.
- GPU consumer: no aplica; el formato RKNN no esta pensado para GPUs NVIDIA/AMD.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; comprobar la version en el dispositivo con `rknn-smi -v`.
- Opciones de despliegue: RKNN Runtime sobre los chips soportados; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-TTS-Qwen3-TTS-12Hz-0.6B-Base | 0,6B | No disponible | RKNN (w4a16/w8a16) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6B | No disponible | Safetensors (modelo base) | Apache 2.0 | Hugging Face |
| Otros TTS embebidos para NPU Rockchip | No disponible | No disponible | RKNN | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo funciona en chips RK1820 y RK1828 con RKNN Runtime v1.1.0; no es portable a otras plataformas sin reconversion.
- Es obligatorio usar los ficheros de una misma configuracion y verificar los checksums con `sha256sum -c SHA256SUMS` antes del despliegue.
- La cuantizacion w4a16 puede degradar la calidad del audio frente al modelo base; no se publican metricas que lo cuantifiquen.
- No se documentan idiomas soportados, sesgos ni tasas de alucinacion en la sintesis.
- La licencia Apache 2.0 del modelo base no exime del cumplimiento de las licencias del RKNN Toolkit y del RKNN Runtime.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-TTS-Qwen3-TTS-12Hz-0.6B-Base
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Documentacion de configuracion (ingles): Qwen3-TTS-12Hz-0.6B-Base-w4a16-8/README.md
- Documentacion de configuracion (chino): Qwen3-TTS-12Hz-0.6B-Base-w4a16-8/README_CN.md
- Licencia: LICENSE
- Atribucion y notas de conversion: NOTICE
- Checksums: Qwen3-TTS-12Hz-0.6B-Base-w4a16-8/SHA256SUMS
