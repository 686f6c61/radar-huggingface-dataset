# WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all

## Resumen
NemoChonk Nano 95B-A7B Preview es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado conjuntamente por Mistral y NVIDIA, con un total de 95,2 millones de parametros (95B) y 6,7B parametros activos por token. Este repositorio concreto, publicado por WaveCut, es una conversion del checkpoint original MXFP4 de Mistral al formato propietario NInfer v4, disenado para ejecutarse en el motor de inferencia NInfer-all.

El modelo resuelve tareas de generacion de texto e imagen-a-texto dentro de un mismo checkpoint, incluyendo el codificador de imagen Pixtral, el tokenizador Tekken v15 y un draft MTP para decodificacion especulativa. Su relevancia actual radica en que permite ejecutar un modelo de 95B con solo 6,7B activos en una unica GPU NVIDIA mediante residencia de expertos en RAM del host, lo que reduce los requisitos de memoria frente a cargar todos los pesos en VRAM.

La conversion preserva los expertos enrutados en MXFP4 (con 32 codigos de 4 bits y escala E8M0 por bloque) y convierte las 112 matrices con escala por 32 valores a MXFP8. El resto de tensores mantienen su precision original BF16 o FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con vision (Pixtral encoder) y draft MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token |
| Longitud de contexto | Hasta 65.536 tokens en `ninfer-serve` (configurado con `--max-context 65536`) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (112 matrices con escala por 32), BF16/FP32 (resto) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | NInfer v4 (`.ninfer`), ~56,91 GiB |

## Arquitectura y entrenamiento
El modelo es un MoE de 95,2B parametros con 6,7B activos por token, lo que significa que en cada paso de generacion solo se activa una fraccion del total, reduciendo el coste computacional. La arquitectura ha sido preentrenada conjuntamente por Mistral y NVIDIA. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La conversion a NInfer v4 introduce varias optimizaciones: los expertos enrutados se almacenan en MXFP4, la mitad de las matrices con escala por 32 valores se convierten a MXFP8, y los tensores densos BF16 mantienen su precision bit a bit en bloques de 256 valores. El checkpoint incluye el tokenizador Tekken v15, un chat template compatible con las herramientas de mistral-common v15, el codificador de imagen Pixtral y un draft MTP con copia Q4_0 de la matriz de salida para decodificacion especulativa.

## Capacidades
- Generacion de texto y razonamiento general.
- Generacion de codigo y resolucion de problemas matematicos.
- Comprension de imagenes (pipeline image-text-to-text) mediante el codificador Pixtral.
- Tool calling y function calling con los formatos de mistral-common v15.
- Soporte de agentes y razonamiento multi-paso.
- Modo de razonamiento configurable (`--reasoning-effort`).
- Decodificacion especulativa mediante el draft MTP incluido en el archivo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso
- **Atencion al cliente automatizada**: gestion de conversaciones multi-turno con contexto de hasta 65.536 tokens gracias a la ventana de contexto configurable en `ninfer-serve`, lo que permite mantener el historial completo de la interaccion sin truncar.
- **Generacion de codigo en produccion**: el modelo soporta tool calling y function calling, por lo que puede integrarse en pipelines de CI/CD para tareas de revision de codigo, generacion de parches y ejecucion de acciones mediante herramientas.
- **Analisis de documentos con imagenes**: la capacidad image-text-to-text permite procesar facturas, formularios, capturas de pantalla o diagramas y extraer informacion estructurada combinando texto e imagen en una sola pasada.
- **Agentes autonomas**: el soporte de razonamiento multi-paso y tool calling permite construir agentes que planifican y ejecutan secuencias de acciones encadenadas, con control del esfuerzo de razonamiento mediante `--reasoning-effort`.
- **Asistentes con contexto largo**: con 65.536 tokens de ventana se pueden construir asistentes sobre codebases, contratos o documentacion tecnica extensa sin necesidad de tecnicas de retrieval adicionales.
- **Despliegue en entornos con VRAM limitada**: mediante `--expert-residency host` los expertos se ubican en RAM del host (44,6 GiB) y solo ~5,6 GiB de pesos de texto fijos residen en GPU, permitiendo ejecutar el modelo en un solo dispositivo NVIDIA con menos memoria que cargando todo el checkpoint.
- **Servidor compatible con APIs de OpenAI y Anthropic**: `ninfer-serve` expone un endpoint con ambos formatos de API en el puerto 8080, facilitando la migracion de integraciones existentes sin cambiar el codigo cliente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de velocidad (`Speed`) evaluada con `ninfer-serve` 2026-12-28.8 y contexto de 65.536 tokens, pero los datos numericos de throughput o latencia no estan recogidos en el extracto proporcionado.

