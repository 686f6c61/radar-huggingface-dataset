# WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-v3

## Resumen
Qwen3.6-35B-A3B-NVFP4-NInfer-v3 es un artefacto de inferencia empaquetado en formato `.ninfer` (v3) por el usuario WaveCut a partir del modelo base Qwen/Qwen3.6-35B-A3B, un transformer MoE (Mixture of Experts) multimodal de 35.000 millones de parámetros totales y unos 3.000 millones activos. El paquete integra los pesos NVFP4 de los expertos enrutados y compartidos procedentes de RedHatAI/Qwen3.6-35B-A3B-NVFP4, junto con un drafter DFlash2 de incoai para decodificación especulativa y la torre de visión cuantizada en Q4/Q5.

Su relevancia radica en que permite ejecutar el modelo completo (ventana de 262.144 tokens, MTP, visión y drafter) en GPUs Blackwell con núcleos tensoriales FP4 (`sm_120a`), como las RTX 50 series y la RTX PRO 6000 Blackwell, reduciendo el peso residente a 19,13 GiB de pesos de texto sin visión ni drafters. No obstante, el artefacto está atado a NInfer-all, el fork de NInfer mantenido por el autor, y no funciona con NInfer upstream ni con builds `sm_80`, `sm_86` o `sm_89`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atención (10) y Gated DeltaNet / GDN (30), más torre de visión y cabeza MTP |
| Parametros totales | 35B (modelo base Qwen3.6-35B-A3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y compartido), Q8 (proyecciones de atención/GDN, token table, cabeza MTP), Q6 (output head, patch embedding), Q4/Q5 (torre de visión), BF16 (router, normas, convolución), FP32 (`A_log`, `dt_bias`), Q4 (proposal head) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero único de 22.586.296.580 bytes, 21,04 GiB) |

## Arquitectura y entrenamiento
El modelo base Qwen3.6-35B-A3B emplea una arquitectura MoE con 40 capas que combinan 10 capas de atención clásica y 30 capas de GDN (Gated DeltaNet), una variante de atención lineal con estado recurrente. Cada capa contiene 256 expertos enrutados más un experto compartido. El artefacto de WaveCut no reentrena el modelo: recibe los pesos NVFP4 de RedHatAI para los expertos (códigos FP4 con escala FP8 cada 16 pesos y un divisor FP32 por matriz apilada, copiados sin recuantizar) y cuantiza el resto de componentes desde el checkpoint BF16 del modelo base en revisiones concretas (`995ad96e` para el base, `e94a930c` para RedHatAI, `51ef7b69` para el drafter).

La innovación técnica principal es el uso de W4A4 en los bancos de expertos NVFP4, que se ejecutan en los núcleos tensoriales FP4 de Blackwell (`sm_120a`). Además, el paquete incluye un drafter DFlash2 de incoai con seis capas de ventana deslizante de anchura 2.048 que generan borradores a partir de los estados ocultos del modelo, y una "proposal head" que reutiliza las filas de la output head para los 131.072 tokens más frecuentes en Q4. La conversión se realiza con `tools.convert` de NInfer-all y puede ejecutarse en CPU (`--device cpu`) en unos cuatro minutos.

