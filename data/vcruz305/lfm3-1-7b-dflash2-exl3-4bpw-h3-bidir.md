# vcruz305/LFM3-1.7B-DFlash2-EXL3-4bpw-h3-bidir

## Resumen

LFM3-1.7B-DFlash2-EXL3-4bpw-h3-bidir es una cuantizacion EXL3 de 4 bits por peso (4bpw) del modelo draft LFM3-1.7B-DFlash2, publicado por el usuario vcruz305 sobre el modelo base LiquidAI/LFM3-1.7B. Se trata de un modelo borrador (draft model) pensado para decodificacion especulativa con el motor exllamav3, con una variante bidireccional identificada por el sufijo "bidir" y un parametro de configuracion "h3".

El modelo deriva de la familia LFM3 de LiquidAI, de arquitectura Liquid Foundation Model, y conserva el rol funcional de DFlash2: acelerar la generacion del modelo objetivo mediante propuestas de tokens que luego se verifican. Al estar cuantizado en EXL3 a 4 bits, reduce el peso en memoria del borrador (el repo ocupa 0,4 GB) para que la decodificacion especulativa sea viable en GPUs con VRAM limitada.

Es relevante ahora porque la decodificacion especulativa se ha consolidado como tecnica estandar para reducir latencia en inferencia local, y este repositorio ofrece una version ya cuantizada y lista para cargar en exllamav3. El acceso es restringido (gated) y la licencia es lfm1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model (LFM3), modelo draft para decodificacion especulativa (lfm3_dflash2_draft) |
| Parametros totales | 191.673.600 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 4 bits por peso (4bpw), formato rexl3 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (EXL3 / exllamav3) |

## Arquitectura y entrenamiento

El repositorio contiene un modelo draft de la familia LFM3 de LiquidAI, identificado en los tags como lfm3_dflash2_draft. Su funcion es proponer tokens candidatos en un esquema de decodificacion especulativa: el modelo objetivo (el LFM3-1.7B completo) verifica esas propuestas en paralelo y acepta o rechaza cada una, de modo que se generan varios tokens por paso de verificacion. El sufijo "bidir" sugiere una variante bidireccional del borrador, y "h3" corresponde a un parametro de configuracion de la cuantizacion o del propio draft.

La cuantizacion se ha realizado con EXL3 (exllamav3) a 4 bits por peso, con el formato rexl3. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco hay datos publicados sobre innovaciones tecnicas adicionales mas alla de la propia decodificacion especulativa.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa junto a un modelo objetivo LFM3.
- Integracion nativa con el motor de inferencia exllamav3.
- Formato cuantizado EXL3 de 4 bits, orientado a reducir huella de memoria del borrador.
- Variante bidireccional ("bidir") del draft, segun la denominacion del repositorio.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Aceleracion de inferencia local con exllamav3: cargar este draft junto al modelo objetivo LFM3-1.7B para reducir la latencia por token mediante verificacion especulativa, aprovechando que el borrador cuantizado ocupa solo 0,4 GB.
- Despliegue en GPUs de consumo: al mantener el borrador en 4 bits, el coste adicional de VRAM es bajo, lo que permite usar decodificacion especulativa en equipos donde el modelo objetivo ya ocupa la mayor parte de la memoria.
- Servidores de baja latencia: en escenarios de atencion al cliente o chat interactivo, la decodificacion especulativa reduce el tiempo hasta el primer token y el tiempo por token percibido por el usuario.
- Pipelines de generacion por lotes: en tareas de resumen o extraccion de informacion con muchos prompts cortos, el borrador ayuda a aumentar el throughput del motor exllamav3.
- Evaluacion comparativa de tecnicas de aceleracion: usar este repositorio como punto de partida para medir la tasa de aceptacion del draft frente a otras configuraciones (unidireccional frente a bidireccional, distintos valores de h3).
- Investigacion sobre cuantizacion de draft models: analizar el impacto de EXL3 a 4bpw en la tasa de aceptacion del borrador y en la calidad final de la salida verificada.
- Integracion en entornos de desarrollo con restricciones de memoria: prototipos de asistentes de codigo o generacion de texto en estaciones de trabajo con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,4 GB en disco segun el tamano del repo; en memoria, al estar en EXL3 de 4 bits, el peso ronda los 0,1-0,2 GB mas overhead del motor.
- VRAM total: depende del modelo objetivo LFM3-1.7B que acompania al draft; el borrador anade una fraccion pequena sobre el objetivo.
- GPU recomendadas: no disponible de forma especifica; por el tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 junto al modelo objetivo cuantizado.
- Cabe en consumer GPU: si, siempre que el modelo objetivo tambien quepa en la misma GPU.
- Opciones de despliegue: exllamav3 (unica libreria declarada en el Hub). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vcruz305/LFM3-1.7B-DFlash2-EXL3-4bpw-h3-bidir | 191,7 M | no disponible | EXL3 4bpw (safetensors) | lfm1.0 | Gated en Hugging Face |
| LiquidAI/LFM3-1.7B-DFlash2 | no disponible | no disponible | safetensors | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B | no disponible | no disponible | safetensors | lfm1.0 | Hugging Face |

La comparativa se limita a los modelos base declarados en el Hub, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de la misma categoria (draft models cuantizados para exllamav3).

## Limitaciones y advertencias

- Es un modelo borrador: no esta pensado para generar respuestas finales por si solo, sino para proponer tokens que verifica el modelo objetivo.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia lfm1.0: conviene revisar las condiciones de uso comercial antes de integrarlo en produccion.
- Dependencia de exllamav3: no se declara compatibilidad con otros motores de inferencia, lo que limita su portabilidad.
- Sin datos de benchmarks ni de tasa de aceptacion publicados: el beneficio real de aceleracion no esta cuantificado en la informacion disponible.
- Sin informacion sobre idiomas soportados ni sobre sesgos conocidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso o validacion.
- La cuantizacion a 4bpw puede reducir la tasa de aceptacion del draft frente a una version en mayor precision, aunque no hay datos que lo confirmen.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/LFM3-1.7B-DFlash2-EXL3-4bpw-h3-bidir
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-1.7B
