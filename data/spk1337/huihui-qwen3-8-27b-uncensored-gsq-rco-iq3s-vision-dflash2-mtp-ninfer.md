# SPK1337/Huihui-Qwen3.8-27B-Uncensored-GSQ-RCO-IQ3S-Vision-DFlash2-MTP-NInfer

## Resumen
Huihui-Qwen3.8-27B-Uncensored-GSQ-RCO-IQ3S-Vision-DFlash2-MTP-NInfer es un artefacto de inferencia empaquetado por el usuario SPK1337 a partir de un modelo base Qwen3.8 de 27B en su variante Huihui abliterated (sin censura). No se distribuye como safetensors ni como GGUF directamente cargable, sino en el formato propietario NInfer v3 (`.ninfer`), pensado para el motor de inferencia NInfer-all RTX 4090, un motor C++/CUDA derivado de NInfer-all y mantenido de forma independiente, con binarios portables para Windows x64 y perfil SM89 (Ada Lovelace).

El paquete combina pesos de texto cuantizados en precisión mixta GSQ-RCO IQ3_S (procedentes de un GGUF Huihui abliterated), junto con componentes de visión, MTP (multi-token prediction) y DFlash2 (decodificación especulativa). El resultado es un modelo multimodal image-text-to-text de aproximadamente 27B parámetros que cabe en 24 GB de VRAM y está optimizado para ejecutarse localmente en una RTX 4090, ofreciendo una API compatible con OpenAI.

