# XeWay/Muse-Glimmer-1.5-30B-AutoRound-Native-INT3

## Resumen

Muse Glimmer 1.5 30B AutoRound Native INT3 es un paquete de pesos cuantizados publicado por XeWay para su motor de inferencia local XeWay 2.0, orientado a GPUs Intel Arc (Alchemist y Battlemage) y compatible con API OpenAI y Anthropic. Se construye sobre el modelo multimodal Muse Glimmer 1.5 30B (pipeline `image-text-to-text`) y sobre la variante MXFP4 Mixed W4A16 de intel-ai, más el drafter assistant de 5 capas. El paquete ocupa 17,8 GB (16,6 GiB) en disco y 13,9 GB (13,0 GiB) residentes en cargas de trabajo.

El modelo es una arquitectura densa de 52 capas con atención SWA/NoPE y una torre de visión de 50 capas. El pack se distribuye en formato nativo XeWay (`xeway-native-plain-v1`, sin GGUF), con visión y drafter empaquetados por separado (`vision.bin` y `dflash2.pack`), y aplica una cuantización mixta: MXFP4 sin pérdida para embeddings, `lm_head`, capas de frontera y proyecciones de atención/`ffn_down` en capas NoPE, y AutoRound3 de 3,25 bpw para el resto. Su relevancia radica en ofrecer un despliegue de 30B multimodal en una sola Intel Arc Pro B70 de 32 GB con decodificación especulativa y tool calling ATEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas SWA/NoPE, hidden 6656, FFN 19968, torre de vision de 50 capas |
| Parametros totales | 30B (modelo base Muse Glimmer 1.5 30B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 1M tokens |
| Tipos de cuantizacion | Mixta: MXFP4 sin perdida + AutoRound3 MSE-optimal (3,25 bpw) con clipping |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | XeWay Native (`xeway-native-plain-v1`): `tensors.bin`, `vision.bin`, `dflash2.pack`, `xeway_model.json`; sin GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con atención de ventana deslizante y sin codificación posicional (SWA/NoPE), dimensión oculta de 6656 y FFN de 19968. La torre de visión consta de 50 capas empaquetadas nativamente en `vision.bin` (3,85 GB) con slabs temporales divididos para imágenes y vídeo de marcos emparejados. El drafter de decodificación especulativa es un modelo assistant oficial de 5 capas empaquetado en `dflash2.pack` (1,71 GB).

El pack se repackea desde `intel-ai/Muse-Glimmer-1.5-30B-MXFP4-Mixed-W4A16` (revisión `cad6c568aa63f1a37557d90f265d6437f72c6c19`) y `meta-models/Muse-Glimmer-1.5-30B-assistant` siguiendo el Intel Arc Quantization Playbook de XeWay. Las capas 0, 1, 50 y 51, los embeddings y el `lm_head` se mantienen en MXFP4 sin pérdida; el resto de proyecciones densas se cuantizan con AutoRound3 calibrado con MSE y clipping. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que el pack no incluye esos datos del modelo original.

## Capacidades

- Generación de texto y razonamiento en un modelo denso de 30B con contexto de hasta 1M tokens.
- Comprensión de imágenes (pipeline `image-text-to-text`) y vídeo de marcos emparejados mediante slabs temporales.
- Tool calling ATEM, verificado con test de llamada a herramienta correcto.
- Decodificación especulativa nativa con el drafter DFlash2 (aceptación de borrador del 57,7 % en la prueba publicada).
- Sanity check de capacidades matemáticas y repetibilidad superado (5/5 y nota 391).
- Compatibilidad de API OpenAI y Anthropic a través del motor XeWay.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con ventana de hasta 1M tokens permiten arrastrar historial extenso y documentos de referencia sin truncar el contexto.
- Análisis de documentos con imágenes: el modelo procesa de forma nativa páginas escaneadas o capturas y responde preguntas sobre ellas en el mismo flujo de chat.
- Automatización de agentes con tool calling: el soporte ATEM permite encadenar llamadas a herramientas desde un servidor local expuesto por la API compatible con OpenAI/Anthropic.
- Generación de código asistida en local: un 30B denso con contexto largo es adecuado para rellenar código en repositorios grandes en entornos sin acceso a la nube, en hardware Intel Arc.
- Procesamiento de vídeo de pares de muros/escenas: el empaquetado de slabs temporales para vídeo de marcos emparejados permite tareas de seguimiento o inspección visual sobre clips cortos.
- Despliegue en estaciones de trabajo con una sola GPU Intel Arc Pro B70: la cuantización mixta reduce la huella residente a 13,9 GB, dejando margen para el presupuesto de contexto en 32 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento verificado en el modelo card es una decodificación de 48,1 tok/s en 1× Intel Arc Pro B70 32 GB con `release/xeway-2.0.0`, carga en 24,0 s y aceptación de borrador del 57,7 % con `dflash2.pack`. No se han encontrado resultados de MMLU, HumanEval, GSM8K ni similares para este pack.

## Requisitos de hardware

- VRAM estimada: 13,9 GB (13,0 GiB) residentes en pesos + drafter; el repo en disco ocupa 17,8 GB (16,6 GiB), incluyendo `vision.bin` (3,85 GB) y `dflash2.pack` (1,71 GB).
- GPU verificada: 1× Intel Arc Pro B70 32 GB (release `xeway-2.0.0`), con carga en 24,0 s y decode de 48,1 tok/s.
- GPUs soportadas por el motor: Intel Arc Alchemist y Battlemage, escalando de 1 a 8 tarjetas.
- Cabe en consumer GPU Intel Arc con al menos 16 GB; el modelo card no publica requisitos para GPUs NVIDIA o AMD, y el formato nativo XeWay no está pensado para ellas.
- Opciones de despliegue: motor XeWay 2.0.0 o superior, con API compatible con OpenAI y Anthropic; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato no es GGUF.
- Latencia y throughput: decodificación de 48,1 tok/s con drafter; no se publican latencias de prefill ni throughput de visión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamaño en disco | Licencia | Verificado en |
|---|---|---|---|---|---|---|
| XeWay/Muse-Glimmer-1.5-30B-AutoRound-Native-INT3 (este) | 30B denso | hasta 1M | XeWay Native (INT3 mixto) | 17,8 GB | Apache-2.0 | 1× Arc Pro B70 32 GB |
| XeWay/Muse-Glimmer-1.5-30B-AutoRound-Native-MXFP4 | 30B denso | hasta 1M | XeWay Native (MXFP4) | 20,4 GB | Apache-2.0 | 1× Arc Pro B70 32 GB |
| intel-ai/Muse-Glimmer-1.5-30B-MXFP4-Mixed-W4A16 | 30B denso | hasta 1M | MXFP4 | no disponible | Apache-2.0 | no disponible |
| meta-models/Muse-Glimmer-1.5-30B | 30B denso | hasta 1M | no disponible | no disponible | Apache-2.0 | no disponible |

La variante MXFP4 del mismo autor mantiene pesos sin pérdida y ocupa 20,4 GB (16,5 GB residentes), frente a 17,8 GB (13,9 GB residentes) de esta INT3; el modelo card advierte de que no existe una variante INT2 derivada porque falló el control de calidad en vivo (`0/5` sanity, colapso por repetición).

## Limitaciones y advertencias

- El pack está acoplado al motor XeWay y no se ofrece en formatos estándar como GGUF o safetensors, lo que limita su portabilidad a otros entornos de inferencia.
- Los datos de idiomas soportados no están disponibles; no se puede garantizar rendimiento multilingüe.
- La cuantización AutoRound3 a 3,25 bpw introduce degradación potencial aunque el autor publique un sanity check 5/5; no hay benchmarks estandarizados que cuantifiquen la pérdida frente al modelo MXFP4.
- El modelo card prohíbe derivaciones INT2 por fallos de calidad, señal de que las cuantizaciones más agresivas no son fiables en este modelo denso.
- La licencia Apache-2.0 del pack y del base model es permisiva para uso comercial; el motor XeWay es MIT. No se identifican otras restricciones en la información disponible.
- No se documentan sesgos conocidos, riesgo de alucinación ni restricciones de contexto específicas más allá de la ventana de hasta 1M tokens declarada, por lo que deben asumirse los habituales de un modelo multimodal de este tamaño.
- El contexto de 1M tokens no se ha verificado con pruebas publicadas en la información disponible; el único rendimiento cifrado es a secuencia corta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XeWay/Muse-Glimmer-1.5-30B-AutoRound-Native-INT3
- Variante primaria MXFP4: https://huggingface.co/XeWay/Muse-Glimmer-1.5-30B-AutoRound-Native-MXFP4
- Base model cuantificado: https://huggingface.co/intel-ai/Muse-Glimmer-1.5-30B-MXFP4-Mixed-W4A16
- Assistant drafter: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
- Intel Arc Quantization Playbook: https://github.com/WelcomeToTheWeb/XeWay/blob/main/docs/INTEL_QUANTIZATION_PLAYBOOK.md
