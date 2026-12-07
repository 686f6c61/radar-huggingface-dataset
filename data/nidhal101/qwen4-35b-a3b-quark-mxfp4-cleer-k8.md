# Nidhal101/Qwen4-35B-A3B-Quark-MXFP4-CLEER-k8

## Resumen

Nidhal101/Qwen4-35B-A3B-Quark-MXFP4-CLEER-k8 es una cuantizacion derivada del modelo amd/Qwen4-35B-A3B-Quark-MXFP4, que a su vez parte de la familia Qwen4 en su variante MoE de 35B parametros totales con 3B activos (denominacion A3B). El autor de esta ficha de pesos es el usuario Nidhal101, que aplica una transformacion adicional etiquetada como "CLEER-k8" sobre los pesos ya cuantizados por AMD con su toolkit Quark en formato MXFP4. El resultado se distribuye en safetensors con licencia Apache 2.0, heredada del modelo fuente.

El interes de este artefacto es acotado pero tecnico: se trata de un nodo intermedio en una cadena de cuantizacion (Qwen4 original -> AMD Quark MXFP4 -> CLEER-k8), pensado para entornos que ya trabajan con el formato MXFP4 de AMD y necesitan una variante concreta de empaquetado de pesos. No es un modelo entrenado desde cero ni incorpora modificaciones de arquitectura: es un conjunto de pesos reempaquetados.

La relevancia es, por tanto, la de un experimento de cuantizacion de un modelo MoE de grano fino, no la de un lanzamiento de modelo. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y la model card se limita a declarar la procedencia y la licencia, sin documentar el metodo CLEER-k8 ni resultados de evaluacion. Los datos de parametros reales en safetensors (24.313.358.995) no coinciden con la denominacion "35B" del nombre, lo que conviene tener en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (qwen4_moe), derivada de Qwen4-35B-A3B |
| Parametros totales | 24.313.358.995 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 con transformacion adicional CLEER-k8 (unico formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (48.2 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de grano fino, con 3B parametros activos por token sobre un total nominal de 35B. Esta ficha concreta no entrena nada: parte de los pesos de amd/Qwen4-35B-A3B-Quark-MXFP4, que AMD genero aplicando su toolkit Quark para producir pesos en formato MXFP4 (punto flotante de 4 bits con escala compartida por bloque, definido en el estandar OCP Microscaling). Sobre esa base, el autor aplica la transformacion "CLEER-k8", cuyo detalle no esta documentado en la model card.

No hay informacion sobre el dataset de entrenamiento del modelo original, el numero de tokens, ni sobre fases de RLHF o DPO. Tampoco se documenta que hace exactamente CLEER-k8: por el nombre cabe inferir un esquema de agrupacion (k8) de escalas o de canales, pero es una suposicion, no un dato verificable en la informacion disponible. La discrepancia entre los 24.313 millones de parametros reales y los 35B del nombre puede deberse a como se cuentan los expertos en el checkpoint cuantizado o a un recorte del modelo base; no hay documentacion que lo aclare.

## Capacidades

Las capacidades heredadas del modelo base Qwen4-35B-A3B no estan verificadas en esta ficha; segun la informacion disponible, cabe esperar:

- Generacion de texto y razonamiento general, con la eficiencia de un MoE de 3B activos.
- Generacion de codigo y matematicas, capacidades tipicas de la familia Qwen, no confirmadas aqui.
- Soporte de tool calling y function calling: no documentado en esta ficha.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no documentado.

## Casos de uso

- Evaluacion de cuantizacion MXFP4: usar este checkpoint para medir la degradacion de calidad frente a los pesos originales de Qwen4-35B-A3B en tareas de generacion y razonamiento, comparando perplejidad y exactitud en benchmarks internos.
- Despliegue en hardware AMD con soporte MXFP4: probar el modelo en GPUs Instinct (MI300X y posteriores) que aprovechan formatos de 4 bits con escalas de bloque, validando el rendimiento del pipeline Quark en produccion.
- Servido eficiente de un MoE de 3B activos: al activar solo una fraccion de los parametros por token, el modelo es candidato para servir peticiones concurrentes con coste de computo bajo en relacion al tamano del checkpoint.
- Comparacion de esquemas de empaquetado: analizar si la transformacion CLEER-k8 altera el throughput o la precision numerica respecto al MXFP4 de partida, con pruebas de regresion sobre un conjunto fijo de prompts.
- Investigacion en compresion de modelos: punto de partida para estudiar el efecto de cuantizaciones encadenadas (base -> Quark -> CLEER) sobre modelos MoE, midiendo deriva de pesos y cambios de distribucion de activaciones.
- Prototipado interno en entornos con licencia Apache 2.0: al ser permisiva, permite integrar el checkpoint en pipelines de experimentacion sin restricciones de uso comercial, siempre que se valide la calidad antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones, y no hay datos de comparacion con el modelo base ni con la version sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 48.2 GB en safetensors, de modo que la carga completa en memoria requiere al menos ~48 GB de VRAM (o de memoria unificada) para el checkpoint tal cual.
- GPU recomendadas: AMD Instinct MI300X o MI325X para aprovechar MXFP4 de forma nativa; en el lado NVIDIA, A100 80 GB o H100 80 GB por capacidad de memoria, aunque el soporte de MXFP4 en estas plataformas depende del runtime.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, 3090) sin una cuantizacion adicional a 4 bits tipo GGUF/AWQ y offloading; el formato MXFP4 publicado no esta pensado para estos entornos.
- Opciones de despliegue: vLLM y TGI si soportan el formato MXFP4 y la arquitectura qwen4_moe en la version instalada; llama.cpp/Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nidhal101/Qwen4-35B-A3B-Quark-MXFP4-CLEER-k8 | 24.3B (safetensors) | 3B | no disponible | safetensors MXFP4 | Apache 2.0 | HF, 0 descargas |
| amd/Qwen4-35B-A3B-Quark-MXFP4 | 35B (nominal) | 3B | no disponible | MXFP4 | Apache 2.0 | HF (modelo fuente) |
| Qwen4-35B-A3B (original) | 35B (nominal) | 3B | no disponible | safetensors BF16/FP16 | Apache 2.0 | HF (modelo base de la cadena) |

La comparativa se limita a la propia cadena de derivacion porque no hay datos de rendimiento publicados que permitan contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La model card no documenta el metodo CLEER-k8 ni sus efectos sobre la calidad; no hay garantia de que el checkpoint se comporte igual que el modelo fuente.
- La discrepancia entre 24.3B parametros reales y los 35B del nombre exige verificar que el checkpoint esta completo antes de usarlo en produccion.
- No hay evaluaciones publicadas: el riesgo de degradacion por cuantizaciones encadenadas (Quark MXFP4 y despues CLEER-k8) no esta medido.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de que el artefacto haya sido validado por terceros.
- Riesgo de alucinacion y sesgos del modelo original: no documentados en esta ficha; deben evaluarse con pruebas propias.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo fuente y conviene revisar las condiciones del Qwen4 original y del checkpoint de AMD.
- El formato MXFP4 limita el ecosistema de despliegue: sin soporte explicito en el runtime elegido, el modelo no cargara.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nidhal101/Qwen4-35B-A3B-Quark-MXFP4-CLEER-k8
- Modelo base inmediato: https://huggingface.co/amd/Qwen4-35B-A3B-Quark-MXFP4
- Toolkit Quark de AMD: no disponible en la informacion proporcionada
- Paper o blog de Qwen4-35B-A3B: no disponible en la informacion proporcionada
- Demos o repositorios adicionales: no disponibles en la informacion proporcionada
