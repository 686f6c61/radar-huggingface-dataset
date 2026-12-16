# ToxGl/ToxSB-Gen3-v1.0

## Resumen

ToxSB Gen3 v1.0 es un modelo multimodal de tipo image-text-to-text especializado en generacion de frontend y Vision UI, desarrollado por ToxGl. Se construye de forma secuencial sobre el tronco congelado de Qwen/Qwen3.5-4B, preservando de forma bit-exacta los tensores de texto (426/426) y vision (297/297) de las generaciones anteriores, lo que el autor denomina "zero-forgetting". El resultado es un modelo de arquitectura MoE modular con 7.947.272.944 parametros totales y entre ~4.5B y ~6.5B activos, con capacidades de codigo y vision.

Su relevancia actual radica en que aborda una tarea concreta y muy demandada en desarrollo web: convertir capturas de pantalla en interfaces funcionales y accesibles. El modelo declara mejoras sustanciales frente a su base congelada en benchmarks especificos de Screenshot-to-UI, Frontend Anti-Slop y WCAG Accessibility, manteniendo el rendimiento general de vision y codigo. Se distribuye bajo licencia Apache 2.0 y soporta ingles y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE modular sobre tronco Qwen3.5-4B congelado (transformers, custom_code) |
| Parametros totales | 7.947.272.944 (~7.95B) |
| Parametros activos | ~4.5B–6.5B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4, int4_g32, int4_mixed, int8, bf16, nf4 (legacy GPU) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE modular construida sobre el tronco de Qwen/Qwen3.5-4B, que permanece congelado de forma bit-exacta (SHA-256 verificado sobre 426/426 tensores de texto y 297/297 de vision, mas los tensores de las generaciones 1 y 2). Sobre esa base se anaden modulos de enrutamiento personalizados que aportan las capacidades de generacion de frontend y Vision UI, elevando el total a ~7.95B de parametros con ~4.5B–6.5B activos por token.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es el enfoque de "zero-forgetting": al congelar criptograficamente el tronco base y las generaciones previas, el modelo conserva el rendimiento general de Qwen3.5-4B (vision y codigo) mientras incorpora las nuevas capacidades de frontend. El autor publica un script de verificacion de integridad (`verify/verify_integrity.py`) para comprobar la preservacion bit-exacta de los tensores.

## Capacidades

- Generacion de texto y razonamiento general, heredados del tronco Qwen3.5-4B.
- Generacion de codigo, con enfasis en HTML, CSS, Tailwind y frontend semantico.
- Vision multimodal: interpretacion de capturas de pantalla y generacion de interfaz a partir de imagenes (Screenshot-to-UI).
- Capacidades de Vision UI y auditoria de accesibilidad (WCAG) y anti-slop de frontend.
- Modo de razonamiento activable mediante `enable_thinking=True` en la plantilla de chat (etiquetas think).
- Soporte multilingue limitado a ingles y ruso.
- Integracion con harnesses de agentes (Hermes, OpenCode, Cline, Roo, Continue, Aider) mediante servidor OpenAI local.
- Capacidad de cuantizacion automatica segun VRAM disponible (`--quant auto`).

## Casos de uso

- Conversion de capturas de pantalla a interfaces: el modelo transforma una imagen de diseno en HTML y Tailwind CSS funcional, con un 95.8% de exito en el benchmark Screenshot-to-UI (24 casos), lo que lo hace adecuado para prototipado rapido desde mockups.
- Generacion de frontend accesible en produccion: gracias a su auditoria WCAG (51.0% frente al 36.5% de la base) puede generar componentes con navegacion por teclado y atributos ARIA, integrable en pipelines de revision de accesibilidad.
- Asistente de codigo en IDE: se integra con harnesses como Aider, Cline o Continue mediante un servidor OpenAI local (`toxsb serve gen3`), ofreciendo autocompletado y generacion de componentes en el flujo de desarrollo.
- Auditoria anti-slop de interfaz: el modelo puede evaluar y corregir interfaces generadas por otros sistemas, reduciendo patrones de diseno genericos (62.5% en Frontend Anti-Slop frente al 51.0% de la base).
- Despliegue en equipos con GPU consumer: con cuantizacion int4 ocupa ~5.7 GB y alcanza 86.5–97.8+ tok/s en una RTX 3080 10GB, lo que permite ejecucion local en portatiles con 6 GB de VRAM (3060, 4050 Laptop).
- Generacion de codigo multilingue (en/ru): adecuado para equipos que trabajan en ingles o ruso y necesitan asistencia de codigo con contexto visual.
- Agente multimodal de automatizacion de UI: combinando vision y generacion de codigo, puede participar en flujos de multi-step reasoning para reconstruir o migrar interfaces a partir de capturas.

## Benchmarks y rendimiento

Resultados publicados por el autor en Pure BF16, comparados con el tronco congelado Qwen/Qwen3.5-4B:

