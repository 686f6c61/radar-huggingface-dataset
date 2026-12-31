# Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para el framework MLX de Apple del modelo Qwen4-35B-A3B, un modelo de lenguaje de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones de parametros activos segun la nomenclatura del identificador. La publica el usuario Xylolabs sobre el modelo base oficial Qwen/Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba, y aplica un proceso de "abliteration" (eliminacion de rechazos) que da lugar a una variante sin censura.

El modelo resuelve el problema de ejecutar un LLM MoE de gran tamano en hardware Apple Silicon (Mac con chip M-series) con un peso reducido respecto al modelo original en precision completa, aprovechando la libreria MLX de Apple para inferencia optimizada en memoria unificada. Su relevancia actual radica en la combinacion de tres factores: cuantizacion 8-bit, formato nativo MLX y eliminacion de mecanismos de rechazo, lo que lo hace atractivo para entornos locales de investigacion y para desarrolladores que necesitan un modelo sin restricciones de contenido en Mac.

El repo ocupa 60,3 GB, tiene 5.026 descargas y 3 likes en el momento de la consulta, fue creado el 4 de diciembre de 2026 y actualizado el 30 de diciembre de 2026. El acceso es restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, segun tag `qwen4_moe`; detalles de capas y atencion no disponibles |
| Parametros totales | 35.000 millones (segun identificador del modelo; recuento de parametros no verificado por Hugging Face) |
| Parametros activos | 3.000 millones (segun identificador `A3B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); no se especifican otros formatos en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados en 8 bits, libreria MLX |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repo | 60,3 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen4-35B-A3B, etiquetada como `qwen4_moe`: un transformer disperso de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de 35B. Sobre esa arquitectura, Xylolabs aplica dos transformaciones: cuantizacion a 8 bits en formato MLX (pensado para memoria unificada de Apple Silicon) y "abliteration", una tecnica que modifica los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento, produciendo la variante "uncensored".

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detalla el procedimiento exacto de abliteration ni el metodo de cuantizacion (group size, calibracion). La unica informacion tecnica adicional son los tags: `quantized`, `uncensored`, `abliterated`, `8-bit` y `base_model:quantized:Qwen/Qwen4-35B-A3B`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tags `conversational`).
- Razonamiento y codigo: no se documentan capacidades especificas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (campo de idiomas vacio en la model card).
- Variante sin censura: el proceso de abliteration elimina los mecanismos de rechazo, por lo que el modelo responde a peticiones que el base rechazaria; no se documenta si conserva el resto de capacidades intactas.
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: comparar las respuestas del modelo abliterated con las del base Qwen4-35B-A3B permite medir el efecto de eliminar la direccion de rechazo en distintos dominios, algo util en estudios de red-teaming y evaluacion de robustez.
- Inferencia local en Mac con Apple Silicon: al estar en formato MLX 8-bit, el modelo se ejecuta sobre la memoria unificada de chips M-series sin GPU dedicada, adecuado para desarrolladores que trabajan en local con privacidad de datos.
- Generacion creativa sin filtros: escritura de ficcion, guiones o contenido editorial donde el modelo base rechazaria temas sensibles; la variante uncensored evita reintentos y reformulaciones de prompt.
- Prototipado de asistentes conversacionales: el modelo soporta generacion conversacional multi-turno y permite iterar rapidamente en entornos de desarrollo antes de pasar a un modelo en produccion.
- Evaluacion comparativa de eficiencia MoE: con 3B parametros activos sobre 35B totales, sirve para medir el rendimiento de arquitecturas dispersas en hardware Apple frente a alternativas densas.
- Experimentacion academica con modelos cuantizados: el formato 8-bit MLX permite estudiar el impacto de la cuantizacion en la calidad de generacion respecto al modelo base en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 60,3 GB en disco; esta cifra es el tamano del repositorio, no una estimacion de VRAM, y el recuento de parametros no esta verificado.
- No se dispone de estimaciones oficiales de VRAM; en formato 8-bit un modelo de 35B totales suele requerir del orden de decenas de GB de memoria, pero este dato no esta confirmado en la informacion disponible.
- GPU recomendadas: no disponibles. El formato MLX esta orientado a Apple Silicon (memoria unificada), no a GPU NVIDIA.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible; MLX no esta disenado para CUDA.
- Opciones de despliegue: libreria MLX (obligatoria para este formato); no se indican conversiones a vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B totales / 3B activos (no verificado) | no disponible | MLX 8-bit | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors (precision completa) | Apache 2.0 | Publico en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa posible con la informacion dada es frente al modelo base: misma arquitectura y licencia, pero la variante de Xylolabs anade cuantizacion 8-bit MLX y abliteration, con acceso restringido y un repo de 60,3 GB. No se dispone de datos de otros modelos MoE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o eticamente problematico; no debe desplegarse en produccion orientada al publico sin filtros externos.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos por idioma o dominio.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM generativo, existe.
- Limitaciones de contexto e idioma: no disponibles (campo de idiomas vacio, longitud de contexto no indicada).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso es gated (requiere aceptar condiciones en Hugging Face) y la model card no detalla condiciones adicionales.
- La cuantizacion 8-bit puede degradar ligeramente la calidad respecto al base en precision completa; no se proporcionan evaluaciones que lo cuantifiquen.
- El recuento de parametros no esta verificado por Hugging Face; no debe usarse para inferir tamano de pesos ni VRAM.
- El formato MLX limita el despliegue a entornos Apple; no es portable directamente a CUDA sin conversion.
- Fecha de creacion reciente (diciembre de 2026) y solo 3 likes: ecosistema de validacion limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
