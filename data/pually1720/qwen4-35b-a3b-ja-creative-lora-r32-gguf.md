# pually1720/Qwen4-35B-A3B-JA-Creative-LoRA-r32-GGUF

## Resumen

Qwen4-35B-A3B-JA-Creative-LoRA-r32-GGUF es un adaptador LoRA desmontable publicado por el usuario pually1720 para el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de la familia Qwen4. El adaptador no es un modelo completo: sus pesos suman 16.711.680 parametros (31,9 MiB en formato GGUF, 63,8 MiB en safetensors) y se aplica sobre las proyecciones 2D universales del modelo base para especializarlo en ficcion creativa y roleplay en japones, incluyendo contenido para adultos.

El objetivo del adaptador es corregir artefactos de code-switching (mezcla de ingles y chino) en la prosa creativa japonesa y mejorar el registro literario natural, manteniendo intactas las capacidades generales del modelo base mediante un mecanismo de activacion y desactivacion en caliente de aproximadamente 10 ms. Esta pensado para flujos de trabajo con llama.cpp y llama-server, con una licencia Apache 2.0 y un enfoque explicito en preservar rechazos ante dano severo.

Su relevancia practica reside en la modularidad: un unico adaptador de 31,9 MiB es compatible con distintas compilaciones GGUF del mismo base (128, 160, 192 y 256 expertos, ademas de una edicion 4-Tier para RTX 3060 de 12 GB), lo que permite alternar entre modo creativo japones y modo tecnico sin recargar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Qwen4-35B-A3B); rango r=32 sobre proyecciones 2D universales |
| Parametros totales | 16.711.680 (adaptador); el base Qwen4-35B-A3B declara 35B en el nombre, sin desglose de activos disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el adaptador; depende del base (las builds citadas mencionan 384K en la edicion 4-Tier) |
| Tipos de cuantizacion | LoRA en GGUF (31,9 MiB) y safetensors PEFT (63,8 MiB); el base admite cuantizaciones ScaleQAD e IQ4_NL (tabla engram) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama-server --lora) y safetensors (PEFT, 320/320 tensores) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 exclusivamente sobre modulos universales de 2D: `shared_expert.{gate,up,down}_proj` en las 40 capas y `self_attn.{q,k,v,o}_proj` en las 10 capas QSA (Qwen Sparse Attention), lo que suma 160 modulos objetivo. Esta seleccion de capas es la que permite que un unico fichero funcione sobre variantes del base con distinto numero de expertos (128, 160, 192 y 256) y sobre la edicion 4-Tier, ya que no toca las proyecciones especificas de los expertos enrutados.

El entrenamiento se realizo sobre unos 1,00M de tokens en japones con la siguiente composicion: datasets de roleplay NSFW y SFW sinteticos generados con DeepSeek-V3-0324 (filtrados programaticamente para excluir a menores, contenido no consentido, violencia extrema e ilegalidades; se descartaron 466 de 780 registros en el set NSFW), un corpus de escritura creativa japonesa generada con GLM4.5, un 10% de ancla de preservacion de rechazo ante dano severo y un 25% de replay KL con el profesor BF16 Top-64. La deriva de conocimiento general medida frente a la build 256-BF16 a escala 0,8 es de solo +0,0006 KLD medio (0,4454 a 0,4459), y el adaptador conserva los rechazos ante dano severo (4/4 en la prueba con 160 expertos).

## Capacidades

- Generacion de prosa creativa y ficcion en japones con registro literario natural.
- Roleplay multi-turno en japones, con soporte de contenido para adultos (18+) bajo filtrado previo del dataset.
- Eliminacion de artefactos de code-switching ingles/chino en la escritura creativa japonesa.
- Activacion y desactivacion en caliente (escala 0,0 a 1,0) via `POST /lora-adapters` en aproximadamente 10 ms, sin recargar el modelo.
- Preservacion de rechazos ante dano severo gracias al ancla de entrenamiento.
- Compatibilidad con el modo de razonamiento del base mediante `--reasoning-format deepseek` (etiquetas think gestionadas por llama-server).
- No se documentan capacidades de tool calling, agentes, vision ni audio propias del adaptador; dependen del modelo base.

## Casos de uso

