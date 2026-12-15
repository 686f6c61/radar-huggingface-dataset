# unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-nax

## Resumen

DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-nax es un empaquetado cuantizado de tipo híbrido del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario unigilby. No es un modelo entrenado desde cero, sino un pack de cuantización en formato SiOQ (Silicon-Optimized Quantization) orientado a Apple Silicon, concretamente a un Mac con chip M5 Ultra y 256 GB de memoria unificada. Combina un tronco base residente en RAM de 150,4 GiB (cuantización CPT-I8 CurveTQ) con un compañero "caliente" de 269 GiB en NVMe en MXFP4 sin pérdida, del que se promocionan dinámicamente los expertos más usados a un pool fijo de 48 GiB en GPU.

El modelo base es un transformer MoE multimodal (image-text-to-text) de DeepSeek con 40 capas, atención MLA, expertos compartidos, torre de visión, capas MTP DSpark y proyecciones Engram. El pack resultante ocupa 450,4 GB en disco y está diseñado para ejecutarse con el runtime propietario TensorFold (tensorfold-dsv41), no con vLLM, llama.cpp ni Ollama. Su relevancia radica en demostrar que un modelo MoE de gran tamaño puede servirse en un único equipo de escritorio con 256 GB de memoria unificada manteniendo una calidad casi idéntica al modelo sin cuantizar (98,7 % de acuerdo frente a la referencia lossless en la suite oficial de 228 ítems).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención MLA, expertos compartidos, torre de visión, capas MTP DSpark y proyecciones Engram; modelo base DeepSeek-V4.1-Flash-1214 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE de 40 capas con 384 expertos por capa en el modelo base) |
| Longitud de contexto | 262 144 tokens (configuración de ejecución verificada con `--context 262144`) |
| Tipos de cuantizacion | SiOQ v0.9.3 CPT-I8 CurveTQ ROT_NONE (tronco 17,48 GiB + MoE frío 132,95 GiB a 2,00-2,50 bpw), MXFP4 4,25 bpw en el compañero caliente NVMe, BF16 en decodificación directa |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | SiOQ (`.sioq`, `.sioqhi`), librería `tensorfold`, 16 KiB alineado, layout ABI `nax` |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer MoE de 40 capas con atención MLA (Multi-head Latent Attention), expertos compartidos en todas las capas, torre de visión para entrada image-text-to-text, tres capas MTP (Multi-Token Prediction) DSpark integradas y ocho tensores de proyección Engram. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, ya que la model card del pack cuantizado no los detalla.

La innovación técnica de este pack es el esquema SiOQ DynaMoE: un tronco "lossless" de 17,48 GiB (embeddings, lm_head, atención MLA, expertos compartidos, torre de visión, capas MTP y proyecciones Engram) más 40 capas de MoE enrutado cuantizadas a 2,00 bpw (capas internas L4-L35, SQNR medido 11,38-11,41 dB) y 2,50 bpw (capas externas L0-L3 y L36-L39, SQNR 13,96-14,30 dB). El compañero NVMe `hot_mxfp4` mantiene los pesos MXFP4 originales de los 384 expertos por capa y promociona dinámicamente unos 2 708 expertos activos (~18 %) a un pool fijo de 48 GiB en GPU. El runtime usa decodificación especulativa con las capas MTP DSpark integradas, decodificación BF16 directa, prefill con MMA por bloques y tablas Engram en NVMe como compañeras.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 262 144 tokens.
- Razonamiento y matemáticas (evaluado en GSM8K con 94/100 en la suite oficial).
- Conocimiento general y MMLU (87/100 en la suite oficial).
- Comprensión de imágenes y texto (pipeline image-text-to-text, torre de visión verificada).
- Tool calling y llamadas a funciones en paralelo (verificado con 2/2 herramientas en el benchmark de visión + tool calling paralelo).
- Capacidades de agente y razonamiento multi-paso mediante las capas MTP DSpark y el modo conversacional.
- Modo de decodificación especulativa con borradores MTP (DSpark) para acelerar la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional local de largo contexto: el modelo puede mantener conversaciones multi-turno de hasta 262 144 tokens, lo que permite cargar documentos extensos (contratos, informes, bases de código) y consultarlos sin truncar. La ventana verificada de 131K tokens con NIAH en PASS respalda este uso.
- Generación y revisión de código en local: con tool calling y 67-79 tok/s en decodificación especulativa para código, es viable integrarlo en un flujo de desarrollo sobre Apple Silicon sin enviar código a la nube.
- Análisis de documentos con imágenes: la torre de visión permite procesar capturas, diagramas o páginas escaneadas junto con texto, con 1,46 s de latencia de visión medida.
- Atención al cliente automatizada en una máquina dedicada: el contexto largo y el soporte de tool calling permiten gestionar consultas con acceso a sistemas internos mediante function calling, con 150-158 tok/s agregados en concurrencia c=4.
- Razonamiento matemático y resolución de problemas: GSM8K 94/100 y decodificación DSpark de 67,4 tok/s en matemáticas lo hacen apto para asistencia técnica con cálculos.
- Investigación y experimentación con cuantización: el pack sirve como referencia reproducible de un esquema DynaMoE con métricas verificadas (SQNR, KLD, acuerdo con el modelo lossless) para estudiar el impacto de la cuantización extrema en MoE.
- Servidor de inferencia personal multi-usuario: con 150-158 tok/s agregados en c=4 y carga en 26,8 s, puede atender a un pequeño equipo desde un único Mac M5 Ultra de 256 GB.

