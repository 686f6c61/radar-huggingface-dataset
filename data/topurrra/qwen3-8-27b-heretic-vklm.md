# Topurrra/Qwen3.8-27B-Heretic-VKLM

## Resumen

Qwen3.8-27B-Heretic-VKLM es una conversión a 4 bits del checkpoint DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, publicada por el usuario Topurrra el 19 de diciembre de 2026. Se trata de un modelo denso de 27.000 millones de parámetros derivado de la familia Qwen3.8, afinado posteriormente por DavidAU y Nightmedia con un ajuste "Heretic" que reduce los rechazos del modelo original ante ciertas peticiones. El problema que resuelve es el despliegue local: el checkpoint original en precisión completa no cabe en equipos de consumo, y esta versión lo comprime en un único archivo de 16,39 GB.

La pieza diferencial es el formato de pesos propietario `.vklm` (vkllm v2), pensado para ejecutarse sobre Vulkan en GPUs de consumo y también en modo solo CPU. El archivo incluye 1.199 tensores mezclando cuantización Q4 para matrices seleccionadas con F16 y F32 para el resto, e incorpora además tensores de MTP (multi-token prediction) y de visión, lo que indica que el modelo base es multimodal y con decodificación especulativa.

Es relevante ahora porque demuestra una vía de distribución de modelos grandes fuera del ecosistema GGUF/llama.cpp: un solo archivo, un binario portable para Windows y Linux x64 y arranque inmediato con contexto de 4.096 tokens. La contrapartida es que el autor declara explícitamente que todavía no ha verificado calidad ni velocidad de esta release candidate, y que la librería `vkllm` es de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), con tensores MTP y de visión |
| Parametros totales | 27B (modelo denso, sin parámetros activos separados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en la configuración de arranque por defecto; el máximo nativo no está documentado en la información disponible |
| Tipos de cuantizacion | Q4 en matrices seleccionadas, F16 y F32 en el resto (1.199 tensores en total) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.vklm` (vkllm v2), archivo único de 16,39 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parámetros, descendiente de la familia Qwen3.8-27B de Alibaba (equipo Qwen). Sobre ese checkpoint base, DavidAU y Nightmedia aplicaron tres etapas de ajuste adicionales que desembocan en el checkpoint "TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU". El sufijo "Heretic" designa una variante que, según el autor de la conversión, puede responder a peticiones que el modelo original rechazaría; se trata por tanto de un ajuste orientado a reducir la tasa de negativas, no de una mejora de capacidades.

La conversión de Topurrra no reentrena nada: transforma los pesos al formato vkllm v2 y cuantiza a Q4 determinadas matrices, manteniendo F16 y F32 en las sensibles. El archivo resultante conserva los tensores de MTP (multi-token prediction), lo que sugiere soporte de decodificación especulativa en la arquitectura original, y los tensores de visión, lo que implica que el modelo base es multimodal aunque la model card no documente el pipeline de visión. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en ninguna de las etapas.

## Capacidades

- Generación de texto en modo chat, con conversaciones multi-turno gestionadas por el binario vkllm (`/reset` para reiniciar, `/exit` para salir).
- Razonamiento y generación de código heredados del modelo base Qwen3.8-27B; no hay documentación específica de rendimiento en esta conversión.
- Capacidad multimodal latente: el archivo incluye tensores de visión, pero la model card no describe cómo activarla ni qué entradas acepta.
- Decodificación especulativa potencial vía tensores MTP; el autor no confirma que vkllm la explote en esta versión.
- Ejecución local sobre Vulkan en GPU o en modo solo CPU (`--gpu 0`), con ajuste automático de parámetros mediante `--auto`.
- Ajuste "Heretic" que reduce los rechazos frente a peticiones que el modelo original declinaría.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no lista idiomas.

## Casos de uso

- Chat local en estaciones de trabajo con GPU de consumo: el archivo único de 16,39 GB se descarga con `hf download` y se ejecuta con el binario vkllm sin servidor intermedio, lo que simplifica el despliegue en equipos Windows o Linux x64.
- Experimentación con modelos por encima de los 20B en hardware modesto: la cuantización Q4 reduce el peso a un tamaño que, según el autor, puede caber en la RAM de un portátil, aunque las respuestas largas serán lentas.
- Evaluación de formatos alternativos a GGUF: útil para investigadores que quieran comparar el rendimiento de vkllm v2 frente a llama.cpp en el mismo modelo base.
- Pruebas de robustez frente a filtros de contenido: al ser una variante "Heretic", sirve para estudiar cómo cambia la tasa de rechazo tras el ajuste, con fines de evaluación de seguridad.
- Generación de texto en entornos sin acceso a la nube: el modo solo CPU (`--gpu 0`) permite ejecutar el modelo en máquinas sin GPU compatible con Vulkan.
- Prototipado de pipelines de texto con contexto moderado: los 4.096 tokens de contexto inicial cubren tareas de resumen, clasificación y generación de código de longitud media sin necesidad de configurar nada.
- Base para futuras conversiones: al publicar `config.json`, el listado de tensores (`qwen3.8-27b-heretic-q4.vklm.json`) y el `SHA256SUMS.txt`, el repo sirve de referencia reproducible para quien quiera portar el checkpoint a otro formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no ha verificado la calidad ni la velocidad de esta release candidate.

## Requisitos de hardware

- VRAM/RAM estimada: 16,39 GB es solo el tamaño del archivo de pesos; hay que añadir espacio para el contexto, los búferes de trabajo y las asignaciones de GPU. Con contexto de 4.096 tokens, un presupuesto realista ronda los 18-20 GB de memoria total.
- GPU recomendadas: no hay lista oficial. Por tamaño, encaja en GPUs con 24 GB o más (RTX 3090, RTX 4090, RTX 5090) y en GPUs de datacenter (A100 40/80 GB, H100). En GPUs de 16 GB habrá que reducir contexto o recurrir a memoria del sistema.
- GPU de consumo: sí cabe en consumer GPU de gama alta con 24 GB; en portátiles con 16 GB o menos, el modo solo CPU es la vía documentada.
- Opciones de despliegue: únicamente el binario vkllm (Windows x64 y Linux x64, con builds ARM64 en GitHub Releases). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.vklm` es propietario.
- Latencia y throughput: no disponibles. El autor advierte que, aunque el modelo quepa en RAM, las respuestas largas pueden tardar bastante, y recomienda empezar con prompts cortos y contexto pequeño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-VKLM | 27B denso | 4.096 por defecto | `.vklm` (Q4/F16/F32) | Apache 2.0 | Conversión comunitaria, runtime vkllm, calidad no verificada |
| DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | 27B denso | no disponible | safetensors (checkpoint original) | Apache 2.0 | Modelo base de esta conversión; requiere más memoria |
| Qwen/Qwen3.8-27B | 27B denso | no disponible | safetensors | Apache 2.0 (según upstream) | Modelo original del equipo Qwen, sin ajuste Heretic |
| Versiones GGUF de 27B (familia Qwen) | 27B denso | variable | GGUF Q4/Q5/Q8 | Apache 2.0 | Ejecutables con llama.cpp/Ollama; ecosistema mucho más amplio |

La comparativa se limita a estos datos porque no se dispone de benchmarks ni de especificaciones de contexto del modelo base en la información proporcionada.

## Limitaciones y advertencias

- Calidad no verificada: el autor declara que no ha comprobado la calidad ni la velocidad de esta release candidate; es un artefacto experimental.
- Riesgo de alucinación: inherente a un modelo de 27B cuantizado a Q4 y ajustado con técnicas de reducción de rechazos; no hay evaluación publicada.
- Sesgos: el ajuste "Heretic" elimina parte de los mecanismos de negativa del modelo original, lo que puede aumentar la probabilidad de generar contenido inapropiado o factualmente incorrecto sin aviso.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no registró la revisión exacta del checkpoint upstream en el momento de la conversión, por lo que la trazabilidad de la licencia depende del enlace al README del modelo base.
- Dependencia de un runtime de nicho: el formato `.vklm` solo lo lee vkllm; no hay integración con vLLM, llama.cpp, Ollama ni TGI, lo que limita el despliegue en producción.
- Contexto por defecto corto: 4.096 tokens en el arranque; el máximo real no está documentado y ampliarlo consume memoria adicional.
- Idiomas no documentados: la model card no lista idiomas soportados, por lo que no se puede asumir un buen rendimiento multilingüe.
- Multimodalidad sin documentar: los tensores de visión están presentes en el archivo, pero no se explica cómo usarlos.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado el artefacto.
- Fecha de creación en el futuro (2026-12-19) respecto a los metadatos habituales; conviene verificar la procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Topurrra/Qwen3.8-27B-Heretic-VKLM
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio vkllm: https://github.com/Topurrra/vkllm
- Release vkllm v1.9.0-rc.1: https://github.com/Topurrra/vkllm/releases/tag/v1.9.0-rc.1
- Binario Windows x64: https://github.com/Topurrra/vkllm/releases/download/v1.9.0-rc.1/vkllm-windows-x64.exe
- Binario Linux x64: https://github.com/Topurrra/vkllm/releases/download/v1.9.0-rc.1/vkllm-linux-x64
- Aviso de conversión: https://huggingface.co/Topurrra/Qwen3.8-27B-Heretic-VKLM/blob/main/NOTICE
- Configuración del modelo: https://huggingface.co/Topurrra/Qwen3.8-27B-Heretic-VKLM/blob/main/config.json
- Detalle de tensores: https://huggingface.co/Topurrra/Qwen3.8-27B-Heretic-VKLM/blob/main/qwen3.8-27b-heretic-q4.vklm.json
- Checksum SHA-256: https://huggingface.co/Topurrra/Qwen3.8-27B-Heretic-VKLM/blob/main/SHA256SUMS.txt
