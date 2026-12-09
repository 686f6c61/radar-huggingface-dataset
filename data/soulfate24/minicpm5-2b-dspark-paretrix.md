# Soulfate24/MiniCPM5-2B-DSpark-Paretrix

## Resumen

MiniCPM5-2B-DSpark-Paretrix es una distribución de cuantizaciones GGUF del modelo MiniCPM5-2B de OpenBMB, publicada por el usuario Soulfate24 bajo la suite de cuantización Paretrix. No se trata de un modelo entrenado desde cero, sino de un paquete de pesos cuantizados con criterio empírico (Pareto) que busca dominar estrictamente a las cuantizaciones estándar de llama.cpp en la relación tamaño-calidad. El modelo base es un transformer denso de 2.516.756.480 parámetros (unos 2,5 mil millones) orientado a generación de texto, contexto largo, tool calling y despliegue en dispositivo (edge).

La relevancia de esta ficha radica en dos elementos: por un lado, el modelo base MiniCPM5-2B está pensado para ejecución local con ventanas de contexto largas y capacidades de agente; por otro, la suite Paretrix aplica un plan de cuantización por clase de tensor (atención, MLP, embeddings, etc.) medido contra los logits BF16, con lo que consigue reducciones de tamaño notables sin degradar la perplejidad de forma lineal. Además, el paquete incluye el módulo de borrador (draft) DSpark para decodificación especulativa, lo que permite acelerar la inferencia en GPUs de consumo.

