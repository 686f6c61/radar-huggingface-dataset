# ponzles/Qwen4-35B-A3B-DFlash2-FP4-GGUF

## Resumen

`ponzles/Qwen4-35B-A3B-DFlash2-FP4-GGUF` es un modelo borrador (draft model) cuantizado en formato GGUF, derivado de `Qwen/Qwen4-35B-A3B` y de `RadixArk/Qwen4-35B-A3B-Dflash2`, pensado para decodificacion especulativa en llama.cpp y LM Studio. Su funcion no es generar respuestas finales de alta calidad, sino proponer tokens candidatos que el modelo objetivo verifica, reduciendo la latencia de inferencia en arquitecturas MoE de gran tamano.

El repositorio ocupa 1,7 GB y declara 395.158.784 parametros en los metadatos del Hub, lo que encaja con un modelo auxiliar pequeno y no con los 35B nominales del modelo base. La cuantizacion es FP4 y la licencia es Apache 2.0, lo que facilita su integracion en pipelines de inferencia locales y en entornos comerciales sin restricciones adicionales.

Su relevancia actual radica en que la decodificacion especulativa se ha convertido en una tecnica estandar para acelerar modelos MoE en hardware de consumo, y este repositorio ofrece una pieza lista para usar con el ecosistema llama.cpp/LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); este repo es un draft model para decodificacion especulativa |
| Parametros totales | 395.158.784 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP4 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer con arquitectura de mezcla de expertos (MoE), con 35B parametros nominales y aproximadamente 3B activos por token, segun la nomenclatura del identificador. Este repositorio concreto es un draft model derivado de `RadixArk/Qwen4-35B-A3B-Dflash2`, con relacion `drafter` respecto al modelo base, es decir, un modelo auxiliar entrenado para predecir secuencias de tokens que el modelo objetivo valida en paralelo.

La cuantizacion FP4 reduce el peso del borrador a 1,7 GB, permitiendo cargarlo junto al modelo principal en GPUs de consumo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el uso de decodificacion especulativa con un borrador DFlash2, que acelera la generacion al proponer varios tokens por paso de verificacion.

## Capacidades

- Generacion de texto como modelo borrador en decodificacion especulativa.
- Compatible con llama.cpp y LM Studio para inferencia local.
- Integracion con endpoints compatibles (tag `endpoints_compatible`).
- Uso conversacional (tag `conversational`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponible.

## Casos de uso

- Aceleracion de inferencia local de Qwen4-35B-A3B: cargar este borrador junto al modelo objetivo en llama.cpp para reducir la latencia por token mediante decodificacion especulativa.
- Despliegue en LM Studio: usar el GGUF FP4 como draft model en configuraciones de escritorio con GPU de consumo, aprovechando su tamano reducido de 1,7 GB.
- Servidores de inferencia con endpoints compatibles: integrar el borrador en un servidor OpenAI-compatible para servir Qwen4-35B-A3B con menor tiempo de respuesta.
- Evaluacion comparativa de tecnicas de especulacion: medir el ratio de aceptacion de tokens del borrador DFlash2 frente a otras alternativas en tareas de generacion de codigo o texto.
- Prototipado de asistentes conversacionales: usar el par modelo objetivo + borrador para iterar rapidamente en aplicaciones de chat con presupuesto de latencia ajustado.
- Investigacion sobre cuantizacion FP4: analizar el impacto de la cuantizacion a 4 bits en la tasa de aceptacion de tokens del borrador en distintos dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 1,7 GB en FP4, segun el tamano del repositorio.
- VRAM total necesaria: la del modelo objetivo Qwen4-35B-A3B cuantizado mas el borrador; no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el formato GGUF y el tamano reducido permiten su uso en GPUs de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: si, por el tamano del borrador (1,7 GB), aunque el modelo objetivo determina el requisito real.
- Opciones de despliegue: llama.cpp, LM Studio y endpoints compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ponzles/Qwen4-35B-A3B-DFlash2-FP4-GGUF | 395.158.784 (borrador) | no disponible | Apache 2.0 | GGUF | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (MoE, ~3B activos) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa entre estas alternativas.

## Limitaciones y advertencias

- Es un modelo borrador: no debe usarse como modelo principal de generacion, ya que su salida se verifica contra el modelo objetivo.
- La cuantizacion FP4 puede reducir la tasa de aceptacion de tokens frente a versiones de mayor precision.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos.
- No se dispone de informacion sobre idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del borrador original RadixArk.
- El rendimiento real depende del modelo objetivo, del hardware y de la configuracion de decodificacion especulativa en llama.cpp.
- No se documentan caveats adicionales para produccion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Qwen4-35B-A3B-DFlash2-FP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
