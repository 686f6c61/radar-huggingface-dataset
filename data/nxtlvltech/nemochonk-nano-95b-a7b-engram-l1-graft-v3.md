# nxtlvltech/NemoChonk-Nano-95B-A7B-Engram-L1-Graft-V3

## Resumen
NemoChonk-Nano-95B-A7B-Engram-L1-Graft-V3 es un adaptador de memoria condicional (Engram) de tipo "graft" para el modelo NemoChonk-Nano-95B-A7B, desarrollado por el usuario de Hugging Face nxtlvltech (Mark Abass). El adaptador inyecta en la red base una tabla de memoria Engram de la capa 1, congelada y procedente de DeepSeek-V4.1-Flash-1214 (384.006.168 filas FP8, dimensión de Engram de 6144), sobre una arquitectura NemoChonk de tres flujos residuales (mHC) con dimensión de modelo de 3072.

El problema que resuelve es la ausencia de memoria n-grama condicional en modelos base densos o MoE de gran tamaño, que hasta ahora dependían exclusivamente del contexto en la ventana de atención. La incorporación de un mecanismo de memoria condicional indexada por hashes de n-gramas permite recuperar patrones repetidos y hechos factuales frecuentes sin consumir contexto, con un coste adicional muy reducido y un interruptor exacto (alpha = 0.0) para desactivarlo.

Es relevante ahora porque demuestra que se puede añadir capacidad de memoria estructurada a un modelo base sin redistribuir pesos del donante ni violar los términos de licencia: todo el adaptador es clean-room Apache-2.0, pesa 72,05 MiB y funciona sobre hardware tan diverso como Intel Arc (SYCL, B70/B60), NVIDIA CUDA, AMD ROCm, Apple MPS o CPU.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador residual de capa 1 (Engram, memoria condicional) sobre red base NemoChonk-Nano-95B-A7B de tres flujos residuales (mHC); inyección en el flujo dominante `s2` |
| Parámetros totales | El adaptador distribuye 72,05 MiB en BF16 (`75.547.568` bytes); el modelo base NemoChonk declara 95B en el nombre (no verificable en la información) |
| Parámetros activos | No disponible (el nombre sugiere 7B activos, sin confirmar en el README) |
| Longitud de contexto | 262.144 tokens (según ejemplo de servidor `--context 262144`); depende del modelo base |
| Tipos de cuantización | Adaptador en BF16; el pack base citado es MXFP4-Q8; el donante Engram está en FP8 E4M3FN + UE8M0 nativo; KV cache int4 en ejemplo |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`nemochonk95b_engram_l1_graft_v3.safetensors`, 72,05 MiB, SHA-256 `a4b95bb…5601c`); bundle `basalt_pr3932/` adicional de 144,5 MiB |

## Arquitectura y entrenamiento
El adaptador es una proyección residual de capa 1 con compuerta sparse de 24 cabezas sobre n-gramas de tamaño 2, 3 y 4 multiplicados por 8 cabezas. La inyección se realiza exclusivamente en el flujo residual dominante (`mhc_target_stream = 2`) del modelo base NemoChonk de tres flujos residuales (s0, s1, s2), sin mutar los otros dos flujos. Un puente determinista de sufijos UTF-8 convierte los tokens byte de Tekken en ventanas UTF-8 comprometidas para la tokenización del donante, y una compuerta calibrada "fail-closed" (tau = 0,705) decide cuándo activar el recuerdo Engram en cada paso.

La tabla Engram es completamente congelada y no se reentrena: procede de DeepSeek-V4.1-Flash-1214 (shard 47 de 48, 94,6 GiB, formato FP8 E4M3 + UE8M0). El adaptador (proyección y compuerta) entrena en modo clean-room Apache-2.0 indemnizando al usuario final respecto de pesos donantes. El servidor nativo en C++ con SYCL (`b-line` v1.5) añade +75,9 MiB por tarjeta y +0,52 ms por paso con el graft activo. No se han especificado detalles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades
- Generación de texto en inglés con memoria condicional Engram, complementando el modelo base NemoChonk-Nano-95B-A7B.
- Recuperación O(1) de entradas de la tabla Engram mediante `os.pread` sobre el shard YAML con menos de 50 MB de RAM host.
- Interruptor bit-exacto `alpha = 0.0` para desactivar el adaptador sin variar un solo logit (25/25 pruebas greedy idénticas).
- Integración con drafter propio (DBlaze-V2) para decodificación especulativa en `bline-server`.
- Ejecución multi-GPU con tensor parallel (`--tp 2`), cuantización int4 de KV cache y contexto de 262.144 tokens.
- Compatibilidad con backend nativo SYCL (Intel Arc Pro B70/B60) y con backend PyTorch de referencia en CUDA, ROCm, Intel XPU, Apple MPS y CPU.
- Herramientas incluidas: constructor y validador de manifiesto `make-engram-json.py` y módulo de referencia `run_engram_pytorch.py`.

