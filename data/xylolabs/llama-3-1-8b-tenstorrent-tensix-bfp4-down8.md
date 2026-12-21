# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8 es una cuantización de los pesos de meta-llama/Llama-3.1-8B publicada por Xylolabs, empaquetada específicamente para NPUs Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: es el mismo transformer de 8B parámetros de Meta, pero con los pesos almacenados como tiles Tensix y precisión block-floating-point (bfloat4_b / bfloat8_b) en lugar de bfloat16, de modo que el runtime de Tenstorrent (tt-metal, TT-NN, tt-forge) puede ejecutarlo directamente sobre silicio Tensix.

La variante BFP4 combina bfloat4_b en atención y en las proyecciones gate/up del MLP, bfloat8_b en la proyección down del MLP y bf16 en el resto. El repo ocupa 14,4 GB e incluye dos carpetas empaquetadas: `bfp4-packed/` (6,985 GB) y `bfp8-packed/` (9,535 GB). La relevancia está en que permite servir un Llama 3.1 8B en hardware Tenstorrent con pérdida de calidad medida (KL media de 0,03860 para BFP4 y 0,00095 para BFP8 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos empaquetados como tiles Tensix |
| Parametros totales | 8B (modelo base meta-llama/Llama-3.1-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP gate/up, bfloat8_b en MLP down, bf16 en el resto) y BFP8 (bfloat8_b en atencion y MLP, bf16 en el resto); empaquetado en tiles Tensix |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; desempaquetables a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (GPTQ con block floating point) de Llama-3.1-8B, no un modelo entrenado desde cero. La arquitectura subyacente es el transformer decoder-only estándar de Llama 3.1 con 8B parámetros; lo específico de esta publicación es el formato de almacenamiento: los pesos se guardan como tiles Tensix con una precisión por carpeta, usando tipos block-floating-point propietarios del stack de Tenstorrent (bfloat4_b y bfloat8_b). La cuantización se realiza con la herramienta tensix-bfp-gptq del propio autor.

No se detallan en la información disponible el número de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO (eso pertenece a la model card de Meta). Sí se documenta la calibración de la cuantización: la KL media se mide sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano (texto plano), con 0,03860 para BFP4 y 0,00095 para BFP8. El autor reporta que la decodificación greedy de 32 tokens coincide con transformers en configuraciones 1 chip, 2 chips y BFP4 4 chips, con PCC mínimo por capa >= 0,999978.

## Capacidades

- Generación de texto autoregresiva en ocho idiomas (en, de, fr, it, pt, hi, es, th), heredadas de Llama 3.1 8B.
- Razonamiento, matemáticas y generación de código: capacidades del modelo base, no modificadas por la cuantización más allá de la pérdida medida en KL.
- Soporte de tool calling / function calling: heredado de Llama 3.1, aunque no se documenta explícitamente en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base; no se documentan pruebas específicas en esta publicación.
- Ejecución nativa en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tensix-runner, tt-metal, TT-NN y tt-forge.
- Dos niveles de precisión seleccionables por carpeta: BFP4 (menor huella, mayor degradación) y BFP8 (mayor huella, degradación mínima).
- Desempaquetado a BF16 para inspección o ejecución fuera de Tenstorrent con tensix-bfp-gptq.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un Llama 3.1 8B directamente sobre NPUs Wormhole o Blackhole usando tensix-runner, sin necesidad de GPU NVIDIA; el formato empaquetado evita conversiones en tiempo de carga.
- Servicio de chat en inglés y multilingüe en entornos con restricciones de consumo energético: con BFP4 en un Blackhole p300c (límite de placa 180 W) se miden 79,8 W y 1,101 J/token en configuración de 1 chip, lo que lo hace adecuado para despliegues con presupuesto térmico o eléctrico ajustado.
- Escalado horizontal por tensor parallelism: el modelo soporta 1, 2 y 4 chips; con BFP4 a 4 chips se alcanzan 8.649,45 tokens/s en prefill (pp512) y 118,14 tokens/s en generación (tg128), útil para servir varios usuarios concurrentes en un TT-QuietBox 2.
- Evaluación de cuantización en producción: comparar BFP4 frente a BFP8 con las métricas de KL publicadas (0,03860 vs 0,00095) para decidir el equilibrio entre huella (6,985 GB vs 9,535 GB) y fidelidad al modelo original.
- Investigación en formatos block-floating-point: el repo sirve como referencia reproducible de GPTQ con bfloat4_b/bfloat8_b sobre un modelo abierto popular, con scripts de empaquetado y desempaquetado disponibles.
- Prototipado de pipelines de generación de texto en entornos de investigación con acceso a TT-QuietBox 2: la coincidencia greedy 32/32 con transformers permite validar resultados frente a la implementación de referencia en PyTorch.
- Integración en flujos de CI para verificar kernels Tensix: el autor documenta commits concretos de TT-NN (0.83.0) y comparaciones de PCC por capa, lo que facilita usar el modelo como caso de prueba de regresión de kernels.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2), p300c con límite de placa de 180 W, batch 1, decodificación trazada simple (MTP desactivado), TT-NN 0.83.0:

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.767,92 | 57,48 | 57,13 | 72,53 | 79,8 | 1,101 |
| `bfp8-packed/` | 1 | 3.594,48 | 54,05 | 46,19 | 54,03 | 84,4 | 1,564 |
| `bfp4-packed/` | 2 | 2.988,91 | 98,83 | 86,12 | 106,74 | 139,3 | 1,305 |
| `bfp8-packed/` | 2 | 4.963,78 | 88,21 | 79,77 | 92,75 | 153,8 | 1,659 |
| `bfp4-packed/` | 4 | 8.649,45 | 118,14 | 105,50 | 124,96 | 236,7 | 1,894 |
| `bfp8-packed/` | 4 | 7.014,75 | 105,97 | 91,01 | 104,39 | 224,1 | 2,147 |

