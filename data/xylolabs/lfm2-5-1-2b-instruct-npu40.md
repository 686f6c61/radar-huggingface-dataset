# Xylolabs/LFM2.5-1.2B-Instruct-NPU40

## Resumen
LFM2.5-1.2B-Instruct-NPU40 es un export cuantizado del modelo instruct de 1,17B par&aacute;metros LiquidAI/LFM2.5-1.2B-Instruct (revisi&oacute;n `b9d816ab510f9a28dca37cb182e9da8b0226e13c`), preparado por Xylolabs para su despliegue en una tarjeta NPU PCIe mediante el compilador `xylo-npu-compiler`. El modelo base forma parte de la familia LFM2.5 de Liquid AI, dise&ntilde;ada expl&iacute;citamente para inferencia en dispositivo (on-device): arquitectura h&iacute;brida de convoluciones cortas y atenci&oacute;n, 32.768 tokens de contexto y una cuantizaci&oacute;n W8A16 (Global8) que comprime el checkpoint a un &uacute;nico fichero `.n40pack` de 1,46 GB.

Su inter&eacute;s pr&aacute;ctico radica en que traslada un modelo conversacional de 1,2B multiling&uuml;e (ocho idiomas, incluido el espa&ntilde;ol) a hardware NPU de bajo consumo que normalmente no puede ejecutar modelos en BF16. El resultado mantiene el pipeline `text-generation` y el formato de conversaci&oacute;n original, pero est&aacute; atado a la pila de ejecuci&oacute;n de Xylolabs (`npu40-rt`), lo que lo convierte en una pieza de integraci&oacute;n m&aacute;s que en un modelo de prop&oacute;sito general.

Conviene se&ntilde;alar dos condiciones de uso: el paquete compilado y sus textos pasan a la licencia propietaria Xylolabs 1.0, mientras el modelo subyacente conserva LFM Open License v1.0, que exige licencia separada de Liquid AI para entidades con 10 millones de d&oacute;lares o m&aacute;s de ingresos anuales. Adem&aacute;s, la propia model card advierte de que la disposici&oacute;n actual de contenedores obliga a reconvertir los ficheros antes de que `npu40-rt` pueda cargarlos.

## Especificaciones t&eacute;cnicas

| Par&aacute;metro | Valor |
|---|---|
| Arquitectura | H&iacute;brida: 16 capas (10 bloques de convoluci&oacute;n doblemente con puerta + 6 bloques GQA de atenci&oacute;n) |
| Par&aacute;metros totales | 1,17B |
| Par&aacute;metros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizaci&oacute;n | W8A16 (Global8), empaquetado en `.n40pack` |
| Idiomas soportados | Ingl&eacute;s, &aacute;rabe, chino, franc&eacute;s, alem&aacute;n, japon&eacute;s, coreano y espa&ntilde;ol |
| Licencia | Archivos compilados: Xylolabs Proprietary License 1.0; modelo base: LFM Open License v1.0 |
| Formato de pesos | `.n40pack` (contenedor propietario para NPU PCIe); la versi&oacute;n original est&aacute; en formato nativo, GGUF, ONNX y MLX |

Otros datos relevantes de la model card: vocabulario de 65.536 tokens, cutoff de conocimiento a mediados de 2024, tama&ntilde;o del repositorio de 1,5 GB y fichero principal `lfm25_1p2b_inst_w8a16o16_global8.n40pack` de 1,46 GB.

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura h&iacute;brida que alterna bloques de convoluci&oacute;n corta con puerta (shortconv, etiquetados como double-gated convolution) y bloques de atenci&oacute;n con Grouped-Query Attention. Con 16 capas en total, solo 6 usan atenci&oacute;n expl&iacute;cita; el resto resuelve el contexto mediante convoluciones, lo que reduce el coste de memoria y de c&aacute;lculo frente a un transformer denso de tama&ntilde;o equivalente. Esa proporci&oacute;n explica que el modelo pueda ejecutarse en cpu y npu con un presupuesto de memoria por debajo de 1 GB seg&uacute;n el autor del modelo base.

El entrenamiento del checkpoint original incluido en la informaci&oacute;n disponible abarca una pre-entrenamiento ampliado de 10T a 28T tokens y una fase de refuerzo (reinforcement learning) a gran escala y en m&uacute;ltiples etapas, adem&aacute;s de un ajuste de instrucciones. No se detalla la composici&oacute;n exacta del dataset ni si hubo RLHF o DPO espec&iacute;ficos. La transformaci&oacute;n aplicada por Xylolabs sobre este checkpoint concreto es una cuantizaci&oacute;n de BF16 a W8A16/O16 (8 bits en pesos, 16 bits en activaciones, Global8) seguida del empaquetado en `.n40pack` para la NPU PCIe, trabajo realizado por Jiyong Youn (hletrd) en Xylolabs Inc.