## Casos de uso
- Servidor de chat conversacional con contexto largo: con 262.144 tokens de ventana y memoria Engram que resume patrones recurrentes, el modelo puede mantener hilos de conversación extensos sin perder referencias frecuentes ni inundar el contexto con copias del mismo hecho.
- Asistencia sobre documentación técnica: la tabla Engram acelera la recuperación de términos y frases comunes (n-gramas de tamaño 2 a 4) en dominios técnicos interlocutores del modelo base, reduciendo latencia frente a RAG completo.
- Ejecución local en clústeres con GPU Intel Arc Pro B70/B60: `bline-server` con SYCL permite desplegar el modelo en hardware sin CUDA, con adaptador en +75,9 MiB/card y +0,52 ms por paso.
- Investigación sobre memoria condicional: el módulo `run_engram_pytorch.py` (con test bit-exacto `alpha = 0.0`) permite reproducir ablaciones sobre el efecto de la tabla Engram en tareas estándar.
- Despliegue multi-GPU con tensor parallel y KV en int4: dos o más GPU combinadas con `--tp 2` ofrecen contexto amplio con huella reducida de KV cache, útil para agentes multi-turno con historial extenso.
- Integración en pipelines de generación con decodificación especulativa: el drafter DBlaze-V2 reduce el coste por token en producción sin salir del ecosistema `b-line`.
- Evaluación de licencias en entornos corporativos: al ser Apache-2.0 clean-room, el uso comercial exige únicamente suministrar aparte el modelo base y las tablas donantes bajo sus propias licencias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM del adaptador: 72,05 MiB en BF16 para los pesos del graft; el shard donante Layer-1 (94,6 GiB) vive en almacenamiento y se lee bajo demanda con `os.pread`, sin cargarse entero en memoria.
- Coste de activación en servidor SYCL: +75,9 MiB por tarjeta y +0,52 ms por paso.
- VRAM total: dominada por el modelo base NemoChonk-Nano-95B-A7B. Con el pack MXFP4-Q8 citado no se detalla la cifra exacta; para 95B totales/7B activos en MXFP4-Q8 es esperable un rango de decenas de GB de VRAM (no disponible como dato verificado).
- GPU recomendadas: Intel Arc Pro B70 y B60 (backend SYCL nativo); NVIDIA CUDA y AMD ROCm mediante el módulo PyTorch de referencia; Apple MPS y CPU para depuración.
- Compatibilidad con GPU de consumo: no disponible; el modelo base no fue probado en tarjetas consumer según la información.
- Opciones de despliegue: `bline-server` (SYCL bare-metal), `run_engram_pytorch.py` (CUDA/ROCm/XPU/MPS/CPU), `make-engram-json.py` para validar manifiestos. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: solo el incremento del adaptador +0,52 ms por paso; throughput global no disponible.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Engram-L1-Graft-V3 | Adaptador Engram sobre base tipo MoE | Adaptador 75,5 M BF16; base 95B (7B activos, sin confirmar) | 262.144 tokens (ejemplo) | Apache-2.0 | Clean-room, no redistribuye pesos donantes; requiere pack base y tablas aparte |
| DeepSeek-V4.1-Flash-1214 | Modelo base donante | No disponible | No disponible | MIT | Fuente de las tablas Engram Layer-1; 48 shards, 208,9 GB GGUF citado |
| NemoChonk-Nano-95B-A7B-Preview | Base NemoChonk | 95B (7B activos, sin confirmar) | No disponible | No disponible | Base sobre la que se aplica el graft |
| Otros modelos con memoria en el contexto (p. ej. RAG externo) | Alternativa arquitectónica | Variable | Depende del modelo base | Variable | Mayor coste por token al reponer contexto en cada turno |

## Limitaciones y advertencias
- Solo idioma inglés: la model card declara `language: en`; no hay evidencia de capacidades multilingües.
- No incluye modelos base ni pesos donantes: para funcionar exige descargar una copia local del modelo base NemoChonk (MXFP4-Q8 o similar) y el shard 47 de DeepSeek-V4.1-Flash-1214 (~94,6 GiB). La configuración es compleja y con dependencias de licencias de terceros.
- La compuerta sparse está calibrada con tau = 0,705; fuera del dominio de calibración puede fallar cerrada (no activar memoria) o abrir en contextos ruidosos, con efecto sobre la coherencia.
- Riesgo de alucinación heredado del modelo base; la tabla Engram reduce olvido de n-gramas frecuentes pero no corrige errores factuales del modelo base.
- El interruptor `alpha = 0.0` es bit-exacto, pero no se documenta el número de pruebas fuera de 25 casos greedy.
- Uso comercial: el adaptador es Apache-2.0, pero el shard de DeepSeek-V4.1 (MIT) y el modelo base NemoChonk tienen sus propias condiciones que el usuario debe verificar.
- Sin benchmarks publicados: no existen métricas de calidad MMLU/HumanEval/GSM8K comparables en la información facilitada.
- Requiere compilación o descarga de `b-line` v1.5 para el servidor SYCL; no hay binarios listos ni integración documentada con frameworks tipo vLLM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-Engram-L1-Graft-V3
- Repositorio B-Line (servidor SYCL): https://github.com/nxtlvlyt/b-line
- Modelo base NemoChonk (pack MXFP4-Q8 referenciado): https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-MXFP4-Q8
- Donante DeepSeek-V4.1-Flash-1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base citado: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