## Requisitos de hardware
- **Residencia total en GPU**: los pesos de texto ocupan 51,7 GiB con todos los expertos en GPU.
- **Modo host**: ~5,6 GiB de pesos de texto fijos en GPU y 44,6 GiB de expertos enrutados en RAM fijada del host; es necesario dejar margen para el sistema operativo, activaciones, KV cache, transferencias de expertos y cache del dispositivo.
- **Modo disco**: alternativa `--expert-residency disk` sobre un SSD local rapido cuando no hay RAM suficiente.
- **GPU recomendadas**: no se especifican modelos concretos; el motor NInfer-all soporta CUDA 13.4 y CUDA 12.9 (esta ultima para Pascal y Volta).
- **Despliegue**: NInfer-all 2026-12-18.10 o posterior, disponible para Linux, Windows y como imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta). Requiere esa version; las releases anteriores rechazan el archivo.
- **Latencia y throughput**: no disponibles.
- **Compatibilidad con consumer GPU**: no confirmada en la informacion disponible; el requisito de RAM del host (44,6 GiB en modo host) o de VRAM (51,7 GiB en modo GPU completo) limita los dispositivos de gama consumidor.

## Comparativa con modelos similares
| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B-A7B Preview (original) | 95,2B | 6,7B | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, safetensors MXFP4 |
| NemoChonk Nano 95B-A7B Preview MXFP4 NInfer-all | 95,2B | 6,7B | 65.536 (en `ninfer-serve`) | mistral-5-ecosystem-open-weight-license | Hugging Face, formato NInfer v4 |
| NemoChonk Nano 95B-A7B Uncensored MXFP4 NInfer-all | 95,2B | 6,7B | No disponible | no disponible | Hugging Face, variante sin censura |
| Adaptador OpenUncensored LoRA (GGUF 1,85 MB) | adaptador | — | — | no disponible | Hugging Face, para `--lora` |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- El archivo solo funciona con NInfer-all 2026-12-18.10 o posterior; versiones anteriores del motor rechazan el archivo.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones que deben revisarse antes de cualquier uso comercial; los terminos completos figuran en el archivo LICENSE.md del repositorio.
- El modelo base es un Preview, por lo que puede contener comportamientos no finales y no garantizar estabilidad en produccion.
- Los idiomas soportados no estan documentados en la informacion disponible, lo que supone un riesgo en despliegues multilingues.
- El modo host requiere ~44,6 GiB de RAM fijada y deja margen necesario para SO, activaciones, KV cache y transferencias; un dimensionamiento insuficiente puede degradar el rendimiento.
- La decodificacion especulativa utiliza una copia Q4_0 de la matriz de salida en el draft MTP, lo que puede introducir pequenas diferencias respecto a la generacion sin draft.
- El autor del repositorio solicita patrocinio para financiar los alquileres de GPU del proyecto; no afecta a la licencia del modelo pero es un dato a tener en cuenta sobre la sostenibilidad del mantenimiento.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante OpenUncensored en NInfer v4: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all
- Adaptador LoRA OpenUncensored: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OpenUncensored-LoRA-NInfer-all
- Motor NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release 2026-12-18.10: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-18.10
- Release 2026-12-28.8: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-28.8
- Guia de configuracion para texto, imagenes, MTP y expert placement: https://iamwavecut.github.io/ninfer-all/docs/mistral5.html
- Contacto del autor para patrocinio: https://selit.ski/#contact
