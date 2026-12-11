# Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed

## Resumen

Qwen4-35B-A3B-MTPLX-Optimized-Speed es una cuantización optimizada para Apple Silicon del modelo Qwen 4 35B-A3B de Alibaba Qwen, publicada por el usuario Youssofal dentro del ecosistema MTPLX. Se trata de un modelo Mixture-of-Experts (MoE) híbrido orientado a programación, agentes y visión, con 35.000 millones de parámetros totales y 3.000 millones activos por token, una ventana de contexto de 1 millón de tokens, una tabla de memoria n-gram de 20B y un cabezal de borrador especulativo integrado.

El pack aplica cuantización GPTQ de 4 bits calibrada a 64K de contexto con rotación Hadamard sobre los expertos enrutados, mantiene en 8 bits las capas más sensibles a la divergencia KL (down_proj enrutados, MLPs de expertos compartidos, capas Gated DeltaNet y Qwen Sparse Attention, routers, embeddings y lm_head) y preserva la torre de visión completa en BF16. El resultado son 25,49 GB de pesos (38,29 GB de descarga total incluyendo la tabla n-gram de 12,80 GB), lo que permite ejecutar el modelo en Macs con memoria unificada de 36 GB o más.

La relevancia del pack está en su equilibrio entre calidad y velocidad: alcanza 200,3 tok/s en decodificación sobre un M5 Max y hasta 293,9 tok/s en M5 Ultra en modo S, con una divergencia KL de 0,0339 frente al modelo BF16 original en contexto de 12K y 0,0158 en sesiones reales de programación multi-turno. Está pensado para desarrolladores que quieren ejecutar localmente un modelo de agentes y código de gama alta en hardware de consumo Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + Qwen Sparse Attention, expertos enrutados y compartidos, torre de visión) |
| Parámetros totales | 12.608.618.899 en safetensors del pack cuantizado; el modelo base declara 35B totales y 3B activos |
| Parámetros activos | 3B por token (modelo base) |
| Longitud de contexto | 1.000.000 tokens (modelo base); calibración GPTQ a 64K |
| Tipos de cuantización | GPTQ 4 bits con rotación Hadamard block-32 y codebook LUT no uniforme (grupo 32) en expertos enrutados; 8 bits affine (grupo 64) en capas sensibles; BF16 en visión, normas y pesos estructurales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen 4 35B-A3B es un MoE híbrido que combina capas Gated DeltaNet con Qwen Sparse Attention, e incorpora un cabezal de predicción multi-token (MTP) que actúa como borrador especulativo, una tabla de memoria n-gram de 20B parámetros y una torre de visión para entrada image-text-to-text. El pack de Youssofal no reentrena el modelo: parte de los pesos BF16 de Qwen y aplica un pipeline de cuantización post-entrenamiento.

La innovación técnica del pack reside en la calibración: los 101 tensores de expertos enrutados en 4 bits se calibran con GPTQ consciente del Hessiano sobre 64K tokens de código y prosa reales, precedidos de rotación Hadamard block-32. Se promueven a 8 bits 19 capas down_proj enrutadas especialmente sensibles a la KL, los 40 MLPs de expertos compartidos (59 tensores down_proj y 80 gate_proj/up_proj), todas las capas Gated DeltaNet y Qwen Sparse Attention, routers, embeddings y lm_head. La torre de visión (0,89 GB) se mantiene íntegra en BF16 y se verifica en la carga. El runtime MTPLX 3.0 añade decodificación especulativa por bloques con DFlash2 activada por defecto en todos los Macs con 36 GB o más de memoria unificada.

## Capacidades

- Generación de texto y razonamiento multi-paso con ventana de contexto de hasta 1M tokens en el modelo base.
- Programación y agentes: el pack está calibrado específicamente sobre sesiones de código reales con arneses como Claude Code, Codex, OpenCode, Pi y Hermes.
- Visión image-text-to-text: la torre de visión completa en BF16 permite procesar capturas de pantalla, mockups de interfaz y diagramas.
- Predicción multi-token y decodificación especulativa mediante el cabezal MTP del modelo base y el borrador de bloques DFlash2 del runtime.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la información disponible).
- Capacidades multilingües: no disponible.
- Modo S opcional en el runtime para priorizar velocidad sobre fidelidad de muestreo.
- Tabla de memoria n-gram de 20B parámetros para recuperación de secuencias largas.

## Casos de uso

- Asistencia de programación local en Mac: el pack está calibrado sobre sesiones reales de código y alcanza 200 tok/s en M5 Max, por lo que puede alimentar un asistente tipo Claude Code o Codex en local sin depender de la nube, con una KL de 0,0158 frente a BF16 en conversaciones de programación de hasta 32K tokens.
- Agentes autónomos multi-paso: la ventana de 1M tokens y el cabezal MTP permiten mantener el estado de tareas largas con muchas llamadas a herramientas, y el borrador DFlash2 reduce la latencia en bucles de razonamiento.
- Revisión de código y análisis de repositorios: con contexto extendido y calibración a 64K, el modelo puede ingerir varios ficheros y mantener coherencia entre turnos, lo que encaja en pipelines de revisión de PRs ejecutados en local.
- Análisis de interfaces y diagramas: la torre de visión en BF16 permite interpretar capturas de pantalla y mockups para generar código de UI o detectar problemas de accesibilidad en un flujo de diseño a código.
- Automatización de documentación técnica: generación y actualización de documentación a partir de código y capturas, aprovechando la ventana larga y la preservación de visión.
- Despliegue en estaciones de trabajo Apple para equipos de investigación: con 36 GB de memoria unificada mínima, un MacBook Pro o Mac Studio puede servir el modelo a varios desarrolladores mediante la CLI de MTPLX sin GPU dedicada.
- Prototipado de agentes con tool calling: el soporte de function calling del modelo base, combinado con la baja latencia de decodificación, permite iterar rápidamente en el diseño de herramientas y prompts.

