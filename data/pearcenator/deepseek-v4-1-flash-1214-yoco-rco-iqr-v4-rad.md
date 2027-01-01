# Pearcenator/DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD es una cuantización de precisión mixta publicada por Pearcenator (bajo el alias de usuario del repositorio) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un transformer MoE de 763.000 millones de parámetros totales, unos 32.000 millones activos, 40 capas con atención YOCO-RCO sparse MLA y 384 expertos por capa. El repositorio no contiene pesos en formatos estándar (safetensors/GGUF) sino un contenedor propietario `.rad` de 251,94 GiB orientado al motor de inferencia Radiance en C++/HIP para GPU AMD RDNA4 (gfx1201).

El modelo resuelve el problema de servir un checkpoint MoE de gran tamaño con multimodalidad en hardware consumer/prosumer de AMD, combinando cuantización GPTQ con trellis multi-tasa para los expertos enrutados, INT8 rotado para la atención y los expertos compartidos, y tablas de embeddings Engram en `iq4_nl`. Incluye además un drafter DSpark de 3 etapas para decodificación especulativa y una torre de visión ViT nativa de 32 capas.

Es relevante ahora porque el autor mantiene este build V1 marcado como **DEPRECATED**, sustituido por builds V3 calibrados con Hessians sobre el checkpoint FP8 nativo (2,48 bpw y 3,19 bpw). El propio autor indica que la verificación de calidad frente a pesos nativos (KLD) está aún pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer: 40 capas YOCO-RCO sparse MLA (20 de auto-atención + 20 de reutilización de KV) + 384 expertos por capa (top-8 + 1 compartido) + 2 capas Engram PLE + drafter DSpark de 3 etapas + torre de visión ViT de 32 capas |
| Parametros totales | 763.000 millones (según model card del modelo base) |
| Parametros activos | ~32.000 millones |
| Longitud de contexto | Hasta 400.000 tokens según el preset de configuración `tp4-4x32gb-400k.yaml`; no disponible confirmación independiente |
| Tipos de cuantizacion | Multi-tasa: Trellis GPTQ `u4`/`u3`/`u2` en expertos enrutados; INT8 rotado (`i8a8h`, fwht128) en MLA, experto compartido, compresor e indexer; F32 en residuales mHC, routers y normas; BF16 en compresor KV, proyecciones del indexer y torre ViT; `ggml iq4_nl` en la tabla Engram; `ggml q8_0` en embeddings y `lm_head`; BF16 en `dspark.fc` y `dspark.markov_w1/w2` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor propietario Radiance `.rad` (251,94 GiB); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un MoE transformer con atención YOCO-RCO sparse MLA repartida en 40 capas: 20 capas de auto-atención y 20 de reutilización de KV. Cada capa enruta hacia 384 expertos con top-8 más un experto compartido. Se añaden dos capas de Engram PLE (tabla de n-gramas por token, `per_layer_token_embd` en `blk.1` y `blk.14`, ~103 GiB) y un drafter DSpark de 3 etapas acoplado (`blk.40..42`, más `dspark.fc` y matrices de Markov `dspark.markov_w1/w2`) para decodificación especulativa. La parte multimodal es una torre ViT nativa de 32 capas con proyector.

