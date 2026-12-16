# ngoan/milmmt-46-1b-v128k-sm8850-exp

## Resumen

`ngoan/milmmt-46-1b-v128k-sm8850-exp` es un paquete experimental de bundles LiteRT-LM derivados del modelo base `xiaomi-research/MiLMMT-46-1B-v1.0`, con vocabulario ampliado a 131.072 tokens en cuatro idiomas y escalado residual exacto `s=1/32`. Lo publica el usuario `ngoan` y esta orientado a benchmarking en dispositivo real sobre Snapdragon 8 Elite Gen 5 (SM8850, QNN 2.50 / HTP v81). No es un modelo nuevo entrenado desde cero, sino una reempaquetadura y cuantizacion del modelo base para ejecucion en NPU y CPU de plataformas moviles Qualcomm.

El repositorio ocupa 3,6 GB e incluye tres variantes de pesos LiteRT-LM: una en FP16 puro para HTP v81 (1.700,08 MB), una `a16w8` con `float_norm` y sin cuantizar la salida de logits de decodificacion (1.033,50 MB), y una variante CPU con cuantizacion dinamica `wi8_afp32` (886,90 MB). Su relevancia es practica: permite validar el modelo base en hardware movil real antes de un flujo QDC (Qualcomm Device Cloud) y comparar precision frente a tamano en NPU y CPU.

La ficha se basa unicamente en la informacion disponible en Hugging Face; no hay model card completa del autor ni datos de entrenamiento, benchmarks o evaluaciones publicadas en la fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de `xiaomi-research/MiLMMT-46-1B-v1.0`; formato LiteRT-LM) |
| Parametros totales | no disponible (el nombre del base indica 1B; no se confirma en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la etiqueta `v128k` sugiere vocabulario de 131.072 tokens, no necesariamente contexto de 128k) |
| Tipos de cuantizacion | FP16 puro; `a16w8` con `float_norm`; CPU `dynamic_wi8_afp32` |
| Idiomas soportados | no disponible (la model card menciona vocabulario de 4 idiomas, sin detallar cuales) |
| Licencia | gemma |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamano del repositorio | 3,6 GB |
| Libreria | litert-lm |
| Modelo base | `xiaomi-research/MiLMMT-46-1B-v1.0` |
| Hardware objetivo | Snapdragon 8 Elite Gen 5 (SM8850, QNN 2.50 / HTP v81) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `MiLMMT-46-1B-v1.0`: no se especifica si es un transformer denso, MoE o hibrido, ni el numero exacto de capas, dimensiones o cabeceras. El paquete publicado es una conversion a LiteRT-LM con tres artefactos diferenciados por backend y precision: `npu_v3h_res32_v128k_pure_fp16` (FP16 puro para HTP v81), `npu_v3i_res32_v128k_a16w8_fl` (activaciones de 16 bits y pesos de 8 bits, con `float_norm` y la salida de logits de decodificacion sin cuantizar) y `cpu_int8_v128k` (cuantizacion dinamica `wi8_afp32` con prefill configurable a 32, 64 y 128).

La innovacion tecnica destacable es el escalado residual exacto `s=1/32` aplicado en las variantes NPU, junto con el vocabulario ampliado a 131.072 tokens en cuatro idiomas. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base recibio RLHF, DPO o tecnicas similares. Tampoco se documenta ninguna tecnica de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto: capacidad presumible por tratarse de un modelo de lenguaje, pero no documentada en la fuente.
- Razonamiento, codigo y matematicas: no disponible.
- Vision: no disponible (el prefijo `MiLMMT` podria sugerir multimodalidad, pero no se confirma en la informacion proporcionada).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card indica vocabulario de cuatro idiomas, sin especificar cuales ni el nivel de competencia.
- Capacidades especiales: ejecucion optimizada en NPU HTP v81 de Qualcomm y en CPU mediante LiteRT-LM; escalado residual exacto `s=1/32`; vocabulario de 131.072 tokens.

## Casos de uso

