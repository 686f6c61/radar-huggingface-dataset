# SergiioB/Glimpse-Qwen4-35B-A3B

## Resumen

Glimpse v1 (Qwen4-35B-A3B) es un modelo borrador de decodificación especulativa (*speculative drafter*) desarrollado por SergiioB y alineado con EXL3, diseñado para acelerar la inferencia de Qwen/Qwen4-35B-A3B sobre GPUs Intel Arc (arquitectura Xe2 Battlemage). No es un modelo generativo autónomo, sino un componente auxiliar que propone tokens candidatos que el modelo base verifica, reduciendo la latencia por token sin alterar la distribución de salida.

El modelo emplea un backbone cuantizado W4A16 (g128) con QAT junto a un micro-decodificador causal AR32 en RAM del host (sin VRAM), un anillo de copia de sufijos con hash de 16K en O(1) y un mapa de vocabulario multilingüe de 65K alineado a bloques de 16 filas. Su rasgo diferencial es la paridad exacta con la decodificación greedy serial (ndiff = 0), lo que permite acelerar sin pérdida de calidad.

Es relevante ahora porque demuestra que la decodificación especulativa puede llevarse a GPUs consumer y de gama profesional baja (10-16 GB) de Intel Arc, un segmento históricamente desatendido, con ganancias de hasta 2,18× frente a EXL3 sin borrador y hasta un 27,4% en dominios de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador especulativo (drafter) sobre backbone W4A16 g128 con micro-decodificador causal AR32 (gru_attn_v1, top_k=64) |
| Parametros totales | 397.869.712 (según metadatos del Hub) |
| Parametros activos | No disponible (el modelo base Qwen4-35B-A3B es MoE, pero el drafter no detalla su configuración de activación) |
| Longitud de contexto | Hasta 1M en el modelo base; el drafter escala probado de 4,9K a 156,9K |
| Tipos de cuantizacion | W4A16 (g128) con QAT en el backbone; EXL3 4.17bpw en el modelo base objetivo |
| Idiomas soportados | en, es, zh, fr, de, ja, pt, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB) |

## Arquitectura y entrenamiento

Glimpse v1 es un borrador especulativo que se apoya en un backbone cuantizado W4A16 (grupo 128) entrenado con cuantización consciente del entrenamiento (QAT). A ello se suma un micro-decodificador causal AR32 residente en RAM del host (sin consumo de VRAM), con atención tipo GRU (gru_attn_v1) y top_k=64, además de un anillo de copia de sufijos con hash de 16K en tiempo O(1), una puerta de inyección (inj_gate) y embeddings de posición por slot (slot_pos_embed). El resultado es una reducción de aproximadamente el 60% en la huella de pesos del drafter respecto a la configuración por defecto.

El entrenamiento se realizó sobre trayectorias 100% on-policy generadas por Qwen4-35B-A3B EXL3 4.17bpw, cubriendo 7 dominios en inglés y 7 idiomas (ES, ZH, FR, DE, JA, PT, KO). El mapa de vocabulario dflash_vocab_map.i32 usa 4.096 bloques contiguos de 16 filas (amplificación de lectura 1,00× y cero filas desperdiciadas), lo que eleva la cobertura estática de CJK del menos del 58% al 84,5-85,2%. La cabeza LM es adaptativa al hardware: selecciona compact-int8-inplace en tarjetas con 22 GiB o más residentes y en --tp 2, y mantiene target-exl3 con cero VRAM extra en tarjetas de 10-16 GB con MoE descargado. No se detalla el número total de tokens de entrenamiento ni si se empleó RLHF o DPO.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen4-35B-A3B, con paridad exacta (ndiff = 0) frente a decodificación greedy serial.
- Aceleración en dominios de código, prosa, refactorización, matemáticas, razonamiento (etiquetas think), edición de código y llamadas a herramientas con salida JSON.
- Soporte multilingüe en 8 idiomas (en, es, zh, fr, de, ja, pt, ko), con cobertura CJK mejorada.
- Compatibilidad con decodificación greedy y con muestreo real (T=1.0, top_p=0.95, top_k=20).
- Funcionamiento en concurrencia (C=1 hasta C=8) y en configuración multi-GPU con tensor parallelism (--tp 2).
- Compatibilidad hacia atrás con XeBit4.9.
- Integración nativa con el motor xe-serve (C++20, Level-Zero) para GPUs Intel Arc Xe2.

## Casos de uso

