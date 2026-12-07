# TheBigBlockPC/qwen4-anti-loop

## Resumen

Qwen4-anti-loop es un adaptador LoRA de rango 1 desarrollado por TheBigBlockPC sobre el modelo Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del modelo base). El adaptador no es un modelo independiente: es una modificacion quirurgica del `output.weight` del modelo base orientada a mitigar un fallo concreto de razonamiento, la tendencia a entrar en bucles de razonamiento repetitivo del tipo "espera, dejame reconsiderar" que degeneran en continuaciones casi identicas.

La propuesta tecnica es poco convencional y por eso resulta interesante: en lugar de fine-tuning con descenso de gradiente, aplica una actualizacion de rango 1 en forma cerrada, obtenida mediante analisis discriminante lineal (LDA) sobre estados ocultos y una solucion de minimos cuadrados con restricciones de no positividad sobre los coeficientes de token. El resultado es un fichero de aproximadamente 1 MB en formato LoRA GGUF compatible con llama.cpp, con intensidad ajustable en inferencia y sin modificar los pesos originales.

Es relevante ahora porque aborda un problema practico muy extendido en modelos con modo de razonamiento (overthinking, loops verbatim) con un coste de entrenamiento practicamente nulo y un consumo de recursos minimo. No obstante, se trata de un experimento con un dataset de calibracion muy reducido (13 prompts, 26 muestras), por lo que su robustez generalizada esta por demostrar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 sobre la proyeccion de salida (`output.weight`) de un transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | No disponible para el adaptador (fichero de ~1 MB). El dato de 250.368 parametros del repo safetensors no es coherente con el tamano descrito y se considera no fiable |
| Parametros activos | No disponible para el adaptador (modelo base: 3.000 millones, segun nomenclatura A3B) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | El adaptador se ajusto sobre la cuantizacion UD-Q4_K_M del modelo base; el adaptador en si es un LoRA GGUF de ~1 MB |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato LoRA de llama.cpp) |

## Arquitectura y entrenamiento

El adaptador introduce una actualizacion de rango 1 sobre la matriz de proyeccion de salida: ΔW = u ⊗ v, de modo que los logits se recalculan como logits' = logits + u · (vᵀh), donde h es el estado oculto final de 2.048 dimensiones que alimenta `output.weight`. El vector v es una direccion LDA de 2.048 dimensiones ajustada con estados ocultos capturados en modo teacher-forced sobre continuaciones en bucle y continuaciones productivas; se aplica blanqueado con la covarianza intra-clase agrupada y ortogonalizacion respecto al estado productivo medio. El vector u contiene coeficientes por token restringidos a valores no positivos, calculados mediante minimos cuadrados en forma cerrada contra un objetivo fijo de supresion de logits.

El conjunto de calibracion es muy pequeno: 13 prompts, cada uno con dos continuaciones sinteticas (una productiva y una repetitiva), lo que da 26 muestras y 3.268 estados ocultos capturados (2.923 en bucle, 345 productivos). Se identificaron 375 tokens "huella de bucle" que reciben coeficientes distintos de cero, con un ajuste medio de logit de aproximadamente -0,39 y un coeficiente absoluto maximo de aproximadamente 0,5. No hay descenso de gradiente, retropropagacion ni RLHF/DPO: todo el ajuste es estadistico en forma cerrada. La innovacion destacable es precisamente el enfoque de edicion de modelo mediante una unica actualizacion lineal de rango 1 sobre la capa de salida, con fuerza de intervencion escalable en tiempo de inferencia.

## Capacidades

- Mitigacion de bucles de razonamiento repetitivo: reduce la probabilidad de los 375 tokens identificados como huella de bucle cuando el estado oculto proyecta positivamente sobre el eje de bucle.
- Preservacion del razonamiento: no desactiva el modo de razonamiento, solo penaliza continuaciones repetitivas.
- Intensidad ajustable en inferencia mediante el parametro de escalado LoRA (de 0,0 a 2,0 y superiores).
- Compatibilidad con llama.cpp: se carga como LoRA GGUF junto a un checkpoint compatible de Qwen4-35B-A3B.
- No modifica permanentemente los pesos del modelo base.
- Las capacidades funcionales (generacion de texto, codigo, matematicas, tool calling, agentes, multilingue) son las del modelo base Qwen4-35B-A3B y no se documentan de forma especifica en la informacion disponible.