## Benchmarks y rendimiento

Calidad frente al modelo BF16 original (KL menor es mejor; Top-1 mayor es mejor), medida con el sampler oficial de Qwen 4 (temperatura 1,0, top-p 0,95, top-k 20):

| Pack | Pesos / descarga total | KL 12K Lossless (Top-1) | KL 12K S-Mode | KL 40 chats de código (Lossless / S-Mode) | Visión |
|---|---:|---:|---:|---:|---|
| BF16 original | 113,65 GB | 0,0000 (100,0%) | 0,0000 | 0,0000 | BF16 completa |
| Optimized Speed (este pack) | 25,49 / 38,29 GB | 0,0339 (94,0%) | 0,0349 (93,7%) | 0,0158 / 0,0167 | BF16 completa |

En los 40 chats de código reales de hasta 32K de contexto, el pack alcanza un 96,6% de acuerdo Top-1 en modo Lossless y un 96,7% en S-Mode, sin picos severos de divergencia con KL >= 4,0.

Velocidad medida en MTPLX 3.0.0 sobre M5 Max (GPU de 40 núcleos, 128 GB) y M5 Ultra (GPU de 80 núcleos, 512 GB), con prompts en frío y sin límite de max_tokens:

| Modo | Decode M5 Max | Prefill 4K M5 Max (TTFT) | Decode M5 Ultra | Código 4K M5 Ultra | Prefill 4K M5 Ultra (TTFT) |
|---|---:|---:|---:|---:|---:|
| Default (Lossless DFlash2) | 200,3 tok/s | 5.592 tok/s (0,73 s) | 257,9 tok/s | 229,6 tok/s | 10.049 tok/s |
| S-Mode (opt-in) | 221,7 tok/s | 5.418 tok/s (0,75 s) | 293,9 tok/s | 221,5 tok/s | 9.968 tok/s |

En M5 Max, el consumo energético es de 0,195 J/tok en modo Lossless y 0,176 J/tok en S-Mode, con una huella máxima de 27 a 28 GiB.

## Requisitos de hardware

- Memoria unificada mínima: 36 GB para el pack completo con la tabla n-gram; el autor recomienda un Mac de 64 GB o más para el pack Optimized Quality.
- Huella máxima medida: 27 a 28 GiB en M5 Max en modo Lossless.
- GPU compatibles: Apple Silicon M1 a M5 mediante el motor Metal V3 de MTPLX 3.0. En M1 y M2 el autor recomienda el pack hermano Optimized Speed FP16.
- Hardware de referencia: M5 Max (40 núcleos GPU, 128 GB) y M5 Ultra (80 núcleos GPU, 512 GB); también etiquetado para M3, M4, M5, M5 Max, M5 Ultra, MacBook Pro y Mac Studio.
- Despliegue: aplicación y CLI MTPLX 3.0 (librería mtplx); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 200,3 tok/s de decodificación en M5 Max en modo Lossless y 293,9 tok/s en M5 Ultra en S-Mode; TTFT de 0,73 s para un prefill de 4K en M5 Max.
- No está pensado para GPU NVIDIA o AMD; el pack es específico de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTPLX-Optimized-Speed | 35B totales / 3B activos | 1M (calibrado a 64K) | GPTQ 4 bits + 8 bits selectivo | Apache 2.0 | Apple Silicon (MTPLX) |
| Qwen4-35B-A3B-MTPLX-Bare-Speed | 35B totales / 3B activos | 1M | 4 bits, sin calibración 64K | Apache 2.0 | Apple Silicon (MTPLX) |
| Qwen4-35B-A3B-MTPLX-Optimized-Quality | 35B totales / 3B activos | 1M | 8 bits, más cercano a BF16 | Apache 2.0 | Apple Silicon (MTPLX) |
| Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 | 35B totales / 3B activos | 1M | FP16 nativo | Apache 2.0 | Apple Silicon M1/M2 (MTPLX) |

El pack Optimized Speed ocupa un punto intermedio entre Bare Speed (menor huella, menor fidelidad) y Optimized Quality (mayor fidelidad, requiere 64 GB o más). El pack FP16 es la opción para M1 y M2, donde el motor no aprovecha la cuantización de la misma forma. No se dispone de datos de benchmarks frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: la divergencia KL de 0,0339 en 12K implica que aproximadamente un 6% de los tokens muestreados no coinciden con el Top-1 del BF16 original.
- El pack está atado al runtime MTPLX 3.0 y a Apple Silicon; no es portable a vLLM, llama.cpp u otros motores sin conversión adicional.
- Requiere 36 GB o más de memoria unificada; en Macs de 36 GB el margen es ajustado y el autor recomienda Bare Speed para ese caso.
- En M1 y M2 el autor redirige al pack FP16, lo que sugiere que este pack no rinde igual en silicio anterior a M3.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del runtime MTPLX por separado.
- No se detallan los idiomas soportados ni sesgos conocidos en la información disponible; al ser una cuantización, hereda los sesgos y el riesgo de alucinación del modelo base.
- Los benchmarks de velocidad se midieron en condiciones concretas (prompts en frío, presión térmica nominal, sampler oficial); el rendimiento real puede variar con la carga del sistema y la longitud de contexto.
- La tabla n-gram de 12,80 GB forma parte de la descarga total y debe residir en memoria junto con los pesos, lo que condiciona los requisitos de RAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack hermano Bare Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
- Pack hermano Optimized Quality: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality
- Pack hermano Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Sitio de MTPLX: https://mtplx.com
