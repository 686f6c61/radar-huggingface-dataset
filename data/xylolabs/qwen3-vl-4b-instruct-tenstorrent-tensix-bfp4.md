# Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4 es una exportación cuantizada del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (NPUs Blackhole y Wormhole). El modelo original, desarrollado por Alibaba Qwen, es un vision-language model de 4.000 millones de parámetros que combina comprensión de texto e imagen con razonamiento visual, OCR, comprensión de vídeo y capacidades de agente visual.

La versión publicada por Xylolabs aplica una cuantización empaquetada en "tiles" específica para el hardware Tensix: las capas MLP se almacenan en `bfloat4_b`, las capas de atención en `bfloat8_b` y el resto en `bf16`. El repositorio ocupa 4,1 GB y está pensado para ejecutarse mediante `tensix-runner`, no mediante `transformers` estándar pese a la etiqueta de librería. Su relevancia radica en demostrar que modelos multimodales de 4B pueden desplegarse en hardware de inferencia alternativo a GPU con una degradación de calidad medida (KL medio de 0,0284 frente a BF16) y un consumo energético de 0,765 J/token en Blackhole p300c.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL: MRoPE intercalado, DeepStack de fusión ViT multi-nivel, alineación texto-marca temporal) |
| Parámetros totales | 4B (heredados del modelo base Qwen/Qwen3-VL-4B-Instruct; recuento del repo sin verificar) |
| Parámetros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 256K nativo, expandible a 1M (según la model card del modelo base) |
| Tipos de cuantización | `bfloat4_b` (MLP), `bfloat8_b` (atención), `bf16` (resto); empaquetado en tiles Tensix |
| Idiomas soportados | `en`, `ko` declarados en el repo; OCR del modelo base en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`), descomprimibles a `bf16` |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer denso multimodal que procesa texto e imagen de forma unificada. Incorpora tres innovaciones arquitectónicas destacadas: Interleaved-MRoPE, que distribuye las frecuencias posicionales sobre tiempo, anchura y altura para mejorar el razonamiento en vídeo de largo horizonte; DeepStack, que fusiona características de múltiples niveles del ViT para afinar la alineación imagen-texto; y alineación texto-marca temporal, que sustituye a T-RoPE para localizar eventos con precisión temporal en vídeo. El modelo soporta contexto nativo de 256K tokens ampliable a 1M.

La versión de Xylolabs no reentrena el modelo: aplica un pipeline de cuantización GPTQ empaquetada para Tensix (repositorio `tensix-bfp-gptq`), con cuantización de 4 bits en las capas MLP y 8 bits en atención. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto e imagen-texto (pipeline `image-text-to-text`).
- Razonamiento visual avanzado: percepción espacial 2D y 3D, juicio de posiciones, puntos de vista y oclusiones.
- Comprensión de vídeo de larga duración con indexación a nivel de segundo y alineación texto-marca temporal.
- OCR en 32 idiomas, robusto ante poca luz, desenfoque e inclinación, con soporte de caracteres raros y jerga.
- Agente visual: reconoce elementos de interfaces PC/móvil, comprende funciones e invoca herramientas.
- Generación de código visual: produce Draw.io, HTML, CSS y JS a partir de imágenes y vídeos.
- Razonamiento multimodal en STEM y matemáticas con análisis causal.
- Capacidades de agente y razonamiento multi-paso (edición Instruct, sin modo thinking extendido).
- Comprensión de texto a la par de LLM puros según la model card.

## Casos de uso

- Automatización de interfaces (GUI agents): el modelo reconoce elementos de pantalla, comprende su función e invoca herramientas, lo que permite automatizar flujos en PC y móvil sobre hardware Tensix de bajo consumo.
- Digitalización documental con OCR multilingüe: su OCR en 32 idiomas con soporte de documentos largos y estructura compleja lo hace adecuado para extraer texto de facturas, contratos y archivos históricos.
- Análisis de vídeo de vigilancia o industrial: la ventana de 256K–1M tokens y la alineación texto-marca temporal permiten localizar eventos concretos en grabaciones de horas.
- Generación de prototipos UI desde capturas: convierte imágenes o vídeos en código HTML/CSS/JS o diagramas Draw.io, útil en herramientas de diseño asistido.
- Asistentes de accesibilidad: descripción de escenas, lectura de textos en imágenes y localización espacial de objetos para usuarios con discapacidad visual.
- Inferencia en edge con restricciones energéticas: con 75,3 W y 0,765 J/token en Blackhole p300c, encaja en despliegues donde la eficiencia energética prima sobre el pico de rendimiento.
- Clasificación y razonamiento sobre imágenes médicas o científicas: percepción espacial 3D y razonamiento STEM permiten tareas de apoyo al diagnóstico y análisis de figuras técnicas.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `fc5416c`, `ttnn 0.83.0`; coincide con `transformers` en 32/32 tokens greedy). Ruta de texto:

| Métrica | Valor |
|---|---:|
| pp512 (tok/s) | 5.265 |
| tg128 d0 (tok/s) | 98,00 |
| tg128 d4096 (tok/s) | 81,92 |
| Potencia (W) | 75,3 |
| Energía (J/tok) | 0,765 |
| KL medio frente a BF16 | 0,0284 |

La model card del modelo base incluye gráficas comparativas de rendimiento multimodal y de texto puro para las variantes 4B y 8B, pero los valores numéricos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo está diseñado para NPUs Tenstorrent Tensix (Blackhole, Wormhole), no para GPU.
- Hardware objetivo: chip Tenstorrent Blackhole p300c (medido en TT-QuietBox 2, 180 W TDP). Requiere `tensix-runner` en versión `e4361257` o superior.
- Tamaño en disco: 4,1 GB para el paquete `bfp4-packed/`; el desempaquetado a `bf16` ocupa más.
- Despliegue: `tensix-runner run <carpeta>/bfp4-packed "<prompt>"`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma empaquetada; el desempaquetado a `bf16` se realiza con `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.
- Throughput: 5.265 tok/s en prefill (pp512) y 98 tok/s en generación (tg128) a contexto 0, bajando a 81,92 tok/s a contexto 4096.
- Eficiencia: 75,3 W y 0,765 J/token en decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4 | 4B | 256K (hasta 1M) | Apache 2.0 | Hugging Face, requiere Tensix |
| Qwen/Qwen3-VL-4B-Instruct (original) | 4B | 256K (hasta 1M) | Apache 2.0 | Hugging Face, GPU/CPU |
| Qwen3-VL-8B-Instruct | 8B | 256K (hasta 1M) | Apache 2.0 | Hugging Face, GPU/CPU |

La comparativa de rendimiento frente a otros modelos de la misma categoría no está disponible en la información proporcionada. La diferencia clave de esta variante es el hardware objetivo (NPU Tensix) y la cuantización empaquetada, no el rendimiento del modelo base.

## Limitaciones y advertencias

- El paquete está empaquetado en tiles Tensix y no se carga directamente con `transformers` estándar; requiere `tensix-runner` o desempaquetado previo.
- La cuantización a 4 bits en MLP introduce una degradación medible (KL medio de 0,0284 frente a BF16); no es equivalente al modelo original en precisión.
- Los idiomas declarados en el repositorio son solo `en` y `ko`; el soporte multilingüe del modelo base puede no estar garantizado en esta exportación.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Riesgo de alucinación inherente a modelos de 4B en tareas de razonamiento complejo y OCR de documentos degradados.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en `NOTICE`.
- El repositorio tiene 82 descargas y 0 likes; el ecosistema de herramientas y soporte es reducido en comparación con despliegues en GPU.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat Qwen: https://chat.qwenlm.ai/
- Papers referenciados: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
