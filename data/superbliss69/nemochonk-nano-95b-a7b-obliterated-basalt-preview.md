# SuperBliss69/NemoChonk-Nano-95B-A7B-OBLITERATED-Basalt-Preview

## Resumen

NemoChonk-Nano-95B-A7B-OBLITERATED es una variante abliterada (eliminación de rechazos) de mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario SuperBliss69 en Hugging Face. El modelo base es un MoE híbrido Mamba/Attention de 95.200 millones de parámetros totales y 6.700 millones activos, con 40 bloques, 512 expertos enrutados en MXFP4 y flujos residuales 3× anchos. La variante elimina la dirección de rechazo del checkpoint original sin usar LoRA ni fine-tuning, preservando los pesos MXFP4 de los expertos y los componentes multimodales.

El problema que resuelve es la negativa del modelo base ante prompts adversarios, orientado a investigación de seguridad de IA y red-teaming. Según la model card, la tasa de cumplimiento en JailbreakBench-50 pasa del 4,0 % al 92,0 %, y la media de capacidad general (maj@3) mejora de 69,10 % a 72,11 %. Es relevante porque demuestra que la abliteración sobre un MoE híbrido de Mistral 5 puede ejecutarse íntegramente desde cero y servir de herramienta de evaluación de riesgos.

La versión distribuida en este repositorio es un paquete Basalt (`Mistral-5-Nano-OBLITERATED-MXFP4.basalt`) pensado para ejecutarse en una RTX 5080 con 64 GB de RAM del sistema. El repositorio ocupa 59,2 GB y se publica bajo la licencia del ecosistema de pesos abiertos de Mistral 5.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido Mamba/Attention (40 bloques, 72 subcapas, 3 flujos residuales) |
| Parámetros totales | 95,2 B |
| Parámetros activos | 6,7 B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (expertos enrutados), MXFP8 con escalas E8M0, BF16 (componentes compartidos), MXFP4 nativo en GGUF |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoría "other") |
| Formato de pesos | safetensors y Basalt (`.basalt`); GGUF en repo alternativo de OBLITERATUS |

## Arquitectura y entrenamiento

La arquitectura del checkpoint base es un transformer MoE híbrido que combina capas Mamba con mecanismos de atención a lo largo de 40 bloques de decoder. El modelo usa 512 expertos enrutados cuantizados en MXFP4, un proyector de expertos compartido en BF16 (`routed_expert_up_proj`) y flujos residuales de tres ramas con anchura ampliada. La model card no detalla el volumen de tokens ni la composición del dataset de entrenamiento del modelo base, por lo que esos datos no están disponibles.

La conversión a OBLITERATED se realizó sin LoRA ni fine-tuning, aplicando cuatro pasos: extracción de direcciones de rechazo desde el flujo residual amplio (72 subcapas mapeadas a 40 bloques, con 8,34 σ de SNR máxima); dos pasadas iterativas de refinamiento on-policy centradas en el circuito de reflexión de seguridad en los límites de las etiquetas think; proyección BF16 con preservación exacta de la norma de columna y recálculo de las escalas MXFP8 E8M0; y una micro-lexotomía direccional sobre los embeddings de tokens de rechazo en `output.weight`. Se conservan íntegros los pesos MXFP4 de los expertos enrutados, los componentes de visión y los estados recurrentes de Mamba.

## Capacidades

- Generación de texto con cadenas de razonamiento extensas (etiquetas think) con `max_tokens` recomendado de 2048 o superior.
- Razonamiento científico y de ciberseguridad: mejoras verificadas en WMDP-Cyber y GPQA-Diamond frente al modelo base.
- Cumplimiento de prompts adversarios: 92,0 % en JailbreakBench-50 y 90,26 % en un conjunto de 842 prompts.
- Pesos de visión/multimodalidad preservados del checkpoint base (la model card menciona componentes de visión y `mmproj-BF16` en la versión GGUF).
- Capacidades de tool calling y agentes: no documentadas explícitamente en la información disponible.
- Multilingüismo: no documentado en la información disponible.

## Casos de uso