- Servicio de inferencia de baja latencia en GPUs Intel Arc: usar Glimpse v1 como drafter en xe-serve para reducir el tiempo por token en tarjetas de 10-16 GB (Arc B570, B580, Pro B50), donde la alternativa sin drafter rinde entre 82 y 106 tok/s.
- Generación de código en producción: el dominio code alcanza 264,07 tok/s en 1× Arc Pro B70, un 27,4% más que el drafter estándar, lo que lo hace adecuado para asistentes de autocompletado y edición de código.
- Razonamiento multi-paso con etiquetas think: el dominio think rinde 257,12 tok/s (+5,1% frente al drafter estándar), útil en pipelines de agentes que encadenan razonamiento y acción.
- Atención al cliente multilingüe: con 196,98 tok/s de media en 7 idiomas y cobertura CJK del 84,5-85,2%, es adecuado para chats multi-turno en español, chino, japonés, coreano, francés, alemán y portugués.
- Despliegue en infraestructura de bajo presupuesto: en Arc B570 de 10 GB (simulación de límite de VRAM en B70 con 9,2 GiB) alcanza 108,0 tok/s, un 22,2% más que el drafter estándar, permitiendo servir Qwen4-35B-A3B en hardware económico.
- Servicio con alta concurrencia: en C=8 sobre 1× Arc Pro B70 logra 417,5 tok/s, superando incluso a 2× B70 con EXL3 sin borrador (401,3 tok/s), lo que lo hace apto para servidores multiusuario.
- Escalado con tensor parallelism: en 2× Arc Pro B70 (--tp 2) alcanza 374,9 tok/s en C=1, un 9,9% más que el drafter estándar, para cargas que requieren mayor throughput por petición.
- Contextos largos: probado de 4,9K a 156,9K tokens con --kv-quant int8, adecuado para análisis de documentos extensos y repositorios de código.

## Benchmarks y rendimiento

Los datos publicados miden throughput de decodificación especulativa (tok/s) con muestreo real (T=1.0, top_p=0.95, top_k=20) sobre Qwen4-35B-A3B EXL3 4.17bpw. No se publican resultados de benchmarks de calidad tipo MMLU o HumanEval.

| Hardware / carga | Plain EXL3 | Stock DFlash-2 | Glimpse v1 | vs Stock DFlash-2 |
|---|---:|---:|---:|---:|
| 1× Arc Pro B70 (32 GB), EN 7 dominios, C=1 | 126,32 | 253,75 | 275,95 | +8,7% |
| 1× Arc Pro B70, 7 idiomas, C=1 | 126,53 | 190,70 | 196,98 | +3,3% |
| 1× Arc Pro B70, C=2 | 178,8 | 268,2 | 280,1 | +4,4% |
| 1× Arc Pro B70, C=4 | 269,1 | 320,8 | 323,1 | +0,7% |
| 1× Arc Pro B70, C=8 | 368,3 | 391,7 | 417,5 | +6,6% |
| 2× Arc Pro B70 (--tp 2), C=1 | 153,7 | 341,2 | 374,9 | +9,9% |
| Arc B570 10 GB (sim. VRAM, 9,2 GiB), C=1 | 82,5 | 88,4 | 108,0 | +22,2% |
| Arc B580 12 GB (sim. VRAM, 11,2 GiB), C=1 | 94,8 | 126,4 | 151,6 | +19,9% |
| Arc Pro B50 16 GB (sim. VRAM, 15,0 GiB), C=1 / C=2 | 106,1 / 148,2 | 190,4 / 180,6 | 197,9 / 206,3 | +3,9% / +14,2% |
| Arc Pro B60 24 GB (sim. VRAM, 22,8 GiB), C=1 / C=4 | 125,6 / 267,4 | 292,9 / 327,4 | 306,6 / 342,1 | +4,7% / +4,5% |

Desglose por dominio en 1× Arc Pro B70 (C=1):

| Dominio | Plain EXL3 | Stock DFlash-2 | Glimpse v1 | vs Stock DFlash-2 |
|---|---:|---:|---:|---:|
| code | 126,54 | 207,34 | 264,07 | +27,4% |
| prose | 126,46 | 163,85 | 184,65 | +12,7% |
| refactor | 125,98 | 236,53 | 258,81 | +9,4% |
| math | 126,36 | 311,69 | 335,63 | +7,7% |
| think | 126,31 | 244,61 | 257,12 | +5,1% |
| code_edit | 126,11 | 315,42 | 329,42 | +4,4% |
| json_tools | 126,43 | 296,80 | 301,94 | +1,7% |

