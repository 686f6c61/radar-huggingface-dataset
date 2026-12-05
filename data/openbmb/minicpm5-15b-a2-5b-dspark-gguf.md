# openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF

## Resumen

MiniCPM5-15B-A2.5B-DSpark-GGUF es la version cuantizada en formato GGUF del modelo borrador (draft model) DSpark del proyecto MiniCPM5 de OpenBMB. No se trata de un modelo de lenguaje autonomo, sino de un modelo auxiliar disenado especificamente para acelerar la decodificacion especulativa (speculative decoding) del modelo principal MiniCPM5-15B-A2.5B cuando se sirve con llama.cpp. Su arquitectura sigue el diseno DSpark descrito por DeepSeek en el paper arXiv:2607.05147.

El modelo principal al que acompana es un MoE con 15B parametros totales y 2.5B parametros activos, orientado a despliegue en dispositivos de borde (on-device, edge-ai) y con soporte de contexto largo y tool calling. Este repositorio concreto contiene unicamente los pesos del borrador en BF16 (862 MB), que se combinan con la variante cuantizada del modelo principal (por ejemplo Q4_K_M) para reducir la latencia de generacion sin alterar la distribucion de salida del modelo grande.

La relevancia actual del modelo radica en que permite obtener aceleraciones notables en inferencia local sobre hardware de consumo, manteniendo la calidad del modelo principal gracias a la verificacion exacta que caracteriza a la decodificacion especulativa. La licencia Apache-2.0 facilita su adopcion tanto en investigacion como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark (modelo borrador para decodificacion especulativa), basada en transformer |
| Parametros totales | 428.633.601 (segun safetensors del repositorio) |
| Parametros activos | no disponible (no es un MoE el borrador; el modelo principal asociado si es MoE con 2.5B activos) |
| Longitud de contexto | no disponible para el borrador; el modelo principal admite contexto largo (sin cifra concreta en la informacion) |
| Tipos de cuantizacion | BF16 (unico fichero publicado: `MiniCPM5-15B-A2.5B-DSpark.gguf`, 862 MB) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16); el modelo principal se distribuye tambien en safetensors y GGUF cuantizado |

## Arquitectura y entrenamiento

El borrador DSpark sigue la arquitectura propuesta por DeepSeek en el paper arXiv:2607.05147. Se trata de un modelo de menor capacidad que el principal, entrenado para predecir secuencias de tokens de forma anticipada; el modelo grande verifica despues esas predicciones en un unico paso forward, aceptando las que coinciden con su propia distribucion. En llama.cpp se integra mediante el tipo de especulacion `draft-dspark`, con un maximo de tokens borrador por paso configurable (el ejemplo de la model card usa `--spec-draft-n-max 7`).

El modelo principal MiniCPM5-15B-A2.5B se entrena sobre un corpus propietario de OpenBMB que incluye Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math y UltraData-Code, junto con datasets de SFT y RL (UltraData-SFT-2605, UltraData-SFT-Agent-2609, UltraData-RL-2609). El borrador se entrena de forma alineada con ese modelo principal para maximizar la longitud media de aceptacion. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento del borrador ni la composicion precisa de su dataset.

## Capacidades

- Aceleracion de inferencia: actua como modelo borrador en decodificacion especulativa junto a MiniCPM5-15B-A2.5B en llama.cpp, reduciendo la latencia por token generado.
- Integracion nativa con llama.cpp mediante `llama-server` y los flags `-md`, `--spec-type draft-dspark`, `--spec-draft-n-max` y `--n-gpu-layers-draft`.
- No genera respuestas de forma autonoma: su salida es siempre verificada por el modelo principal.
- Idiomas: el modelo principal soporta ingles y chino; el borrador hereda ese ambito.
- No dispone de tool calling, vision, audio ni modo de razonamiento propios; esas capacidades pertenecen al modelo principal.

## Casos de uso

- Servicio local de chat de baja latencia: desplegar `llama-server` con el modelo principal en Q4_K_M y este borrador permite servir conversaciones multi-turno en una sola GPU de consumo con mayor throughput que sin especulacion.
- Asistentes de codigo en IDE: el modelo principal soporta tool calling y contexto largo; el borrador reduce el tiempo hasta el primer token efectivo en autocompletado y generacion de parches.
- Agentes multi-paso en local: pipelines con varias llamadas encadenadas al modelo se benefician de la reduccion de latencia por paso que aporta la decodificacion especulativa.
- Despliegue en edge: al ocupar solo 862 MB en BF16 y poder residir en GPU junto al modelo principal cuantizado, encaja en estaciones de trabajo con 16-24 GB de VRAM.
- Evaluacion comparativa de tecnicas de aceleracion: util para medir longitud media de aceptacion y speedup frente a decodificacion autoregresiva estandar en llama.cpp.
- Prototipado de productos en chino e ingles: combinacion del modelo principal (multilingue en y zh) con el borrador para demos interactivas con latencia contenida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del modelo principal (`openbmb/MiniCPM5-15B-A2.5B`) para los benchmarks de longitud de aceptacion y rendimiento; en este repositorio no se incluyen cifras numericas.

## Requisitos de hardware

- VRAM del borrador: 862 MB en BF16; puede residir integramente en GPU junto al modelo principal.
- VRAM total estimada: depende de la cuantizacion del modelo principal (Q4_K_M de un MoE de 15B totales ronda los 9-10 GB); con el borrador en GPU el conjunto cabe en GPUs de 16 GB en adelante.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A100 40/80 GB, H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 4080 con el modelo principal cuantizado; en GPUs de 8-12 GB requeriria offloading parcial.
- Opciones de despliegue: llama.cpp (`llama-server`) es el unico runtime documentado para este borrador; no se menciona soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a las metricas de longitud de aceptacion del modelo principal.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-DSpark-GGUF (este) | Borrador especulativo DSpark | 0,43B | no disponible | Apache-2.0 | llama.cpp |
| MiniCPM5-15B-A2.5B | MoE principal | 15B totales / 2,5B activos | contexto largo (sin cifra publica) | Apache-2.0 | transformers, llama.cpp, GGUF |
| Modelos borrador de otros proyectos (p. ej. EAGLE, Medusa) | Borradores especulativos | variable | n/a | variable | vLLM, llama.cpp, otros |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con otros borradores especulativos.

## Limitaciones y advertencias

- No es un modelo autonomo: no debe usarse para generar respuestas sin el modelo principal MiniCPM5-15B-A2.5B, ya que su funcion es unicamente proponer tokens candidatos.
- Dependencia de runtime: solo esta documentado su uso en llama.cpp con el flag `--spec-type draft-dspark`; otros runtimes no estan soportados segun la informacion disponible.
- Ambito linguistico limitado a ingles y chino; no se garantiza calidad en castellano.
- Riesgo de alucinacion y sesgos heredados del modelo principal, que la model card describe como salidas estadisticas no revisadas por expertos en temas sensibles (politica, salud, finanzas, derecho).
- Licencia Apache-2.0 permite uso comercial, pero el autor declara el modelo "AS IS" sin garantias y prohibe jailbreaks e inyeccion de prompts maliciosos.
- El modelo principal asociado esta etiquetado como `endpoints_compatible`, pero el borrador no se distribuye como endpoint gestionado en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Modelo principal: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Version GGUF del modelo principal: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Paper DSpark: https://arxiv.org/abs/2607.05147
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