## Capacidades
- Generación de texto multimodal (pipeline `image-text-to-text`), con torre de visión integrada en Q4/Q5.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think, según la familia Qwen3.6).
- Generación de código y matemáticas, heredadas del modelo base.
- Soporte de tool calling y function calling a través de la plantilla de chat fijada `qwen3_6.jinja`.
- Capacidades de agente y razonamiento multi-paso con ventana de 262.144 tokens.
- Decodificación especulativa mediante el drafter DFlash2 incluido en el artefacto.
- Cabeza MTP (Multi-Token Prediction) cuantizada en Q8 para acelerar la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Atención al cliente automatizada: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos, y el pipeline image-text-to-text admite capturas o imágenes de soporte.
- Generación de código en producción: el soporte de tool calling y la plantilla `qwen3_6.jinja` permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores.
- Análisis de documentos largos con imágenes: informes técnicos, contratos o expedientes con tablas y figuras, aprovechando la torre de visión y el contexto de 262.144 tokens.
- Asistentes de agentes autónomos: el modo de pensamiento y la decodificación especulativa DFlash2 reducen la latencia en bucles de razonamiento multi-paso con llamadas a herramientas.
- Inferencia local de alta gama en estaciones de trabajo: con 19,13 GiB de pesos de texto residentes, cabe en una RTX PRO 6000 Blackwell o en una RTX 5090 con cuantización NVFP4, útil para prototipado y desarrollo sin depender de la nube.
- Evaluación de cuantización NVFP4: investigadores que comparan la pérdida de calidad de W4A4 en expertos MoE frente al checkpoint BF16 o al NVFP4 de RedHatAI.
- Servicio de chat multimodal con Docker: el despliegue mediante la imagen `ghcr.io/iamwavecut/ninfer-all` expone un servidor HTTP en el puerto 8080 con GPU passthrough.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- GPU obligatoria con arquitectura Blackwell `sm_120a`: RTX 50 series (RTX 5090) o RTX PRO 6000 Blackwell. Los builds `sm_80`, `sm_86` y `sm_89` rechazan los bancos NVFP4.
- VRAM estimada: 19,13 GiB de pesos de texto residentes sin visión ni drafters; el fichero completo ocupa 21,04 GiB. Con visión, MTP y drafter DFlash2 la huella es mayor, pero no se especifica en la información disponible.
- Driver NVIDIA de la rama CUDA 13 (580 o superior) y NVIDIA Container Toolkit para el despliegue Docker.
- Build `120a` de la rama `master` de NInfer-all desde el commit `a00d1636` (commits anteriores requieren `-DNINFER_SM120_NATIVE=ON`).
- Opciones de despliegue: imagen Docker `ghcr.io/iamwavecut/ninfer-all` (servidor en el puerto 8080) o compilación desde GitHub releases de NInfer-all. No es compatible con NInfer upstream, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base BF16) | 35B totales / 3B activos | 262.144 | BF16 | Apache 2.0 | Hugging Face |
| RedHatAI/Qwen3.6-35B-A3B-NVFP4 | 35B / 3B activos | no disponible | NVFP4 | Apache 2.0 | Hugging Face |
| WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-v3 | 35B / 3B activos | 262.144 | NVFP4 + Q8/Q6/Q4 + DFlash2 | Apache 2.0 | Hugging Face, solo NInfer-all en `sm_120a` |

El artefacto de WaveCut se diferencia del checkpoint NVFP4 de RedHatAI en que empaqueta además la torre de visión, la cabeza MTP, el drafter DFlash2 y una proposal head en un único fichero `.ninfer`, pero pierde portabilidad al requerir NInfer-all y hardware Blackwell.

## Limitaciones y advertencias
- El artefacto solo funciona con NInfer-all (fork de WaveCut); NInfer upstream no lo soporta.
- Requiere GPU Blackwell `sm_120a`; no es ejecutable en A100, H100, RTX 3090, RTX 4090 ni GPUs anteriores.
- Necesita driver NVIDIA de la rama CUDA 13 (580 o superior) y un build `120a` concreto de NInfer-all.
- La cuantización NVFP4 W4A4 en expertos y Q4/Q5 en visión puede degradar la calidad frente al modelo BF16; no se han publicado evaluaciones comparativas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de mitigación en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; la model card no detalla cobertura lingüística.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de NInfer-all y de un build concreto conviene verificarla antes de producción.
- El proyecto NInfer-all busca patrocinadores para costear alquileres de GPU; el mantenimiento a largo plazo no está garantizado.
- La model card incluye avisos y llamadas a patrocinio que no deben interpretarse como instrucciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint NVFP4 de RedHatAI: https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-NVFP4
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/a00d1636
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all`