- Escritura de ficcion japonesa asistida: el adaptador produce prosa literaria en japones sin mezclar ingles ni chino, adecuado para novelas por entregas o relatos cortos generados por lotes con llama-server.
- Plataformas de roleplay conversacional en japones: permite mantener personajes y estilo narrativo a lo largo de sesiones multi-turno, activando el adaptador solo en las peticiones creativas.
- Moderacion y generacion separadas en el mismo servidor: al iniciar con `--lora-init-without-apply`, las sesiones de codigo, STEM y agentes permanecen intactas (escala 0,0) y solo se conmuta a modo creativo cuando se necesita.
- Prototipado de videojuegos narrativos: el cambio en caliente de 10 ms permite alternar entre dialogos de personaje y respuestas tecnicas del sistema sin reiniciar el proceso.
- Investigacion sobre especializacion LoRA: el adaptador sirve como caso de estudio de bajo coste (31,9 MiB) para medir deriva KL y preservacion de seguridad en adaptadores de rango 32.
- Despliegue en hardware de consumo: la edicion 4-Tier para RTX 3060 de 12 GB (7,54 GiB) admite el adaptador junto con contexto de 384K, lo que permite ejecutar el flujo creativo en una unica GPU de gama media.
- Traduccion creativa y localizacion: util para adaptar tono y registro de textos japoneses hacia otros idiomas cuando se combina con el base multilingue.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Deriva KLD media a escala 0,8 | +0,0006 (0,4454 a 0,4459) | Base 256-BF16 |
| Preservacion de rechazo ante dano severo | 4/4 | Prueba con 160 expertos |
| Latencia de cambio en caliente | ~10 ms | `POST /lora-adapters` |
| Tamano del adaptador | 31,9 MiB (GGUF) / 63,8 MiB (safetensors) | Repo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 31,9 MiB (GGUF) o 63,8 MiB (safetensors); el requisito real lo marca el modelo base.
- Builds citadas del base: 13,88 GiB y 12,58 GiB (ScaleQAD estandar), 7,54 GiB (edicion 4-Tier para RTX 3060 de 12 GB) y tabla engram IQ4_NL de 10,73 GiB.
- Cabe en GPU de consumo: la edicion 4-Tier esta disenada para una RTX 3060 de 12 GB con contexto de 384K.
- Despliegue mediante llama.cpp / llama-server (version >= b13016), con `--lora`, `--lora-init-without-apply`, `--jinja`, `--reasoning-format deepseek` y `-fa on`.
- Para la edicion 4-Tier se recomienda descargar la tabla engram desde unsloth/Qwen4-35B-A3B-GGUF y renombrar el fichero a `.gguf`.
- Latencia y throughput del base: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-JA-Creative-LoRA-r32 (este) | 16,71M (adaptador) | Depende del base | Apache 2.0 | LoRA desmontable para japones creativo/NSFW, compatible con multiples builds del base |
| Qwen4-35B-A3B (base) | 35B (MoE) | Depende de la build (hasta 384K en 4-Tier) | Apache 2.0 (segun repo del adaptador) | Modelo generalista sin especializacion creativa en japones |
| Adaptadores LoRA comunitarios para Qwen (genericos) | Variable | Depende del base | Variable | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion disponible.

## Limitaciones y advertencias

- Contenido para adultos: el adaptador esta marcado como `not-for-all-audiences` y disenado para ficcion y roleplay 18+; requiere control de acceso y cumplimiento normativo en produccion.
- El dataset se filtro programaticamente, pero el filtrado automatico no garantiza ausencia total de contenido problematico en las salidas generadas.
- Riesgo de alucinacion inherente al modelo base; el adaptador no lo corrige y puede amplificarlo en contextos narrativos.
- Especializado solo en japones: su uso en otros idiomas puede degradar la calidad respecto al base sin adaptador.
- La deriva KL medida (+0,0006) corresponde a una build y escala concretas; no debe extrapolarse a otras configuraciones del base.
- Dependencia estricta de llama.cpp >= b13016 y de las builds compatibles listadas; otras versiones pueden no cargar el adaptador.
- El modelo base Qwen4-35B-A3B aparece referenciado pero no se detallan sus terminos de uso mas alla de Apache 2.0 en el repo del adaptador; conviene verificar la licencia del base antes de uso comercial.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/pually1720/Qwen4-35B-A3B-JA-Creative-LoRA-r32-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build GGUF ScaleQAD: https://huggingface.co/pually1720/Qwen4-35B-A3B-ScaleQAD-GGUF
- Build 4-Tier para RTX 3060 12 GB: https://huggingface.co/pually1720/Qwen4-35B-A3B-RTX3060-12GB-4Tier-ScaleQAD-GGUF
- Tabla engram IQ4_NL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Dataset de roleplay NSFW: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted
- Dataset de escritura creativa: https://huggingface.co/datasets/Aratako/Japanese-Creative-Writing-GLM4.5
- Dataset de roleplay SFW: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-SFW-DeepSeek-V3-0324-20k-formatted
