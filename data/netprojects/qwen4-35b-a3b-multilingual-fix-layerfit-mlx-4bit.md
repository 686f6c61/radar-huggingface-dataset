# netprojects/Qwen4-35B-A3B-Multilingual-Fix-LayerFit-MLX-4bit

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-LayerFit-MLX-4bit es una derivación cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario netprojects. Se trata de un export en formato MLX (Apple Silicon) que fusiona el adaptador LoRA "Multilingual Fix" de rango 37 del autor LPFchan sobre la cabeza de salida del modelo base, y aplica una asignación de cuantización mixta propia denominada LayerFit, con capas a 3, 4 y 5 bits.

El modelo base es un Mixture of Experts (MoE) de arquitectura qwen4_moe. Según los pesos en safetensors, el checkpoint contiene 56.823.261.843 parámetros totales, aunque la nomenclatura del modelo indica 35B totales y 3B activos por token, una discrepancia que conviene verificar antes de desplegarlo. El repositorio ocupa 35,9 GB.

Su relevancia es acotada: es un artefacto de nicho para inferencia local en hardware Apple, orientado a corregir el comportamiento multilingüe del modelo base mediante el adaptador fusionado. El autor advierte explícitamente de que la calidad en tiempo de ejecución y la calidad multilingüe no se han probado sobre esta derivación exacta, por lo que debe tratarse como un export experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) |
| Parametros totales | 56.823.261.843 (safetensors); nomenclatura del modelo: 35B |
| Parametros activos | 3B (según nomenclatura A3B; no verificado en esta derivación) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 3/4/5 bits (LayerFit) en el tronco; tabla n-gram a 4 bits affine (grupo 32); pesos de visión y MTP en BF16 |
| Idiomas soportados | no disponible (el adaptador apunta a una corrección multilingüe, sin listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. Esta derivación no reentrena el modelo: parte del checkpoint BF16 del autor original y le aplica dos transformaciones. Primero, fusiona el adaptador LoRA de rango 37 de LPFchan, orientado a corregir el comportamiento multilingüe, sobre la cabeza de salida (output head). Segundo, cuantiza el tronco con una asignación LayerFit mixta de 3, 4 y 5 bits por capa, mantiene la tabla n-gram en 4 bits affine con grupo de 32 y conserva los pesos de visión y de decodificación especulativa MTP (multi-token prediction) en BF16.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base, más allá de lo que publique la model card de Qwen. El export declara haber pasado comprobaciones estructurales, incluida la paridad byte a byte de la cabeza adaptada y de los tensores MTP. La innovación técnica relevante es la propia asignación LayerFit de precisión mixta y la conservación de MTP en BF16 para permitir decodificación especulativa, aunque el helper incluido la desactiva por defecto.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Capacidad multimodal de visión, dado que los pesos de visión se conservan en BF16.
- Comportamiento multilingüe potencialmente corregido respecto al base gracias al adaptador fusionado, aunque sin evaluar en esta derivación.
- Decodificación especulativa mediante MTP, disponible en los pesos pero desactivada en el helper incluido.
- Ejecución en Apple Silicon a través de MLX, con carga de la tabla n-gram mediante mmap.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantización mixta de 3/4/5 bits permiten cargar el modelo en equipos con memoria unificada amplia, sin GPU dedicada.
- Experimentación con cuantización de precisión mixta: sirve como referencia para estudiar el impacto de asignaciones LayerFit por capa frente a cuantizaciones uniformes.
- Evaluación de adaptadores multilingües fusionados: permite comparar el comportamiento del base frente a la versión con el LoRA de LPFchan en tareas en varios idiomas.
- Pruebas de decodificación especulativa: al conservar los tensores MTP en BF16, es un banco de pruebas para medir aceleración por multi-token prediction en MLX.
- Prototipado de asistentes multimodales en local: la conservación de los pesos de visión habilita experimentos de imagen-texto en hardware de consumo Apple.
- Investigación sobre paridad de pesos: las comprobaciones byte a byte de cabeza y MTP lo hacen útil para validar pipelines de fusión de adaptadores y conversión de formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a `UPSTREAM-ADAPTER.md` para la evaluación del adaptador original, pero no se incluyen cifras en la información proporcionada, y la calidad en tiempo de ejecución de esta derivación no ha sido probada.

## Requisitos de hardware

- El repositorio ocupa 35,9 GB, por lo que se requiere al menos esa cantidad de memoria unificada más el overhead del runtime para cargar el modelo completo.
- Hardware objetivo: Apple Silicon con memoria unificada amplia (familias M-series Pro, Max y Ultra). No es compatible de forma nativa con GPU NVIDIA sin reconversión de formato.
- No cabe en GPUs de consumo con 8-16 GB de VRAM en su formato actual; requeriría una cuantización adicional o reconversión a GGUF.
- Despliegue mediante MLX y el runtime compatible con Qwen4 (la conversión usó la versión 0.8.5 de oMLX). El helper `run_qwen4.py` incluido reutiliza el runner y el procesador fijados del build estándar de NetProjects.
- Los clientes MLX genéricos pueden no aplicar los ajustes necesarios (mmap para la tabla n-gram, MTP desactivado), lo que puede provocar fallos o comportamiento incorrecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (LayerFit MLX 4-bit) | 56,8B en safetensors (nominal 35B-A3B) | no disponible | MLX safetensors | Apache 2.0 | Derivación experimental con LoRA fusionado |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Modelo original sin cuantizar |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | no disponible | no disponible | LoRA | no disponible | Adaptador multilingüe de rango 37 |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El autor declara que la calidad en tiempo de ejecución y la calidad multilingüe no se han probado sobre esta derivación exacta; úsese con cautela en producción.
- Discrepancia entre los 56,8B parámetros de los safetensors y los 35B nominales del modelo base: conviene auditar el checkpoint antes de asumir requisitos de memoria.
- Requiere un runtime específico (oMLX 0.8.5 o compatible); los clientes MLX genéricos pueden no aplicar los ajustes de mmap y MTP y fallar.
- La decodificación especulativa MTP está desactivada en el helper incluido, por lo que no se aprovecha esa aceleración por defecto.
- Riesgo de alucinación inherente al modelo base, no mitigado por esta derivación.
- Sesgos del modelo base no documentados en esta ficha; no hay evaluación de sesgos sobre la versión adaptada.
- Sin datos sobre longitud de contexto efectiva ni sobre idiomas cubiertos por la corrección multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la falta de pruebas de calidad desaconseja su uso directo en producción sin evaluación previa.
- El repositorio registra cero descargas y cero likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-Multilingual-Fix-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Adaptador LoRA original: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/tree/b34eb577a3a488f593a992c8f7a2f82cbf940a67
