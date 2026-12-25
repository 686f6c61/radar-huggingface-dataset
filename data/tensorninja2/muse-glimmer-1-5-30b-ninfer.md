# tensorninja2/Muse-Glimmer-1.5-30B-NInfer

## Resumen
Muse-Glimmer-1.5-30B-NInfer es un artefacto de inferencia cuantizado a 4 bits derivado del checkpoint Muse-Glimmer-1.5-30B de Meta, empaquetado en el formato nativo `.ninfer` por el proyecto NInfer-4090. El modelo original es un transformer denso de 52 capas orientado a tareas multimodales (image-text-to-text), conversacionales y de codigo. El repo lo convierte, sin perdida de bits, al formato que consumen los kernels C++/CUDA de NInfer.

El resultado es un archivo unico de 16,58 GiB que combina tres regiones: los pesos del modelo de texto con tokenizador, el asistente DFlash-2 (especulativo) y el encoder de vision de 50 capas. El artefacto solo funciona con NInfer-4090 en Linux, CUDA 12.8+ y una RTX 4090 (sm_89), y no es utilizable desde Transformers, llama.cpp, vLLM ni como GGUF.

Es relevante porque demuestra una ruta completa de despliegue de un modelo de 30B en 4 bits sobre una GPU de consumo (RTX 4090, 24 GB), alcanzando hasta 175,6 tok/s en un solo stream con decodificacion especulativa y mas de 1.000 tok/s agregados en 8 streams. La licencia es Apache 2.0 y la descarga esta disponible en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas (atencion hibrida: 3 de cada 4 capas con sliding window de 2.048 tokens + RoPE; 1 de cada 4 con atencion global sin codificacion posicional). Encoder de percepcion de 50 capas para imagen y video |
| Parametros totales | ~30.000 millones (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens en configuracion multisesion (8 permisos concurrentes). Hasta 1.048.576 tokens con `--max-context 1048576 --kv-capacity 1048576 --max-concurrency 1` |
| Tipos de cuantizacion | Pesos 4-bit grupo-256 con escala FP16 y offset fraccional (Q4G256_F16SO) en texto y asistente; vision con Q4G32_F16SM (4-bit grupo-32) y W8G32_F16S (8-bit grupo-32); KV cache `fq4g32` (4-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato nativo de NInfer, container version 2). No utilizable como safetensors, GGUF ni checkpoint de Transformers |

## Arquitectura y entrenamiento
Muse-Glimmer-1.5-30B es un modelo denso de 52 capas que Meta entreno con cuantizacion nativa a 4 bits: pesos en 4 bits, activaciones de 8 bits por token y KV cache global en 4 bits durante el bucle de inferencia. La atencion es hibrida: tres de cada cuatro capas aplican sliding-window de 2.048 tokens con RoPE, mientras que la cuarta capa atiende sobre el contexto completo y sin codificacion posicional. El encoder de percepcion (vision) tiene 50 capas y procesa tanto imagen como video; su peso en el artefacto es de 1,54 GiB.

El repo no modifica los pesos: la conversion `muse_glimmer_1_5_30b-exact-v1` solo repaqueta las matrices cuantizadas en el layout de tiles que leen los kernels de NInfer, y el verificador decodifica cada objeto al tensor original y lo compara bit a bit. El artefacto incluye tambien el asistente DFlash-2 (81 objetos, 1,63 GiB), un modelo auxiliar de decodificacion especulativa con contexto fijo de 2.048 posiciones que se usa con la flag `--spec dflash` y `--draft-tokens` de 1 a 15. Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan descritos en la informacion disponible.

## Capacidades
- Generacion de texto multimodal: pipeline `image-text-to-text`, acepta entradas de imagen y video junto con texto.
- Conversacion multi-turno, con plantilla de chat y archivos de generacion/procesador incluidos en el artefacto.
- Razonamiento y codigo, segun se deduce de los workloads medidos (prefill sobre codigo y documentacion, decodificacion con "thinking on").
- Modo "thinking" disponible en las mediciones de DFlash-2.
- Decodificacion especulativa mediante el asistente DFlash-2 embebido.
- Contexto muy largo: hasta 1.048.576 tokens en una sola sesion.
- Multilingue: no disponible (no se especifican idiomas en la info proporcionada).
- Tool calling / function calling: no disponible (no documentado).
- Capacidades de agente: no disponibles (no documentadas).

## Casos de uso
- **Asistente conversacional multimodal en local**: el modelo acepta imagen y texto y permite sesiones de chat multi-turno con ventana de hasta 262.144 tokens en 8 lanes concurrentes sobre una sola RTX 4090. Apropiado por la combinacion de vision y contexto largo en un unico archivo.
- **Analisis de video y documentos extensos**: la ventana de hasta 1.048.576 tokens en modo sesion unica permite pasar videos y documentos completos sin troceado, usando el encoder de vision de 50 capas.
- **Generacion de codigo asistida en estacion de trabajo**: con 175,6 tok/s en un stream con DFlash-2 y 685 tok/s en 4 streams, encaja en un flujo de copiloto de codigo local.
- **Procesado por lotes de repositorios y documentacion**: el prefill medido de 1.199 tok/s sobre 1.038.436 tokens de fuente y documentacion permite indexar o resumir repositorios completos en una sola pasada.
- **Servidor multiusuario de bajas emisiones**: `ninfer-serve` anuncia el modelo como `muse-glimmer-1.5-30b` con API HTTP; 8 streams con DFlash-2 dan 1.085,6 tok/s agregados, util para un equipo pequeno compartiendo una unica GPU.
- **Prototipado de pipelines multimodales en entornos con presupuesto**: al caber en una RTX 4090 con 16,58 GiB de pesos y licencia Apache 2.0, permite validar integraciones de vision+texto sin GPUs de centro de datos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de velocidad medidas en una RTX 4090 a 480 W con KV `fq4g32` y CUDA Graphs activadas:

| Workload | Resultado |
|---|---:|
| Prefill, 4.096 / 32.768 tokens de codigo | 7.880 / 6.720 tok/s |
| Prefill, 1.038.436 tokens de codigo y documentacion | 1.199 tok/s |
| Decode, 1 stream, greedy, sin drafter | 60,3 tok/s |
| Decode, 1 stream, DFlash-2 con 15 draft tokens | 175,6 tok/s |
| Decode, 4 streams, DFlash-2 con 15 draft tokens | 684,9 tok/s |
| Decode, 8 streams, sin drafter / DFlash-2 con 7 draft tokens | 457,7 / 1.085,6 tok/s |
| Decode a ~1,04M posiciones, sin drafter | 46,7 tok/s |

## Requisitos de hardware
- **WRAM/VRAM**: el artefacto ocupa 16,58 GiB en disco; en GPU se cargan 15,02 GiB de tensores (13,38 de texto + 1,63 de asistente + 1,54 de vision, esta ultima puede fijarse en memoria host con Vision dinamico). Ademas requiere ~2,2 GiB de RAM de host libre (tabla de tokens de 0,65 GiB en memoria mapeada y, opcionalmente, el encoder de vision de 1,54 GiB).
- **GPU recomendada**: NVIDIA GeForce RTX 4090 (sm_89), unica arquitectura soportada por NInfer-4090. No se documentan otras GPUs.
- **Consumer GPU**: si, cabe en una RTX 4090 de 24 GB; no se indica compatibilidad con otras consumer (3090, 4080, etc.).
- **Entorno**: Linux 64-bit, CUDA Toolkit 12.8 o superior, NInfer-4090 compilado desde fuente (build por defecto incluye este modelo).
- **Opciones de despliegue**: `ninfer-serve` (binario C++), o imagen Docker `ghcr.io/tensorninja/ninfer-4090:latest` montando el archivo y con `NINFER_FETCH=0`. No hay soporte para vLLM, llama.cpp, Ollama, TGI ni Transformers.
- **Latencia y throughput**: ver tabla de benchmarks (60,3 tok/s base en un stream; 175,6 con DFlash-2; ~1.085,6 tok/s con 8 streams y 7 draft tokens).
- **Flags relevantes**: `--max-context 262144 --max-concurrency 8 --kv-capacity auto --spec dflash --draft-tokens 7` (por defecto); `--draft-tokens` acepta 1-15; 15 recomendado para 1-4 lanes, 7 para 8; `--vision` activo por defecto (Vision dinamico).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Formato / despliegue | Licencia | Observaciones |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NInfer (este) | Denso 30B, 4-bit QAT | Hasta 1.048.576 | `.ninfer` + NInfer-4090 | Apache 2.0 | Solo RTX 4090, solo Linux/CUDA 12.8+ |
| Muse-Glimmer-1.5-30B-INT4 (base) | Denso 30B, 4-bit | No disponible | Checkpoint de Meta | Apache 2.0 (repo derivado) | Es la fuente de la conversion; no es un formato de inferencia directo |
| Muse-Glimmer-1.5-30B (BF16 si existe) | Denso 30B | No disponible | No disponible | No disponible | No aparece en la info; se asume el modelo sin cuantizar como base |
| Otros modelos 30B densos de la competencia | No disponible | No disponible | No disponible | No disponible | No hay datos comparables en la informacion proporcionada |

No se dispone de resultados de benchmarks para comparar rendimiento frente a modelos similares.

## Limitaciones y advertencias
- **Compatibilidad muy restringida**: el archivo `.ninfer` solo funciona con NInfer-4090 en Linux 64-bit, CUDA 12.8+ y RTX 4090 (`sm_89`). No es convertible a GGUF, Safetensors ni formato de Transformers.
- **No es un checkpoint estandar**: `inference: false` en la tarjeta; no cargable con `AutoModel`, no hay pesos publicados en otros formatos en este repo.
- **Idiomas no documentados**: no se listan idiomas soportados; el comportamiento multilingue no esta garantizado.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base (Meta) y el asistente DFlash-2 pueden tener condiciones adicionales; conviene revisar la model card original de `meta-models/Muse-Glimmer-1.5-30B` antes de despliegue comercial.
- **Sesgos y alucinacion**: no hay informacion sobre evaluaciones de sesgo, toxicidad ni tasa de alucinacion. Al ser 4-bit con QAT, es previsible cierta degradacion frente al modelo sin cuantizar, pero no hay mediciones publicadas.
- **Memoria host**: requiere ~2,2 GiB de RAM libre; en entornos contenerizados hay que reservarla explicitamente.
- **Contexto maximo**: alcanzar 1.048.576 tokens exige reducir concurrencia a 1 y ajustar `--kv-capacity`; en 8 lanes el limite es 262.144 tokens.
- **Verificacion de integridad**: se recomienda descargar `SHA256SUMS` y validar `sha256sum --check` antes de servir, dado el tamano del binario.

## Enlaces
- Hugging Face: https://huggingface.co/tensorninja2/Muse-Glimmer-1.5-30B-NInfer
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Asistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Repositorio de NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Seccion Muse Glimmer 15 30B del README de NInfer-4090: https://github.com/tensorninja/ninfer-4090#muse-glimmer-15-30b
- Imagen Docker: ghcr.io/tensorninja/ninfer-4090:latest
- Seccion de rendimiento referencada en la model card: https://github.com/tensorninja/ninfer-4090 (Performance)
