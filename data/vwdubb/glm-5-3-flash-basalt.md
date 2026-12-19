# vwdubb/GLM-5.3-Flash-Basalt

## Resumen

GLM-5.3-Flash-Basalt es un paquete de pesos cuantizado en formato `.basalt` del modelo GLM-5.3-Flash de Zhipu (zai-org), publicado por el usuario vwdubb. Se trata de una conversión del GGUF `UD-IQ1_S` de Unsloth al motor de inferencia Basalt (repositorio jesdga95/basalt, etiqueta v0.9.0), no de un modelo entrenado desde cero. El paquete ocupa 93,3 GB en un único archivo con 15 secciones y se distribuye bajo licencia MIT.

La arquitectura subyacente, identificada como `glm5next`, es un transformer híbrido con 45 bloques más un drafter next-n integrado como último bloque, bloques de atención lineal KDA intercalados con atención dispersa MLA, 288 expertos enrutados más 1 compartido por capa (MoE) y hiperconexiones mHC. La cuantización UD-IQ1_S es muy agresiva: el propio autor reporta una perplejidad de 6,31 frente a 3,23 del modelo BF16 de referencia, con aproximadamente un 69 % de coincidencia top-1.

Su relevancia es práctica: permite ejecutar un modelo MoE de gran tamaño en equipos con 128 GB de memoria unificada, como una NVIDIA DGX Spark (GB10), alojando el pool de expertos de 78 GiB en RAM sin necesidad de capa SSD. Está orientado a texto únicamente, ya que la torre de visión no se incluye en el paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `glm5next`: 45 bloques + drafter next-n como último bloque, atención lineal KDA con MLA dispersa intercalada, MoE con 288 expertos enrutados + 1 compartido por capa, hiperconexiones mHC |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el paquete; el ejemplo de servicio usa `--max-context 32768` |
| Tipos de cuantizacion | UD-IQ1_S (Unsloth Dynamic IQ1_S); el autor menciona UD-IQ2_XXS (~95 GiB) como alternativa de mayor calidad |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (paquete único de 93.332.244.714 bytes, 15 secciones); GGUF de origen en 3 shards (86,7 GiB) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura híbrida identificada como `glm5next`, compuesta por 45 bloques más un drafter next-n que actúa como bloque final, bloques de atención lineal KDA intercalados con atención MLA dispersa, 288 expertos enrutados más uno compartido por capa y hiperconexiones mHC. El paquete Basalt conserva esta estructura: incluye tokenizer, sección densa e índice, expertos (78,03 GiB) con su layout, espejo GGUF (6,21 GiB), secciones del drafter MTP (densa y expertos) y metadatos.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada. La conversión a Basalt se realizó con `tools/convert/convert.py` de la etiqueta v0.9.0 del repositorio basalt, y la verificación `convert.py --verify` reporta 1412/1412 tensores idénticos a los GGUF de origen, salvo los expertos enrutados según el método de auditoría del propio motor. El drafter next-n se activa con `--spec 5`; el autor indica que la decodificación especulativa pierde velocidad cuando los expertos residen en RAM.

## Capacidades

- Generación de texto en modo texto únicamente; la torre de visión del checkpoint no está incluida en el paquete y el motor no implementa visión para esta arquitectura.
- Razonamiento y generación de código: capacidades heredadas del modelo base GLM-5.3-Flash, sin benchmarks publicados en la información disponible.
- Soporte de tool calling y function calling: no disponible en la documentación proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación proporcionada.
- Capacidades multilingües: no disponible.
- Decodificación especulativa mediante drafter next-n integrado (activación con `--spec 5`, con la advertencia de que ralentiza cuando los expertos están en RAM).
- Ejecución con un único slot de secuencia: el estado KDA pertenece a una sola secuencia, por lo que no admite `--max-running` ni `--kv`.

## Casos de uso

