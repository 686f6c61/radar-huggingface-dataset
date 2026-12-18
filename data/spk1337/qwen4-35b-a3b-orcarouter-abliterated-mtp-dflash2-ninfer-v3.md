# SPK1337/Qwen4-35B-A3B-OrcaRouter-Abliterated-MTP-DFlash2-NInfer-v3

## Resumen

Este repositorio contiene una conversión comunitaria del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por Qwen (Alibaba), cuantizado y modificado por el autor SPK1337 para inferencia local en una única RTX 4090. El modelo ha sido "abliterated" (eliminación de la capa de rechazo para obtener respuestas sin censura), se le ha añadido decodificación especulativa nativa mediante MTP (Multi-Token Prediction) y DFlash2, y se distribuye en el formato propietario NInfer v3 en lugar de GGUF o safetensors.

La relevancia de esta ficha radica en que muestra un caso de uso muy concreto: ejecutar un modelo MoE de 35.000 millones de parámetros totales con solo 3.000 millones activos en una GPU de consumo de 24 GB, alcanzando hasta 199,9 tokens por segundo según las mediciones del autor. El repositorio incluye dos variantes listas para ejecutar (MTP y DFlash2 Q8_0), con soporte de offload de expertos a RAM del host y configuración de contexto de hasta 131.072 tokens.

