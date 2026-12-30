# SvetDana/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

SvetDana/Qwen4-35B-A3B-abliterated-UD-GGUF es una publicacion de pesos cuantizados en formato GGUF de un modelo de la familia Qwen4 con arquitectura de mezcla de expertos (MoE), en su variante de 35B de parametros totales y 3B de parametros activos (A3B). Deriva del repositorio unsloth/Qwen4-35B-A3B-GGUF, sobre el que se ha aplicado una modificacion de tipo "abliterated" (eliminacion de direcciones de rechazo en los pesos) y una cuantizacion dinamica etiquetada como UD-GGUF. Es un modelo multimodal con pipeline image-text-to-text, es decir, admite entradas de imagen y texto.

El problema que aborda es la disponibilidad de una variante sin los mecanismos de rechazo del modelo original, orientada a red-teaming, evaluacion de seguridad y escenarios que requieren respuestas sin filtros editoriales. Su interes practico reside en la arquitectura MoE: con 3B de parametros activos presenta un coste de inferencia mucho menor que un modelo denso de 35B, manteniendo la capacidad del modelo completo. La cuantizacion GGUF permite ejecutarlo con llama.cpp en equipos de consumo.

La licencia declarada es Apache-2.0 y los idiomas soportados son ingles y chino. La informacion publica disponible del repositorio es muy limitada: no consta una model card descriptiva con datos de entrenamiento, contexto ni evaluaciones, y el repositorio ocupa 338,8 GB. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; etiquetas indican "moe" y "mixture-of-experts" |
| Parametros totales | 35B (segun la denominacion del modelo; no verificado) |
| Parametros activos | 3B (segun la denominacion A3B; no verificado) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF dinamica (UD-GGUF); el autor menciona 12 niveles y un LoRA P3 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

Nota: el recuento de parametros no esta verificado y el tamano del repositorio (338,8 GB) no debe interpretarse como tamano de pesos de una unica variante, sino como el conjunto de todos los ficheros GGUF publicados.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Qwen4 en su variante MoE con 35B de parametros totales y 3B activos por token. Segun las etiquetas del repositorio, incorpora capacidades de razonamiento, ventana de contexto larga y un modulo multimodal que permite el procesamiento conjunto de imagen y texto (pipeline image-text-to-text). Sobre la arquitectura base de Unsloth se ha aplicado una cuantizacion dinamica GGUF con el esquema denominado UD, disponibilizando varios niveles de compresion.

El componente diferencial es el ajuste de tipo abliterated: la eliminacion de las direcciones de rechazo en las capas internas de los pesos, una tecnica que reduce la probabilidad de respuestas de negativa ante peticiones sensibles. Los metadatos mencionan tambien el uso de un LoRA ("P3 LORA") y tecnicas de "tensor-transplant" en la preparacion de los pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la aplicacion de RLHF o DPO, ni sobre el proceso de cuantizacion con detalle de bits por tensor. No se han especificado innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con etiquetas think segun la descripcion del modelo.
- Comprension de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Generacion de codigo y matematicas: no hay evaluaciones publicadas que lo confirmen, pero la categoria del modelo lo incluye.
- Soporte de ventana de contexto larga, con la etiqueta "long-context"; sin cifra publicada.
- Bilinguismo declarado en ingles y chino.
- Capacidad de respuesta sin filtros editoriales derivada del proceso de abliteracion, orientada a red-teaming.
- No se documenta uso de tool calling, function calling ni modo agente con invocacion de herramientas.

## Casos de uso

