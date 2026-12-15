# NeverGoy/npuserver-asr-models

## Resumen

`NeverGoy/npuserver-asr-models` es un repositorio de Hugging Face que agrupa dos paquetes de reconocimiento automático del habla (ASR) en formato ONNX para sherpa-onnx, pensados para ejecutarse en CPU dentro de la aplicación local-npuserver (servidor local compatible con la API de OpenAI para Android, orientado a Pixel con Tensor G5). No es un modelo entrenado por el autor: los pesos son copias sin modificar de bundles públicos de sherpa-onnx, redistribuidos para que el descargador integrado de la app pueda obtenerlos con reanudación por rangos HTTP.

Los dos paquetes incluidos son `gigaam-v4` (transductor NeMo con puntuación, ruso e inglés, derivado de GigaAM v4 de Giga, licencia MIT) y `parakeet-v3` (Parakeet TDT 0.6B v3 de NVIDIA, cuantizado a int8, licencia CC-BY-4.0). El repositorio ocupa aproximadamente 1,0 GB y su relevancia es práctica: facilita el despliegue de ASR local y sin conexión en dispositivos Android, sin depender de servicios en la nube.

Al tratarse de un repositorio de redistribución y no de una model card de entrenamiento, no hay información sobre arquitectura interna, datos de entrenamiento, benchmarks ni requisitos de hardware más allá de lo que indican los bundles de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (bundles ONNX para sherpa-onnx; los modelos de origen son transductores NeMo: GigaAM v4 y Parakeet TDT 0.6B v3) |
| Parametros totales | No disponible (Parakeet TDT 0.6B v3 declara 0,6B en su nombre; GigaAM v4 no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos ASR; la ventana depende del chunking de sherpa-onnx) |
| Tipos de cuantizacion | No disponible de forma explícita; el bundle de `parakeet-v3` proviene de una variante int8 |
| Idiomas soportados | `gigaam-v4`: ruso e inglés (según el nombre del bundle); `parakeet-v3`: no disponible en la información proporcionada |
| Licencia | `gigaam-v4`: MIT; `parakeet-v3`: CC-BY-4.0; el repositorio en conjunto no declara licencia propia |
| Formato de pesos | ONNX (bundles sherpa-onnx) |

## Arquitectura y entrenamiento

No se dispone de información sobre el entrenamiento de los modelos: el autor del repositorio no ha entrenado nada, solo ha copiado los ficheros de bundles públicos de sherpa-onnx sin modificaciones. Según la model card, `gigaam-v4` proviene de `ai-sage/GigaAM-v4` (MIT) y del bundle `csukuangfj/sherpa-onnx-nemo-transducer-punct-giga-am-v4-ru-en-2026-11-28`; `parakeet-v3` proviene de `nvidia/parakeet-tdt-0.6b-v3` y del bundle `csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8`.

Los nombres de los bundles indican que ambos son modelos de tipo transductor NeMo (encoder-decoder con transductor) ejecutados mediante sherpa-onnx en CPU. El bundle de GigaAM incluye puntuación y cubre ruso e inglés; el de Parakeet es la variante int8 de Parakeet TDT 0.6B v3. No hay datos sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas específicas.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en CPU mediante sherpa-onnx.
- `gigaam-v4`: transcripción con puntuación en ruso e inglés (según el nombre del bundle).
- `parakeet-v3`: transcripción con el modelo Parakeet TDT 0.6B v3 de NVIDIA en versión int8.
- Integración con la app local-npuserver: descarga desde la interfaz (Models -> Speech recognition) con reanudación `.part`/Range e instalación en `externalFilesDir/asr/<model>/`.
- Instalación manual mediante `adb push` de las carpetas `gigaam-v4/` y `parakeet-v3/`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo thinking.

## Casos de uso