Calidad de cuantización (KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Tamaño empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 6,985 | 0,03860 |
| `bfp8-packed/` | 9,535 | 0,00095 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole (probado en TT-QuietBox 2 con Blackhole p300c).
- Huella de pesos empaquetados: 6,985 GB para BFP4 y 9,535 GB para BFP8; el repo completo ocupa 14,4 GB.
- Configuraciones soportadas: 1, 2 y 4 chips en Blackhole; el autor indica coincidencia greedy 32/32 con transformers en 1 chip, 2 chips y BFP4 4 chips.
- No está pensado para GPU consumer (RTX 4090, etc.) ni para ejecución directa con llama.cpp, Ollama, vLLM o TGI: los pesos están en formato de tiles Tensix, no en GGUF ni safetensors estándar de transformers.
- Despliegue: tensix-runner (repositorio XylolabsInc/tensix-runner) con kernels Tensix; guía en Model Zoo de Xylolabs.
- Desempaquetado a BF16 con tensix-bfp-gptq para uso fuera de Tenstorrent o inspección.
- Consumo medido en Blackhole p300c: entre 79,8 W (BFP4, 1 chip) y 236,7 W (BFP4, 4 chips), con eficiencia de 1,101 a 2,147 J/token según configuración.
- Throughput medido: de 57,48 tok/s (BFP4, 1 chip, tg128) a 118,14 tok/s (BFP4, 4 chips, tg128); prefill pp512 de 2.767,92 a 8.649,45 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8 (este) | 8B | no disponible | KL 0,03860 (BFP4) / 0,00095 (BFP8); 57-118 tok/s tg128 en Blackhole | Llama 3.1 Community | Hugging Face, formato Tensix |
| meta-llama/Llama-3.1-8B (BF16 original) | 8B | 128K (según model card de Meta, no verificada aquí) | Referencia sin cuantizar | Llama 3.1 Community | Hugging Face, safetensors BF16 |
| Otras cuantizaciones de Llama-3.1-8B (GGUF, AWQ, GPTQ) | 8B | heredado del base | no disponible en esta información | Llama 3.1 Community | Hugging Face, formatos GGUF/AWQ/GPTQ |

La comparativa con cuantizaciones genéricas (GGUF, AWQ, GPTQ) no está documentada en la información proporcionada; el autor menciona "rivals" en BENCHMARKS.md, pero no se incluyen sus datos en la model card.

## Limitaciones y advertencias

- Es una cuantización: la variante BFP4 introduce una degradación medible (KL media 0,03860 frente a 0,00095 en BFP8); para tareas sensibles a la fidelidad conviene usar BFP8 o el modelo BF16 original.
- Los pesos están en formato de tiles Tensix empaquetados: no son cargables directamente con transformers, llama.cpp, vLLM, TGI ni Ollama; requieren tensix-runner y kernels Tensix, o desempaquetado previo a BF16.
- Dependencia de hardware propietario: solo ejecuta de forma nativa en NPUs Tenstorrent Wormhole/Blackhole; no hay soporte documentado para GPU NVIDIA, AMD ni CPU.
- Dependencia de versiones concretas de software: los benchmarks se midieron con TT-NN 0.83.0 y commits específicos; cambios de versión pueden alterar el rendimiento o la corrección.
- Licencia Llama 3.1 Community con Acceptable Use Policy: restricciones para uso comercial y obligaciones de atribución ("Built with Llama"); las modificaciones se documentan en NOTICE.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación: heredado del modelo base Llama 3.1 8B; no se han publicado evaluaciones específicas de alucinación para esta cuantización.
- Sesgos: heredados del modelo base; no se documentan análisis de sesgo en la información proporcionada.
- La model card no detalla la longitud de contexto efectiva tras la cuantización; debe asumirse la del modelo base hasta que el autor lo publique.
- El recuento de parámetros de Hugging Face no está verificado; el tamaño real de los pesos viene dado por las carpetas empaquetadas (6,985 GB y 9,535 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repo del modelo)