## Casos de uso

- Razonamiento en produccion con cadenas largas: en pipelines de agentes que generan trazas de razonamiento extensas, el adaptador reduce la probabilidad de que el modelo entre en bucles de verificacion repetida, lo que ahorra tokens y latencia.
- Despliegue local con llama.cpp: al ser un LoRA GGUF de ~1 MB, se puede anadir a un servidor `llama-server` existente con una unica bandera `--lora`, sin reentrenar ni reconvertir el modelo base.
- Ajuste fino del comportamiento sin reentrenamiento: equipos que ya sirven Qwen4-35B-A3B en Q4_K_M pueden probar distintos escalados (0,25, 0,5, 1,0) para calibrar cuanto frenan los bucles sin degradar la calidad del razonamiento.
- Investigacion sobre edicion de modelos: sirve como caso de estudio reproducible de intervencion en forma cerrada sobre la proyeccion de salida, util para quienes investigan control de comportamiento sin fine-tuning.
- Reduccion de coste en inferencia por lotes: en tareas de generacion larga donde el overthinking infla el numero de tokens de salida, la supresion de continuaciones repetitivas puede reducir el consumo de computo.
- Experimentacion con control de estilo de razonamiento: permite comparar A/B el mismo modelo con el adaptador activado y desactivado para medir el impacto en calidad y en longitud de las trazas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de calibracion internas:

| Metrica de calibracion | Valor |
|---|---|
| Prompts unicos | 13 |
| Muestras de calibracion | 26 |
| Estados ocultos totales | 3.268 |
| Estados ocultos en bucle | 2.923 |
| Estados ocultos productivos | 345 |
| Tokens objetivo | 375 |
| Dimension del estado oculto | 2.048 |
| Rango LoRA | 1 |
| LoRA alpha | 1,0 |
| Tamano del adaptador | ~1 MB |
| Proyeccion media (bucle) | +4,44 (desv. tip. 1,45) |
| Proyeccion media (productivo) | +0,00 (desv. tip. 1,40) |
| Ajuste medio de logit objetivo | ~ -0,39 |
| Coeficiente de token maximo absoluto | ~ 0,5 |

## Requisitos de hardware

- VRAM: el adaptador en si ocupa ~1 MB; los requisitos reales los marca el modelo base Qwen4-35B-A3B en su cuantizacion (el adaptador se ajusto sobre UD-Q4_K_M).
- GPU recomendadas: las del modelo base; no hay datos especificos en la informacion disponible.
- GPU de consumo: depende del modelo base; no hay datos especificos en la informacion disponible.
- Despliegue: llama.cpp (`llama-server` con `--lora` o `--lora-scaled`). No se documenta soporte para vLLM, TGI, Ollama u otros runtimes.
- Latencia y throughput: no disponibles; el adaptador anade una operacion de rango 1 sobre la proyeccion de salida, de coste despreciable frente al modelo base.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores comparables de mitigacion de bucles de razonamiento para Qwen4-35B-A3B ni para modelos de la misma categoria.

## Limitaciones y advertencias

- Dataset de calibracion muy reducido: 13 prompts y 26 muestras, lo que limita la generalizacion del eje de bucle y de los coeficientes de token.
- La intervencion no es estrictamente supresiva: al ser una actualizacion lineal de rango 1 sin compuerta rectificada, proyecciones negativas pueden aumentar los logits de los tokens objetivo durante generacion productiva.
- Los tokens fuera del subconjunto de 375 no reciben ajuste directo de logit, aunque sus probabilidades relativas de muestreo pueden cambiar.
- Riesgo de alucinacion y sesgos: no documentados de forma especifica; se heredan los del modelo base.
- Solo idioma ingles declarado.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador se distribuye sin garantias y con cero descargas y cero likes en el momento de la consulta.
- Los valores de escalado descritos son intensidades relativas, no niveles de calidad o rendimiento validados independientemente.
- El adaptador se ajusto sobre una cuantizacion concreta (UD-Q4_K_M); su comportamiento sobre otras cuantizaciones no esta documentado.
- El dato de parametros del repo safetensors (250.368) no concuerda con el tamano descrito del adaptador y no debe usarse como referencia.

## Enlaces

- Hugging Face: https://huggingface.co/TheBigBlockPC/qwen4-anti-loop
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (runtime compatible): https://github.com/ggml-org/llama.cpp
