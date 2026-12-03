# SPK1337/Huihui-Qwen3.8-27B-Swift1.5-Abliterated-IQ3S-DFlash2-NInfer

## Resumen

Este artefacto es una conversión comunitaria y combinación de componentes, no un modelo entrenado desde cero. Lo publica el usuario SPK1337 y ensambla tres piezas: los pesos de texto de Huihui-Qwen3.8-27B-abliterated en cuantización Swift-1.5 GSQ-RCO IQ3_S (con MTP incluido), un drafter preentrenado Qwen3.8-27B-DFlash2 para decodificación especulativa y el proyector de visión del Qwen3.8-27B original. El resultado se empaqueta en formato NInfer v3 (`.ninfer`, bloques GGUF) de aproximadamente 13,99 GiB.

El modelo base es Qwen3.8-27B, un transformer multimodal de 27.000 millones de parámetros con capacidades de imagen-texto. La variante abliterated elimina los mecanismos de rechazo del modelo original, lo que da lugar a un modelo sin filtros de seguridad en las respuestas. La cuantización IQ3_S reduce el peso a unos 14 GiB, lo que permite ejecutarlo en una GPU consumer de 24 GB de VRAM como la RTX 4090.

Su relevancia práctica reside en el motor de inferencia que lo acompaña: NInfer-all RTX 4090, un motor C++/CUDA para Windows x64 con soporte nativo de DFlash2 (decodificación especulativa) y MTP, API compatible con OpenAI y monitor integrado. El autor reporta hasta 229,04 tokens/s de salida en una petición única de 2.048 tokens con 32K de entrada sobre una RTX 4090, mediciones del lado del cliente que incluyen todo el servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión), base Qwen3.8-27B con decodificación especulativa DFlash2 y MTP |
| Parametros totales | 27.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | hasta 160K tokens en las pruebas reportadas (configuración recomendada inicial: 32K) |
| Tipos de cuantizacion | IQ3_S (GSQ-RCO, formatos de bloque mixtos); artefacto único de ~13,99 GiB |
| Idiomas soportados | en, zh, de |
| Licencia | Apache-2.0 (preservando avisos upstream) |
| Formato de pesos | NInfer v3 `.ninfer` con bloques GGUF (`gguf_blocks_v1`); no es un checkpoint estándar de Transformers |

## Arquitectura y entrenamiento

El artefacto no introduce entrenamiento nuevo. Combina los pesos de texto abliterated de Huihui (derivados de Qwen3.8-27B mediante ablación de direcciones de rechazo), el proyector de visión del Qwen3.8-27B original y un drafter DFlash2 preentrenado por z-lab. La cuantización IQ3_S con GSQ-RCO y formatos de bloque mixtos reduce el modelo a ~13,99 GiB manteniendo el proyector visual y las cabezas MTP.

La innovación técnica principal es la integración de dos backends de decodificación especulativa, DFlash2 y MTP, seleccionables uno a la vez al arrancar el servidor. DFlash2 actúa como drafter para proponer tokens que el modelo principal verifica, acelerando la decodificación en GPUs Ada Lovelace (sm_89). El motor NInfer-all RTX 4090 implementa esta lógica en C++/CUDA con binarios portables para Windows x64 y CUDA 13.4, sin requerir el CUDA Toolkit instalado.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (probado hasta 160K tokens de entrada).
- Comprensión de imágenes: pipeline image-text-to-text con proyector de visión incluido, activable explícitamente en tiempo de ejecución.
- Modo sin censura (abliterated): responde sin los rechazos del modelo original.
- Decodificación especulativa con DFlash2 y MTP para acelerar la generación.
- API local compatible con OpenAI, lo que facilita la integración con clientes existentes.
- Soporte multilingüe en inglés, chino y alemán.
- Monitor integrado en `/monitor` para inspeccionar uso de GPU, VRAM, temperatura, throughput, aceptación de DFlash2 y ocupación de KV.
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en RTX 4090: el artefacto de ~14 GiB cabe en 24 GB de VRAM y el motor NInfer está optimizado para sm_89, lo que permite servir un modelo de 27B en un equipo de escritorio Windows sin GPU de datacenter.
- Asistentes conversacionales de contexto largo: con ventanas de hasta 160K tokens probadas, se puede cargar documentación extensa o historiales de conversación completos en una sola petición.
- Análisis de documentos con imágenes: al incluir el proyector de visión, se pueden procesar capturas, diagramas o páginas escaneadas junto con texto en un mismo prompt.
- Desarrollo y pruebas de pipelines de decodificación especulativa: sirve como banco de pruebas reproducible para comparar DFlash2 frente a MTP en cargas reales, con métricas de aceptación expuestas en el monitor.
- Sustitución de API en entornos de desarrollo: al ser compatible con OpenAI, se puede apuntar un SDK existente al servidor local para pruebas de integración sin coste de API.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, útil para análisis de robustez y evaluación de sesgos.
- Prototipado multilingüe en inglés, chino y alemán: adecuado para aplicaciones que requieran estos tres idiomas en local.

