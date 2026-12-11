# TiGa-RCE/dolphin-cyber-oQ4

## Resumen

dolphin-cyber-oQ4 es una cuantizacion mixta de precision del modelo dolphin-cyber, publicada por el usuario TiGa-RCE en Hugging Face. El checkpoint contiene 8.030.277.632 parametros (aproximadamente 8.030B) y esta empaquetado en formato safetensors con la libreria MLX, lo que lo orienta a la inferencia en hardware Apple Silicon. La cuantizacion se ha realizado con la herramienta oQ (oMLX v0.8.6rc1), que aplica precision mixta por tensor en lugar de una cuantizacion uniforme.

El resultado es un checkpoint con un promedio efectivo de 4.800 bits por peso, distribuido en capas de 4, 5 y 6 bits con grupo de 64, y un peso residual en BF16. El repositorio ocupa 4.8 GB, de los cuales 4.487 GiB corresponden a los pesos del modelo de lenguaje. Se trata de una publicacion reciente (creada el 10 de diciembre de 2026) sin descargas ni likes registrados en el momento de la consulta.

La relevancia de esta ficha es limitada por la escasez de informacion: la model card solo documenta el proceso de cuantizacion y la distribucion de bits, sin detallar el modelo base, los datos de entrenamiento, los idiomas ni la licencia. Cualquier evaluacion de capacidades o rendimiento debe hacerse con cautela y verificarse contra el modelo original del que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (inferido de la tag `llama`; no confirmado en la model card) |
| Parametros totales | 8.030.277.632 (8.030B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit (78,138% de los pesos), affine 5-bit (13,750%), affine 6-bit (8,109%), BF16 (0,003%); grupo 64; promedio efectivo 4,800 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento. La unica informacion tecnica disponible se refiere al esquema de cuantizacion: se aplico oQ (oMLX v0.8.6rc1), una tecnica de cuantizacion de precision mixta que asigna distintos anchos de bit a distintos tensores segun su sensibilidad. La distribucion resultante es de 6.275B parametros en affine 4-bit (grupo 64), 1.104B en affine 5-bit, 0.651B en affine 6-bit y un remanente minimo en BF16, con un promedio efectivo de 4.800 bits por peso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones arquitectonicas como atencion lineal o decodificacion especulativa. La tag `llama` sugiere una arquitectura de tipo Llama, pero este dato no esta confirmado en la documentacion del autor.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje de 8B, aunque no se documenta explicitamente.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Matematicas: no disponible en la informacion proporcionada.
- Vision: no disponible; no se indica que el modelo sea multimodal.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 4.8 GB permiten ejecutar el modelo en Macs con memoria unificada, usando la libreria MLX para aprovechar los nucleos GPU y Neural Engine. Es el caso de uso mas directo dada la naturaleza del checkpoint.
- Prototipado rapido en portatiles: al ocupar menos de 5 GB, el modelo cabe en equipos con 16 GB de RAM unificada, lo que facilita experimentos de generacion de texto sin infraestructura dedicada.
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint documenta con detalle la distribucion de bits, por lo que resulta util para estudiar el impacto de la cuantizacion mixta frente a la cuantizacion uniforme de 4 bits.
- Pruebas de calidad en entornos con restricciones de memoria: util para validar si un modelo de 8B cuantizado a ~4.8 bits mantiene calidad aceptable en tareas de generacion antes de invertir en hardware mayor.
- Desarrollo de aplicaciones de escritorio en macOS: integrable en apps nativas que usen MLX como backend de inferencia para funciones de asistencia textual o resumen.
- Educacion e investigacion: sirve como ejemplo practico de un pipeline de cuantizacion con oQ y de la estructura de un repositorio MLX cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 4.8 GB para los pesos en formato MLX; el consumo real depende del contexto y del backend, pero cabe en equipos con 8-16 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada; no se documenta soporte para GPU NVIDIA o AMD en este checkpoint.
- Cabe en consumer GPU: si, en el ecosistema Apple Silicon; para GPU NVIDIA seria necesario convertir el checkpoint a otro formato (por ejemplo GGUF o safetensors estandar), lo cual no se documenta.
- Opciones de despliegue: MLX (libreria nativa del checkpoint); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI sin conversion previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dolphin-cyber-oQ4 | 8.030B | no disponible | Mixta 4/5/6-bit (4.800 bits/peso) | no disponible | Hugging Face (MLX) |
| Modelo base dolphin-cyber | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |
| Alternativas de 8B cuantizadas a 4-bit | ~8B | variable | 4-bit uniforme | variable | amplia en Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas. La comparacion se limita a la categoria (modelos de ~8B cuantizados a 4 bits) y debe completarse consultando el modelo original del que deriva este checkpoint.

## Limitaciones y advertencias

- La model card no identifica el modelo base ni la licencia, por lo que no se puede confirmar el uso comercial ni las restricciones legales.
- No se documentan los idiomas soportados ni el contexto maximo, lo que impide planificar despliegues multilingues o de contexto largo.
- La cuantizacion mixta a ~4.8 bits puede degradar la calidad frente al modelo en BF16, especialmente en tareas de razonamiento o codigo; no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no disponible; dependen del dataset de entrenamiento del modelo original, que no se documenta.
- El checkpoint esta orientado a MLX, lo que limita su uso directo fuera del ecosistema Apple; la conversion a otros formatos no esta documentada ni garantizada.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: no hay evidencia de validacion por parte de la comunidad.
- El autor indica que se re-cuantizo con oMLX v0.8.6rc1 y recomienda volver a descargar copias anteriores; conviene verificar la version descargada.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/dolphin-cyber-oQ4
- Repositorio de la herramienta oQ (oMLX): https://github.com/jundot/omlx