Es importante señalar que se trata de una conversión independiente de la comunidad, no de una versión oficial de Qwen, y que las mediciones publicadas son del autor y no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 35.000 millones (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (según nomenclatura del modelo base) |
| Longitud de contexto | Hasta 131.072 tokens (configurable en runtime) |
| Tipos de cuantizacion | Formatos mixtos heredados de GGUF: IQ4_XS, Q4_K, Q5_K, Q8_0, IQ4_NL (tabla n-gram nativa) |
| Idiomas soportados | no disponible |
| Licencia | mixed-component-licensing (licencia "other" con componentes mixtos) |
| Formato de pesos | NInfer v3 (.ninfer), artefacto propietario; no es GGUF ni safetensors |
| Tamano del repo | 67,1 GB |
| Variante MTP | 33,29 GB |
| Variante DFlash2 Q8_0 | 33,83 GB |
| Libreria | ninfer |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un rendimiento computacional equivalente a un modelo denso de 3B manteniendo la capacidad de representación de un 35B. Sobre esta arquitectura, el autor ha aplicado varias modificaciones: abliteración (eliminación de la dirección de rechazo en el espacio de activaciones para producir un modelo sin censura), cuantización en formatos mixtos heredados de GGUF (IQ4_XS, Q4_K, Q5_K, Q8_0, IQ4_NL) y la integración de dos mecanismos de decodificación especulativa nativos: MTP (Multi-Token Prediction) y DFlash2 con cuantización Q8_0 del modelo borrador.

El repositorio se distribuye como artefactos NInfer v3 listos para ejecutar, que no requieren conversión adicional. La variante DFlash2 retiene los pesos del modelo objetivo y el bloque MTP nativo dentro del adjunto. Las tablas n-gram de IQ4_NL ya están incrustadas en los artefactos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base o en esta conversión.

## Capacidades

- Generación de texto en modo chat y completado de prompts.
- Razonamiento de múltiples pasos y soporte de agentes (según las capacidades heredadas del modelo base Qwen4).
- Generación de código: los ejemplos de la model card incluyen prompts de programación en Python (por ejemplo, fusionar dos listas ordenadas y explicar su complejidad).
- Decodificación especulativa nativa con MTP y DFlash2 para acelerar la generación.
- Soporte de contexto largo configurable hasta 131.072 tokens.
- Modo sin censura (abliterated): el modelo no aplica la capa de rechazo estándar del modelo base.
- API local compatible con OpenAI mediante `ninfer-serve.exe` en `http://127.0.0.1:8080/v1`.
- Solo texto: el artefacto fuente no incluye torre de visión, aunque la runtime NInfer v0.1.15 menciona soporte de visión para artefactos compatibles.
- Multilingüe: no disponible (no se especifican idiomas en la información proporcionada).

## Casos de uso

- Asistente de programación local en una RTX 4090: el modelo puede generar funciones en Python y explicar su complejidad, como demuestra el prompt de ejemplo de la model card, con hasta 199,9 tokens/s en la variante DFlash2 Q8_0, lo que lo hace viable para bucles de edición interactivos en IDE.
- Servidor de inferencia local compatible con OpenAI: mediante `ninfer-serve.exe` se puede exponer el modelo en `http://127.0.0.1:8080/v1` y conectar herramientas que hablen el protocolo OpenAI (clientes de chat, frameworks de agentes, plugins de IDE) sin depender de la nube.
- Procesamiento de documentos largos con contexto de 128K: la configuración de 131.072 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada, con KV cache en int8 o rk4v4 para reducir el consumo de VRAM.
- Generación de texto sin restricciones de contenido: la abliteración elimina la capa de rechazo, lo que resulta adecuado para investigación en seguridad, red-teaming, generación de datos sintéticos para entrenamiento o evaluación de filtros de contenido, siempre que se cumplan las obligaciones legales y éticas aplicables.
- Experimentación con decodificación especulativa: el repositorio incluye dos mecanismos (MTP y DFlash2) seleccionables en runtime con parámetros como `--spec mtp --draft-tokens 3` o `--spec dflash2 --draft-tokens 6 --draft-min-p 0.6`, lo que lo convierte en una plataforma práctica para medir el impacto de la especulación en throughput y latencia.
- Despliegue en entornos con VRAM limitada mediante offload de expertos: con `--expert-residency host --expert-cache-mib 12000` se descargan expertos a la RAM del sistema (64 GB DDR5 en el banco de pruebas del autor), permitiendo ejecutar un MoE de 35B en 24 GB de VRAM.
- Evaluación comparativa de cuantizaciones: al ofrecer formatos mixtos (IQ4_XS, Q4_K, Q5_K, Q8_0, IQ4_NL), el modelo sirve para estudiar el compromiso entre calidad y velocidad en GPUs de consumo.

## Benchmarks y rendimiento

Las únicas mediciones publicadas en la información disponible son las del autor en una RTX 4090 de 24 GB con Ryzen 9 9950X3D, 64 GB DDR5, Windows y CUDA 13.4.92, usando NInfer 2026-12-04.4 (build de desarrollo, SM89). Se trata de un único prompt de programación de 36 tokens con hasta 128 tokens generados, una sola petición y expertos en host, con una ejecución por configuración.

| Metrica | Valor |
|---|---|
| Throughput maximo medido | Hasta 199,9 tokens/s en una RTX 4090 (24 GB) |
| Prompt de prueba | 36 tokens de prompt, hasta 128 tokens generados |
| Variante con maximo rendimiento | DFlash2 Q8_0 |
| Metodo de especulacion | MTP nativo y DFlash2 Q8_0 |
| Contexto en la prueba de 128K | 131.072 tokens (configuracion DFlash2) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras de velocidad son del autor y no han sido verificadas de forma independiente; la propia model card advierte de que las mediciones son históricas y específicas del artefacto, y que los archivos v0.1.15 publicados no han sido probados de forma independiente en GPU.

## Requisitos de hardware

- VRAM estimada: 24 GB para la RTX 4090 con offload de expertos al host (`--expert-residency host --expert-cache-mib 12000`). El tamaño de los artefactos es de 33,29 GB (MTP) y 33,83 GB (DFlash2 Q8_0), por lo que no caben íntegros en 24 GB y requieren descarga parcial a RAM del sistema.
- RAM del host: el banco de pruebas del autor usa 64 GB DDR5; la configuración de DFlash2 con 128K añade `--ngram-ram-mib 4096`.
- GPU recomendadas: RTX 4090 (24 GB) es el objetivo declarado del proyecto (SM89 nativo). No se especifican requisitos para A100, H100 u otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB con offload de expertos. No se indica compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: runtime NInfer v0.1.15 Stable para Windows y Linux (CUDA 12.9/13.4), con CLI (`ninfer.exe`) y servidor compatible con OpenAI (`ninfer-serve.exe`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; los artefactos `.ninfer` no son GGUF ni checkpoints de Transformers.
- Latencia y throughput: hasta 199,9 tokens/s medidos por el autor en RTX 4090 con DFlash2 Q8_0, prompt de 36 tokens y 128 tokens generados. No se publican cifras de latencia por token ni de time-to-first-token.
- Nota de compatibilidad: las builds v0.1.10 y anteriores no soportan Qwen4; se requiere v0.1.15 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B OrcaRouter Abliterated NInfer v3 (este) | 35B totales / 3B activos | Hasta 131.072 | Hasta 199,9 tok/s en RTX 4090 (autor) | mixed-component-licensing | Hugging Face, formato .ninfer |
| Qwen4-35B-A3B Uncensored Unsloth NInfer v3 | 35B totales / 3B activos (mismo base) | no disponible | No disponible | no disponible | Hugging Face (variante IQ3_S / IQ4_XS) |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (oficial) |

La información disponible solo permite comparar con las dos variantes relacionadas mencionadas en la model card: la versión Unsloth IQ3_S/IQ4_XS del mismo autor y el modelo base oficial Qwen4-35B-A3B. No se dispone de datos de benchmarks ni de especificaciones detalladas de esas alternativas para una comparación cuantitativa completa.

## Limitaciones y advertencias

- La abliteración elimina la capa de rechazo del modelo base, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado; no es apto para despliegues orientados al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual para esta conversión; al ser una cuantización agresiva (formatos mixtos IQ4_XS/IQ4_NL), la calidad puede degradarse respecto al modelo base.
- La licencia es `mixed-component-licensing` (tipo "other") con componentes de procedencia mixta; no queda claro qué restricciones aplican al uso comercial y debe revisarse antes de cualquier despliegue en producción.
- Las mediciones de rendimiento son del autor, de una build de desarrollo y de una única ejecución por configuración; no han sido verificadas de forma independiente y no deben tratarse como cifras de producción.
- El formato `.ninfer` es propietario y solo funciona con el runtime NInfer; no hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni Transformers, lo que limita la portabilidad.
- Los archivos v0.1.15 publicados no han sido probados de forma independiente en GPU según la propia model card; los tests en GPU del código fuente fusionado sí pasaron localmente.
- Solo texto: el artefacto fuente no incluye torre de visión, aunque la runtime mencione soporte de visión para artefactos compatibles.
- No se especifican idiomas soportados ni evaluación multilingüe.
- El contexto de 131.072 tokens requiere configuraciones específicas de KV cache (`int8` o `rk4v4`) y offload de la tabla n-gram a disco, lo que puede afectar la latencia.
- El repositorio ocupa 67,1 GB, aunque cada variante descargable es de unos 33 GB; hay que prever espacio en disco y ancho de banda de descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-OrcaRouter-Abliterated-MTP-DFlash2-NInfer-v3
- Variante MTP (33,29 GB): https://huggingface.co/SPK1337/Qwen4-35B-A3B-OrcaRouter-Abliterated-MTP-DFlash2-NInfer-v3/resolve/main/Qwen4-35B-A3B-OrcaRouter-Abliterated-MTP-ninfer-v3.ninfer
- Variante DFlash2 Q8_0 (33,83 GB): https://huggingface.co/SPK1337/Qwen4-35B-A3B-OrcaRouter-Abliterated-MTP-DFlash2-NInfer-v3/resolve/main/Qwen4-35B-A3B-OrcaRouter-Abliterated-DFlash2-Q8_0-ninfer-v3.ninfer
- Checksums SHA256: https://huggingface.co/SPK1337/Qwen4-35B-A3B-OrcaRouter-Abliterated-MTP-DFlash2-NInfer-v3/blob/main/SHA256SUMS
- Runtime NInfer v0.1.15 Stable (RTX 4090): https://github.com/spk-c/ninfer-all-rtx4090/releases/tag/rtx4090-v0.1.15
- Proyecto NInfer RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090
- Guía de configuración de Qwen4: https://spk-c.github.io/ninfer-all-rtx4090/qwen4.html
- Variante Unsloth IQ3_S / IQ4_XS: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3
- Notas de benchmarks V2: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3/blob/main/BENCHMARKS-V2.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
