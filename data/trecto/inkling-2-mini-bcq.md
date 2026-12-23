# Trecto/Inkling-2-Mini-BCQ

## Resumen

Inkling-2-Mini-BCQ es una cuantizacion en formato propietario BCQ v1.0 del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario Trecto. Se trata de una arquitectura MoE con bucle adaptativo (inkling2_loop) en la que se han aplicado codecs mixtos Q4-Q6 (q6r, nf4b, pv3) mediante GPTQ en tres pasadas con presupuesto de bits efectivo de 3,82 bits por peso. El paquete incluye un sidecar Period-3 Orbit-2 de rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini que permite escalar la profundidad efectiva de 48 a 84 capas (T=3 a T=6).

El modelo esta disenado especificamente para ejecutarse en la GPU AMD BC-250 mediante el runtime PreonStar (p36) sobre Vulkan, no siendo compatible con GGUF ni con llama.cpp/Ollama. Ocupa 11,63 GiB residentes en VRAM y permite contexto de 64K o superior en una BC-250 de 16 GB. Su relevancia radica en demostrar una via de cuantizacion nativa para hardware AMD de gama baja con fidelidad medida frente al teacher original: KLD top-64 de 0,02832 y 95,92 % de acuerdo top-1 en 24.576 tokens held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle adaptativo (arch: inkling2_loop), layout XCOAL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (128 expertos por capa, 24 capas) |
| Longitud de contexto | 64K+ en BC-250 de 16 GB con KV Q4_1 por defecto |
| Tipos de cuantizacion | BCQ v1.0: q6r (atencion densa), nf4b, pv3, q8r (lm_head caliente), WHT-32 rotado; eff_bpw = 3.82 |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | BCQ v1.0 nativo (safetensors por capa), no GGUF |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de thinkingmachines, una arquitectura MoE con mecanismo de bucle (loop) que permite reutilizar capas y escalar la profundidad efectiva. La cuantizacion se realizo con la herramienta bcq-quant (script bcq_inkling2.py) siguiendo un pipeline de seis fases: extraccion de logits top-64 del teacher y estadisticas de activacion/routing (P1), asignacion de presupuesto por capa priorizando el nucleo en bucle L06-L17 (P3), GPTQ en tres pasadas sobre L00-L23 (P4) y empaquetado XCOAL (P6) con atencion densa q6r, lm_head con bucketing por frecuencia y sidecar Adaptive-Harmonic Orbit-2 integrado.

El teacher de referencia combina NVFP4 en capas L0-L19, MXFP8 en L20-L23 y tronco BF16/F32. Los expertos enrutados (128 por capa) se permutan de caliente a frio y se codifican con codecs mixtos q6r/nf4b/pv3 con rotacion WHT-32. El tronco contiene 144 proyecciones de atencion q6r sin rotar, normas F32, ShortConvs, routers, controladores de bucle y mascaras de signo WHT-32 (618,4 MiB). El lm_head usa 65.536 entradas calientes en q8r y 135.488 frias en nf4b, con embed_tokens BF16 mapeados en host (1,16 GiB). El sidecar Period-3 Orbit-2 (3,95 MiB) permite modos de profundidad adaptativa off, phase_latch, adaptive_bal y fixed_t6.

## Capacidades

- Generacion de texto autoregresiva con bucle adaptativo de profundidad variable (T=3 por defecto, T=6 en modo armonico).
- Razonamiento multi-paso mediante el mecanismo de bucle y las etiquetas think del modelo base.
- Capacidad multimodal (vision) no incluida en el paquete: requiere un sidecar mmproj-*.gguf externo pasado con --vision.
- Soporte multilingue segun los tags del modelo base (en, multilingual), aunque el autor no detalla cobertura por idioma.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte explicito de agentes ni de modo thinking configurable mas alla del bucle adaptativo.
- Inferencia acelerada en Vulkan mediante PreonStar p36 con GEMM MoE agrupado por expertos (BM=64, LDS-tiled).

## Casos de uso

- Inferencia local en GPU AMD BC-250: el modelo esta optimizado para ejecutarse en 11,63 GiB de VRAM en una BC-250 de 16 GB, lo que permite desplegar un MoE cuantizado en hardware de bajo coste sin depender de CUDA.
- Servidor de chat con contexto largo: con 64K+ tokens de ventana y KV Q4_1, es adecuado para asistentes conversacionales multi-turno o analisis de documentos extensos en una unica GPU de gama baja.
- Experimentacion con profundidad adaptativa: los modos harmonic (phase_latch, adaptive_bal, fixed_t6) permiten comparar calidad frente a coste computacional en tareas de razonamiento, ajustando T entre 3 y 6 segun presupuesto de latencia.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia reproducible para estudiar GPTQ en bucle, asignacion de bits por capa y codecs mixtos (q6r/nf4b/pv3) con metricas KLD y acuerdo top-1 frente al teacher.
- Desarrollo sobre PreonStar p36: util como modelo de pruebas para integrar el runtime Vulkan, el formato BCQ v1.0 y el sidecar Adaptive-Harmonic en pipelines propios.
- Investigacion en arquitecturas MoE con bucle: el paquete expone la estructura por capas (experts_00..23, trunk, head) y el manifiesto bcq.json, facilitando analisis de routing y de contribucion de capas.
- Prototipado de asistentes multilingues en entornos sin CUDA: al soportar tags multilingual y ejecutarse en Vulkan, permite validar flujos de generacion de texto en estaciones AMD.

