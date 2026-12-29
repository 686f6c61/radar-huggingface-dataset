# ruisv/rcdl-lfm3

## Resumen
`ruisv/rcdl-lfm3` es una conversión de los modelos LiquidAI/LFM3-1.7B y LiquidAI/LFM3-VL-2B de Liquid AI para ejecutarse sobre la NPU de los SoC Rockchip RK3588, RK3588S y RK3576 (por ejemplo, placas SBC compatibles con rknpu). El repositorio publica dos directorios independientes (`lfm3-1.7b-w8/` y `lfm3-vl-2b-w8/`) con los pesos ya compilados en el formato propio del motor RCDL, de modo que no hace falta ejecutar `rknn-toolkit2` ni instalar `librknnrt` o `rkllm`.

El motivo de relevancia es que RCDL accede directamente al driver de kernel `rknpu` desde C++17 y Python, manteniendo la cuantización en int8 por canal de salida tras rotaciones de Hadamard mientras las convoluciones, la atención y las normalizaciones se ejecutan en CPU en float32. En RK3588S con NPU a 1 GHz los resultados medidos rondan 15 tokens/s de generación, 500 tokens/s de prefill (512 tokens) y una perplexidad en WikiText-2 de −0,02 % respecto a float32.

Los modelos derivan de checkpoints de Liquid AI (`f382538c` para LFM3-1.7B y `2c4698d3` para LFM3-VL-2B) y heredan la LFM Open License v1.0. La conversión es de RCDL y no ha sido revisada por Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM híbrido de 24 capas con convoluciones con compuerta de ventana corta, atención de ventana deslizante y seis capas de atención global; en LFM3-VL-2B se añade codificador visual con proyector |
| Parametros totales | 1.7B (LFM3-1.7B) / 2B (LFM3-VL-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 8.192 tokens de contexto medidos en generación (64 / 2.048 / 8.192 tokens evaluados) |
| Tipos de cuantizacion | int8 por canal de salida con rotaciones de Hadamard para las capas lineales en NPU; float32 para normas, taps de convolución y atención en CPU; codificador visual en float16 en NPU |
| Idiomas soportados | en, zh |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiqueta `other`) |
| Formato de pesos | `safetensors` (layout del motor RCDL) para el LLM; `.rnpu` (float16, 9 piezas) y `.npz` para el codificador visual |

## Arquitectura y entrenamiento
El modelo base es una arquitectura híbrida de Liquid AI: 24 capas que combinan convoluciones con compuerta de ventana corta (short gated convolutions), atención de ventana deslizante y seis capas de atención global. Esta mezcla reduce el coste cuadrático de la atención pura mientras mantiene capacidad de modelado a larga distancia. En la build de RCDL las capas lineales se cuantizan a int8 con una escala por canal de salida tras aplicar rotaciones de Hadamard; las activaciones se cuantizan por token en tiempo de ejecución. Las convoluciones, la atención y las normalizaciones permanecen en CPU en float32.

En LFM3-VL-2B se añade un codificador visual dividido en nueve piezas compiladas a float16 (`.rnpu`), con las convoluciones 3×3 intermedias en CPU y pesos auxiliares más frecuencias rotatorias en `vision_576.npz`. El codificador procesa hasta 576 parches de 16×16 píxeles sin recortar la imagen, preservando la relación de aspecto. No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; los metadatos solo apuntan a los checkpoints originales de Liquid AI.

## Capacidades
- Generación de texto conversacional en inglés y chino.
- Modo de razonamiento ("thinks"): el modelo soporta etiquetas think internas para razonamiento paso a paso.
- Llamada a herramientas (tool calling / function calling): se validaron 20 prompts y los 20 generaron llamadas equivalentes a float32.
- Uso en agentes y razonamiento multi-paso dentro del bucle de tool calling.
- Lectura de imágenes en LFM3-VL-2B: pipeline `image-text-to-text` con preguntas sobre la imagen («Describe this image.»).
- Preservación de la relación de aspecto de la imagen gracias al procesamiento en parches de 16×16 (hasta 576).
- Ejecución en NPU de Rockchip RK3588 / RK3588S / RK3576 sin dependencias de `rknn-toolkit2` ni `rkllm`.
- Ventana de contexto operativa validada hasta 8.192 tokens.

