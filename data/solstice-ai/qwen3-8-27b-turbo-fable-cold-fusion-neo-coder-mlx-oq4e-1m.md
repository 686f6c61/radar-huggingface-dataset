# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ4e-1M

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER es un checkpoint de inferencia en formato Apple MLX publicado por Solstice-AI, derivado del modelo base de DavidAU `Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU`. Se trata de una cuantizacion mixta de 4 bits (oQ4e, calibrada con matriz de importancia) del modelo original de 27 781 millones de parametros, empaquetada junto con escalado YaRN de 1 048 576 tokens de contexto y pensada para ejecutarse de forma nativa sobre memoria unificada de Apple Silicon. El repositorio ocupa 17 GB.

El modelo hereda la arquitectura Qwen 3.8 hibrida del original: una combinacion de atencion lineal recurrente (Gated Delta Recurrent Network, GDN) en aproximadamente el 75 % de las capas y atencion global con Grouped-Query Attention en el 25 % restante, lo que reduce el coste de memoria a O(1) en la mayoria de bloques y hace viable un contexto de un millon de tokens. Sobre esa base, DavidAU aplico una fusion de pesos GAIN (Guided Activation Interleaved Normalization) y una ablacion de vectores de rechazo bajo el nombre Project Heretic, orientada a eliminar restricciones de contenido.