## Benchmarks y rendimiento

Mediciones del lado del cliente reportadas por el autor sobre RTX 4090 (19 de octubre de 2026), que miden el servidor completo y no solo la aceleración de DFlash2:

| Metrica | Valor |
|---|---|
| Throughput de salida, petición única ~32K entrada | 229,04 tok/s |
| Throughput de salida, petición única ~160K entrada | 191,78 tok/s |
| Peticiones HTTP correctas | 63/63 |
| Tamaño del archivo del modelo | 13,99 GiB |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que estas cifras son históricas, observadas por el cliente, y no constituyen una clasificación general de modelos.

## Requisitos de hardware

- VRAM estimada: ~14 GiB para los pesos; el autor orienta el artefacto a configuraciones de 24 GB de VRAM.
- GPU recomendada: NVIDIA RTX 4090 (Ada Lovelace, sm_89). El motor está compilado para sm_89 con CUDA 13.4.
- Cabe en GPU consumer: sí, en RTX 4090 de 24 GB; no hay datos para otras consumer.
- Despliegue: motor NInfer-all RTX 4090 (binarios Windows x64 portables) o build upstream de NInfer-all que soporte bloques GGUF y DFlash2. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 229,04 tok/s de salida con ~32K de entrada y 191,78 tok/s con ~160K en petición única sobre RTX 4090.
- Sistema operativo: Windows x64; el paquete no requiere el CUDA Toolkit instalado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este artefacto (Huihui Qwen3.8-27B Swift1.5 Abliterated IQ3S DFlash2) | 27B | hasta 160K probados | NInfer v3 / GGUF blocks | Apache-2.0 | Abliterated, visión, DFlash2 + MTP, motor propio |
| Huihui Qwen3.8-27B Uncensored GSQ-RCO IQ3S Vision DFlash2 MTP (NInfer) | 27B | no disponible | NInfer / GGUF blocks | Apache-2.0 | Variante sin Swift-1.5; mismo tamaño ~13,99 GiB; reporte de 1.831 peticiones |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors (Transformers) | no disponible en la información | Modelo original con alineación estándar y visión |
| z-lab/Qwen3.8-27B-DFlash2 | 27B | no disponible | no disponible | no disponible | Drafter de decodificación especulativa |

El autor indica que las cargas de trabajo y builds difieren entre artefactos, por lo que los resultados no establecen una clasificación directa de velocidad o calidad.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo han sido eliminados, por lo que puede generar contenido dañino, ilegal o sesgado sin filtros. No apto para aplicaciones orientadas al público sin moderación adicional.
- No es un checkpoint estándar de Transformers: requiere el motor NInfer-all compatible; no se puede cargar directamente con `transformers`, vLLM o llama.cpp según la información disponible.
- Plataforma restringida: binarios para Windows x64 y sm_89 (RTX 4090); no hay soporte documentado para Linux, AMD u otras arquitecturas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la ablación puede agravar la confianza en respuestas incorrectas.
- Idiomas limitados a inglés, chino y alemán; el rendimiento en castellano no está documentado.
- Los benchmarks son mediciones del cliente sobre el servidor completo, no comparaciones aisladas de DFlash2, y corresponden a una sola configuración de hardware.
- La licencia Apache-2.0 se hereda de los componentes upstream; conviene revisar los avisos de cada modelo base para uso comercial.
- Es una conversión comunitaria sin validación exhaustiva: el propio autor señala que la verificación de humo en GPU real no certifica todas las variantes del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SPK1337/Huihui-Qwen3.8-27B-Swift1.5-Abliterated-IQ3S-DFlash2-NInfer
- Modelo relacionado (sin Swift 1.5): https://huggingface.co/SPK1337/Huihui-Qwen3.8-27B-Uncensored-GSQ-RCO-IQ3S-Vision-DFlash2-MTP-NInfer
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Portal del proyecto: https://spk-c.github.io/ninfer-all-rtx4090/
- Configurador de VRAM: https://spk-c.github.io/ninfer-all-rtx4090/configurator.html
- Benchmarks reproducibles: https://spk-c.github.io/ninfer-all-rtx4090/benchmarks.html
- Guía del monitor: https://spk-c.github.io/ninfer-all-rtx4090/monitor.html
- Repositorio GitHub: https://github.com/spk-c/ninfer-all-rtx4090
- Releases (binarios Windows): https://github.com/spk-c/ninfer-all-rtx4090/releases/latest
- Guía de configuración RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090/blob/master/docs/rtx4090.md
- NInfer-all upstream: https://github.com/iamwavecut/ninfer-all