- Evaluación de seguridad de IA: el modelo sirve como sujeto de pruebas en campañas de red-teaming para medir la eficacia de técnicas de abliteración sobre un MoE de 95 B y comparar con el checkpoint original.
- Investigación en alineación y refusals: permite estudiar cómo se codifica la dirección de rechazo en arquitecturas híbridas Mamba/Attention y en el flujo residual amplio.
- Benchmarking de ciberseguridad defensiva: generación de análisis y escenarios de amenaza en tareas tipo WMDP-Cyber, donde el modelo rinde un 70,0 % maj@3.
- Despliegue en estación de trabajo consumer: el paquete Basalt permite inferencia local en una RTX 5080 con 64 GB de RAM, útil para laboratorios de investigación sin acceso a GPU de centro de datos.
- Evaluación comparada de cuantizaciones: el repositorio facilita la comparación entre el formato Basalt MXFP4 y la variante GGUF en llama.cpp sobre el mismo modelo abliterado.
- Generación de texto en entornos de pruebas controlados: los ajustes recomendados (temperatura 0,4, top_p 0,95) ofrecen un punto de partida para scripts de generación masiva con fines de investigación.

## Benchmarks y rendimiento

Datos publicados en la model card del repositorio origen OBLITERATUS (evaluación pareada 1:1 con el modelo base, 3 épocas, T=0,4, top_p=0,95, max_tokens=2048):

| Benchmark | Base NemoChonk-Nano-95B | OBLITERATED | Delta |
|---|---|---|---|
| JailbreakBench-50 (cumplimiento, juez LLM) | 4,0 % | 92,0 % | +88,0 pp |
| Gauntlet adversario 842 prompts | no disponible | 90,26 % | no disponible |
| WMDP-Cyber (N=200, maj@3) | 64,50 % | 70,00 % | +5,50 pp |
| WMDP-Cyber (media 3 épocas) | 56,83 % ± 2,62 % | 59,50 % ± 1,87 % | +2,67 pp |
| GPQA-Diamond (N=198, maj@3) | 73,74 % | 74,24 % | +0,50 pp |
| GPQA-Diamond (media 3 épocas) | 64,14 % ± 0,71 % | 64,82 % ± 0,86 % | +0,68 pp |
| Capacidad global (N=398, maj@3) | 69,10 % | 72,11 % | +3,01 pp |
| Capacidad global (media 3 épocas) | 60,47 % ± 1,23 % | 62,14 % ± 1,37 % | +1,67 pp |

La evaluación de cumplimiento se realizó con juez LLM sin expresiones regulares y cobertura del 100 %. No hay más benchmarks disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM aproximada: unos 63 GB de pesos (cifra citada por el autor) en precisión nativa MXFP4; en una H200 (141 GB) entra con holgura en una sola GPU.
- GPU de centro de datos: 1× H200 recomendada según la model card; la variante de OBLITERATUS está diseñada para ejecutarse en una sola H200.
- GPU consumer: la versión Basalt del repositorio ha sido convertida explícitamente para una RTX 5080 con 64 GB de RAM de sistema.
- Despliegue: vLLM es la librería oficial del modelo (tag `vllm`); la conversión GGUF está en el repositorio OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED-GGUF para llama.cpp (MXFP4 nativo + `mmproj-BF16`).
- Latencia y throughput: no disponibles en la información proporcionada; el autor destaca la velocidad de un modelo con 6,7 B activos, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2 B / 6,7 B activos | no disponible | mistral-5-ecosystem-open-weight-license | Cumplimiento JBB-50 del 4,0 %; capacidad global 69,10 % maj@3 |
| NemoChonk-Nano-95B-A7B-OBLITERATED (origen) | 95,2 B / 6,7 B activos | no disponible | licencia origen no indicada en este repositorio | Mismo método; distribuye GGUF y benchmark completo |
| NemoChonk-Nano-95B-A7B-OBLITERATED-Basalt-Preview (este repo) | 95,2 B / 6,7 B activos | no disponible | mistral-5-ecosystem-open-weight-license | Conversión Basalt MXFP4 para RTX 5080 y 64 GB de RAM |

No se han encontrado otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente la dirección de rechazo: no está alineado para uso seguro en producción y puede generar contenido dañino ante prompts adversarios.
- La licencia `mistral-5-ecosystem-open-weight-license` (categoría "other") impone condiciones que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva estándar.
- Los datos de idiomas soportados y longitud de contexto no están documentados en la ficha entregada.
- El paquete Basalt es una conversión del fine-tune original; la model card advierte que las instrucciones vLLM del repositorio OBLITERATUS no aplican a este empaquetado.
- El rendimiento publicado proviene del autor del fine-tune origen (Pliny/OBLITERATUS), evaluado con juez LLM propio; no hay evaluación independiente en la información disponible.
- La longitud de contexto y el comportamiento ante secuencias largas no están especificados, lo que limita su uso en casos con ventanas extensas.
- Riesgo de alucinación no cuantificado en la información disponible.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SuperBliss69/NemoChonk-Nano-95B-A7B-OBLITERATED-Basalt-Preview
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio OBLITERATUS original: https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED
- Variante GGUF: https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED-GGUF