La relevancia practica del checkpoint es doble: por un lado, comprime una red de razonamiento de 27B en 17 GB, lo que permite ejecutarla en MacBook de 16 GB y 24 GB; por otro, incorpora una cabeza de prediccion multi-token (MTP) con decodificacion especulativa que, segun el autor, acelera la generacion entre 1,72x y 2,20x en Apple Silicon. El autor declara ademas resultados superiores a Claude Opus 4.6 Max en nueve disciplinas de evaluacion, afirmacion que debe tratarse con cautela al no estar acompanada de artefactos reproducibles en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen 3.8: ~75 % capas de atencion lineal GDN y ~25 % capas de atencion global GQA |
| Parametros totales | 27 781 427 952 (~27,8B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1 048 576 tokens (1M) mediante YaRN con factor 4,0 sobre 262 144 tokens originales |
| Tipos de cuantizacion | MLX oQ4e (4 bits mixto calibrado con matriz de importancia); no se documentan otros formatos en este repo |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`); tamano del repo 17,0 GB |
| Pipeline declarado | image-text-to-text |
| Motor recomendado | Anvil Runtime (Metal) y MLX-LM |
| Decodificacion especulativa | Cabeza MTP de doble flujo integrada |

## Arquitectura y entrenamiento

El modelo es una cuantizacion downstream, no un entrenamiento desde cero. La arquitectura subyacente combina bloques de atencion lineal recurrente GDN, con complejidad de memoria constante respecto a la longitud de secuencia, y bloques de atencion global GQA que aportan capacidad de recuperacion exacta a larga distancia. El checkpoint original de DavidAU se construyo mediante una fusion de pesos GAIN que, segun el autor, intercala activaciones normalizadas para preservar el pico de capacidad de razonamiento de los modelos donantes sin degradacion, y se sometio a una ablacion de direcciones de rechazo (Project Heretic) que elimina los patrones de negativa a responder.

La capa de cuantizacion aportada por Solstice-AI es no uniforme: un informe de matriz de importancia (`oq_imatrix_report.json`) guia la asignacion de profundidad de bits, manteniendo cabezas de atencion y proyecciones de router en mayor precision mientras comprime el resto a 4 bits. El escalado de contexto se aplica mediante YaRN con factor 4,0, `beta_fast` 32,0 y `beta_slow` 1,0, sobre una ventana nativa de 262 144 tokens. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento encadenado (chain-of-thought) con etiquetas think, segun los tags de la model card.
- Generacion y depuracion de codigo, con enfasis declarado en tareas de ingenieria de software tipo SWE-bench y depuracion de repositorios completos.
- Razonamiento matematico y resolucion de problemas de competicion (LiveCodeBench v6 en la evaluacion del autor).
- Procesamiento de imagen y texto de entrada (pipeline `image-text-to-text`), aunque la model card no detalla la torre visual ni resoluciones soportadas.
- Seguimiento de restricciones complejas en instrucciones largas (IFBench en la evaluacion declarada).
- Control de entorno de escritorio y movil en escenarios agente (OSWorld-Verified, AndroidWorld), segun los datos del autor.
- Ventana de contexto de hasta 1 048 576 tokens para recuperacion sobre documentos extensos.
- Soporte bilingue ingles-chino.
- Decodificacion especulativa mediante cabeza MTP integrada.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Refactorizacion y depuracion de repositorios completos: con 1M tokens de contexto el modelo puede cargar arboles de codigo extensos y trazas de error en una sola pasada, lo que resulta adecuado para tareas de reparacion multi-archivo sin trocear el contexto.
- Asistente de desarrollo en local sobre MacBook: al ocupar 17 GB en memoria unificada, se puede ejecutar en un equipo de 24 GB sin GPU dedicada, lo que permite flujos de autocompletado y revision de codigo sin enviar codigo a servicios externos.
- Analisis de documentacion tecnica extensa: contratos, normativas o manuales de cientos de miles de tokens caben en la ventana YaRN, permitiendo preguntas con recuperacion sobre el documento completo en lugar de sobre fragmentos.
- Automatizacion de tareas de sistema operativo: los resultados declarados en OSWorld y AndroidWorld sugieren uso en agentes que interpretan capturas de pantalla y emiten acciones sobre interfaces, util para pruebas de regresion de UI.
- Generacion de codigo en pipelines de CI: integrable via MLX-LM o Anvil para tareas de generacion de tests y parches sugeridos, con la ventaja de que la licencia Apache 2.0 permite uso comercial sin restricciones de atribucion adicionales.
- Procesamiento de imagenes tecnicas con texto asociado: diagramas de arquitectura, capturas de paneles o esquemas anotados, aprovechando el pipeline image-text-to-text para extraer descripciones o generar codigo a partir de diagramas.
- Investigacion sobre alineacion y comportamiento: la ablacion Heretic lo hace util como objeto de estudio de modelos sin capas de rechazo, por ejemplo para medir tasas de cumplimiento de politicas o analizar sesgos residuales.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la model card del autor y no se acompanan de artefactos reproducibles, scripts de evaluacion ni registros publicos en la informacion proporcionada. Se reproducen tal cual, con la advertencia correspondiente.

| Suite | Enfoque | Modelo (declarado) | Claude Opus 4.6 Max (declarado) | Margen |
|---|---|---|---|---|
| SWE-bench Pro | Ingenieria de software agentica | 61,7 % | 53,4 % | +8,3 |
| LiveCodeBench v6 | Resolucion de problemas en tiempo real | 90,3 % | 88,8 % | +1,5 |
| QwenSWEBench | Depuracion de repositorio completo | 79,0 % | 63,8 % | +15,2 |
| OSWorld-Verified | Control de SO | 84,3 % | 72,7 % | +11,6 |
| AndroidWorld | Autonomia en SO movil | 81,9 % | 62,0 % | +19,9 |
| IFBench | Seguimiento de restricciones | 79,5 % | 62,5 % | +17,0 |
| CoWorkBench | Flujos multi-archivo de largo horizonte | 70,7 % | 68,2 % | +2,5 |
| ARC-C | Abstraccion cientifica | 735 (8 bits) / 719 (4 bits) | ~710-720 | Tier frontera |
| ARC-E | Sentido comun basico | 882 | ~870 | Por encima |

No se han publicado resultados de benchmarks independientes en la informacion disponible. Las cifras de ARC-C y ARC-E se expresan como puntuaciones absolutas, no como porcentajes, y el propio autor indica que la cuantizacion a 4 bits reduce ARC-C de 735 a 719.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 17,0 GB para el checkpoint oQ4e completo; en la practica se necesita margen adicional para el KV cache, que crece con la longitud de contexto y puede ser relevante cerca del limite de 1M tokens.
- Plataforma objetivo: Apple Silicon con memoria unificada. El autor indica funcionamiento en MacBook de 16 GB y 24 GB; en 16 GB el margen para contexto largo es muy limitado.
- GPU dedicadas: no se documenta soporte para CUDA en este repositorio; el formato es MLX y el motor recomendado es Anvil Runtime sobre Metal. Para A100, H100 o RTX 4090 habria que recurrir al modelo base en otro formato.
- Despliegue: Anvil Runtime (opcion principal segun el autor) y MLX-LM. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Aceleracion: cabeza MTP con decodificacion especulativa, con una aceleracion declarada de 1,72x a 2,20x en Apple Silicon.
- Latencia y throughput: no disponibles mas alla del factor de aceleracion relativo indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion (este checkpoint) | ~27,8B | 1 048 576 | MLX oQ4e, Apple Silicon | Apache 2.0 | Cuantizacion mixta 4 bits, MTP, ablacion Heretic |
| DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | ~27,8B | 262 144 nativo (ampliable) | Safetensors, multiplataforma | Apache 2.0 | Modelo base sin cuantizar; mayor precision, mayor huella de memoria |
| Qwen3 base de referencia (familia Qwen 3) | No disponible en la informacion | No disponible en la informacion | Multiples formatos | Apache 2.0 en la mayoria de variantes | Sin fusion GAIN ni ablacion; comportamiento de rechazo estandar |

No se dispone de datos verificables de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Las cifras de benchmarks proceden exclusivamente de la model card del autor, sin scripts ni registros de evaluacion publicos; deben considerarse no verificadas de forma independiente.
- La ablacion de vectores de rechazo (Project Heretic) elimina los mecanismos de negativa del modelo, lo que incrementa el riesgo de generar contenido danino, ilegal o inseguro sin filtro. No es adecuado para aplicaciones de cara al publico sin una capa de moderacion externa.
- Riesgo de alucinacion inherente a un modelo de 27B, agravado por la cuantizacion a 4 bits y por el contexto muy largo, donde la recuperacion de detalles precisos puede degradarse.
- La cuantizacion oQ4e reduce la precision: el propio autor reporta una caida de ARC-C de 735 a 719 respecto al modelo sin cuantizar.
- El contexto de 1M tokens se obtiene por extrapolacion YaRN con factor 4,0 sobre 262 144 tokens nativos; el rendimiento en la parte alta de la ventana no esta documentado y suele degradarse respecto al rango nativo.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta evaluado y previsiblemente sera inferior.
- La plataforma esta restringida a Apple Silicon con MLX; no hay pesos GGUF ni CUDA en este repositorio, lo que limita el despliegue en servidores con GPU dedicada.
- El pipeline declarado es image-text-to-text, pero la model card no detalla la torre visual; conviene validar las capacidades multimodales antes de disenar un producto sobre ellas.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado por un modelo sin capas de rechazo recae integramente en el desplegador.
- El modelo base es una fusion de pesos de terceros (DavidAU) con procedencia de datos de entrenamiento no documentada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ4e-1M
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Perfil del autor original: https://huggingface.co/DavidAU
- Perfil del cuantizador: https://huggingface.co/Solstice-AI
- Motor Anvil Runtime: https://github.com/Solstice-Labs/anvil
