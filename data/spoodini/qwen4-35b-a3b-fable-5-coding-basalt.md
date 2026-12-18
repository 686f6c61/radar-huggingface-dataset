# spoodini/Qwen4-35B-A3B-Fable-5-Coding-Basalt

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Basalt es una conversión comunitaria del modelo Qwen4-35B-A3B de Qwen, en la que se ha fusionado el adaptador LoRA de destilación en código Fable-5 (rango 32) sobre los pesos base en BF16 y se ha empaquetado en el formato propietario `.basalt` del runtime Basalt. El modelo es un MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, diseñado para generación de texto y tareas de programación.

La arquitectura `qwen4exp` combina 40 capas (30 gated delta-net y 10 de atención dispersa QSA), 256 expertos enrutados por capa más un experto compartido y un tamaño oculto de 2.048. Su contexto nativo alcanza 1.048.576 tokens y el pack incluye torre de visión y borradores de decodificación especulativa (MTP y, opcionalmente, DFlash 2).

Su relevancia es limitada y experimental: es una conversión no oficial, sin benchmarks públicos, con expertos cuantizados a NVFP4 sin calibración y que solo funciona en GPUs NVIDIA Blackwell mediante el runtime Basalt. Resulta útil como referencia para quienes ya trabajan con ese stack, pero no como alternativa de producción frente a los pesos oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE híbrido: 30 capas gated delta-net + 10 capas QSA sparse attention) |
| Parametros totales | 35B (aproximado, según nombre del modelo) |
| Parametros activos | 3B (aproximado, según nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens nativos; configurable con `--max-context` (por defecto 8.192) |
| Tipos de cuantizacion | Expertos en NVFP4; proyecciones densas en int8 o Q6_K; tabla n-gram en IQ4_NL o Q8_0; KV cache int8 (recomendado) o nvfp4 (opcional) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack de un solo archivo del runtime Basalt) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` en BF16 y le aplica un LoRA de destilación en código denominado Fable-5 (rango 32, escala 1.0) procedente de `banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF`. La fusión se realizó con la fórmula `W' = W + (B @ A) * (alpha / rank)` en FP32 y se guardó de nuevo en BF16. El LoRA modifica las proyecciones de atención y del experto compartido; los expertos enrutados, el router y la tabla n-gram provienen del modelo base y fueron recuantizados por el conversor.

La arquitectura `qwen4exp` tiene 40 capas: 30 de gated delta-net (atención lineal con estado recurrente) y 10 de QSA sparse attention, con 256 expertos enrutados por capa más un experto compartido y un tamaño oculto de 2.048. El pack incluye una torre de visión y borradores de decodificación especulativa MTP y, opcionalmente, DFlash 2. La conversión se hizo con el conversor de Basalt v0.8.0-202, con una corrección sobre la anchura de filas de la tabla n-gram (128 en lugar de 160) para adaptarla a la configuración de Qwen4-35B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés con modo de razonamiento configurable mediante `reasoning_effort` (`xhigh`, `high`, `low`, `off`).
- Programación y tareas de código, potenciadas por el LoRA de destilación Fable-5.
- Entrada de imágenes mediante torre de visión (requiere `--vision dynamic`).
- Decodificación especulativa con borradores MTP y DFlash 2 (activa por defecto; no altera la salida greedy).
- API compatible con OpenAI a través de `basalt serve`.
- No se documenta soporte explícito de tool calling, function calling ni flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Asistencia de programación en local sobre GPU Blackwell: el modelo puede servir completados y explicaciones de código mediante la API compatible con OpenAI de `basalt serve`, aprovechando el LoRA de destilación en código.
- Procesamiento de repositorios completos: con hasta 1.048.576 tokens de contexto nativo, es posible cargar archivos extensos o varios módulos en una sola petición para tareas de revisión y resumen.
- Análisis de capturas y diagramas técnicos: la torre de visión incluida permite describir o extraer información de imágenes junto con texto en la misma conversación.
- Experimentación con decodificación especulativa: los borradores MTP y DFlash 2 permiten medir ganancias de latencia en inferencia local, aunque su precisión puede verse reducida al no haberse entrenado contra este merge.
- Evaluación de cuantización NVFP4 en MoE: útil para estudiar el impacto de cuantizar expertos enrutados sin estadísticas de calibración frente a packs oficiales.
- Prototipado de pipelines de razonamiento con `reasoning_effort`: permite alternar entre modos de razonamiento alto y desactivado para comparar calidad y coste computacional.
- Integración en herramientas internas que ya usen Basalt: al ser un pack `.basalt`, se carga directamente con `basalt serve` sin conversiones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ninguna cifra de benchmark y que no debe asumirse que el pack iguale o supere al modelo base. Tampoco se han medido perplejidad ni KLD frente al merge en BF16.

## Requisitos de hardware

- GPU objetivo: NVIDIA Blackwell. El runtime Basalt no soporta otras arquitecturas según la documentación del pack.
- Una GPU de 32 GB de VRAM puede alojar todos los expertos; tarjetas más pequeñas mantienen parte de los expertos en RAM del sistema.
- El tamaño del pack `.basalt` no está indicado en la información disponible (aparece como marcador `{{SIZE}}`).
- La tabla n-gram ocupa aproximadamente 11 GiB con IQ4_NL o unos 20 GiB con Q8_0 si se fija en RAM con `--ple-io ram`; por defecto se lee desde SSD.
- Despliegue: exclusivamente mediante `basalt serve` (v0.8.0 o superior). No carga en llama.cpp, vLLM ni otros runtimes.
- No se dispone de datos de latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Basalt | 35B totales / 3B activos (aprox.) | 1.048.576 tokens | `.basalt` | Apache 2.0 | Solo Basalt en Blackwell |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (aprox.) | 1.048.576 tokens | BF16 | Apache 2.0 | Múltiples runtimes |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35B totales / 3B activos (aprox.) | No disponible | GGUF | Apache 2.0 | llama.cpp y otros |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Conversión comunitaria no oficial: no es un lanzamiento de Qwen, Anthropic ni Basalt, y debe tratarse como experimental.
- Expertos enrutados cuantizados a NVFP4 sin estadísticas de calibración (`--expert-stats`), lo que previsiblemente aumenta el error de cuantización respecto al pack oficial.
- Los borradores MTP y DFlash 2 se entrenaron contra el modelo base, no contra este merge, por lo que pueden acertar menos y reducir la ganancia de velocidad (sin afectar a la salida greedy).
- La calidad del fine-tune LoRA no ha sido verificada de forma independiente.
- Solo funciona en el runtime Basalt sobre GPUs NVIDIA Blackwell; para llama.cpp o vLLM deben usarse los GGUF del autor del LoRA o los pesos BF16 fusionados.
- Soporte de idiomas limitado al inglés.
- Licencia Apache 2.0: permite uso comercial, pero el pack hereda las condiciones del modelo base y del adaptador; conviene revisar ambas fichas antes de desplegarlo.
- Riesgo de alucinación no evaluado; no hay mediciones de perplejidad ni de benchmarks públicos.
- El tamaño del archivo y la máquina de conversión no están documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/spoodini/Qwen4-35B-A3B-Fable-5-Coding-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA y GGUF: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Runtime Basalt: https://github.com/jesdga95/basalt