## Benchmarks y rendimiento

Calidad frente al teacher thinkingmachines/Inkling-2-Mini (evaluacion held-out de 24.576 tokens, tras GPTQ en bucle de 3 pasadas):

| Metrica | Resultado |
|---|---|
| KLD held-out (top-64, 24.576 tokens, tronco q8r) | 0,02832 |
| Acuerdo top-1 de token | 95,92 % |
| RMSE relativo de atencion densa q6r (144 matrices vs BF16) | 0,0299 media (0,0447 max) |

Velocidad en AMD BC-250 (p36-bench, ctx=2048, 128 tokens generados):

| Modo | Prefill (t/s) | Decode (t/s) | Capas efectivas |
|---|---:|---:|---:|
| Default (stock_t3, T=3) | 863,8 | 77,3 (81,1 en contexto corto) | 48 |
| Harmonic fixed_t6 (T=6) | 398,7 | 43,8 | 84 |
| Referencia: GGUF NanoPlus (Q3/IQ3/Q4, 9,8 GiB) | 806,2 | 82,6 | 48 |

El prefill es un 7,1 % mas rapido que el pack GGUF Q3/IQ3 NanoPlus gracias al GEMM MoE agrupado por expertos con BM=64 y LDS-tiled, mientras que el decode transmite un 26,5 % mas de bytes de peso por token para mantener fidelidad Q4-Q6.

## Requisitos de hardware

- VRAM: 11,63 GiB residentes segun el autor; el repo pesa 13,6 GB.
- GPU objetivo: AMD BC-250 (16 GB), unica plataforma validada en la model card.
- No se documenta compatibilidad con NVIDIA (A100, H100, RTX 4090) ni con GPUs consumer CUDA; el runtime PreonStar usa Vulkan.
- No cabe en GPUs consumer de 8-12 GB con margen para contexto largo; en BC-250 de 16 GB admite 64K+ de contexto con KV Q4_1.
- Despliegue: exclusivamente PreonStar (p36-server) con commit minimo 022569d; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 863,8 t/s y decode 77,3 t/s en BC-250 a ctx=2048 con T=3; 398,7 t/s y 43,8 t/s en modo fixed_t6.
- Vision: requiere sidecar mmproj-*.gguf externo no incluido en el paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Inkling-2-Mini-BCQ (este) | no disponible (MoE, 24 capas, 128 expertos/capa) | 64K+ en BC-250 | BCQ v1.0 | Apache-2.0 | AMD BC-250 / Vulkan (PreonStar) |
| thinkingmachines/Inkling-2-Mini (teacher) | no disponible | no disponible | safetensors (NVFP4/MXFP8/BF16) | Apache-2.0 | no disponible |
| rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini | no disponible | no disponible | safetensors + sidecar Orbit-2 | Apache-2.0 | no disponible |
| GGUF NanoPlus (Q3/IQ3/Q4, 9,8 GiB) | no disponible | no disponible | GGUF | no disponible | BC-250 (referencia del autor) |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada; el autor solo compara contra el pack GGUF NanoPlus del mismo modelo base.

## Limitaciones y advertencias

- Formato propietario BCQ v1.0: solo funciona con PreonStar (p36) en su commit 022569d o superior; no hay soporte en llama.cpp, Ollama, vLLM ni TGI.
- Hardware restringido: validado unicamente en AMD BC-250 con Vulkan; no hay datos de rendimiento en NVIDIA u otras GPUs.
- La cuantizacion Q4-Q6 introduce perdida medible frente al teacher (KLD 0,02832, acuerdo top-1 95,92 %), lo que puede degradar tareas sensibles a precision como matematicas o codigo.
- Vision no incluida: requiere un mmproj-*.gguf externo compatible con Inkling-2-Mini.
- No se documenta soporte de tool calling, function calling ni uso como agente; conviene validarlo antes de produccion.
- Cobertura multilingue declarada pero sin evaluacion detallada por idioma en la model card.
- Riesgo de alucinacion no cuantificado por el autor; no hay evaluaciones de sesgo ni de seguridad.
- El modelo tiene 73 descargas y 0 likes en el momento de la consulta: ecosistema y validacion comunitaria muy limitados.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias del runtime (PreonStar) y los sidecars externos deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Inkling-2-Mini-BCQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sidecar Adaptive-Harmonic: https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Herramienta de cuantizacion bcq-quant: https://github.com/Trecto34/bcq-quant
- Issues de bcq-quant: https://github.com/Trecto34/bcq-quant/issues
- Coleccion BCQ: https://huggingface.co/collections/Trecto/preonstar-bcq-quants-6b29915bd1307a000a8d34fe
