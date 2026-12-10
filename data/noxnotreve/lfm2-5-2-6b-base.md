# NoxNotreve/LFM2.5-2.6B-Base

## Resumen

LFM2.5-2.6B-Base es un checkpoint base preentrenado de 2.700 millones de parametros desarrollado originalmente por Liquid AI. La version aqui descrita es un empaquetado en formato LiteRT-LM (`.litertlm`) publicado por el usuario NoxNotreve, orientado a ejecucion en dispositivo (on-device) sobre CPU mediante XNNPACK y sobre aceleradores NPU/TPU concretos: Qualcomm Snapdragon SM8850 (Hexagon HTP v81) y Google Tensor G6. El modelo no es un asistente conversacional afinado, sino una base para continuacion de texto sin formato de chat.

La arquitectura es un hibrido de convoluciones cortas con compuerta y atencion global agrupada (GQA): 30 capas en total, de las cuales 22 son convoluciones cortas de anchura 3 y 8 son capas de atencion global. El tamano oculto es 2.048, el intermedio 10.752 y el vocabulario 128.000 tokens. La ventana de contexto es de 2.048 tokens, una cifra reducida frente a los estandares actuales, coherente con su orientacion a inferencia en dispositivo.

Su relevancia radica en el empaquetado: ofrece tres variantes precompiladas con cuantizacion int8 por canal (`weight_only_wi8_afp32`) y despliegue 100 % offloaded en NPU/TPU en una sola particion, con paridad numerica verificada frente a la referencia en PyTorch. Esta pensado para desarrolladores que necesitan ejecutar un modelo de casi 3.000 millones de parametros en moviles de gama alta sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 22 convoluciones cortas con compuerta (anchura 3) + 8 capas de atencion global con GQA (`model_type="lfm2"`) |
| Parametros totales | 2.700 millones (2,70B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (KV + cache de convolucion) |
| Tipos de cuantizacion | int8 por canal (`dynamic_wi8_afp32`, `weight_only_wi8_afp32`) con reescalados fp16 potencia de dos; variante Tensor G6 con truncamiento `half` |
| Idiomas soportados | Arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano, japones, coreano, polaco, portugues, ruso, espanol, tailandes, vietnamita (16 idiomas) |
| Licencia | `lfm1.0` (etiquetada como `other`) |
| Formato de pesos | `.litertlm` (LiteRT-LM); pesos TFLite externos con `mmap` en la variante CPU; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue el diseno `lfm2` de Liquid AI: una columna de 30 capas que intercala convoluciones cortas con compuerta (gated short convolutions de anchura 3) y capas de atencion global con query grouping (GQA). Esta combinacion busca reducir el coste de atencion cuadratica manteniendo capacidad de modelado de dependencias largas dentro de la ventana de 2.048 tokens. El tamano oculto es 2.048, el intermedio 10.752 y el vocabulario de 128.000 entradas, con tokens especiales BOS `124894` y EOS `124900`.

El empaquetado LiteRT-LM aplica una cuantizacion int8 por canal con reescalados fp16 potencia de dos (`lm_head * 8`, MLP `w1`/`w3 * 4`), normalizacion `PlainRMSNorm`, guardas de tokens validos derivadas de mascara en la prefill de las convoluciones cortas y convoluciones de decodificacion con `tfl.sum(..., keepdim=True)`. El autor declara paridad numerica verificada frente a las salidas de referencia en PyTorch y CPU. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; al tratarse de un checkpoint base, no se espera un ajuste por preferencias.

## Capacidades

- Generacion de texto y continuacion de texto sin formato de chat (modelo base, no instruido).
- Razonamiento y conocimiento general derivados del preentrenamiento en 16 idiomas.
- Capacidades multilingues en arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano, japones, coreano, polaco, portugues, ruso, espanol, tailandes y vietnamita.
- Ejecucion portable en CPU mediante XNNPACK (Android arm64, Linux, macOS).
- Despliegue 100 % offloaded en NPU Qualcomm Hexagon HTP v81 (Snapdragon SM8850) y en TPU Google Tensor G6.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado y continuacion de texto en aplicaciones moviles: el modelo puede generar continuaciones a partir de un prompt crudo con `--use_session=true --async=false`, adecuado para editores o teclados predictivos que necesitan inferencia local sin red.
- Procesamiento de texto en el dispositivo por privacidad: al ejecutarse en CPU o NPU local, permite clasificar, resumir o reformatear texto sin enviar datos a servidores, util en sectores regulados.
- Generacion asistida en aplicaciones Android de gama alta: el bundle para Snapdragon SM8850 permite integrar generacion de texto en apps nativas con el SDK Kotlin/C++ de LiteRT-LM y `Backend.NPU`.
- Funciones de IA en dispositivos Pixel con Tensor G6: el bundle especifico permite desplegar el modelo mediante Play for On-Device AI y el runtime NPU de Google en Maven.
- Prototipado de pipelines on-device: la variante CPU en Python (`pip install litert-lm`) sirve para validar prompts y comportamiento antes de compilar para NPU.
- Filtrado y etiquetado de texto multilingue en el borde: con 16 idiomas cubiertos, puede emplearse para tareas de continuacion y scoring en dispositivos sin conexion.
- Investigacion sobre modelos hibridos conv-atencion: el paquete incluye `recipe/` con extensiones `litert-torch`, tests unitarios y scripts `build_lfm2_5.py` y `verify_lfm2_5.py` para reproducir la conversion y verificar paridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la variante CPU ocupa 2,80 GB en disco; la de Qualcomm SM8850, 3,05 GB; la de Google Tensor G6, 5,38 GB. El modelo requiere cargar los pesos int8 completos en memoria del dispositivo.
- GPU recomendadas: no se documenta soporte GPU; los backends son CPU (XNNPACK) y NPU/TPU especificos.
- Cabe en dispositivo movil de gama alta con Snapdragon SM8850 o Google Tensor G6; no se indica soporte para GPUs de consumo como RTX 4090 ni para A100/H100 mediante este empaquetado.
- Opciones de despliegue: `litert_lm_advanced_main` (CLI Android arm64), SDK Python `litert-lm` (macOS/Linux), SDK Kotlin/C++ de LiteRT-LM con `Backend.NPU` y runtime NPU de Google vía Maven.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Los buckets de prefill son `1024, 256, 64, 16, 4, 1`, lo que sugiere optimizacion para prompts de distinta longitud en el borde.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-Base (este empaquetado) | 2,70B | 2.048 | `.litertlm` (CPU, NPU Qualcomm, TPU Google) | `lfm1.0` | Hugging Face (NoxNotreve) |
| LiquidAI/LFM2.5-2.6B-Base (original) | 2,70B | 2.048 | Pesos originales (no detallado) | `lfm1.0` | Hugging Face (LiquidAI) |
| Alternativas on-device de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no un asistente instruido: no sigue instrucciones de forma fiable ni mantiene formato conversacional sin ajuste adicional.
- Ventana de contexto muy limitada (2.048 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion y de continuaciones incoherentes propio de un modelo base sin alineamiento.
- Sesgos potenciales heredados del corpus de preentrenamiento multilingue; no se documentan evaluaciones de sesgo.
- La licencia `lfm1.0` (etiquetada como `other`) impone condiciones especificas para uso comercial; debe revisarse el archivo `LICENSE` antes de desplegar en produccion.
- El empaquetado esta atado a backends concretos (XNNPACK, Hexagon HTP v81, Tensor G6); no es portable a otras NPU sin recompilacion.
- El autor del empaquetado no es Liquid AI; la paridad numerica la declara el publicador y conviene verificarla con `recipe/verify_lfm2_5.py`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Repositorio del empaquetado: https://huggingface.co/NoxNotreve/LFM2.5-2.6B-Base
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
- Guia de aceleracion NPU de LiteRT: https://developers.google.com/edge/litert/next/npu
- Play for On-Device AI: https://developers.google.com/edge/litert/next/npu
