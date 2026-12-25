# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8

## Resumen

`edama-petit-0.1-31b-a3b-roleplay-ja-w4a8` es una reedición cuantizada en W4A8 del modelo japonés de rol y chat de personajes `edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja`, publicado por StudioYebisu-ship-it bajo licencia Apache-2.0. Se distribuye en cuatro shards de safetensors que ocupan 20,4 GB en el repositorio, con pesos de los expertos enrutados en INT4 (grupo de 64) y cálculo de activaciones en FP8 E4M3 o INT8 dinámico según el hardware disponible.

El modelo parte de una arquitectura híbrida Nemotron-H: capas Mamba-2 combinadas con atención, expertos compartidos y un MoE disperso de aproximadamente 31,2B parámetros totales con 3,2B activos por token, lo que lo hace viable en GPU de gama media con presupuesto de 15 GiB. Incluye además un sidecar externo de memoria denominado `EdamaEngramSidecar`, un kit de creación de LoRA de personaje (`kit/`) y un notebook de Colab para ejecución en T4 gratuito.

Su relevancia radica en ser un ejemplo poco habitual de cuantización W4A8 en PyTorch para un MoE híbrido Mamba/atención, junto con un motor de inferencia propio (`edama-studio`, Apache-2.0) que offloadea expertos a CPU y mantiene en GPU las capas no expertas (unos 3,46 GiB), con picos medidos de 5,10 GiB de VRAM y 16,93 tok/s de decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Nemotron-H (Mamba-2 + atención) con MoE disperso y expertos compartidos |
| Parametros totales | ~31,2B (según ficha del autor; el contador de parámetros no está verificado) |
| Parametros activos | ~3,2B (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8: pesos INT4 (grupo 64) en expertos enrutados; activaciones FP8 E4M3 (Tensor Core en sm_89+) o INT8 simétrico dinámico por token (fallback en sm_75 y CPU) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 20,4 GB en el repo) |

## Arquitectura y entrenamiento

La red sigue el diseño híbrido Nemotron-H: intercala capas Mamba-2 con capas de atención y emplea un MoE disperso con expertos compartidos. Para la inferencia cuantizada, los expertos enrutados almacenan pesos INT4 con cuantización por grupo de 64 elementos y el cálculo se realiza con activaciones de 8 bits: FP8 E4M3 mediante `torch._scaled_mm` en GPU Ada, Hopper y Blackwell (`sm_89+`), o INT8 simétrico dinámico por token en T4 (`sm_75`) y CPU. Esta segunda ruta está verificada dentro del límite duro de 15,0 GiB de Colab Free, cubriendo inferencia, recuperación de Engram y entrenamiento de LoRA.

El componente Engram es un sidecar externo (`EdamaEngramSidecar`) que aporta memoria de personaje mediante ediciones calibradas con `edit_engram_lore`, con opciones de anclaje (`lambda_anchor=2.0`, `steps=30`, `lr=0.02`) y actualización de diferencias dispersas. El modelo se apoya en un LoRA base (`roleplay-character-lora-kit-ja`) y permite apilar LoRAs de personaje adicionales o regímenes Looped LoRA (`--lora-loops 3`). El autor no documenta en la información disponible el número de tokens, la composición del dataset ni el detalle de la fase de ajuste; solo describe el flujo de creación de datasets de tono (30-200 conversaciones) con instrucciones para agentes de IA (`AI_AGENT_HOWTO_JA.md`, `CHARACTER_GUIDE_JA.md`).

## Capacidades

- Generación de texto conversacional en japonés e inglés, optimizada para roleplay y chat de personajes.
- Memoria de personaje editable mediante el sidecar `EdamaEngramSidecar` y parches de lore JSON.
- Adhesión de LoRA de personaje entrenables (`r=32`, ~90 MB por adaptador) para fijar tildes, primera persona y estilo narrativo.
- Conmutación en caliente de LoRA y Engram, e inyección inmediata de entradas con `EngramEdit`.
- Modo de pensamiento desactivable (`enable_thinking`).
- Servidor compatible con OpenAI `/v1/chat/completions` en `edama-studio`, apto para SillyTavern.
- Aplicación de escritorio complementaria con previsualización vertical, generación de trama en dos etapas y supresión de repeticiones ("estudio de escritura de novela").
- No se documentan tool calling ni capacidades multimodales en la información disponible.

## Casos de uso

