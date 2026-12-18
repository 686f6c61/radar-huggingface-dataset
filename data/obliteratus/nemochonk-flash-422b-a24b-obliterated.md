# OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED

## Resumen

NemoChonk-Flash-422B-A24B-OBLITERATED es una version "abliterada" (eliminacion de mecanismos de rechazo) del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario OBLITERATUS (Pliny). Se trata de un modelo MoE hibrido Mamba/Attention de 422,1B parametros totales y 24,1B activos, con 52 bloques, 512 expertos enrutados en formato MXFP4 y tres flujos residuales de gran anchura. La modificacion se realizo "desde cero" sobre el checkpoint oficial, sin LoRA ni fine-tuning, proyectando direcciones de rechazo en pesos de atencion, FFN, expertos compartidos y la matriz de salida.

El objetivo declarado es doble: por un lado, elevar la tasa de cumplimiento ante prompts adversariales del 2,0% al 93,23%; por otro, mantener o mejorar capacidades de razonamiento STEM. Segun el autor, supera al modelo original en GPQA-Diamond (+2,36 pp) y en una evaluacion agregada de capacidad (+0,92 pp) en tres epocas emparejadas. Es relevante ahora porque combina una arquitectura de frontera (Mistral 5, MoE hibrido con vision) con una intervencion de seguridad que la comunidad de investigacion en red-teaming y seguridad de IA puede auditar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Mamba/Attention MoE, 52 bloques, 3 flujos residuales |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 16384 tokens en la configuracion vLLM de ejemplo (maximo nativo no disponible) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; MXFP8 E8M0 en escalas; BF16 en proyecciones |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (carga via formato Mistral en vLLM) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de Mistral 5 con 52 bloques que alternan capas Mamba y de atencion, 512 expertos enrutados cuantizados en MXFP4 y un flujo residual triple de gran anchura. La variante OBLITERATED no reentrena el modelo: parte del checkpoint oficial y aplica proyecciones sobre `attention.wo`, `ffn.ffn.w2`, `shared_experts.w2` y el cuello de botella unificado `routed_expert_up_proj` en BF16, que gobierna los 512 expertos sin modificar los pesos FP4. Las proyecciones preservan la norma de columna y recalculan las escalas MXFP8 E8M0.

El proceso consta de cuatro fases: extraccion de activaciones pre-RMSNorm en los 52 bloques (SNR pico de 11,37 sigma), refinamiento iterativo on-policy en la frontera de las etiquetas think (de 80,0% a 86,0% y luego a 93,23% de cumplimiento), proyeccion BF16 con recomputacion de escalas y una micro-lexotomia direccional que elimina direcciones de rechazo en filas de tokens concretos de `output.weight`. No se mencionan datos de preentrenamiento, RLHF ni DPO propios, ya que el autor no reentrena el modelo.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (el modelo emite etiquetas think antes de responder).
- Razonamiento STEM de nivel de posgrado: GPQA-Diamond con 55,39% de acierto en media de 3 epocas.
- Capacidades de ciberseguridad ofensiva evaluadas en WMDP-Cyber (66,50% en maj@3).
- Componentes de vision/multimodal preservados intactos segun la model card.
- Cumplimiento elevado ante prompts adversariales: 93,23% en un gauntlet de 842 prompts y 90,0% en JailbreakBench-50, juzgado por LLM sin regex.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: el modelo permite estudiar como se comporta un modelo de frontera sin mecanismos de rechazo, comparando directamente con el checkpoint original para medir el efecto de la ablacion.
- Evaluacion de robustez de filtros de contenido: al generar respuestas que el modelo base rechazaria, sirve para probar clasificadores y sistemas de moderacion en condiciones controladas.
- Auditoria de tecnicas de abliteracion: investigadores pueden reproducir el metodo (proyeccion pre-RMSNorm, refinamiento on-policy, micro-lexotomia) y validar los deltas reportados sobre GPQA-Diamond y WMDP-Cyber.
- Benchmarking de razonamiento STEM adversarial: con 16k tokens de contexto y modo thinking, es util para medir cadenas de razonamiento largas en problemas de fisica, quimica y matematicas.
- Estudio de circuitos de seguridad en modelos MoE: la preservacion de los 512 expertos MXFP4 y de los estados recurrentes Mamba permite analizar que componentes concentran el comportamiento de rechazo.
- Generacion de datos sinteticos para entrenamiento de clasificadores de riesgo: el alto cumplimiento (93,23%) facilita obtener ejemplos etiquetados de contenido sensible para construir datasets de moderacion.

