# Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4

## Resumen

Clef-flash para Tenstorrent Tensix es una versión cuantizada del modelo Cloudflare/clef-flash, publicada por Xylolabs y optimizada para ejecutarse en NPUs de Tenstorrent (arquitecturas Wormhole y Blackhole). No es un modelo generativo al uso, sino un modelo de decisión y clasificación: recibe un estado estructurado (por ejemplo, un JSON con datos de facturación) y un conjunto de preguntas con opciones permitidas, y devuelve una distribución de probabilidad sobre cada opción en una sola pasada hacia delante. El modelo base tiene 9.409.813.744 parámetros según los pesos en safetensors.

La relevancia de esta ficha está en la cuantización: Xylolabs aplica block floating point de 4 bits (bfloat4_b) a las proyecciones de atención, DeltaNet y MLP, dejando el resto en bf16, con un tamaño empaquetado de unos 9,12 GB frente a los 25 GB del repositorio. La divergencia media medida (KL medio de 0,0084616933 frente a BF16) sobre 44 registros y 55 preguntas indica una degradación muy contenida para una cuantización de 4 bits.

El modelo está pensado para integrarse en pipelines de decisión automatizada donde la salida es una elección entre opciones acotadas (clasificación, validación de campos, preguntas sí/no), no texto libre. Soporta inglés y coreano, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y capas DeltaNet (modelo de decisión/classification sobre el backbone de Cloudflare/clef-flash) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 16.384 tokens en la evaluación publicada (rango de registros de 152 a 16.384 tokens) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atención, DeltaNet y MLP; resto en bf16; opción de empaquetado BFP8 con `--as bfp8` |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp4-packed/` con tiles Tensix); requiere código custom (`joint_schema_model`) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash es un transformer con capas de atención y DeltaNet, según se desprende de la descripción de la cuantización, que aplica bfloat4_b específicamente a "Attention, DeltaNet and MLP". Esta ficha no dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; esos datos corresponden a la model card de Cloudflare/clef-flash, no incluida aquí.

La innovación técnica de esta release es el pipeline de cuantización de Xylolabs (tensix-bfp-gptq v0.1.0): block floating point de 4 bits con escalas por bloque, almacenamiento en formato de tiles Tensix y verificación tensor a tensor contra los pesos publicados. La carpeta `bfp4-packed/` contiene los mismos valores que `bfp4/` pero almacenados como bytes de tile Tensix, idénticos salvo el signo del cero (-0.0 se carga como +0.0), y se carga con tensix-runner 1cd8d64 o posterior. El modelo evalúa todas las opciones permitidas en un único forward pass, lo que reduce la latencia frente a esquemas de generación autoregresiva para tareas de clasificación.

## Capacidades

- Clasificación y decisión sobre opciones acotadas: devuelve logits y probabilidades por cada opción permitida de cada pregunta.
- Preguntas de tipo elección múltiple (`choice`) con criterios etiquetados y preguntas de tipo sí/no (`noul`, según el ejemplo de la model card).
- Procesamiento de estados estructurados (JSON) como entrada, con preguntas anidadas.
- Evaluación de múltiples preguntas en un solo forward pass.
- Soporte de registros largos: la evaluación cubre entradas de 152 a 16.384 tokens.
- Capacidades multilingües limitadas a inglés y coreano.
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante TT-NN, además de CUDA con Transformers.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión ni audio.

## Casos de uso

- Validación de facturas y documentos financieros: el modelo recibe el estado de una factura (proveedor, importe, moneda, estado) y responde preguntas de elección como el estado del pago o umbrales de importe, tal como muestra el ejemplo de la model card.
- Clasificación de tickets de soporte: con un estado estructurado del ticket y un conjunto de categorías permitidas, el modelo devuelve la distribución de probabilidad por categoría en una sola pasada.
- Extracción de decisiones en pipelines ETL: dado un registro JSON y preguntas de sí/no, se usa como paso de validación determinista antes de escribir en la base de datos.
- Moderación o triaje por reglas: con criterios etiquetados explícitos, el modelo puntúa cada opción permitida, lo que facilita auditar por qué se tomó una decisión.
- Despliegue en hardware Tenstorrent: al estar cuantizado a BFP4 y empaquetado en tiles Tensix, encaja en entornos con NPUs Wormhole o Blackhole donde no hay GPU disponible.
- Evaluación de formularios y encuestas: clasificación de respuestas de texto libre contra opciones predefinidas, con contexto de hasta 16.384 tokens para formularios largos.
- Enrutamiento de documentos multilingües inglés-coreano: clasificación de documentos en estos dos idiomas dentro de un flujo de gestión documental.

## Benchmarks y rendimiento

La model card publica una única métrica de fidelidad de cuantización, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproduce a continuación:

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 (BFP4) | 0,0084616933 |
| Registros evaluados | 44 |
| Preguntas evaluadas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud de registro | 152 a 16.384 tokens |
| Tamano empaquetado BFP4 | 9,12 GB |
| Tamano empaquetado BFP4 packed | 9,14 GB |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en CUDA: alrededor de 9-10 GB en BFP4 (pesos empaquetados de 9,12 GB) más overhead de activaciones y contexto; el repositorio completo ocupa 25 GB.
- GPU recomendadas: cualquier GPU con al menos 12-16 GB de VRAM para BFP4; A100, H100 o RTX 4090 son adecuadas. El ejemplo de la model card usa `device="cuda"`.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) para la variante BFP4.
- NPUs soportadas: Tenstorrent Wormhole y Blackhole mediante tt-metal y TT-NN, con layout de tiles y `ttnn.bfloat4_b`.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch y CUDA; TT-NN para Tensix; tensix-runner 1cd8d64 o posterior para la variante empaquetada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación en un solo forward pass por conjunto de preguntas sugiere menor latencia que esquemas autoregresivos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4 | 9,41 mil M | hasta 16.384 tokens (evaluado) | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix y CUDA |
| Cloudflare/clef-flash (modelo base) | 9,41 mil M | no disponible en esta ficha | bf16 | Apache 2.0 | GPU |
| Xylolabs/clef-flash-Tenstorrent-Tensix (variante sin BFP4) | 9,41 mil M | no disponible en esta ficha | bf16 / otras | Apache 2.0 | Tenstorrent Tensix |

No se dispone de información sobre otros modelos de decisión comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce distribuciones sobre opciones permitidas; no genera texto libre ni mantiene conversaciones.
- Idiomas limitados a inglés y coreano; el rendimiento en otros idiomas no está documentado.
- La cuantización BFP4 introduce una divergencia media de KL de 0,0084616933 frente a BF16; en decisiones sensibles conviene validar contra el modelo original.
- Requiere código custom (`joint_schema_model`, `pack_tensix.py`, `verify_grid.py`) y una versión concreta de Transformers (5.23.0); no es plug-and-play con pipelines estándar.
- El soporte en Tensix exige tt-metal, TT-NN y tensix-runner con versiones específicas; la variante `bfp4-packed/` solo carga con tensix-runner 1cd8d64 o posterior.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de calibración: las probabilidades por opción pueden estar mal calibradas en dominios alejados de los datos de entrenamiento del modelo base.
- Sesgos: no se documentan sesgos específicos en la información disponible; hereda los del modelo base Cloudflare/clef-flash.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en `NOTICE` y los helpers de Xylolabs mantienen los mismos términos (`CODE_LICENSE`).
- No se han publicado benchmarks de tareas estándar, por lo que la comparación con alternativas es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