Su relevancia es doble: por un lado, demuestra un flujo de despliegue local de un modelo de 27B multimodal en hardware de consumo; por otro, ilustra la fragmentación del ecosistema de inferencia, donde formatos y motores propietarios compiten con GGUF/llama.cpp y safetensors/vLLM. La licencia declarada es Apache 2.0, aunque el modelo base y el proceso de abliteration condicionan su uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del backbone no disponibles |
| Parametros totales | 27B (según nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card sugiere arrancar con 32K) |
| Tipos de cuantizacion | GSQ-RCO IQ3_S, precisión mixta (aprox. 13,99 GiB en disco) |
| Idiomas soportados | en, de, zh |
| Licencia | apache-2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`); no es safetensors ni GGUF directamente cargable |

## Arquitectura y entrenamiento
El modelo base es un Qwen3.8 de 27B, presumiblemente un transformer denso con capacidad multimodal (visión) integrada, si bien la model card no detalla la arquitectura interna, el número de tokens de entrenamiento ni la composición del dataset. La variante Huihui aplica abliteration sobre el modelo original para eliminar los mecanismos de rechazo, y posteriormente se cuantiza a IQ3_S con esquema GSQ-RCO en precisión mixta. No se documenta si hubo RLHF o DPO adicionales en esta variante comunitaria.

La innovación técnica principal no reside en el entrenamiento sino en el empaquetado para inferencia: el artefacto incluye MTP (multi-token prediction) y DFlash2 como backends de decodificación especulativa seleccionables de forma mutua (`--spec dflash2` o `--spec mtp`), y la visión debe activarse explícitamente con `--vision`. El motor NInfer-all RTX 4090 está compilado con CUDA 13.4 y perfil SM89, e incorpora un monitor integrado en `/monitor` para inspeccionar uso de GPU, VRAM, temperatura, throughput, aceptación de DFlash2 y ocupación de KV cache.

## Capacidades
- Generación de texto y razonamiento general en inglés, alemán y chino.
- Procesamiento de imágenes (pipeline image-text-to-text) con activación opcional mediante `--vision`.
- Decodificación especulativa con dos backends alternativos: DFlash2 (5 tokens draft en la configuración medida) y MTP.
- Servidor local con API compatible con OpenAI, lo que facilita integración con clientes existentes.
- Monitor integrado de métricas de inferencia (GPU, VRAM, temperatura, throughput, aceptación especulativa).
- Variante abliterated: responde sin los filtros de rechazo del modelo original.
- Soporte de despliegue en Windows x64 mediante binarios portables sin necesidad de CUDA Toolkit.

## Casos de uso
- Asistente local multimodal en estación de trabajo: con una RTX 4090 de 24 GB, el modelo permite conversaciones texto-imagen sin depender de la nube, útil para prototipado de productos con requisitos de privacidad.
- Análisis de documentos e imágenes en local: activando `--vision`, se pueden procesar capturas, diagramas o fotografías junto con preguntas en texto, adecuado para entornos con datos sensibles que no deben salir de la máquina.
- Generación de texto sin restricciones para investigación: la variante abliterated resulta útil en estudios sobre sesgos, seguridad y comportamiento de modelos sin alineamiento, siempre en un entorno controlado.
- Desarrollo y benchmarking de motores de inferencia: el artefacto sirve como caso de prueba reproducible para medir decodificación especulativa (DFlash2 vs. MTP) y throughput en SM89.
- Integración en aplicaciones de escritorio Windows: gracias a la API compatible con OpenAI y a los binarios portables, se puede conectar un front-end propio o herramientas tipo chat sin infraestructura adicional.
- Evaluación de cuantización IQ3_S en 24 GB: permite comparar calidad y velocidad frente a otras cuantizaciones del mismo modelo base en hardware de consumo.
- Experimentación multilingüe en en/de/zh: útil para tareas de traducción o generación en esos tres idiomas con un modelo local.

## Benchmarks y rendimiento
Los datos publicados corresponden a métricas de serving, no a benchmarks de calidad académicos (MMLU, HumanEval, GSM8K no están disponibles).

| Metrica | Resultado observado |
|---|---|
| Velocidad de decodificación mediana | 146,6 tokens/s |
| Velocidad de decodificación P90 | 215,5 tokens/s |
| Prefill largo mediano (>4.096 tokens, 316 peticiones) | 2.345 tokens/s |
| Peticiones completadas / tokens generados | 1.831 / 2.754.629 |
| Tamano del archivo del modelo | 13,99 GiB |

Medición realizada en RTX 4090 24 GB, CUDA 13.4, perfil SM89, con DFlash2 y 5 tokens draft, sobre peticiones reales registradas el 30 y 31 de octubre de 2026. El autor advierte que no es throughput end-to-end ni un benchmark estandarizado, y que no demuestra una mejora frente a NInfer estándar.

## Requisitos de hardware
- VRAM estimada: aproximadamente 14 GiB para los pesos; con overhead de KV cache y visión, encaja en 24 GB, pero el contexto debe ajustarse (el autor recomienda empezar con 32K).
- GPU objetivo: NVIDIA RTX 4090 (SM89, Ada Lovelace) con CUDA 13.4; es el único perfil validado explícitamente.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB; no se documenta compatibilidad con otras GPU (A100, H100, RTX 3090, etc.).
- Despliegue: exclusivamente mediante NInfer-all RTX 4090 v0.1.8 o superior (binarios Windows x64); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: 146,6 tok/s de decodificación mediana y 2.345 tok/s de prefill largo en el perfil indicado.
- Sistema operativo: Windows x64; no se menciona soporte Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este artefacto (Huihui Qwen3.8 27B IQ3_S NInfer) | 27B | no disponible | NInfer v3 | apache-2.0 | Solo motor NInfer, Windows, RTX 4090 |
| Huihui Qwen3.8 27B Swift 1.5 IQ3_S NInfer (mismo autor) | 27B | no disponible | NInfer v3 | apache-2.0 | Conversión alternativa con DFlash2, MTP y visión; benchmarks no comparables directamente |
| Qwen3.8 27B base (upstream) | 27B | no disponible | safetensors/GGUF | según modelo base | Modelo original con alineamiento; no abliterated |

No se dispone de datos de benchmarks de calidad que permitan una comparación cuantitativa entre estos modelos.

## Limitaciones y advertencias
- La abliteration elimina los mecanismos de rechazo: el modelo puede generar contenido dañino, ofensivo o inexacto sin filtros, lo que exige supervisión humana en producción.
- Riesgo elevado de alucinación, agravado por la cuantización IQ3_S y por la ausencia de benchmarks de calidad publicados.
- Idiomas limitados a inglés, alemán y chino; el rendimiento en castellano no está documentado.
- Formato propietario NInfer v3: no es portable a otros motores, lo que genera dependencia del proyecto NInfer-all RTX 4090 y de su mantenimiento.
- Compatibilidad restringida a Windows x64 y a GPU SM89 (RTX 4090); no hay validación en otras GPU ni en Linux.
- El contexto máximo no está especificado; el autor sugiere 32K como punto de partida, pero no se garantiza estabilidad por encima.
- La licencia Apache 2.0 declarada puede entrar en conflicto con las condiciones del modelo base Qwen3.8 y con el proceso de abliteration; conviene verificar los términos del modelo original antes de uso comercial.
- Los benchmarks publicados son de serving y dependen de la carga de trabajo; no certifican calidad ni superioridad frente a otras variantes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SPK1337/Huihui-Qwen3.8-27B-Uncensored-GSQ-RCO-IQ3S-Vision-DFlash2-MTP-NInfer
- Modelo relacionado (Swift 1.5): https://huggingface.co/SPK1337/Huihui-Qwen3.8-27B-Swift1.5-Abliterated-IQ3S-DFlash2-NInfer
- Repositorio del motor: https://github.com/spk-c/ninfer-all-rtx4090
- Binarios Windows: https://github.com/spk-c/ninfer-all-rtx4090/releases/latest
- Release v0.1.8: https://github.com/spk-c/ninfer-all-rtx4090/releases/tag/rtx4090-v0.1.8
- Guía RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090/blob/master/docs/rtx4090.md
- Benchmarks del proyecto: https://github.com/spk-c/ninfer-all-rtx4090#rtx-4090-benchmarks
- Portal del proyecto: https://spk-c.github.io/ninfer-all-rtx4090/
- Configurador de VRAM: https://spk-c.github.io/ninfer-all-rtx4090/configurator.html
- Benchmarks reproducibles: https://spk-c.github.io/ninfer-all-rtx4090/benchmarks.html
- Guía del monitor: https://spk-c.github.io/ninfer-all-rtx4090/monitor.html
