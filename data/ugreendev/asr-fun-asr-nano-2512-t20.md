# UGREENDEV/ASR-Fun-ASR-Nano-2512-T20

## Resumen

ASR-Fun-ASR-Nano-2512-T20 es una conversión a formato RKNN del modelo de reconocimiento automático de voz FunAudioLLM/Fun-ASR-Nano-2512, publicada por UGREENDEV. El modelo está específicamente optimizado para ejecutarse en los NPU Rockchip RK1820 y RK1828, lo que lo convierte en una opción orientada a despliegue en hardware embebido con aceleración neuronal en lugar de GPU convencional.

La arquitectura subyacente es de tipo ASR con un encoder y un LLM acoplado, cuantizado en el encoder a fp16 y en el LLM a w4a16 (pesos de 4 bits, activaciones de 16 bits), con 8 núcleos NPU asignados tanto al encoder como al LLM. El contexto del LLM es de 2048 tokens y el KVCache se mantiene en fp16.

Su relevancia radica en que permite ejecutar un modelo de reconocimiento de voz de la familia Fun-ASR en dispositivos con NPU Rockchip, un nicho de despliegue edge que normalmente queda fuera del alcance de los formatos GGUF o safetensors estándar. La licencia Apache 2.0 facilita su integración en productos comerciales, siempre que se respeten las condiciones del RKNN Toolkit y Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR con encoder y LLM acoplado (derivado de FunAudioLLM/Fun-ASR-Nano-2512) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (LLM) |
| Tipos de cuantizacion | Encoder: fp16; LLM: w4a16; KVCache: fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con condiciones adicionales de RKNN Toolkit y Runtime) |
| Formato de pesos | RKNN (runtime v1.1.0) |
| Chips soportados | RK1820, RK1828 |
| Nucleos NPU | Encoder: 8; LLM: 8 |
| Tamano del repositorio | 1.3 GB |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada y empaquetada en RKNN del modelo base FunAudioLLM/Fun-ASR-Nano-2512. La model card describe la estructura como un pipeline de ASR compuesto por un encoder y un LLM, con cuantización diferenciada: el encoder se mantiene en fp16 mientras que el LLM se cuantiza a w4a16, lo que reduce el consumo de memoria y ancho de banda en el NPU. El KVCache del LLM se almacena en fp16 y el contexto máximo es de 2048 tokens.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia conversión a RKNN y la configuración de cuantización w4a16 con 8 núcleos NPU para encoder y LLM. El runtime RKNN requerido es la versión v1.1.0.

## Capacidades

- Reconocimiento automático de voz (ASR) a partir de audio de entrada.
- Pipeline de tipo conversacional (`conversational` en los tags del repositorio).
- Ejecución acelerada en NPU Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- Cuantización w4a16 en el LLM para reducir huella de memoria en dispositivos embebidos.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modos de razonamiento extendido.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Transcripción de voz en dispositivos embebidos con NPU Rockchip: el modelo está empaquetado en RKNN para RK1820 y RK1828, por lo que puede integrarse en productos edge (altavoces inteligentes, grabadoras, terminales industriales) que carecen de GPU pero sí disponen de NPU.
- Subtitulado y actas en tiempo casi real en hardware de bajo consumo: con un contexto de 2048 tokens y KVCache en fp16, es adecuado para sesiones de transcripción acotadas en dispositivos con recursos limitados.
- Asistentes de voz locales sin conexión: al ejecutarse en NPU, permite reconocimiento de voz en escenarios de privacidad donde el audio no debe salir del dispositivo.
- Automatización de atención telefónica en kioscos o centralitas embebidas: el pipeline conversacional y la compatibilidad con endpoints facilitan la integración en flujos de diálogo locales.
- Procesamiento de audio en entornos industriales o de campo: la ejecución en NPU Rockchip encaja en equipos robustos con requisitos de consumo y temperatura estrictos.
- Pipelines de accesibilidad en dispositivos personales: transcripción de voz a texto para usuarios con discapacidad auditiva en hardware de bajo coste con NPU Rockchip.
- Verificación de integridad en despliegues: el repositorio incluye `SHA256SUMS` para validar los ficheros antes de desplegar, lo que facilita su uso en entornos de producción con controles de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chips soportados: RK1820 y RK1828 (NPU Rockchip), con RKNN Runtime v1.1.0 y driver correspondiente.
- Verificación de versión en dispositivo: `rknn-smi -v` antes de ejecutar.
- VRAM equivalente: no disponible; el despliegue es en NPU, no en GPU.
- GPU recomendadas: no aplica; el formato RKNN no está pensado para inferencia en GPU convencional.
- Cabe en GPU consumer: no, el artefacto está orientado a NPU Rockchip.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1820/RK1828. No se indican soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio completo: 1.3 GB; los ficheros de la configuración `Fun-ASR-Nano-2512-w4a16-8-normal` deben usarse juntos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASR-Fun-ASR-Nano-2512-T20 | no disponible | 2048 tokens (LLM) | RKNN | Apache 2.0 (+ condiciones RKNN) | Hugging Face, 173 descargas |
| FunAudioLLM/Fun-ASR-Nano-2512 (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 (según repositorio derivado) | Hugging Face |
| Alternativas ASR en RKNN para RK182X | no disponible | no disponible | RKNN | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, rendimiento o contexto frente a alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo es compatible con los chips RK1820 y RK1828; no es desplegable en GPU convencional ni en otros NPU sin reconversión.
- Es obligatorio usar el RKNN Runtime y el driver correspondientes a la versión v1.1.0; una versión distinta puede provocar fallos de ejecución.
- Los ficheros de la configuración `Fun-ASR-Nano-2512-w4a16-8-normal` deben utilizarse conjuntamente; mezclar ficheros de distintas configuraciones no está soportado.
- La cuantización w4a16 en el LLM puede introducir degradación de precisión frente al modelo base en fp16/bf16; no se publican métricas que cuantifiquen esa pérdida.
- El contexto del LLM está limitado a 2048 tokens, lo que restringe la longitud de las sesiones de transcripción o diálogo.
- No se documentan los idiomas soportados ni sesgos conocidos; el modelo base es de FunAudioLLM y la model card no detalla la cobertura lingüística del derivado.
- Riesgo de alucinación en la salida de texto: no se han publicado evaluaciones de fidelidad de transcripción en la información disponible.
- Licencia Apache 2.0 en el modelo base, pero se aplican además los términos de licencia del RKNN Toolkit y del RKNN Runtime; es necesario revisar `LICENSE` y `Notice` antes de uso comercial.
- El repositorio tiene 173 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/ASR-Fun-ASR-Nano-2512-T20
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Configuración incluida: `Fun-ASR-Nano-2512-w4a16-8-normal/README.md` (dentro del repositorio)
- Documentación en chino: `README_CN.md` (dentro del repositorio)
- Licencia: `LICENSE` (dentro del repositorio)
- Aviso de atribución y condiciones: `Notice` (dentro del repositorio)
- Checksums: `SHA256SUMS` (dentro de la configuración)