- Transcripción local en Android sin conexión: la app local-npuserver descarga el bundle y ejecuta sherpa-onnx en CPU, de modo que el audio no sale del dispositivo; adecuado para dictado y notas de voz en Pixel.
- Servidor local compatible con OpenAI para ASR: al exponer un endpoint local, otras aplicaciones del dispositivo o de la red doméstica pueden enviar audio y recibir transcripciones sin depender de APIs externas.
- Subtitulado de grabaciones en ruso o inglés: `gigaam-v4` incluye puntuación en su nombre de bundle, lo que facilita generar subtítulos legibles para contenido en esos idiomas.
- Automatización de actas de reuniones en dispositivo: la ejecución en CPU con sherpa-onnx permite procesar grabaciones por lotes en segundo plano sin GPU ni NPU.
- Flujos de accesibilidad: dictado por voz en aplicaciones Android para usuarios con dificultades de escritura, con el modelo instalado en almacenamiento externo de la app.
- Evaluación y prototipado de ASR en sherpa-onnx: el repositorio sirve como fuente reproducible de bundles ONNX para probar ambos modelos en escritorio o en Android antes de integrarlos en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecución en CPU mediante sherpa-onnx; no requiere GPU ni NPU según la model card.
- Tamaño del repositorio completo: aproximadamente 1,0 GB (incluye ambos bundles).
- VRAM estimada: no aplica (inferencia en CPU); memoria RAM necesaria no disponible.
- GPU recomendadas: no aplica; el caso de uso declarado es CPU en Android (Pixel con Tensor G5).
- Cabe en cualquier dispositivo Android con espacio de almacenamiento suficiente para los bundles en `externalFilesDir/asr/`.
- Opciones de despliegue: sherpa-onnx (CPU), app local-npuserver en Android, instalación manual por `adb push`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NeverGoy/npuserver-asr-models` (bundle) | No disponible (Parakeet 0,6B; GigaAM no disponible) | No disponible | No disponible | MIT (gigaam-v4) y CC-BY-4.0 (parakeet-v3) | Hugging Face |
| `ai-sage/GigaAM-v4` (origen) | No disponible | No disponible | No disponible | MIT | Hugging Face |
| `nvidia/parakeet-tdt-0.6b-v3` (origen) | 0,6B | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face |
| Bundles `csukuangfj/sherpa-onnx-nemo-*` (origen) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos de origen citados en la model card; no hay datos de rendimiento ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Es un repositorio de redistribución: el autor no ha entrenado ni modificado los modelos; los problemas de calidad deben atribuirse a los modelos de origen.
- Licencias distintas por subcarpeta: `gigaam-v4` es MIT y `parakeet-v3` es CC-BY-4.0, que exige atribución a NVIDIA Parakeet TDT 0.6B v3; el repositorio en conjunto no declara licencia propia.
- GigaAM v3 no se incluye porque su licencia upstream debe comprobarse antes de redistribuir; no se redistribuyen modelos compilados con SDK de compilador restringido (por ejemplo, ficheros NPU para Tensor G5).
- Cobertura de idiomas limitada según la información disponible: ruso e inglés para `gigaam-v4`; para `parakeet-v3` no se indica.
- No hay datos de benchmarks, sesgos, tasas de error (WER) ni latencia; no se puede evaluar su idoneidad en producción sin medir con datos propios.
- Dependencia de sherpa-onnx y de la app local-npuserver: los bundles están pensados para ese runtime concreto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.
- Riesgo de alucinación en ASR: no hay información sobre comportamiento en audio ruidoso, con acentos o con cambios de idioma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NeverGoy/npuserver-asr-models
- Proyecto local-npuserver: https://git.shellgod.icu/larpattack/local-npuserver
- GigaAM v4 (origen): https://huggingface.co/ai-sage/GigaAM-v4
- Bundle sherpa-onnx de GigaAM v4: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-transducer-punct-giga-am-v4-ru-en-2026-11-28
- Parakeet TDT 0.6B v3 (origen): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Bundle sherpa-onnx de Parakeet TDT 0.6B v3 int8: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