## Capacidades
- Generaci&oacute;n de texto conversacional multiling&uuml;e en ocho idiomas, con espa&ntilde;ol incluido.
- Ajuste de instrucciones de prop&oacute;sito general orientado a asistente (pipeline `text-generation`).
- Ventana de 32.768 tokens, adecuada para documentos largos y di&aacute;logos multi-turno.
- Par&aacute;metros de generaci&oacute;n recomendados por el autor: temperatura 0,1, top_k 50 y penalizaci&oacute;n por repetici&oacute;n de 1,05.
- No se documentan en la informaci&oacute;n disponible capacidades de tool calling, agentes, razonamiento en m&uacute;ltiples pasos, visi&oacute;n ni audio: el modelo es de texto puro y esas capacidades corresponden a otras variantes de la familia (Thinking, VL, Audio).
- No se menciona un modo de razonamiento con etiquetas think en este checkpoint; el ajuste es de tipo instruct convencional.

## Casos de uso
- Asistentes conversacionales en borde para kioscos, terminales o electrodom&eacute;sticos: un modelo de 1,17B con 32.768 tokens de contexto puede mantener di&aacute;logos multi-turno sin salir del dispositivo, gestionando el estado local sin exponer datos a la nube.
- Atenci&oacute;n al cliente en espa&ntilde;ol y otros siete idiomas: el multiling&uuml;ismo nativo permite atender consultas en Espa&ntilde;a y mercados europeos con un &uacute;nico despliegue, sin modelos de traducci&oacute;n adicionales.
- Resumen y clasificaci&oacute;n de documentos locales en port&aacute;tiles con NPU: al tener contexto de 32K y memoria reducida, es viable procesar informes o correos extensos en dispositivos port&aacute;tiles sin red.
- Transcripci&oacute;n y reescritura en aplicaciones de notas: combinar una entrada de voz con un modelo de texto corto permite generar res&uacute;menes y puntuaciones directamente en el equipo.
- Rellaw/autocompletado en herramientas de escritorio para PDP o plataformas de gesti&oacute;n: la baja latencia t&iacute;pica de un modelo de ~1,2B cuantizado lo hace apto para sugerencias interactivas dentro de aplicaciones de escritorio.
- Filtrado y moderaci&oacute;n en local: permite clasificar mensajes o detectar contenido sensible antes de enviarlo a un servicio externo, reduciendo la exposici&oacute;n de datos.
- Prototipado de pipelines de inferencia en etapas tempranas: el modelo sirve para validar el flujo con `transformers` o `vllm` antes de empaquetar en NPU, dado que dispone de exportaciones GGUF, ONNX y MLX del mismo checkpoint.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informaci&oacute;n disponible. La model card del fabricante original s&iacute; ofrece cifras de velocidad declaradas para el modelo base: 239 tokens por segundo en decodificaci&oacute;n sobre cpu AMD y 82 tokens por segundo en npu m&oacute;vil, as&iacute; como ejecuci&oacute;n con menos de 1 GB de memoria, pero no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones con modelos rivales. No se ha trasladado ning&uacute;n dato de rendimiento espec&iacute;fico para esta versi&oacute;n cuantizada W8A16 en NPU PCIe.

## Requisitos de hardware
- VRAM / memoria estimada: el fichero de pesos ocupa 1,46 GB en W8A16; con buffers de inferencia y contexto de trabajo la huella se sit&uacute;a en el entorno de 1,6-2 GB, aunque la model card no publica una cifra cerrada para esta versi&oacute;n.
- GPU/NPU recomendadas: tarjeta NPU PCIe compatible con `xylo-npu-compiler` y `npu40-rt` (formato `.n40pack`). No se aclara en la informaci&oacute;n disponible un listado de tarjetas concretas.
- Consumer GPU: el checkpoint original en BF16 (aproximadamente 2,3 GB de pesos) y las variantes GGUF caben sin problema en GPUs de 6-8 GB, como uma RTX 3060, RTX 4060 o RTX 4090. Esta versi&oacute;n `.n40pack` no est&aacute; pensada para ejecutarse en GPU.
- Opciones de despliegue: `npu40-rt` para el fichero `.n40pack`; para el modelo base, `transformers`, `vllm`, `llama.cpp` (GGUF), ONNX Runtime y MLX en Apple Silicon.
- Latencia y throughput: 239 tok/s (decode en cpu AMD) y 82 tok/s (npu m&oacute;vil) seg&uacute;n la model card del upstream; no se aportan mediciones de esta cuantizaci&oacute;n en NPU PCIe.

## Comparativa con modelos similares