- Red-teaming de sistemas LLM: utilizar el modelo como adversario para generar intentos de jailbreak y evaluar la robustez de otros sistemas de moderacion, aprovechando su proceso de abliteracion.
- Evaluacion de seguridad y alineamiento: como modelo de control sin filtros para comparar con la version base y medir el efecto de la eliminacion de direcciones de rechazo.
- Inferencia local en GPU de consumo: la combinacion MoE (3B activos) y GGUF permite ejecutar el modelo en un equipo con una sola tarjeta de gama entusiasta mediante llama.cpp.
- Procesamiento de documentos con imagenes: al soportar image-text-to-text, permite extraer informacion de capturas, tablas escaneadas o diagramas junto con instrucciones en texto.
- Generacion de texto bilingue en ingles y chino: util en pipelines que requieren alternar entre ambos idiomas sin cambiar de modelo.
- Investigacion academica sobre cuantizacion: la publicacion de 12 niveles GGUF distintos permite estudio comparativo de precision frente a tamano para modelos MoE.
- Chat local con contexto largo: aprovechable en aplicaciones que requieren mantener conversaciones extensas en entornos sin conectividad a la nube.
- Generacion de texto creativo sin restricciones editoriales en entornos controlados, con la advertencia de los sesgos y riesgos de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma precisa. La model card no indica los tamanos por fichero GGUF de los 12 niveles. Como referencia orientativa, un modelo de 35B en cuantizacion de 4 bits requiere del orden de 20-25 GB de VRAM para pesos, mas la cache KV; en 8 bits rondaria los 35-40 GB. Esta estimacion no proviene de la informacion del repositorio y debe verificarse consultando los ficheros del repo.
- Del repositorio no se desprende una recomendacion de GPU concreta. La etiqueta llama-cpp sugiere despliegue en equipos de consumo, pero sin datos de VRAM por nivel de cuantizacion no es posible confirmar si cabe en tarjetas como RTX 4090 (24 GB) o RTX 3090 en los niveles inferiores.
- Despliegue: llama.cpp y cualquier frontend compatible (por ejemplo, Ollama o LM Studio, no confirmados explicitamente). No se menciona soporte de vLLM ni TGI para esta variante GGUF.
- Latencia y throughput: no disponibles. La arquitectura MoE con 3B activos reduce el coste por token respecto a un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Licencia | Formato | Benchmarks publicados |
|---|---|---|---|---|---|
| SvetDana/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B / 3B (no verificado) | no disponible | Apache-2.0 | GGUF | no disponible |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 35B / 3B (no verificado) | no disponible | no disponible en la informacion | GGUF | no disponible |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (repositorio referenciado en la model card) | 35B / 3B (no verificado) | no disponible | no disponible | GGUF | no disponible |

Los repositorios SC117 referenciados en la model card (variantes GSQ-RCO, Strata, Basalt, Swift) corresponden a cuantizaciones alternativas del mismo modelo abliterated. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- Sesgos y alucinacion: la abliteracion reduce los mecanismos de rechazo, lo que aumenta el riesgo de respuestas inapropiadas, sesgadas o incorrectas sin advertencia. Debe asumirse una tasa de alucinacion no medida.
- Riesgo de contenido dañino: el modelo puede generar contenido sensible con mayor facilidad que la version base. No es apto para exposicion directa a usuarios finales sin moderacion externa.
- Idiomas: solo se declaran ingles y chino. El rendimiento en castellano no esta documentado y probablemente sea inferior.
- Contexto: la longitud maxima no esta publicada, aunque existen etiquetas de "long-context". No es seguro asumir un valor concreto.
- Licencia: Apache-2.0 permitiria uso comercial, pero conviene verificar si el modelo base unsloth/Qwen4-35B-A3B-GGUF y el modelo Qwen4 subyacente tienen condiciones adicionales no recogidas en esta ficha.
- Repositorio sin adopcion: 0 descargas y 0 likes en la informacion proporcionada. No hay evidencia de testeado por terceros ni mantenimiento documentado.
- Aviso sobre el recuento de parametros: la propia informacion declara que el recuento de parametros no esta verificado.
- El contenido de la model card incluye HTML y enlaces a repositorios de otros autores; debe revisarse la autoria y la integridad de los ficheros GGUF antes de usarlos en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SvetDana/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio SC117 de referencia (variante equivalente): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
