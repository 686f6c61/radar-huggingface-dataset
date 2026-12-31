# SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF es una cuantizacion en formato GGUF de una variante "abliterated" (con rechazos reducidos mediante modificacion selectiva de pesos) del modelo Qwen4-35B-A3B, publicada por el usuario SC117. El modelo base sobre el que se construye es `ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF`, que a su vez deriva de la familia Qwen4 y aplica una combinacion de tecnicas de cuantizacion mixta (GSQ, RCO) y de "tensor transplant" para conservar capacidades del modelo original.

Se trata de un modelo de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que permite una inferencia mucho mas economica que un modelo denso de tamanio equivalente. La model card lo etiqueta explicitamente como experimental y orientado a modos de razonamiento "Swift" (XHIGH-first), dirigido a usuarios que buscan un nivel de rechazo menor que el del modelo original.

Su relevancia actual radica en que combina tres tendencias de la comunidad open source: la cuantizacion mixta agresiva para llevar modelos MoE grandes a hardware de consumo, la eliminacion selectiva de sesgos de rechazo (abliteration) y la compatibilidad con llama.cpp. El repositorio tiene un volumen considerable de descargas (mas de 116.000) y 77 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) segun inferencia por nombre y etiquetas; detalles exactos no disponibles |
| Parametros totales | 35.000 millones (denominacion "35B" del nombre del modelo) |
| Parametros activos | 3.000 millones (denominacion "A3B" del nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantizacion mixta (GSQ, RCO); niveles concretos y bits por tensor no disponibles |
| Idiomas soportados | Ingles y chino (etiquetas `en`, `zh` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador. La model card no detalla el numero de expertos, la dimension oculta, el numero de capas ni la estrategia de enrutamiento, por lo que esos datos deben considerarse no disponibles. Si aparece la etiqueta `mtp` en los tags, lo que sugiere soporte de prediccion multi-token (multi-token prediction), tecnica habitual en modelos recientes de Qwen para acelerar la decodificacion.

Sobre el entrenamiento del modelo base no se aporta informacion en la model card: no hay numero de tokens, composicion del dataset, fases de RLHF/DPO ni detalles del proceso de alineacion. Lo que si se describe es el proceso de post-procesado aplicado por el autor: una "abliteration" consistente en modificar de forma precisa un subconjunto de pesos para reducir los rechazos del modelo preservando al maximo las capacidades originales. Ademas, se aplica una cuantizacion mixta denominada GSQ-RCO y un "tensor transplant" que reutiliza tensores del modelo de referencia. Los tamanios de fichero coinciden con los niveles upstream de Swift GSQ-RCO, lo que sugiere una correspondencia directa entre variantes publicadas.

## Capacidades

- Generacion de texto en ingles y chino, segun los idiomas declarados.
- Razonamiento en modo "Swift", con niveles que la model card recomienda empezar por el nivel `xhigh`.
- Reduccion de rechazos (abliterated) frente al modelo original, orientada a consultas que el modelo base rechazaria por politica.
- Compatibilidad con llama.cpp por el formato GGUF, lo que facilita la integracion en entornos locales.
- Soporte de prediccion multi-token (`mtp`) segun los tags, con impacto potencial en la velocidad de generacion.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes; deben considerarse no disponibles a partir de la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware de consumo: al ser un MoE con 3.000 millones de parametros activos y estar en GGUF, puede ejecutarse con llama.cpp en GPUs de gama alta de consumo o incluso en CPU con la cuantizacion adecuada, lo que permite prototipar sin infraestructura de datacenter.
- Experimentacion con alineacion y seguridad: la variante abliterated permite estudiar como la modificacion selectiva de pesos afecta a las tasas de rechazo y a la calidad de las respuestas, como caso de estudio en investigacion sobre seguridad de modelos.
- Evaluacion de cuantizacion mixta GSQ-RCO: util para comparar la degradacion de calidad entre niveles de cuantizacion con un mismo modelo base y medir el impacto del "tensor transplant".
- Generacion de texto en ingles y chino para tareas internas de baja criticidad, aprovechando el soporte bilingue declarado.
- Razonamiento multi-paso en modo Swift con `xhigh` como configuracion de partida, para tareas que requieren cadenas de pensamiento largas y donde el autor recomienda ese nivel.
- Integracion en pipelines de generacion de texto mediante llama.cpp, aprovechando el ecosistema de servidores compatibles con GGUF para despliegue local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma concreta. El repositorio ocupa 54,5 GB en total, lo que sugiere multiples niveles de cuantizacion; el nivel mas grande podria requerir del orden de 20-35 GB de VRAM segun la cuantizacion, pero es una estimacion no confirmada en la model card.
- GPU recomendadas: no disponibles. Por el perfil MoE de 3.000 millones de parametros activos, deberia ser viable en GPUs de consumo con suficiente VRAM para el nivel de cuantizacion elegido, aunque el autor no especifica modelos.
- Cabe en GPU de consumo: probablemente si con cuantizaciones bajas, pero no confirmado en la informacion disponible.
- Opciones de despliegue: llama.cpp (explicitamente compatible segun la libreria GGUF); otros motores como vLLM, Ollama o TGI no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | No disponible | Apache 2.0 | GGUF | Variante abliterated experimental, bilingue en/zh |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B activos | No disponible | No disponible | GGUF | Modelo base sin abliteration; referencia directa |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B / 3B activos | No disponible | No disponible | GGUF | Misma familia, cuantizacion UD en lugar de GSQ-RCO |
| SC117/Qwen4-35B-A3B-abliterated-Strata | 35B / 3B activos | No disponible | No disponible | No disponible | Misma familia, esquema de cuantizacion distinto |

## Limitaciones y advertencias

- La model card califica el modelo como experimental; no se garantiza estabilidad ni calidad frente al modelo original.
- La abliteration reduce rechazos modificando pesos, lo que puede degradar capacidades de razonamiento, seguridad o alineacion; el autor no aporta evaluaciones cuantitativas del impacto.
- No hay benchmarks publicados, por lo que no es posible comparar objetivamente el rendimiento frente al modelo base ni frente a otras variantes.
- La longitud de contexto no esta documentada; no debe asumirse una ventana concreta.
- El soporte linguistico se limita a ingles y chino segun los tags; no se declara castellano.
- La licencia Apache 2.0 permite uso comercial, pero las etiquetas `abliterated` y `experimental` sugieren cautela en entornos de produccion con requisitos de seguridad o cumplimiento.
- Los datos de cuantizacion concreta (bits por tensor, tamano de cada fichero) no aparecen en la informacion disponible; es necesario consultar el repositorio o el fichero TECHNICAL.md del autor.
- No se documentan capacidades de tool calling, agentes o vision; no deben asumirse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante UD: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Documentacion tecnica del autor: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF/blob/main/TECHNICAL.md
- Sumas de verificacion: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- README en chino: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF/blob/main/README.zh-CN.md
