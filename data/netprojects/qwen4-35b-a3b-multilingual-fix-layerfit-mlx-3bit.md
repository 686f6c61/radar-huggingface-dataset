# netprojects/Qwen4-35B-A3B-Multilingual-Fix-LayerFit-MLX-3bit

## Resumen

Qwen4 35B A3B Multilingual Fix LayerFit MLX 3-bit es una derivacion cuantizada del modelo Qwen4 35B A3B de Alibaba Qwen, publicada por el usuario netprojects. Se trata de una exportacion en formato MLX (Apple Silicon) que combina tres transformaciones: la fusion de un adaptador LoRA de correccion multilingue (rank 37, autoria de LPFchan) en la cabeza de salida en BF16, una asignacion mixta de cuantizacion 2/3/4 bits sobre el tronco del modelo mediante la tecnica LayerFit, y la conservacion en BF16 de los pesos de vision y de MTP (multi-token prediction).

El modelo base es un MoE de 35B parametros con aproximadamente 3B activos por token, segun la nomenclatura A3B. Los safetensors del repositorio suman 56.823.261.843 parametros reales (incluyendo pesos no cuantizados como vision y MTP), y el repositorio ocupa 31,6 GB. La licencia es Apache 2.0.

Su relevancia es practica: permite ejecutar un MoE de gran tamano en hardware Apple Silicon con un peso en disco reducido, incorporando una correccion multilingue pensada para preservar literales (nombres propios, URLs) en idiomas distintos del ingles. No obstante, el propio autor advierte que la calidad en tiempo de ejecucion y multilingue no se ha probado sobre esta derivacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe), pesos en formato MLX |
| Parametros totales | 56.823.261.843 (safetensors reales) |
| Parametros activos | aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mixta 2/3/4 bits en el tronco (LayerFit); tabla n-gram en 4 bits affine (grupo 32); vision y MTP en BF16; cabeza de salida en BF16 |
| Idiomas soportados | no disponible (el adaptador se orienta a correccion multilingue; el ejemplo de la model card es griego) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 31,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y unos 3B activos por token. Sobre esa base, esta derivacion aplica una asignacion de precision no uniforme por capas (LayerFit) que combina 2, 3 y 4 bits en el tronco, mantiene la tabla n-gram en 4 bits affine con grupo 32, y conserva en BF16 los pesos de vision y de MTP. La cabeza de salida incorpora la fusion del adaptador LoRA Multilingual Fix (rank 37) de LPFchan, verificada con paridad byte a byte.

Los pesos MTP corresponden a la actualizacion del checkpoint 1207 de Qwen y se conservan en BF16; el autor indica que los tensores retenidos se comprobaron byte a byte teniendo en cuenta cambios de layout del conversor. No se documenta en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La conversion se realizo con el runtime oMLX 0.8.5.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4 35B A3B.
- Capacidades de vision, ya que los pesos del modulo visual se conservan en BF16.
- Soporte de MTP (multi-token prediction) en los pesos, aunque el runner incluido desactiva el MTP especulativo.
- Correccion multilingue orientada a preservar literales exactos (nombres propios y URLs) dentro de texto en otros idiomas, segun el adaptador fusionado.
- Tabla n-gram con lookup respaldado por SSD (mmap) para acelerar la decodificacion en el helper offline.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en Apple Silicon: el formato MLX y la cuantizacion mixta 2/3/4 bits permiten cargar el modelo en equipos con memoria unificada, usando el runner `run_qwen4.py` incluido.
- Traduccion y redaccion multilingue con preservacion de literales: el adaptador Multilingual Fix esta disenado para mantener intactos nombres propios y URLs al generar texto en idiomas como el griego, util en localizacion de contenidos.
- Procesamiento de documentos con componente visual: al conservarse los pesos de vision en BF16, puede emplearse en tareas de descripcion de imagenes o extraccion de informacion de capturas y PDF renderizados.
- Prototipado de asistentes conversacionales offline: el modelo puede ejecutarse sin conexion con el procesador empaquetado, adecuado para entornos con requisitos de privacidad.
- Experimentacion con tecnicas de cuantizacion: sirve como referencia para evaluar el impacto de LayerFit y de la cuantizacion de la tabla n-gram en la calidad de salida.
- Evaluacion de adaptadores LoRA fusionados: util para investigadores que quieran comparar el efecto del adaptador de correccion multilingue frente al modelo base sin adaptador.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, aunque no verificadas en esta derivacion concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad en tiempo de ejecucion y multilingue no se ha probado sobre esta derivacion exacta, y que la aceptacion de borradores MTP, la paridad de salida y la aceleracion no se han verificado en estas builds.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 31,6 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, mas overhead de runtime y cache KV.
- Hardware objetivo: equipos Apple Silicon con memoria unificada suficiente (por ejemplo, configuraciones de 48 GB o 64 GB en adelante); no esta pensado para GPUs CUDA.
- GPU consumer: no aplica en su formato nativo MLX; para GPUs NVIDIA habria que recurrir a otras exportaciones del mismo autor (existe una build GGUF referenciada en la model card).
- Despliegue: runtime oMLX compatible con Qwen4 (conversion con 0.8.5) y el helper `run_qwen4.py`; clientes MLX genericos pueden no aplicar los ajustes de mmap y desactivacion de MTP especulativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4 35B A3B Multilingual Fix LayerFit MLX 3-bit (este) | 56,8B reales, ~3B activos | no disponible | MLX safetensors | Apache 2.0 | Cuantizacion mixta 2/3/4 bits, adaptador multilingue fusionado |
| Qwen4 35B A3B (base) | 35B, ~3B activos | no disponible | safetensors | Apache 2.0 | Referencia sin cuantizar ni adaptador |
| Qwen4 35B A3B Multilingual Fix GGUF (netprojects) | 35B, ~3B activos | no disponible | GGUF | Apache 2.0 | Misma correccion multilingue, orientada a llama.cpp y GPUs |

## Limitaciones y advertencias

- La calidad en tiempo de ejecucion y multilingue no ha sido validada por el autor sobre esta derivacion concreta; solo se verificaron comprobaciones estructurales y paridad byte a byte.
- La cuantizacion mixta 2/3/4 bits puede degradar la calidad respecto al modelo en BF16, especialmente en tareas sensibles a precision.
- El MTP especulativo esta desactivado en el runner incluido; no se ha verificado la aceleracion ni la paridad de salida con MTP activo.
- Clientes MLX genericos pueden no aplicar los ajustes de mmap para la tabla n-gram ni la desactivacion de MTP, lo que puede provocar comportamientos distintos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de fidelidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idiomas: no documentadas; el ejemplo de la model card es en griego, pero no se especifica cobertura idiomatica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del adaptador upstream.
- Solo 90 descargas y 0 likes en el momento de la consulta; ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-Multilingual-Fix-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Commit de actualizacion del checkpoint 1207: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Adaptador LoRA Multilingual Fix (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/tree/b34eb577a3a488f593a992c8f7a2f82cbf940a67
- Guia de ejecucion local (build GGUF del mismo autor): https://huggingface.co/netprojects/Qwen4-35B-A3B-Multilingual-Fix-GGUF/blob/main/RUN-QWEN4-LOCALLY.md