## Casos de uso
- **Asistente conversacional local en placa SBC**: el modelo ejecuta 15 tokens/s de generación con 1.024 tokens de contexto en RK3588S, adecuado para chat multi-turno en dispositivos sin GPU dedicada.
- **Detección y ejecución de tool calls en edge**: los 20 prompts de prueba se parsean y ejecutan igual que en float32, lo que permite integrar APIs locales (domótica, ficheros, shell) desde un agente embebido.
- **Descripción de imágenes y respuesta a preguntas visuales**: LFM3-VL-2B codifica una imagen de 147.456 píxeles en 0,38 s y responde a partir de 1,4 s, útil para cámaras conectadas a la placa.
- **Filtrado y etiquetado multimodal en streaming**: la codificación en 0,38 s por imagen permite clasificar fotogramas sueltos o miniaturas sin salir al cloud.
- **Razonamiento paso a paso offline**: el modo con etiquetas think permite resolver tareas intermedias (planificación, cálculo, chequeos) en entornos sin conectividad.
- **Procesamiento de documentos escaneados**: el modelo VL puede responder preguntas sobre capturas o escaneos de forma local siempre que la imagen se preprocese a ≤576 parches de 16×16.
- **Prototipado de agentes con RCDL**: al cargar los ficheros `weights.safetensors` y `model.json` directamente desde RCDL 0.10.1+, se puede construir un pipeline de LLM + visión en C++ o Python sin compilar modelos en la propia placa.
- **Asistente bilingüe en, zh**: soporte nativo para los dos idiomas declarados, útil en mercados con usuarios chinos e ingleses.

## Benchmarks y rendimiento
Datos medidos por el autor en RK3588S y RK3588 (BSP kernel 6.1.118, driver NPU 0.9.8, NPU a 1 GHz, CPU governor `performance`):

| Metrica | rcdl-lfm3 (RK3588S) | llama.cpp Q8_0 (misma placa, 4 cores grandes) |
|---|---|---|
| Generación (64 / 2.048 / 8.192 ctx) | 15,3 / 15,0 / 13,8 tok/s | 13,2 / 11,3 / 6,5 tok/s |
| Prefill 512 tokens | 500 tok/s | 85 tok/s |
| Estabilidad 10 min (gobernadores por defecto) | 13,1 tok/s, 69 °C | 12,8 → 9,5 tok/s, 90 °C |
| Perplexidad WikiText-2 vs float32 | −0,02 % (13,850 vs 13,853) | no disponible |
| Concordancia next-token | 97,8 % | no disponible |
| MMLU 0-shot (500 preguntas) | 52,4 % (float32: 52,6 %) | no disponible |
| C-Eval 0-shot (500 preguntas) | 44,0 % (float32: 44,6 %) | no disponible |
| Tool calls (20 prompts) | 20/20 correctos respecto a float32 | no disponible |
| Latencia imagen (147.456 píxeles) | 0,38 s codificación; 1,4 s hasta respuesta | 3,9–4,3 s hasta primer token con imagen |
| Similitud codificador visual vs float32 | coseno medio 0,9996–0,9998 | no disponible |

No se han publicado benchmarks adicionales (HumanEval, GSM8K, MATH, etc.) en la información disponible.

