# UGREENDEV/RK182X-VLM-InternVL3-2B

## Resumen

UGREENDEV/RK182X-VLM-InternVL3-2B es una conversión y cuantización del modelo multimodal OpenGVLab/InternVL3-2B al formato RKNN, orientada a la ejecución en los NPU de Rockchip RK1820 y RK1828. Lo publica UGREENDEV y el repositorio incluye los artefactos necesarios para desplegar un modelo de visión-lenguaje (VLM) de 2B parámetros en hardware embebido, con cuantización w4a16 tanto en la torre de visión como en el LLM.

La propuesta resulta relevante porque traslada un VLM moderno a un runtime NPU de bajo consumo (RKNN Runtime v1.1.0), algo poco habitual en el ecosistema open source, donde la mayoría de las conversiones se limitan a GGUF/llama.cpp para CPU o GPU. La configuración publicada fija la entrada de visión a 448x448, 8 núcleos NPU para visión y 8 para el LLM, y una longitud de contexto de 4096 tokens con KVCache en fp16.

El modelo base InternVL3-2B pertenece a la familia InternVL3 de OpenGVLab, con arquitectura transformer multimodal (torre de visión más LLM decoder). Al tratarse de una conversión derivada, las capacidades lingüísticas y de visión heredan las del modelo original, sujetas a las restricciones del formato RKNN y del hardware destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM): torre de visión + LLM decoder, derivado de InternVL3-2B |
| Parametros totales | 2B (según el modelo base InternVL3-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (LLM), KVCache en fp16 |
| Tipos de cuantizacion | w4a16 (visión y LLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0), repositorio con directorio de configuración `InternVL3-2B-448x448-w4a16-8-4096` |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada de OpenGVLab/InternVL3-2B al formato RKNN, no un entrenamiento nuevo. La arquitectura subyacente es un VLM de tipo transformer: una torre de visión que procesa la imagen a resolución 448x448 y un LLM decoder que consume los tokens visuales junto con el texto. La cuantización aplicada es w4a16 (pesos en 4 bits, activaciones en 16 bits) tanto en visión como en el LLM, con 8 núcleos NPU asignados a cada componente.

El despliegue usa RKNN Runtime v1.1.0 sobre los chips RK1820 y RK1828. El repositorio proporciona checksums SHA-256 por directorio de configuración y exige usar conjuntamente los ficheros de una misma configuración. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni sobre procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto condicionada a imagen (image-text-to-text) mediante la pipeline `image-text-to-text`.
- Comprensión de imágenes a resolución 448x448, heredada de la torre de visión de InternVL3-2B.
- Razonamiento multimodal y respuesta conversacional (etiqueta `conversational`).
- Ejecución en NPU de Rockchip RK1820 y RK1828 con RKNN Runtime v1.1.0.
- Contexto de hasta 4096 tokens con KVCache en fp16.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inspección visual en dispositivos embebidos: el modelo procesa imágenes de 448x448 en el NPU RK1820/RK1828, adecuado para cámaras de vigilancia, domótica o robots de bajo consumo que necesitan describir o clasificar escenas sin GPU.
- Asistencia a personas con discapacidad visual en hardware portátil: un dispositivo con RK1828 puede tomar una foto y generar una descripción en lenguaje natural con un presupuesto de energía reducido.
- Control de calidad en línea de producción: integrado en una placa Rockchip junto a una cámara, el VLM puede detectar defectos y responder preguntas sobre la imagen en tiempo casi real.
- Automatización de inventario y logística: lectura de etiquetas, códigos y estado de paquetes en dispositivos de borde con contexto de 4096 tokens para mantener el historial de una conversación de inspección.
- Asistente de campo para técnicos: consultas visuales sobre equipos o componentes con respuestas en lenguaje natural, ejecutándose localmente sin conexión a la nube.
- Prototipado de aplicaciones VLM en borde: punto de partida para desarrolladores que quieren evaluar InternVL3-2B en NPU Rockchip antes de portar a producción, con verificación de integridad mediante SHA256SUMS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware destino: NPU Rockchip RK1820 o RK1828, con RKNN Runtime v1.1.0 y driver correspondiente.
- Verificación de versión en dispositivo con `rknn-smi -v` antes de ejecutar.
- VRAM/RAM estimada para inferencia: no disponible; el repositorio ocupa 1.7 GB y la cuantización w4a16 reduce el peso de pesos y activaciones respecto al modelo original en fp16.
- GPU recomendadas: no aplica; el modelo está empaquetado en formato RKNN para NPU Rockchip, no para GPU.
- Cabe en consumer GPU: no, al estar orientado exclusivamente a NPU RK182X.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1820/RK1828; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-VLM-InternVL3-2B | 2B | 4096 tokens | RKNN (w4a16) | Apache 2.0 | Hugging Face, 156 descargas |
| OpenGVLab/InternVL3-2B (modelo base) | 2B | no disponible en la información | safetensors (original) | Apache 2.0 | Hugging Face |
| Otros VLM de 2B en formato GGUF | no disponible | no disponible | GGUF | variable | no disponible |

La comparativa directa con el modelo base OpenGVLab/InternVL3-2B es la más relevante: misma familia y licencia, pero el formato RKNN restringe el despliegue a NPU Rockchip RK1820/RK1828, mientras que el original se distribuye en safetensors para GPU/CPU. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El modelo solo funciona en chips RK1820 y RK1828 con RKNN Runtime v1.1.0 y driver compatible; no es portable a GPU ni a CPU convencional.
- Es una conversión cuantizada w4a16: puede haber degradación de precisión respecto al InternVL3-2B original, especialmente en tareas de razonamiento fino o reconocimiento de texto en imagen.
- La resolución de visión está fijada a 448x448; imágenes de mayor resolución requieren redimensionado previo.
- Contexto limitado a 4096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados no disponibles en la información; no se garantiza un comportamiento multilingüe más allá del modelo base.
- Riesgo de alucinación inherente a los VLM de 2B parámetros; se recomienda validación en producción.
- Licencia Apache 2.0 del modelo base, pero también aplican los términos de licencia de RKNN Toolkit y RKNN Runtime; revisar `Notice` y `LICENSE` antes de uso comercial.
- Los ficheros de una configuración deben usarse conjuntamente; mezclar configuraciones o versiones de runtime puede provocar fallos.
- Verificar la integridad con `sha256sum -c SHA256SUMS` antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VLM-InternVL3-2B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-2B
- Directorio de configuración: `InternVL3-2B-448x448-w4a16-8-4096/README.md` dentro del repositorio
- Documentación en chino: `README_CN.md` dentro del repositorio
- Licencia y atribuciones: `LICENSE` y `Notice` en la raíz del repositorio