| Modelo | Par&aacute;metros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-NPU40 (este) | 1,17B | 32.768 | `.n40pack` W8A16 | Xylolabs Proprietary 1.0 / LFM Open v1.0 | Creado por Xylolabs; requiere `npu40-rt` |
| LFM2.5-1.2B-Instruct (original) | 1,17B | 32.768 | Nativo, GGUF, ONNX, MLX | LFM Open License v1.0 | Ejecutable en cpu, gpu, npu m&oacute;vil y Apple Silicon |
| LFM2.5-1.2B-Thinking | 1,2B | 32.768 | Nativo y cuantizaciones | LFM Open License v1.0 | Variante orientada a razonamiento del mismo modelo |
| LaMDA/Qwen3-1.7B (comparables de 1-2B) | 1,7B | 32.768 | Nativo, GGUF | Apache-2.0 (seg&uacute;n release p&uacute;blica) | No disponible en la informaci&oacute;n proporcionada; se cita solo como referencia de categor&iacute;a |

Nota: los datos de la fila de comparaci&oacute;n con Qwen3-1.7B no provienen de la informaci&oacute;n disponible y solo se incluyen como referencia de la categor&iacute;a. No se dispone de otros modelos comparables detallados en el material proporcionado.

## Limitaciones y advertencias
- Licencia propietaria en las piezas compiladas: el fichero `.n40pack` y los textos a&ntilde;adidos quedan bajo Xylolabs Proprietary License 1.0; el modelo base mantiene LFM Open License v1.0, que exige licencia separada de Liquid AI para entidades con 10 millones de d&oacute;lares o m&aacute;s de ingresos anuales.
- Dependencia de runtime: `npu40-rt` solo puede cargar estos ficheros despu&eacute;s de que se sustituyan por copias convertidas; la model card indica que el contenedor actual es antiguo, por lo que el uso inmediato est&aacute; condicionado a un paso de conversi&oacute;n.
- Limitaci&oacute;n de hardware: no es un modelo portable; su ejecuci&oacute;n fuera de la NPU PCIe de Xylolabs no est&aacute; soportada con este formato.
- Riesgo de alucinaci&oacute;n: el modelo base tiene una ventana de conocimiento que GMT a mediados de 2024 y un tama&ntilde;o de 1,17B, lo que lo hace propenso a errores factuales en consultas de dominio abierto; su uso requiere verificaci&oacute;n.
- Sesgos: no se documentan evaluaciones de sesgo o seguridad en la informaci&oacute;n disponible para esta versi&oacute;n ni para la original.
- Limitaciones de idioma: se soportan ocho idiomas, pero no hay m&eacute;tricas por idioma; el espa&ntilde;ol est&aacute; incluido, aunque su rendimiento relativo al ingl&eacute;s no se especifica.
- Ausencia de tool calling y de modos de razonamiento expl&iacute;cito: para flujos de agentes o integraci&oacute;n con APIs conviene usar la variante Thinking o valorar otros modelos.
- Cuantizaci&oacute;n W8A16: introduce p&eacute;rdida de precisi&oacute;n frente al BF16 original; no se han publicado evaluaciones que cuantifiquen esa degradaci&oacute;n.
- Repositorio con 0 descargas y 0 "likes" en la fecha de consulta: no hay evidencia p&uacute;blica de adopci&oacute;n ni de pruebas de terceros.

## Enlaces
- [Hugging Face: Xylolabs/LFM2.5-1.2B-Instruct-NPU40](https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-NPU40)
- [Modelo base: LiquidAI/LFM2.5-1.2B-Instruct](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct)
- [Repositorio del compilador xylo-npu-compiler](https://github.com/XylolabsInc/xylo-npu-compiler)
- [Repositorio tensix-bfp-gptq (activos y herramientas de Xylolabs)](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Blog de Liquid AI: presentaci&oacute;n de LFM2.5](https://www.liquid.ai/blog/introducing-lfm2-5-the-next-generation-of-on-device-ai)
- [Playground de Liquid AI](https://playground.liquid.ai/)
- [Documentaci&oacute;n de LFM](https://docs.liquid.ai/lfm/getting-started/welcome)
- [LEAP (plataforma de Liquid AI)](https://leap.liquid.ai/)
- [Discord de Liquid AI](https://discord.com/invite/liquid-ai)
- [Modelo relacionado: LFM2.5-1.2B-Base](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base)
- [Modelo relacionado: LFM2.5-1.2B-Thinking](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking)
- [Modelo relacionado: LFM2.5-1.2B-Instruct-GGUF](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF)
- [Modelo relacionado: LFM2.5-1.2B-Instruct-ONNX](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-ONNX)
- [Modelo relacionado: LFM2.5-1.2B-Instruct-MLX-8bit](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-MLX-8bit)
- [Paper asociado (arXiv:2511.23404)](https://arxiv.org/abs/2511.23404)
