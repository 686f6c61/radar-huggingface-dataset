# simaai/Gemma-4-E4B-it-parking-assist-a16w8-4

## Resumen

Gemma-4-E4B-it-parking-assist-a16w8-4 es un paquete de despliegue compilado por simaai que combina el modelo base google/gemma-4-E4B-it con el adaptador LoRA `parking_assist`, orientado a asistencia de aparcamiento en el acelerador SiMa.ai Modalix y el backend Palette IVI. No es un modelo entrenado desde cero: es una compilación del checkpoint FP/BF16 original junto con el adaptador, preparada para ejecución en hardware de borde.

La configuración de cuantización es mixta: el codificador de visión se mantiene en BF16 nativo de Gemma4, el modelo de lenguaje usa activaciones BF16 con pesos INT8 en prefill e INT4 en decode, y tanto los embeddings como la KV cache están cuantizados. La compilación se realizó con LLiMa 0.6.1 y Model SDK 3.0.0, no a partir de un modelo GPTQ pre-cuantizado.

Su relevancia es acotada pero concreta: demuestra un flujo completo de adaptación LoRA y compilación para un NPU específico (Modalix de 32 GB), con entrada de imagen fija de 288 × 864 píxeles y un máximo de 4.096 tokens. El repositorio ocupa 11,4 GB e incluye artefactos de compilación (`devkit/`, `elf_files/`, `npy_files/`) que deben mantenerse juntos para el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4) con adaptador LoRA; compilado para SiMa.ai Modalix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (maximo de tokens en la compilacion) |
| Tipos de cuantizacion | Vision en BF16; lenguaje con activaciones BF16, pesos INT8 en prefill e INT4 en decode; embeddings y KV cache cuantizados (configuracion a16w8-4) |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el paquete; el modelo base upstream se declara bajo Apache 2.0 |
| Formato de pesos | Artefactos compilados para Modalix (`devkit/`, `elf_files/`, `npy_files/`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete se apoya en google/gemma-4-E4B-it, un modelo multimodal de la familia Gemma 4 con codificador de visión nativo. Sobre ese base se aplica el adaptador LoRA `parking_assist`, que según la model card afecta únicamente a las capas de lenguaje. El adaptador se distribuye por separado en simaai/Gemma-4-E4B-it-parking-assist-LoRA, lo que permite recompilar el paquete con `compile.sh` a partir del checkpoint base y del adaptador fuente.

La compilación se hizo con LLiMa 0.6.1 y Model SDK 3.0.0 desde el checkpoint FP/BF16 original, y el despliegue conserva la plantilla de chat generada por el compilador. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se detalla el método de cuantización más allá de la configuración a16w8-4 (activaciones de 16 bits, pesos de 8 bits en prefill y 4 bits en decode).

## Capacidades

- Procesamiento de imagen y texto: acepta entradas visuales con resolución fija de 288 × 864 píxeles (alto × ancho) mediante el codificador de visión nativo de Gemma4.
- Generación de texto condicionada por imagen, orientada al dominio de asistencia de aparcamiento (conteo de plazas y elementos del entorno).
- Razonamiento multimodal de un solo turno o multiturno dentro de un límite de 4.096 tokens.
- Adaptación específica de dominio mediante LoRA en las capas de lenguaje, sin modificar el codificador de visión.
- Ejecución en hardware de borde SiMa.ai Modalix con cuantización mixta para reducir huella de memoria.
- Soporte de tool calling, agentes, modo thinking, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de aparcamiento en vehículo: el modelo recibe una imagen de la escena con resolución 288 × 864 y genera texto descriptivo o conteos de plazas, integrándose en el backend Palette IVI para mostrar la respuesta al conductor.
- Demostración de IVI (in-vehicle infotainment): el paquete está pensado para el repositorio demo-palette-ivi de SiMa.ai, de modo que sirve como ejemplo funcional de un asistente visual embebido en el salpicadero.
- Evaluación de cuantización a16w8-4 en NPU: permite medir en Modalix el impacto de INT8 en prefill e INT4 en decode sobre la calidad de las respuestas en una tarea perceptiva concreta.
- Prototipado de adaptadores LoRA de dominio: el flujo `compile.sh` con checkpoint base y adaptador fuente sirve de plantilla para compilar otros adaptadores sobre Gemma 4 E4B para el mismo acelerador.
- Validación de pipelines de visión en borde: con entrada fija de 288 × 864 y 4.096 tokens, es adecuado para pruebas de latencia y memoria en un dispositivo de 32 GB.
- Investigación sobre sensibilidad a prompts en conteo visual: la propia model card advierte de que los conteos de aparcamiento dependen del prompt, lo que lo convierte en un caso de estudio de robustez en tareas de conteo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Runtime objetivo: SiMa.ai Modalix de 32 GB, Platform 3.0.0 y Neat/LLiMa/PyNeat 0.6.1.
- VRAM o memoria: no se especifica un requisito de VRAM para GPU; el despliegue está pensado para el NPU Modalix. El repositorio ocupa 11,4 GB en disco.
- GPU recomendadas: no disponible; el paquete no está orientado a GPU convencionales (A100, H100, RTX 4090) sino a Modalix.
- Compatibilidad con GPU de consumo: no disponible; los artefactos son ELF y NPY compilados para Modalix, no pesos en safetensors o GGUF.
- Opciones de despliegue: backend Palette IVI de SiMa.ai, apuntando la ruta del modelo al directorio descargado y seleccionando el adaptador `parking_assist`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simaai/Gemma-4-E4B-it-parking-assist-a16w8-4 | no disponible | 4.096 tokens | Paquete compilado para Modalix con LoRA de aparcamiento | no disponible (base Apache 2.0) | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo base multimodal Gemma 4 | Apache 2.0 (según la model card) | Hugging Face |
| simaai/Gemma-4-E4B-it-parking-assist-LoRA | no disponible | no disponible | Adaptador LoRA fuente para recompilación | no disponible | Hugging Face |

La comparación con alternativas de la misma categoría (asistentes visuales de aparcamiento en borde) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los conteos de aparcamiento son sensibles al prompt, según advierte el autor; el paquete está declarado como destinado a demostración y evaluación, no a producción crítica.
- La licencia del paquete compilado no está declarada; solo se indica que el modelo base upstream de Google se distribuye bajo Apache 2.0. Antes de uso comercial hay que verificar los términos del paquete y del adaptador.
- La resolución de imagen está fijada en 288 × 864 píxeles y el contexto en 4.096 tokens, lo que limita escenas de alta resolución y conversaciones largas.
- Los artefactos son específicos de Modalix (`elf_files/`, `npy_files/`, `devkit/`); no son portables a GPU sin recompilación.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validación comunitaria publicada.
- La cuantización INT4 en decode puede degradar la precisión en tareas de conteo fino; no se aportan métricas de calidad tras la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/simaai/Gemma-4-E4B-it-parking-assist-a16w8-4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Adaptador LoRA fuente: https://huggingface.co/simaai/Gemma-4-E4B-it-parking-assist-LoRA
- Demo Palette IVI: https://github.com/SiMa-ai/demo-palette-ivi
- Guía de configuración del backend: https://github.com/SiMa-ai/demo-palette-ivi/blob/main/backend/README.md
- Licencia del modelo base (Apache 2.0): licenses/Gemma4-Apache-2.0.txt (incluida en el repositorio)