## Benchmarks y rendimiento

Datos verificados en Apple M5 Ultra 256 GB con `TF_DSV41_DYNAMOE_HOT_GIB=48`, runtime `tensorfold-dsv41`:

| Metrica | Resultado verificado | vs 2.9bpw-nax estático |
|---|---:|---:|
| Carga en frío | 26,8 s (196,5 GiB residentes) | ~igual (27,0 s) |
| Decodificación plana c=1 | 34,2 tok/s | +6,5 % |
| Decodificación DSpark MTP c=1 (código/matemáticas/chat/quicksort) | 68,1-79,4 / 67,4 / 50,8-51,9 / 74,4 tok/s | +13 % a +20 % |
| Agregado concurrente c=4 | 150,5-158,0 tok/s | +15 % a +21 % |
| Prefill (pp2163 / pp8661) | 444,1 / 622,4 tok/s | +20 % / +23 % |
| NIAH 131K (114 062 tokens) | PASS (599,9 tok/s, 190,1 s) | +28,8 % más rápido |
| Visión + tool calling paralelo | PASS (1,46 s visión, 2/2 herramientas) | ambos PASS |
| Calidad 24 prompts vs L0 lossless | 24/24 Top-1, 23/24 exacto, KLD 0,00000 | empatado (100 % Top-1) |

Suite oficial de calidad TensorFold (228 ítems, `digest=cb6d38c977a7`):

| Pack | Global (228) | GSM8K | MMLU | Instrucciones | Contexto largo | Acuerdo vs L0 |
|---|---:|---:|---:|---:|---:|---:|
| L0-nax / L0-msimd (512 GB lossless) | 212/228 (93,0 %) | 95/100 | 89/100 | 20/20 | 8/8 | Referencia |
| 2.9bpw-nax estático (256 GB) | 209/228 (91,7 %) | 95/100 | 86/100 | 20/20 | 8/8 | 223/228 (97,8 %) |
| DynaMoE-2.1bpw-nax + 48 GiB hot (256 GB) | 209/228 (91,7 %) | 94/100 | 87/100 | 20/20 | 8/8 | 225/228 (98,7 %) |

## Requisitos de hardware

- Objetivo principal: Apple M5 Ultra con 256 GB de memoria unificada (rango soportado 192-512 GB), layout ABI `nax`, alineación de 16 KiB.
- Huella en RAM cableada: 196,5 GiB con pool caliente de 48 GiB; ~180 GiB con `TF_DSV41_DYNAMOE_HOT_GIB=32`; ~150 GiB con `TF_DSV41_DYNAMOE_MODE=off`.
- Espacio en disco: 450,4 GB (repo), más 188,834 GiB adicionales para las tablas Engram compañeras en NVMe.
- Ajuste previo: `sudo sysctl iogpu.wired_limit_mb=249036` para permitir cablear ~211 GiB en un Mac de 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el formato SiOQ y el runtime TensorFold están orientados a Apple Silicon/Metal.
- Despliegue: exclusivamente con `tensorfold-dsv41` (repo `gilby/TensorFold`, rama `sioq`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (34,2 tok/s planos c=1, hasta 79,4 tok/s con DSpark MTP, 150-158 tok/s agregados en c=4, prefill 444-622 tok/s).

## Comparativa con modelos similares

| Modelo | Tamano / cuantizacion | Contexto | Calidad suite 228 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (DynaMoE-2.1bpw-nax + 48 GiB hot) | 150,4 GiB frío + 48 GiB pool (196,5 GiB residentes) + 269 GiB NVMe | 262 144 | 209/228 (91,7 %), acuerdo 98,7 % vs L0 | MIT | Hugging Face, runtime TensorFold |
| SiOQ-2.9bpw-nax estático | 195 GiB en disco, sin compañero NVMe | 262 144 | 209/228 (91,7 %), acuerdo 97,8 % vs L0 | MIT | Hugging Face, runtime TensorFold |
| L0-nax / L0-msimd lossless | 512 GB (requiere Mac de 512 GB) | 262 144 | 212/228 (93,0 %) | MIT | Hugging Face, runtime TensorFold |

No se dispone de comparación con modelos de otras familias (Llama, Qwen, Mistral) en la información proporcionada.

## Limitaciones y advertencias

- Requiere hardware muy específico: Apple M5 Ultra con 192-512 GB de memoria unificada y runtime propietario TensorFold; no es ejecutable en GPU NVIDIA ni con herramientas estándar de inferencia.
- La cuantización a 2,00-2,50 bpw en las capas MoE introduce pérdida medible (SQNR 11,38-14,30 dB), aunque el acuerdo global con el modelo lossless es del 98,7 %.
- El rendimiento depende del modo DynaMoE y del tamaño del pool caliente; desactivarlo (`TF_DSV41_DYNAMOE_MODE=off`) reduce la huella a ~150 GiB pero degrada el throughput.
- Las tablas Engram compañeras (188,834 GiB) son necesarias para el rendimiento verificado y deben residir en NVMe.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe fuera del inglés sin verificación.
- Licencia MIT del pack; la licencia del modelo base DeepSeek-V4.1-Flash-1214 debe consultarse por separado antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria independiente.
- El repositorio ocupa 450,4 GB, lo que exige almacenamiento NVMe amplio además de la RAM.

## Enlaces

- Hugging Face del pack: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-nax
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Tablas Engram compañeras: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-engram
- Alternativa estática 2.9bpw: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-nax
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