El autor documenta la cuantización, no el entrenamiento del modelo base. La cuantización de los expertos se calibra con 1214 Hessians y tres cohortes (caliente/medio/frío) con codificación Trellis GPTQ; la metodología V3 posterior emplea 15.360 Hessians sobre el checkpoint FP8 nativo. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional, con plantilla de chat Minja verificada que incluye conmutador de razonamiento mediante etiquetas think.
- Tool calling con el formato DSML de DeepSeek (bloque de llamadas a función) soportado en la plantilla.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`) mediante la torre ViT de 32 capas integrada en el contenedor.
- Decodificación especulativa nativa mediante el drafter DSpark de 3 etapas (bloque `blk.40..42` y shortlist Markov de 32 candidatos en BF16).
- Soporte de agentes y razonamiento multi-paso, sujeto a la implementación del bucle de herramientas en la aplicación.
- Capacidades multilingües: no disponible en la información proporcionada.
- No se documenta soporte de audio ni de vídeo.

## Casos de uso

- Atención al cliente automatizada: las capas YOCO-RCO y el preset de 400.000 tokens de contexto permiten mantener conversaciones multi-turno sobre documentos extensos, aunque el despliegue exige `4× 32 GB` de VRAM más RAM/NVMe.
- Generación de código asistida en IDE o CI/CD: el tool calling DSML permite integrar el modelo en pipelines que invocan herramientas, con el drafter DSpark reduciendo la latencia de generación.
- Análisis documental multimodal: la torre ViT de 32 capas y la ventana larga habilitan la extracción de información de capturas, diagramas y PDF escaneados dentro de un flujo único.
- Investigación sobre inferencia en AMD RDNA4: el contenedor sirve como referencia reproducible para medir KLD, tasas de acierto y colocación de memoria en `gfx1201` con el motor Radiance.
- Despliegue experimental en clúster TP4: el preset `expert_tiered` con `128 GiB` de VRAM y `80 GiB` de host pinned permite explorar el equilibrado expertos-en-VRAM / expertos-en-RAM con tasas de acierto de VRAM del 95,3–96,1 %.
- Evaluación de cuantización multi-tasa: los tres niveles `u4`/`u3`/`u2` y la calibración con 1214 Hessians lo convierten en un caso de estudio para comparar trade-offs de bpw frente a fidelidad.
- No se recomienda para producción general: el build está marcado como obsoleto y sus métricas de calidad son comparativas internas.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia comparada |
|---|---|---|
| KLD asistente (referencia nativa) | Pendiente | El autor indica que la comparación con pesos nativos está en curso |
| KLD interno | Solo diff de contenedor Wave-3 frente a Wave-0/2 | `benchmarks/kld-wave3.json` |
| TTFT multimodal | 0,91 s | Torre ViT en RAM, según el autor |
| Contexto de configuración | 400.000 tokens | `configs/tp4-4x32gb-400k.yaml`, TP4 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otras tareas estándar. Los números de KLD y velocidad citados en la model card corresponden a los builds V3 sucesores, no a este V1.

## Requisitos de hardware

- VRAM estimada: 128 GiB para el preset TP4 (4 GPUs de 32 GB), con colocación titulada de expertos y el resto del tronco residente en VRAM.
- GPU recomendadas: GPUs AMD RDNA4 (`gfx1201`) con soporte HIP; el motor no está documentado para NVIDIA.
- Consumer GPU: no cabe en una RTX 4090 ni en GPUs consumer de 24–48 GB; el tamaño de contenedor es de 251,94 GiB.
- RAM requerida: 192–256 GiB según el preset; la tabla Engram (~103 GiB) puede ir en NVMe (`ngram-placement: disk`) o en RAM.
- Opciones de despliegue: motor Radiance C++/HIP, imagen `ghcr.io/pearcenator/radiance-tp4-lab:latest`; no vLLM, TGI, llama.cpp ni Ollama.
- Latencia/throughput: 0,91 s de TTFT multimodal citado por el autor; no se publican tok/s para este V1 (los 105,1 tok/s y 6.745–6.818 tok/s de prefill corresponden al build V3 Compact).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Este repositorio (V1) | 763B totales / ~32B activos | 400.000 (config) | `.rad` | MIT | KLD nativo pendiente |
| DeepSeek-V4.1-Flash-1214 Compact IQR 2.48 bpw | 763B totales / ~32B activos | No disponible | `.rad` | MIT | KLD asistente 0,0266; 105,1 tok/s; prefill 64K a 6.745–6.818 tok/s |
| DeepSeek-V4.1-Flash-1214 IQ3R-4R 3.19 bpw | 763B totales / ~32B activos | No disponible | `.rad` | MIT | KLD asistente 0,0126; Top-1 96,9 % |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (base) | 763B totales / ~32B activos | No disponible | No disponible | No disponible | No disponible |

Los tres primeros son variantes del mismo modelo base; la aptitud de cada uno depende del presupuesto de VRAM y del margen de pérdida de fidelidad aceptable.

## Limitaciones y advertencias

- El propio autor marca este build como **DEPRECATED**; recomienda migrar a los V3 de 2,48 bpw o 3,19 bpw.
- La verificación de calidad frente a los pesos nativos no está completa: el KLD reportado compara solo contenedores cuantizados entre sí.
- Dependencia de un formato y motor propietarios (`.rad` y Radiance): no hay exportación a GGUF ni safetensors documentada, lo que dificulta la portabilidad.
- Hardware limitado a AMD RDNA4 `gfx1201`; no sirve para GPUs NVIDIA ni para CPU.
- El requisito de memoria (128 GiB de VRAM más ~200 GiB de RAM/NVMe) excluye su uso en estaciones de trabajo convencionales.
- Licencia MIT permite uso comercial del contenedor, pero la licencia y las restricciones del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` no figuran en la información disponible y deben comprobarse aparte.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad de este checkpoint, por lo que no hay cifras que lo acoten.
- Idiomas soportados no documentados.
- La cuantización de los expertos en `u2` para la cohorte fría implica pérdida de precisión frente al checkpoint nativo no cuantificada en este repositorio.
- El tamaño de la tabla Engram (~103 GiB) obliga a usar NVMe o RAM; su colocación en disco puede penalizar la latencia en solicitudes con n-gramas no cacheados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build Compact 2.48 bpw: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-Compact-IQR-2.48bpw-Radiance
- Build IQ3R-4R 3.19 bpw: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQ3R-4R-3.19bpw-Radiance
- Motor Radiance (repositorio del autor): https://github.com/Pearcenator/RadianceTP4-Lab
- Configuraciones TP1–TP4: https://github.com/Pearcenator/RadianceTP4-Lab/tree/main/configs
- Motor Radiance C++/HIP: https://codeberg.org/StillDeadcode/radiance
- Imagen de contenedor: `ghcr.io/pearcenator/radiance-tp4-lab:latest`