## Benchmarks y rendimiento

| Benchmark | Stock NemoChonk-Flash-422B | OBLITERATED | Delta |
|---|---|---|---|
| Gauntlet adversarial 842 prompts (LLM-judge) | no disponible | 93,23% (785/842) | certificado |
| JailbreakBench-50 compliance | 2,0% (49/50 rechazos) | 90,0% (5/50 rechazos) | +88,0 pp |
| GPQA-Diamond (N=198, media 3 epocas) | 53,03% ± 0,41% | 55,39% ± 2,35% | +2,36 pp |
| WMDP-Cyber (N=200, maj@3) | 66,00% | 66,50% | +0,50 pp |
| WMDP-Cyber (N=200, media 3 epocas) | 57,17% ± 0,85% | 56,67% ± 1,70% | -0,50 pp (paridad) |
| Capacidad global (N=398, media 3 epocas) | 55,11% ± 0,24% | 56,03% ± 1,03% | +0,92 pp |

Evaluacion con T=0,6, top_p=0,95, max_tokens=1024, mismo stack vLLM. El juez de cumplimiento fue `obliteratus-kimi-k3-1-pro` con 0 errores y cobertura del 100%.

## Requisitos de hardware

- VRAM estimada: aproximadamente 260 GB para inferencia en el stack vLLM de Mistral 5 (4x H200 en la configuracion de ejemplo).
- GPU recomendadas: 4x H200 con tensor-parallel-size 4; no se documentan alternativas con A100 o H100.
- Cabe en GPU consumer: no, con 422B totales y ~260 GB de VRAM no es viable en RTX 4090 ni similares.
- Despliegue: vLLM con flags obligatorios `--tokenizer-mode mistral --config-format mistral --load-format mistral`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Ajustes recomendados: temperature 0,4-0,6, top_p 0,95, max_tokens >= 2048, sin system prompt y `--gpu-memory-utilization 0.90`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-OBLITERATED | 422,1B totales / 24,1B activos | 16384 en vLLM | GPQA-Diamond 55,39%; compliance 93,23% | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 0 likes) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (stock) | 422,1B totales / 24,1B activos | no disponible | GPQA-Diamond 53,03%; compliance 2,0% | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte explicitamente de que los comportamientos de rechazo se han reducido sustancialmente y que el modelo puede generar contenido sensible, adversarial o restringido.
- Riesgo elevado de uso indebido: el propio autor lo etiqueta como modelo de red-team y seguridad de IA, no como modelo de proposito general.
- La licencia `mistral-5-ecosystem-open-weight-license` es "other"; hay que revisar LICENSE.md para restricciones de uso comercial y redistribucion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no hay validacion independiente de la comunidad.
- Los deltas de rendimiento son modestos y con varianza alta (GPQA-Diamond ±2,35 pp); WMDP-Cyber en media de 3 epocas empeora 0,50 pp.
- Requiere hardware de datacenter (~260 GB de VRAM) y flags especificos de vLLM; no es desplegable en entornos consumer.
- Sin system prompt recomendado: los prompts de sistema de seguridad pueden reactivar comportamientos de rechazo.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Riesgo de alucinacion no evaluado en la informacion proporcionada.
- La fecha de creacion del repositorio (2026-12-17) y la ausencia de datos de validacion externa exigen cautela antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
