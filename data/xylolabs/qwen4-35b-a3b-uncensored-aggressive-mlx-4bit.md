# Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit

## Resumen

Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Xylolabs el 7 de diciembre de 2026. Por los metadatos disponibles (tag `qwen4_moe` y el sufijo `A3B`), se trata de un modelo de arquitectura MoE (mixture of experts) con 35 000 millones de parametros totales y aproximadamente 3 000 millones de parametros activos, aunque el recuento de parametros de la ficha no esta verificado por Hugging Face. La cuantizacion esta orientada a ejecucion local en Apple Silicon mediante el framework MLX.

El modelo incorpora tecnicas señaladas en sus etiquetas como "uncensored" y "abliterated", es decir, se han aplicado modificaciones para reducir los rechazos de contenido restrictivo por defecto, ademas de un ajuste descrito como "aggressive". El uso practico de esta variante es la ejecucion local en hardware Apple de un modelo de razonamiento y generacion de texto sin filtros de seguridad convencionales.

Es relevante ahora por la combinacion de tres factores: el auge de lanzamientos MoE de codigo abierto con bajo coste de inferencia (solo ~3 000 millones de parametros activos), la popularizacion de MLX como via para correr modelos en Mac, y las etiquetas de abliteracion, que son habituales en la comunidad pero suelen degradar calidad y aumentar riesgos en produccion. La ficha tiene acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo Qwen4, tag `qwen4_moe`; detalles de capas y expertos no disponibles |
| Parametros totales | ~35B segun el nombre; recuento no verificado por Hugging Face |
| Parametros activos | ~3B segun el nombre; recuento no verificado por Hugging Face |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tag `mlx` |
| Libreria | mlx |
| Tamano del repositorio | 35,3 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Fecha de creacion | 2026-12-07 |
| Ultima actualizacion | 2027-01-01 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) heredada del modelo base Qwen/Qwen4-35B-A3B, con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token (valores inferidos del nombre y de los tags, no verificados por plataforma). El modelo base pertenece a la familia Qwen4 de Qwen, pero no se dispone de informacion detallada sobre el numero de capas, dimension oculta, numero de expertos, funcion de enrutamiento ni longitud de contexto.

Sobre el entrenamiento del modelo base no hay datos en la informacion disponible: se desconocen el volumen de datos, la composicion del dataset y si hubo RLHF, DPO o entrenamiento por razonamiento. La modificacion de Xylolabs consiste en una cuantizacion de 4 bits en MLX y, segun los tags, un proceso de abliteracion (supresion de direcciones de rechazo en el espacio de activaciones) con un ajuste calificado como "aggressive". No se detalla la metodologia de abliteracion ni si se aplico antes o despues de la cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de tareas complejas, heredado de la arquitectura MoE de ~35B con ~3B activos.
- Respuestas con menor tasa de rechazo que la version base: la etiqueta "abliterated" indica que se han reducido los mecanismos de negativa a peticiones sensibles.
- Ejecucion local en Apple Silicon optimizada mediante MLX y cuantizacion 4-bit.
- Etiquetas "uncensored" y "aggressive": orientacion a respuestas directas sin filtros de contenido por defecto.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidad de vision, audio o modalidad adicional: no disponible.
- Soporte multilingue: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Investigacion sobre seguridad de LLM y abliteracion: el modelo sirve como objeto de estudio para evaluar hasta que punto la supresion de direcciones de rechazo afecta a la utilidad, la coherencia y la calidad real del modelo en dominios neutros.
- Prototipado local en Mac para desarrolladores: con MLX 4-bit y ~3B parametros activos, se puede ejecutar en un Mac con Apple Silicon para pruebas de pipelines de generacion de texto sin depender de servidores remotos ni de cuotas de API.
- Agentes y automatizaciones con restricciones de coste: la baja activacion (~3B) reduce la latencia y el consumo de memoria por token, apto para prototipos de asistentes en local aunque sin soporte verificado de tool calling.
- Redaccion creativa con contenido sensible: la configuracion abliterated permite generar ficcion, debate o analisis de temas delicados (violencia en narrativa, controvertidos) sin las negativas por defecto del modelo base.
- Evaluacion comparativa de cuantizaciones: util como punto de partida para comparar la perdida de calidad del MLX 4-bit frente al modelo base en tareas estandar de generacion.
- Analisis de textos legales o tecnicos en local: el modelo puede servir para resumir y consultar documentacion privada sin salida de datos a la nube, siempre que se cumplan las condiciones de acceso al repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 35,3 GB en formato MLX 4-bit (safetensors), lo que da una orientacion del espacio en disco y en memoria unificada necesario.
- GPU recomendadas: no disponible; el formato MLX implica un enfoque principal para Apple Silicon (M-series) con memoria unificada suficiente.
- Encaje en GPU de consumo: no disponible. En Mac, el requisito orientativo seria una maquina con al menos 40 GB de memoria unificada por el tamano del repositorio, dato no confirmado por la ficha.
- Opciones de despliegue: framework MLX (nativo en macOS con Apple Silicon); vLLM, llama.cpp, Ollama y TGI no estan soportados por el formato MLX 4-bit.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables verificables; no se han podido confirmar cifras de benchmarks ni de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": la reduccion de rechazos implica que el modelo puede generar contenido ofensivo, inseguro o legalmente problemático; no es recomendable en aplicaciones de cara al usuario sin moderacion adicional.
- Riesgo de alucinacion: no se dispone de mediciones de factualidad; como todo LLM en tareas abiertas, puede inventar datos.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento en castellano u otros idiomas sin evaluacion previa.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas que requieran ventanas largas.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el modelo.
- Licencia Apache 2.0 heredada del modelo base, pero la modificacion (abliteracion y recompresion) es responsabilidad del publicador; conviene revisar terminos de uso en produccion.
- La cuantizacion 4-bit introduce degradacion de calidad respecto al modelo base no cuantizado; no hay comparativas publicadas que cuantifiquen la perdida.
- Repositorio con 0 likes y ~984 descargas: no hay evidencia de la comunidad sobre su estabilidad ni de correcciones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado en la ficha, enlace no verificado)
- Repositorio MLX: https://github.com/ml-explore/mlx (framework referenciado por el tag `mlx`)