| Benchmark | Qwen3.5-4B | ToxSB Gen3 v1.0 | Delta / notas |
|---|---:|---:|---|
| Screenshot-to-UI (24) | 14/24 (58.3%) | 23/24 (95.8%) | +9 / -0 (p = 0.0039) |
| Frontend Anti-Slop (Playwright) | 51.0% | 62.5% | +16 / -5 (p = 0.0266) |
| WCAG Accessibility (Playwright DOM) | 36.5% | 51.0% | +20 / -6 (p = 0.0094) |
| General Vision 40 (VQA guard) | 40/40 (100.0%) | 40/40 (100.0%) | 0% de olvido multimodal |
| HumanEval+ (4096t) | 136/164 | 141/164 (86.0%) | sin olvido de generaciones previas |
| McEval-C (4096t) | 22/50 | 31/50 (62.0%) | sin olvido de generaciones previas |

Los logs por tarea estan publicados en el repositorio GitHub del autor (carpeta `benchmarks/`).

## Requisitos de hardware

- VRAM estimada segun cuantizacion (pesos de Gen 3):
  - int4 (g64 + INT8 lm_head): ~5.7 GB (con `--quant-vision`: ~5.1 GB).
  - int4_g32: ~6.1 GB.
  - int4_mixed (trunk INT8 + routed INT4 g64 + INT8 lm_head): ~6.7 GB.
  - int8 (W8A16 + BF16 lm_head y vision): ~9.3 GB.
  - bf16 (lossless): ~15.9 GB.
- GPU recomendadas por clase de VRAM:
  - 6 GB: RTX 3060, RTX 4050 Laptop (modo int4).
  - 8 GB: RTX 3070, RTX 4060 8G (modo int4_g32).
  - 10–12 GB: RTX 3080 10G, RTX 3060 12G, RTX 4070 12G (modo int4_mixed).
  - 16 GB: RTX 4060 Ti 16G, RTX 4080, RTX 5080 (modo int8).
  - 24+ GB: RTX 3090, RTX 4090, RTX 5090, A100 (bf16).
- Cabe en GPU consumer: si, desde 6 GB de VRAM con cuantizacion int4.
- Opciones de despliegue: `toxsb serve gen3` (servidor OpenAI local con auto-deteccion de VRAM), `transformers` con `trust_remote_code=True`. No compatible con GGUF, llama.cpp ni Ollama por los modulos de enrutamiento personalizados.
- Latencia y throughput de referencia (RTX 3080 10GB, Windows nativo, HTTP SSE, medido sobre Gen 4; Gen 3 igual o mas rapido): 86.5–97.8+ tok/s en int4, ~80–90+ tok/s en int4_g32, 70.3–75.2+ tok/s en int4_mixed, ~55–75+ tok/s en int8.
- GPUs legacy (sm < 8.0, RTX 20xx): requieren `pip install 'toxsb[legacy-gpu]'` para habilitar `--quant nf4` (~5.7 GB).
- Plataformas: verificado fisicamente en NVIDIA CUDA (Windows nativo sin WSL y Linux). AMD ROCm y Apple Silicon MPS marcados como experimentales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToxSB Gen3 v1.0 | ~7.95B totales / ~4.5B–6.5B activos | no disponible | Frontend + Vision UI multimodal | Apache 2.0 | Hugging Face, pip `toxsb` |
| Qwen/Qwen3.5-4B (base) | ~4B (tronco) | no disponible | Multimodal general | no disponible en la info | Hugging Face |
| ToxSB Gen 1–2 / Gen 4 | 5.34B–9.08B (familia) | no disponible | Variantes de la misma familia | Apache 2.0 | Hugging Face (ToxGl) |

La comparativa con alternativas externas de la misma categoria (modelos de generacion de frontend desde imagen) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Techo de conocimiento general: al estar el tronco congelado, el conocimiento general no relacionado con codigo iguala al de Qwen/Qwen3.5-4B; no se espera mejora en conocimiento general.
- Formato de ejecucion: los modulos de enrutamiento personalizados no son compatibles con GGUF, llama.cpp ni Ollama; es obligatorio usar `toxsb serve` o `transformers` con `trust_remote_code=True`.
- Alcance de plataformas: verificado solo en NVIDIA CUDA (Windows nativo y Linux); AMD ROCm y Apple Silicon MPS son experimentales.
- Idiomas limitados a ingles y ruso; no se declara soporte para castellano ni otros idiomas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de codigo y texto, aplica el riesgo habitual.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no obstante, el modelo depende del tronco Qwen/Qwen3.5-4B, cuyos terminos deben verificarse por separado.
- Longitud de contexto: no disponible; condiciona el uso en tareas de contexto muy largo.
- El modelo es de reciente publicacion (36 descargas, 0 likes en el momento de la consulta), por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/ToxGl/ToxSB-Gen3-v1.0
- Repositorio GitHub (motor de inferencia, benchmarks y script de verificacion): https://github.com/ToxGL/toxsb
- Logs de benchmarks: https://github.com/ToxGL/toxsb/tree/main/benchmarks
- Familia de modelos ToxSB (Gen 1–Gen 4): https://huggingface.co/ToxGl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