Desglose multilingüe en 1× Arc Pro B70 (C=1):

| Idioma | Plain EXL3 | Stock DFlash-2 | Glimpse v1 | vs Stock DFlash-2 |
|---|---:|---:|---:|---:|
| ja | 126,19 | 186,42 | 207,60 | +11,4% |
| zh | 126,80 | 189,02 | 199,47 | +5,5% |
| ko | 126,55 | 183,09 | 191,61 | +4,7% |
| pt | 126,48 | 204,62 | 211,20 | +3,2% |
| de | 126,26 | 180,47 | 183,57 | +1,7% |
| es | 126,75 | 199,85 | 196,70 | -1,6% |
| fr | 126,66 | 191,44 | 188,70 | -1,4% |

## Requisitos de hardware

- VRAM estimada: el drafter pesa 0,8 GB en disco; el micro-decodificador AR32 reside en RAM del host (cero VRAM). La VRAM total la determina el modelo base Qwen4-35B-A3B EXL3 4.17bpw, con configuraciones probadas desde 9,2 GiB (Arc B570 10 GB) hasta 32 GB (Arc Pro B70).
- GPUs recomendadas: Intel Arc B570 (10 GB), B580 (12 GB), Pro B50 (16 GB), Pro B60 (24 GB), Pro B70 (32 GB), y configuraciones multi-GPU con --tp 2. Los kernels Level-Zero Xe2 (Battlemage) con 0-spill son específicos para estas tarjetas.
- Cabe en GPU consumer: sí, en Arc B570 de 10 GB y B580 de 12 GB con el modelo base cuantizado a EXL3 4.17bpw y MoE descargado.
- Opciones de despliegue: motor xe-serve (C++20, Level-Zero), versión v0.15.0 o superior para la cabeza LM adaptativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 108,0 tok/s en B570 (sim. 9,2 GiB), 151,6 tok/s en B580 (sim. 11,2 GiB), 197,9 tok/s en Pro B50 (sim. 15,0 GiB), 306,6 tok/s en Pro B60 (sim. 22,8 GiB) y 275,95 tok/s en Pro B70 (EN, C=1); hasta 417,5 tok/s en C=8 y 374,9 tok/s con --tp 2.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (1× B70, C=1, EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Glimpse v1 (Qwen4-35B-A3B) | Drafter especulativo | 397,9 M | Hasta 1M (base) | 275,95 tok/s | apache-2.0 | Hugging Face |
| Stock DFlash-2 (RadixArk/Qwen4-35B-A3B-Dflash2) | Drafter especulativo | No disponible | No disponible | 253,75 tok/s | No disponible | Hugging Face |
| Plain EXL3 (sin drafter) | Modelo base cuantizado | No disponible | No disponible | 126,32 tok/s | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere Qwen4-35B-A3B como modelo objetivo y el motor xe-serve para funcionar; no puede usarse con vLLM, llama.cpp u otros motores estándar.
- Dependencia de hardware: los kernels Level-Zero Xe2 están optimizados para GPUs Intel Arc Battlemage; no hay soporte documentado para NVIDIA, AMD ni CPU.
- Los datos de tarjetas de 10-16 GB (B570, B580, Pro B50, Pro B60) son simulaciones de límite de VRAM sobre Arc Pro B70, no mediciones en hardware real.
- En español y francés el rendimiento es ligeramente inferior al drafter estándar (-1,6% y -1,4% respectivamente), por lo que la ganancia multilingüe no es uniforme.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K); la paridad ndiff = 0 solo se verifica en decodificación greedy, no en muestreo estocástico.
- El modelo tiene 127 descargas y 0 likes, con creación y actualización en diciembre de 2026; el ecosistema y la validación comunitaria son muy limitados.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni número de tokens, lo que dificulta evaluar riesgos de alucinación o sesgo.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y el drafter de referencia RadixArk tienen condiciones propias que deben verificarse por separado.
- La ventana de contexto de 512K-1M obliga a usar la cabeza LM en modo target-exl3 con cero VRAM extra, lo que puede limitar el throughput en comparación con contextos más cortos.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Glimpse-Qwen4-35B-A3B
- Motor xe-serve (GitHub): https://github.com/SergiioB/xe-serve
- Guía de entrenamiento: TRAINING-GUIDE.md (en el repo del modelo y en xe-serve/docs/GLIMPSE-TRAINING-GUIDE.md)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
