# rkcth/NemoChonk-Nano-95B-A7B-Radiance-Omni

## Resumen

NemoChonk-Nano-95B-A7B-Radiance-Omni es un paquete de inferencia empaquetado en un único fichero `.omni` (formato v1.0) que contiene una cuantización IQ8R de NemoChonk-Nano-95B-A7B, un modelo de arquitectura Mixture-of-Experts (MoE) de 95.000 millones de parámetros totales y 7.000 millones activos, derivado de la familia Mistral Large 5. Lo publica el usuario rkcth como distribución para el runtime Radiance Omni v3.2.0, e integra visión Pixtral, un borrador causal DFlash2 de tlwu (d=3) para decodificación especulativa y perfiles HATS de vector de control por petición.

El paquete resuelve dos problemas prácticos: por un lado, reducir el peso en disco y la latencia de decodificación especulativa frente a la variante MTP-3 anterior (de 55,17 GiB a 54,15 GiB y entre +3 % y +7 % de rendimiento según el caso); por otro, permitir ajustes de estilo y comportamiento (incluido un perfil `auto_uncensored` de rango 2) sin recargar pesos, mediante vectores de control seleccionables por petición. Es relevante ahora porque demuestra la combinación de cuantización de bajo bit, decodificación especulativa con borrador denso y control vectorial en un único artefacto portable, con soporte declarado para GPU AMD RDNA4 (ROCm) y NVIDIA Ada/Blackwell.

La información pública disponible es la model card del autor; no hay resultados de benchmarks independientes ni datos de composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de visión Pixtral y borrador denso DFlash2 para decodificación especulativa |
| Parametros totales | 95B (según denominación del modelo) |
| Parametros activos | 7B (según denominación del modelo) |
| Longitud de contexto | Hasta 965.872 tokens de capacidad KV en configuración TP=2 con KV en fp8 (según BetterBench del autor); contexto de entrenamiento no disponible |
| Tipos de cuantizacion | IQ8R (pesos del modelo principal) y fp8 (KV cache); empaquetado en `.omni` v1.0 |
| Idiomas soportados | No disponible (la model card menciona perfiles `prose_en` y `prose_de`, pero no declara lista de idiomas) |
| Licencia | mistral-5-ecosystem-open-weight |
| Formato de pesos | `.omni` v1.0 (bundle de fichero único, 58.148.254.528 B / 54,15 GiB); parche delta `.omnipatch` de 903,4 KiB |
| Tamano del repositorio | 234,8 GB |
| Pipeline | image-text-to-text |
| Libreria | radiance |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B totales con 7B activos por token, identificado en las etiquetas como perteneciente a la familia Mistral Large 5 y publicado como vista previa (`mistralai/NemoChonk-Nano-95B-A7B-Preview`). Sobre esa base, esta distribución añade tres componentes: cuantización IQ8R de los pesos, torre de visión Pixtral para entrada image-text-to-text, y un borrador causal DFlash2 de tlwu con `d=3`, `block=4` y cabeza `u2`, que sustituye al borrador MTP-3 serial. El borrador DFlash2 se ejecuta en una sola pasada densa residente en VRAM, lo que elimina tres pasadas MoE seriales del drafter y sus transferencias de expertos por PCIe en GPU con memoria por niveles.