## Requisitos de hardware
- **Placa**: Rockchip RK3588, RK3588S o RK3576 con kernel BSP y driver RKNPU 0.9.x.
- **Memoria libre**: aproximadamente 3,5 GB para cargar y ejecutar el modelo.
- **Permisos**: usuario en los grupos `video` y `render` para acceder a la NPU.
- **VRAM**: no aplica; el modelo se ejecuta en la memoria unificada del SoC (1,75 GB para LFM3-1.7B y 2,15 GB para LFM3-VL-2B en disco).
- **GPU dedicada**: no requerida ni soportada por esta build; la NPU del SoC es el acelerador principal.
- **Software**: RCDL ≥ 0.10.1 (la versión 0.10.0 falla con prompts de longitud impar-múltiplo de 64 + 2); RCDL ≥ 0.12.0 si se usa RK3576. No se necesita `rknn-toolkit2`, `librknnrt` ni `rkllm`.
- **Despliegue alternativo**: llama.cpp con el GGUF Q8_0 original de Liquid AI funciona, pero con menor throughput (85 tok/s de prefill frente a 500) y peor comportamiento térmico.
- **Latencia y throughput**: 500 tokens/s de prefill y 15,3 tokens/s de generación en RK3588S; 0,38 s de codificación de imagen y 1,4 s hasta primera respuesta en LFM3-VL-2B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la placa | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| rcdl-lfm3 (LFM3-1.7B / VL-2B) | 1,7B / 2B | hasta 8.192 | 15,3 tok/s gen; 500 tok/s prefill; imagen 0,38 s | LFM Open License v1.0 | `safetensors` + `.rnpu` (RCDL) |
| LiquidAI/LFM3-1.7B + GGUF Q8_0 en llama.cpp | 1,7B | 8.192 (según checkpoint) | 13,2 → 6,5 tok/s según ctx; 85 tok/s prompt; 90 °C en 10 min | LFM Open License v1.0 | GGUF Q8_0 |
| LiquidAI/LFM3-VL-2B original (transformers) | 2B | no disponible en la ficha | no disponible en RK3588 | LFM Open License v1.0 | PyTorch/safetensors |

No se han identificado en la información proporcionada otros modelos de la misma categoría (LLM 1–2B para NPU Rockchip) con datos comparables.

## Limitaciones y advertencias
- **Licencia restrictiva**: LFM Open License v1.0 permite uso comercial solo a entidades con ingresos anuales inferiores a 10 millones de dólares; por encima se requiere licencia de Liquid AI. Las ONG pueden usar el modelo solo con fines no comerciales.
- **Conversión no oficial**: la build es de RCDL y no ha sido creada ni revisada por Liquid AI; conviene leer `NOTICE.md` para ver qué cambió la conversión.
- **Idiomas**: solo inglés y chino; no hay garantías de calidad en castellano.
- **Contexto**: aunque se mide hasta 8.192 tokens, el rendimiento baja de 15,3 a 13,8 tokens/s al alejar el contexto; el coste por token crece porque seis capas son de atención global.
- **Cuantización**: los pesos son int8 con escalas por canal y las activaciones se cuantizan dinámicamente; la pérdida en MMLU es de ~0,2 puntos y en C-Eval de ~0,6 puntos respecto a float32.
- **Sesgos y alucinación**: al derivar de checkpoints base sin datos de alineación específicos publicados, se mantienen los sesgos y la tendencia a alucinar del modelo original; no hay evidencia en la ficha de mitigaciones adicionales.
- **Versión de RCDL**: con RCDL 0.10.0 los prompts de longitud impar-múltiplo de 64 + 2 producen salidas incorrectas; es obligatorio ≥ 0.10.1 (y ≥ 0.12.0 en RK3576).
- **Memoria**: la build consume ~3,5 GB de RAM, lo que puede ser limitante en placas con 4 GB compartidos con el sistema.
- **Temperatura**: en RK3588S con gobernadores por defecto la placa se estabiliza a 69 °C tras 10 minutos de generación continua; en cargas más largas conviene monitorización térmica.
- **Visión**: la imagen se procesa en parches de hasta 576×16×16; imágenes de mayor resolución se redimensionan y pueden perder detalle fino.

## Enlaces
- Repositorio: https://huggingface.co/ruisv/rcdl-lfm3
- Licencia (copia en el repo): https://huggingface.co/ruisv/rcdl-lfm3/blob/main/lfm3-1.7b-w8/LICENSE
- Modelo base LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base LFM3-VL-2B: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Librería RCDL: https://github.com/ruisv/rcdl
- Guía de modelos de lenguaje RCDL: https://github.com/ruisv/rcdl/blob/main/docs/LLM.md#liquidais-lfm3-models-and-d1
- Liquid AI: https://www.liquid.ai/