- Inferencia local en estación de trabajo con memoria unificada: el paquete cabe completo en una NVIDIA DGX Spark (GB10, 128 GB), con el pool de expertos de 78 GiB en RAM y margen suficiente, sin necesidad de tier SSD. Es el escenario principal para el que se publicó el paquete.
- Prototipado y evaluación de arquitecturas MoE híbridas: investigadores que quieran estudiar el comportamiento de atención lineal KDA con MLA dispersa y 288 expertos enrutados pueden ejecutar el modelo con el motor Basalt y comparar perplejidad y coincidencia top-1 frente a cuantizaciones más pesadas.
- Generación de texto en entornos con restricciones de memoria: con 93,3 GB de peso total, es una de las pocas formas de ejecutar un modelo de esta familia en una máquina de 128 GB; adecuado para tareas de generación de texto no críticas en calidad.
- Servicio de texto de un solo flujo: el motor impone un único slot de secuencia por el estado KDA, por lo que encaja en servicios interactivos de baja concurrencia donde la latencia importa más que el throughput agregado.
- Banco de pruebas de decodificación especulativa: el drafter next-n integrado permite medir el efecto de `--spec 5` en distintos perfiles de residencia de expertos (RAM frente a copias en tarjeta).
- Validación de conversiones GGUF a Basalt: el paquete sirve como referencia reproducible de una conversión verificada tensor a tensor (1412/1412) para quienes desarrollen herramientas de conversión o auditoría en el ecosistema Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la puerta de perplejidad del motor: PPL 6,31 para UD-IQ1_S frente a 3,23 del modelo BF16 de referencia, con aproximadamente un 69 % de coincidencia top-1.

| Metrica | UD-IQ1_S | BF16 referencia |
|---|---|---|
| Perplejidad (puerta del motor) | 6,31 | 3,23 |
| Coincidencia top-1 | ~69 % | 100 % (referencia) |

## Requisitos de hardware

- VRAM/RAM estimada: 93,3 GB de peso en disco; el pool de expertos ocupa 78,03 GiB y se aloja en RAM con el motor Basalt, mientras la tarjeta mantiene copias de los expertos calientes.
- GPU recomendadas: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) es el equipo validado por el autor; el paquete cabe con margen y sin tier SSD. Las cuantizaciones mayores (NVFP4, IQ3_XXS) no caben en una Spark.
- GPU de consumo: no disponible; el tamaño del paquete (93,3 GB) excede la VRAM de cualquier GPU de consumo actual, por lo que no cabe en RTX 4090 ni similares.
- Opciones de despliegue: motor Basalt versión 0.9.0 o superior con `basalt serve --model GLM5.3-Flash-UD-IQ1_S.basalt --max-context 32768`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor advierte que la decodificación especulativa con `--spec 5` reduce la velocidad cuando los expertos residen en RAM.
- Alternativa de mayor calidad: UD-IQ2_XXS (~95 GiB) también cabe en una máquina de 128 GB de memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Basalt (UD-IQ1_S) | no disponible (MoE, 288+1 expertos por capa) | 32.768 en el ejemplo de servicio | PPL 6,31; ~69 % top-1 | MIT | Hugging Face, formato `.basalt` |
| GLM-5.3-Flash (base, BF16) | no disponible | no disponible | PPL 3,23 (referencia) | MIT | Hugging Face, zai-org |
| GLM-5.3-Flash-GGUF UD-IQ1_S (Unsloth) | no disponible | no disponible | idéntico fuera de expertos enrutados | MIT | Hugging Face, 3 shards, 86,7 GiB |
| GLM-5.3-Flash-Basalt UD-IQ2_XXS | no disponible | no disponible | no disponible (mayor calidad esperada) | MIT | ~95 GiB, cabe en 128 GB |

## Limitaciones y advertencias

- La cuantización UD-IQ1_S es agresiva: PPL 6,31 frente a 3,23 del BF16, con ~69 % de coincidencia top-1. La mayor brecha se concentra donde el modelo base es más confiable. Para trabajo crítico de calidad se recomienda una cuantización más pesada como UD-IQ2_XXS.
- Solo texto: la torre de visión no está incluida y el motor no implementa visión para esta arquitectura.
- Un único slot de secuencia: el estado KDA pertenece a una sola secuencia, lo que impide `--max-running` y `--kv` y limita la concurrencia.
- La decodificación especulativa con `--spec 5` ralentiza cuando los expertos están en RAM; el valor por defecto de `--spec` es 0.
- Requiere el motor Basalt (≥ 0.9.0) y el formato `.basalt`; no hay constancia de compatibilidad con otros motores de inferencia.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- El paquete no está afiliado a Zhipu/zai-org ni a Unsloth; es una conversión de terceros.
- Aunque la licencia es MIT, el uso comercial debe evaluarse junto con las condiciones del modelo base y de los GGUF de origen (ambos MIT según la documentación).

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/vwdubb/GLM-5.3-Flash-Basalt
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