- Benchmarking en dispositivo movil real: el paquete esta disenado explicitamente para medir latencia y precision en Snapdragon 8 Elite Gen 5 antes de un flujo QDC. Se usaria cargando los tres bundles en el dispositivo y comparando la variante FP16 frente a `a16w8` y CPU `wi8_afp32`.
- Validacion de cuantizacion en NPU: la variante `a16w8` con `float_norm` y logits sin cuantizar permite evaluar la perdida de calidad frente a FP16 puro en un mismo hardware, util para decidir el compromiso precision/tamano en produccion.
- Prototipado de asistentes on-device: un modelo de ~1B en formato LiteRT-LM con vocabulario de 131.072 tokens puede integrarse en aplicaciones Android que requieran inferencia local sin conexion, sujeto a validar la calidad real del modelo base.
- Investigacion en despliegue LiteRT-LM: el repositorio sirve como referencia de configuracion de bundles LiteRT-LM para HTP v81 (QNN 2.50), incluyendo parametros de prefill 32/64/128 en la variante CPU.
- Evaluacion comparativa de vocabularios ampliados: la variante `v128k` permite estudiar el impacto de un vocabulario de 131.072 tokens en tamano de embedding, latencia y calidad frente al modelo base original.
- Pruebas de regresion de precision: al ser una conversion experimental, puede usarse para detectar diferencias de salida entre el modelo base y los bundles cuantizados antes de adoptar el modelo en un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los bundles ocupan 1.700,08 MB (FP16 NPU), 1.033,50 MB (`a16w8` NPU) y 886,90 MB (CPU `wi8_afp32`); el repositorio completo ocupa 3,6 GB.
- GPU/NPU recomendadas: Snapdragon 8 Elite Gen 5 (SM8850) con HTP v81 y QNN 2.50 para las variantes NPU; cualquier CPU compatible con LiteRT-LM para la variante CPU.
- Cabe en hardware consumer: si, en dispositivos moviles con Snapdragon 8 Elite Gen 5; no se documenta compatibilidad con GPU de escritorio (A100, H100, RTX 4090) porque el formato `.litertlm` esta orientado a LiteRT-LM.
- Opciones de despliegue: LiteRT-LM (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el proposito declarado del paquete es precisamente medirlos en dispositivo real.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de los bundles, por lo que no es posible una comparativa cuantitativa fiable. Como referencia estructural:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ngoan/milmmt-46-1b-v128k-sm8850-exp` | no disponible (~1B por nombre del base) | no disponible | `.litertlm` | gemma | Hugging Face (0 descargas, experimental) |
| `xiaomi-research/MiLMMT-46-1B-v1.0` | no disponible (~1B por nombre) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Paquete experimental: la propia model card lo etiqueta como "experimental" y "pre-QDC staging"; no debe asumirse estabilidad para produccion.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de calidad, alucinacion o rendimiento en tareas concretas.
- Licencia `gemma`: impone restricciones de uso comercial y obligaciones de atribucion propias de la familia Gemma; es necesario revisar los terminos antes de cualquier despliegue.
- Hardware muy especifico: las variantes NPU estan dirigidas a Snapdragon 8 Elite Gen 5 (SM8850, HTP v81, QNN 2.50); en otro hardware solo seria aplicable la variante CPU.
- Idiomas no detallados: se mencionan cuatro idiomas en el vocabulario, pero no se especifican cuales ni su cobertura real.
- Sin informacion sobre sesgos, seguridad o datos de entrenamiento del modelo base.
- Repositorio con 0 descargas y 0 likes: no hay senales de adopcion ni soporte comunitario.
- El sufijo `v128k` se refiere al vocabulario de 131.072 tokens, no a una ventana de contexto de 128.000 tokens; no confundir ambos conceptos.

## Enlaces

- Hugging Face: https://huggingface.co/ngoan/milmmt-46-1b-v128k-sm8850-exp
- Modelo base: https://huggingface.co/xiaomi-research/MiLMMT-46-1B-v1.0
- LiteRT-LM (libreria declarada): no se proporciona enlace en la informacion disponible.
- Paper, blog o demo: no disponible.