El paquete incorpora además un sistema de perfiles HATS (vectores de control) aplicables por petición mediante el campo `"control_vector"`: `auto` (por defecto), `auto_uncensored` (proyección de rechazo de rango 2, `ou_b11_31_r2_c01_s115`, sobre bloques 11..31, escala 1,15, derivada de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` v2), `prose_en` y `prose_de`. El autor declara que el perfil `auto_uncensored` v2 obtiene 20/20 en `hard_high`, 10/10 en `hard_low` y 6/6 en precisión benigna, sin cambios en el resto de perfiles ni en los pesos IQ8R. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni método de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) referenciado en la model card.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text, torre de visión Pixtral).
- Tool calling y contratos de herramientas: el autor reporta 100/100 contratos de herramienta sin fugas de Tekken en su QualityBench.
- Razonamiento matemático y de código: el autor reporta 96,67 % en AIME y 79,43 % en LCB6.
- Seguimiento de instrucciones: 93,72 % en IFEval según el autor.
- Decodificación especulativa integrada (DFlash2, d=3) para reducir latencia.
- Control de estilo y comportamiento por petición mediante vectores HATS (`auto`, `auto_uncensored`, `prose_en`, `prose_de`).
- Soporte declarado de hardware AMD ROCm/RDNA4 y NVIDIA Ada/Blackwell.
- Capacidades multilingües: no disponible (solo se documentan perfiles de prosa en inglés y alemán).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo, ya que la configuración TP=2 con KV en fp8 alcanza 965.872 tokens de capacidad KV, suficiente para historiales extensos y documentos adjuntos.
- Asistentes con entrada de imagen: al incluir torre Pixtral y pipeline image-text-to-text, sirve para extraer información de capturas, documentos escaneados o diagramas dentro de un flujo conversacional.
- Generación de código en producción: el soporte de tool calling y los 79,43 % en LCB6 reportados lo hacen apto para integrarse en pipelines de CI/CD como revisor o generador de parches con llamadas a herramientas.
- Razonamiento matemático y análisis técnico: los 96,67 % en AIME reportados permiten usarlo en tareas de cálculo simbólico, verificación de derivaciones y resolución de problemas cuantitativos con traza de razonamiento.
- Despliegue en GPU de consumo o memoria por niveles: el paquete está optimizado para el tier de 16 GB y 32 GB (el autor reporta 48,77 t/s en 1× 16 GB y 112,51 t/s en 1× 32 GB), lo que permite servir el modelo en estaciones de trabajo con una sola GPU.
- Agentes autónomos multi-paso: la combinación de tool calling, contexto largo y decodificación especulativa reduce el coste por paso en bucles de agente con muchas llamadas encadenadas.
- Control de estilo editorial: los perfiles `prose_en` y `prose_de` permiten alternar registro y estilo por petición sin cambiar de modelo, útil en plataformas de generación de contenido multilingüe.
- Servicio de alto rendimiento en clúster: con TP=2 el autor reporta 674,68 tok/s con concurrencia 8, adecuado para endpoints con varias peticiones simultáneas.

## Benchmarks y rendimiento

Datos reportados por el autor en su QualityBench y BetterBench 26.12.2.2 (no verificados de forma independiente):

| Metrica | Resultado |
|---|---|
| QualityBench (media) | 77,79 % |
| AIME | 96,67 % |
| IFEval | 93,72 % |
| LCB6 | 79,43 % |
| Contratos de herramienta | 100/100 (0 fugas de Tekken) |
| Throughput 2× R9700, TP=2, fp8 KV, c=1 | 231,93 tok/s (+6,99 % frente a stock 216,78) |
| Throughput 2× R9700, TP=2, fp8 KV, c=4 | 520,99 tok/s (+4,23 %) |
| Throughput 2× R9700, TP=2, fp8 KV, c=8 | 674,68 tok/s (+3,09 %) |
| Throughput 1× 32 GB tiered | 112,51 tok/s (+5,8 %) |
| Throughput 1× 16 GB tiered | 48,77 tok/s (+6,9 %) |
| Contexto largo 22,5K | +11,8 % |
| Prosa c=1 | +14,6 % |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero `.omni` ocupa 54,15 GiB en disco; el autor declara funcionamiento en tiers de 16 GB y 32 GB mediante carga por niveles, y en configuraciones de 2× 32 GB y 96 GB con residencia completa.
- GPU recomendadas: el autor reporta pruebas en 2× AMD R9700 (RDNA4, ROCm) con TP=2; las etiquetas declaran soporte para AMD ROCm/RDNA4 y NVIDIA Ada y Blackwell.
- GPU de consumo: sí, con el tier de 16 GB (48,77 tok/s reportados en 1× 16 GB tiered) y el de 32 GB (112,51 tok/s).
- Opciones de despliegue: runtime Radiance Omni v3.2.0 (instalación mediante `install.sh --native --version v3.2.0` y comando `radiance-omni run nemochonk`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 231,93 tok/s con concurrencia 1 y 674,68 tok/s con concurrencia 8 en 2× R9700 con TP=2 y KV en fp8, según el autor.
- Actualización: existe un parche delta de 903,4 KiB para pasar de `v2.omni` a `v3.omni` sin redescargar los 54,15 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Radiance-Omni (este) | 95B totales / 7B activos | Hasta 965.872 tokens de KV en TP=2 fp8 | QualityBench 77,79 % (autor) | mistral-5-ecosystem-open-weight | Hugging Face, runtime Radiance Omni |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| tlwu/NemoChonk-Nano-95B-A7B-DFlash2 | 95B totales / 7B activos | No disponible | No disponible | No disponible | Hugging Face (borrador DFlash2) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face (origen del perfil auto_uncensored) |

No se dispone de datos públicos de benchmarks ni de contexto para los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks y métricas de rendimiento proceden exclusivamente del autor del paquete; no hay verificación independiente.
- El perfil `auto_uncensored` elimina direcciones de rechazo de forma deliberada; su uso en producción conlleva riesgo de generar contenido inapropiado y requiere filtrado externo.
- La licencia `mistral-5-ecosystem-open-weight` es "other" y no se detallan en la información disponible las restricciones concretas de uso comercial; debe revisarse el texto completo antes de desplegar.
- No se documenta la lista de idiomas soportados ni el contexto de entrenamiento; los perfiles de prosa solo cubren inglés y alemán.
- El formato `.omni` es propietario del runtime Radiance Omni; no hay constancia de conversión a GGUF, safetensors ni compatibilidad con vLLM, llama.cpp u Ollama.
- El tamaño de 54,15 GiB y el requisito de memoria por niveles implican que el rendimiento en GPU de 16 GB depende fuertemente del ancho de banda PCIe.
- Riesgo de alucinación no cuantificado en la información disponible; el modo de pensamiento con etiquetas think puede aumentar la latencia en peticiones simples.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad en producción.
- La actualización desde `v3.1.1` requiere descargar el fichero completo, ya que el parche delta solo cubre `v2` a `v3`.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/NemoChonk-Nano-95B-A7B-Radiance-Omni
- Fichero principal v3: https://huggingface.co/rkcth/NemoChonk-Nano-95B-A7B-Radiance-Omni/resolve/main/nemochonk-nano-95b-a7b-iq8r-df2-v3.omni
- Parche delta v2 a v3: https://huggingface.co/rkcth/NemoChonk-Nano-95B-A7B-Radiance-Omni/resolve/main/patches/nemochonk-nano-95b-a7b-iq8r-df2-v2_to_v3.omnipatch
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Borrador DFlash2: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Modelo uncensored de origen: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Runtime Radiance Omni v3.2.0: https://github.com/rkcth/radiance-omni/releases/tag/v3.2.0
- Script de instalación: https://raw.githubusercontent.com/rkcth/radiance-omni/main/install.sh