- Chat conversacional de personajes en japonés: requiere prompts de sistema con ficha de personaje y, si se necesita consistencia prolongada, un LoRA entrenado con 30-200 conversaciones que ofrece tiempos de entrenamiento de 10-25 minutos.
- Desarrollo de juegos narrativos: el modelo puede corresponder a personajes con memoria persistente mediante `EngramEdit`, manteniendo nombres propios y objetos sin reentrenar el modelo completo (parche de ~560 MB).
- Integración con SillyTavern: el servidor `/v1/chat/completions` de `edama-studio` permite sustituir backends enfrontándose a la interfaz OpenAI estándar tras un solo comando.
- Creación asistida de lore: un agente de IA puede guiar al autor con el protocolo de preguntas del archivo `AI_AGENT_HOWTO_JA.md` para generar dataset de tono, LoRA y parche Engram.
- Entornos con recursos limitados: con `vram_budget_gib=15.0` y `headroom_gib=3.5` funciona en GPUs de 15 GiB; con el motor `edama-studio` y expertos en CPU se ha medido un pico de 5,10 GiB y 16,93 tok/s.
- Generación narrativa larga con supervisión: el estudio incluye generación de trama en dos fases y control de repetición, adecuado para redactar escenas o capítulos emulando el estilo del personaje.
- Prototipado en Colab: el notebook incluido permite ejecutar inferencia, recuperación de Engram y entrenamiento LoRA en un T4 gratuito con fallback INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento aportados son las mediciones del motor `edama-studio` con la variante ternaria (`roleplay-ja-ternary`) y offload en CPU: 5,10 GiB de VRAM máximos y 16,93 tok/s, sin valores equivalentes para esta publicación W4A8.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor recomienda un presupuesto de 15,0 GiB con 3,5 GiB de headroom para el flujo de inferencia y calibración de Engram; la ruta de Colab Free confirma ejecución dentro de 15,0 GiB duros.
- GPU recomendadas: Ada, Hopper o Blackwell (`sm_89+`) para la ruta FP8 con Tensor Core; T4 (`sm_75`) y CPU son compatibles por la ruta INT8 fallback.
- Con el motor `edama-studio` y offload de expertos, pico medido de 5,10 GiB, lo que abre el acceso a GPU consumer con 8 GiB de VRAM.
- Despliegue: `transformers` con código del kit (`edama_ft`), notebook de Colab, y servidor compatible con OpenAI en `edama-studio`. No se menciona soporte en vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 16,93 tok/s de decodificación en el caso medido con expertos en CPU (mejora 2,81× respecto al offload por PCIe convencional). Para la publicación W4A8 en solitario no hay cifras.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables de la misma categoría (MoE híbrido Mamba/atención de ~31B especializado en roleplay japonés con cuantización W4A8 en PyTorch). No se dispone de datos objetivos para construir una tabla comparativa fiable.

## Limitaciones y advertencias

- Riesgo de alucinación en datos de lore si no se consulta ni edita el sidecar de Engram; la memoria del personaje no está integrada en los pesos base.
- El modelo base no contiene personalidad de personaje: `adapters/edama-rp-engram/` está sin editar y `adapters/edama-rp-engram-edited/` es una demo de prueba (Serafina), no un personaje listo para producción.
- El alcance de idiomas se limita a japonés e inglés; no hay garantías para castellano u otros idiomas.
- Las restricciones de licencia son Apache-2.0, sin restricciones conocidas de uso comercial, pero las licencias de los pesos y del kit propio del autor deben revisarse por separado en cada distribución.
- El contador de parámetros de HF no está verificado; no debe usarse para inferir VRAM ni el tamaño real de los pesos.
- La cuantización W4A8 puede degradar la calidad frente al original en tareas fuera de conversación (código, matemáticas), sin métricas publicadas que lo cuantifiquen.
- El despliegue se apoya en código propio del autor (`edama_ft`), no en kernels estándar de llama.cpp o vLLM; la compatibilidad y el mantenimiento dependen de ese repositorio.
- La ruta INT8 fallback y el offload a CPU introducen latencias mayores que la ruta FP8 Tensor Core.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8)
- [Repositorio del modelo base y kit de LoRA de personaje](https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja)
- [Motor de inferencia edama-studio (GitHub)](https://github.com/yebisu0529-ship-it/edama-studio)
- [Notebook de Colab](https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8/blob/main/colab/edama_quantized_colab_ja.ipynb)
- Documentos del repositorio: `AI_AGENT_HOWTO_JA.md`, `CHARACTER_GUIDE_JA.md` (sin URL directa en la información proporcionada)