El resultado es un conjunto de ficheros GGUF que van desde unos 1.071 MiB (Femto-21pc) hasta 2.309 MiB (Fidelity-48pc), más un draft de 217 MiB, todos bajo licencia Apache 2.0 y con soporte para llama.cpp. La información pública no detalla la arquitectura interna exacta del modelo base ni los resultados de benchmarks de razonamiento; esta ficha se limita a lo que la model card y los metadatos de Hugging Face permiten verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia MiniCPM5, base openbmb/MiniCPM5-2B); detalles internos de capas y atención no disponibles |
| Parametros totales | 2.516.756.480 (2,52 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card menciona pruebas con prefijo de 16.000 tokens y `-c 16384` |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y escalones Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo tambien declara `transformers` y safetensors para el modelo base, con un tamano total de repo de 44,6 GB |
| Modelo base | openbmb/MiniCPM5-2B y openbmb/MiniCPM5-2B-DSpark (relacion: quantized) |
| Suite de cuantizacion | Paretrix Quantization Suite (Soulfate24), motor llama.cpp / gguf-py |
| Draft especulativo | DSpark oficial cuantizado Paretrix-Balanced, 217 MiB |

## Arquitectura y entrenamiento

El modelo subyacente es MiniCPM5-2B de OpenBMB, un transformer denso de 2,52 mil millones de parámetros. La model card de esta distribución no describe la arquitectura interna (número de capas, tipo de atención, uso de RMSNorm o SwiGLU, etc.), por lo que esos detalles deben consultarse en la ficha del modelo base. Lo que sí queda documentado es el proceso de cuantización: Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor de forma aislada a cada tipo de cuantización y mide la respuesta contra los logits BF16. Con esas celdas, un problema de mochila exacto planifica cada escalón y un duelo en el régimen de veredicto (contexto 4096) decide si el plan sustituye al campeón. La suite declara 27 dominaciones estrictas de Pareto.

Los datos de entrenamiento del modelo base, según los metadatos, incluyen openbmb/Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609, lo que sugiere un pipeline con preentrenamiento en web, matemáticas y código, seguido de SFT y RL para agentes. No se especifica el número de tokens ni la composición exacta del dataset. La innovación técnica destacable de esta distribución es doble: la cuantización híbrida guiada por medición (Paretrix) y la integración del draft DSpark para decodificación especulativa, con un modo `--spec-type draft-dspark` en llama-server.

## Capacidades

- Generación de texto conversacional en inglés y chino, con plantilla de chat aplicada en todas las pruebas documentadas.
- Contexto largo: la model card reporta pruebas con prefijos de 16.000 tokens, lo que indica manejo de ventanas amplias (la longitud máxima exacta no está confirmada).
- Tool calling y function calling, según las etiquetas del repositorio (`tool-calling`).
- Capacidades de agente y razonamiento multi-paso, respaldadas por los datasets UltraData-SFT-Agent y UltraData-RL.
- Despliegue en dispositivo (edge-ai, on-device): los escalones de cuantización permiten ejecución en hardware modesto.
- Decodificación especulativa con el draft DSpark: aceleraciones de ×2,05 (KV q8_0) y ×2,52 (KV q5_1) medidas en una RTX 4060 de 8 GB.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente local en portátil o mini-PC: con el escalón Mini-30pc (1.484 MiB) el modelo cabe en equipos con 8 GB de RAM y ofrece conversación multi-turno con contexto de miles de tokens, adecuado para asistentes personales sin conexión.
- Agente de automatización con tool calling: el modelo puede invocar funciones y encadenar pasos gracias a su entrenamiento con UltraData-SFT-Agent; se integraría en un orquestador que exponga herramientas vía API y use el modelo como planificador.
- Generación de código en entornos con recursos limitados: con los escalones Quality-36pc o Compact-33pc (1.758 y 1.621 MiB) se obtiene un modelo de código ligero para autocompletado o revisión en IDE, sin depender de la nube.
- Atención al cliente en chino e inglés: la ventana de contexto larga permite mantener historiales de conversación extensos y el soporte bilingüe cubre mercados asiáticos y anglosajones.
- Servicio de inferencia de bajo coste con llama.cpp: usando `llama-server` con el draft DSpark y KV en q5_1 se logra un throughput de ~140 t/s en una RTX 4060, suficiente para un pequeño servicio interno.
- Prototipado de investigación en cuantización: los escalones Paretrix y sus métricas (PPL, KLD, RMS Δp, top-p) sirven como banco de pruebas para estudiar el impacto de la cuantización híbrida en modelos de ~2,5B.
- Despliegue en dispositivos edge con requisitos de latencia: el escalón Femto-21pc (1.071 MiB) permite ejecutar el modelo en hardware con poca memoria, a costa de una perplejidad más alta (ΔPPL +2,18).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de razonamiento (MMLU, HumanEval, GSM8K). Lo que sí aporta son métricas de calidad de cuantización medidas contra los logits BF16, en régimen de contexto 4096:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 2556 | 11,9747 | +0,0145 | 0,0015 | 1,02% | 97,8% |
| Fidelity-48pc | 2309 | 11,9815 | +0,0213 | 0,0025 | 1,29% | 97,3% |
| Precision-42pc | 2032 | 11,9826 | +0,0224 | 0,0043 | 1,70% | 96,5% |
| Q6_K-imx (stock) | 1974 | 12,0129 | +0,0526 | 0,0059 | 1,92% | 95,8% |
| Quality-36pc | 1758 | 12,0520 | +0,0918 | 0,0106 | 2,61% | 94,5% |
| Q5_K_M-imx (stock) | 1724 | 12,1174 | +0,1571 | 0,0171 | 3,41% | 93,3% |
| Compact-33pc | 1621 | 12,1503 | +0,1901 | 0,0169 | 3,38% | 93,2% |
| Mini-30pc | 1484 | 12,3077 | +0,3474 | 0,0342 | 4,77% | 90,9% |
| IQ4_XS-imx (stock) | 1358 | 12,4567 | +0,4965 | 0,0712 | 6,72% | 87,0% |
| Nano-27pc | 1348 | 12,4412 | +0,4810 | 0,0521 | 5,88% | 88,9% |
| Pico-24pc | 1210 | 12,7422 | +0,7820 | 0,0957 | 7,82% | 84,7% |
| IQ3_M-imx (stock) | 1169 | 13,9382 | +1,9779 | 0,2027 | 11,87% | 78,5% |
| Femto-21pc | 1071 | 14,1412 | +2,1810 | 0,2043 | 11,80% | 77,0% |

Rendimiento de decodificación especulativa (RTX 4060 8 GB, prefijo de 16.000 tokens, `--spec-draft-n-max 5`, media de dos barridos):

| Objetivo | Draft | Modulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| MiniCPM5-2B Mini-30pc | oficial | 217 MiB | 149,9 t/s · ×2,05 | 139,9 t/s · ×2,52 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,1 GB (Femto-21pc) y ~2,3 GB (Fidelity-48pc) solo para los pesos; hay que sumar la caché KV, que depende del contexto y del tipo de KV (q8_0 o q5_1).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para los escalones pequeños; una RTX 4060 de 8 GB es suficiente para el escalón Mini-30pc con draft y contexto de 16.000 tokens, según la medición reportada.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también en iGPU y CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (importando el GGUF), y el ecosistema transformers para los pesos safetensors del modelo base. vLLM y TGI no están documentados para estos ficheros GGUF en la información disponible.
- Latencia y throughput: 149,9 t/s con KV q8_0 y 139,9 t/s con KV q5_1 en RTX 4060 8 GB usando el draft DSpark; sin draft, el throughput no se reporta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-DSpark-Paretrix | 2,52B | no disponible (pruebas a 16k) | Apache 2.0 | GGUF | Cuantizacion hibrida Paretrix y draft DSpark |
| MiniCPM5-2B (base) | 2,52B | no disponible | Apache 2.0 | safetensors | Modelo original de OpenBMB, sin cuantizar |
| Qwen2.5-1.5B | 1,54B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar, contexto documentado |
| Llama 3.2 1B | 1,24B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Menor, contexto mayor, licencia no Apache |

La comparación con Qwen2.5-1.5B y Llama 3.2 1B es orientativa: no se dispone de benchmarks comunes en la información proporcionada, por lo que no se puede afirmar superioridad en razonamiento o código. La ventaja diferencial de esta distribución es el ecosistema de cuantización medido y el draft especulativo, no el rendimiento bruto del modelo base.

## Limitaciones y advertencias

- Solo se declaran inglés y chino; el rendimiento en castellano no está verificado y probablemente sea inferior.
- No hay benchmarks de razonamiento, matemáticas o código publicados para esta distribución; las métricas disponibles miden fidelidad de cuantización, no capacidad.
- Los escalones agresivos (Femto-21pc, Pico-24pc) degradan la perplejidad de forma notable (ΔPPL +2,18 y +0,78 respectivamente) y pueden aumentar la tasa de alucinación y errores factuales.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datasets de entrenamiento (UltraData, Ultra-FineWeb) por si imponen restricciones adicionales.
- El repositorio tiene 44,6 GB, lo que incluye todos los escalones y posiblemente los pesos safetensors; la descarga completa no es necesaria si solo se usa un GGUF.
- El soporte de decodificación especulativa requiere una build reciente de llama.cpp (se menciona b13024 con el PR #31372); versiones anteriores pueden no reconocer `--spec-type draft-dspark`.
- La información sobre la arquitectura interna y la longitud máxima de contexto del modelo base no está disponible en esta ficha; debe consultarse la model card de openbmb/MiniCPM5-2B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulfate24/MiniCPM5-2B-DSpark-Paretrix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Draft DSpark: https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset UltraData-SFT-Agent: https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609
- Dataset UltraData-RL: https://huggingface.co/datasets/openbmb/UltraData-RL-2609
