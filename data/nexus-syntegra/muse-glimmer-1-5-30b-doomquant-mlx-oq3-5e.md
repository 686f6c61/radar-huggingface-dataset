# nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ3.5e

## Resumen

Muse Glimmer 1.5 30B DoomQuant MLX oQ3.5e es una cuantizacion de 4 bits (4,25 bits por parametro de media) del modelo base meta-models/Muse-Glimmer-1.5-30B, realizada por nexus-syntegra mediante el metodo propietario DoomQuant y empaquetada en formato MLX para ejecutarse en Apple Silicon con mlx-lm. Reduce el peso de descarga de 59,55 GB a 14,78 GB (un 75 % menos) manteniendo una ventana de contexto de 1.048.576 tokens, orientada a chat, razonamiento, llamadas a herramientas (tool calling) y generacion de texto.

El modelo es relevante porque demuestra que una cuantizacion agresiva de 4,25 bits puede conservar una fidelidad alta respecto al original: segun el autor, el 94,4 % de los tokens siguientes coinciden con la distribucion del modelo sin cuantizar (metrica de "drift" de 34,0). Esto permite ejecutar un modelo nominal de 30.000 millones de parametros en ordenadores Mac con chips Apple M1 o posteriores, algo imposible en su version de 16 bits.

No obstante, gran parte de las cifras de calidad son estimaciones del autor basadas en un modelo estadistico externo, no resultados de benchmarks medidos sobre este archivo concreto, por lo que deben tratarse con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia muse_glimmer, segun tags; detalles internos no disponibles) |
| Parametros totales | No disponible (etiqueta 30B en el nombre y alcance del recuento no verificado; el autor advierte de no inferir tamano de pesos a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits, 4,25 bits por parametro de media (metodo DoomQuant oQ3.5e; variantes oQ4e, oQ5e y oQ6e en repos separados) |
| Idiomas soportados | Ingles (testado en ingles; el fabricante del modelo base no enumera idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

La arquitectura del modelo base no se detalla en la model card disponible; los tags lo encuadran en la familia muse_glimmer y el uso declarado incluye chat, llamadas a herramientas y razonamiento previo a la respuesta (etiquetas think). No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La innovacion destacable de esta version es el proceso de cuantizacion DoomQuant: cada variante se disena especificamente para su modelo y para el programa que lo ejecuta, optimizando primero la calidad, despues la velocidad y por ultimo el tamano. El autor reporta una deriva (drift) de 34,0 sobre un maximo de 100 y una coincidencia del 94,4 % en la prediccion del siguiente token, medidos sobre 266.799 tokens de test no vistos durante el proceso de cuantizacion. La estimacion de calidad (aproximadamente el 99 % de la puntuacion del original en pruebas habituales, con un rango probable del 96 % al 100 %) procede de un modelo estadistico calibrado con 142 copias cuantizadas publicadas de 10 modelos de 1,9 a 35 mil millones de parametros; el autor indica que esas pruebas no se han ejecutado aun sobre este archivo.

## Capacidades

- Generacion de texto conversacional y multi-turno.
- Razonamiento previo a la respuesta mediante etiquetas think.
- Llamadas a herramientas y funciones (tool calling / function calling).
- Razonamiento multi-paso apto para flujos de agentes.
- Contexto largo de hasta 1.048.576 tokens para documentos extensos.
- Idiomas: ingles; no hay soporte multilingue declarado.
- Capacidades de vision: presentes en el modelo original, no confirmadas en esta cuantizacion (la card indica que la version cuantizada esta pensada para chat, herramientas y razonamiento).

## Casos de uso

- Asistentes conversacionales en local para Mac: el modelo carga con mlx-lm sin dependencias adicionales y cubre dialogos multi-turno con hasta 1.048.576 tokens de contexto, lo que permite mantener conversaciones muy largas sin truncar.
- Analisis de documentos extensos en escritorio: contratos, informes o codebases completos que caben en la ventana de contexto y se consultan sin fragmentacion ni recuperacion externa.
- Agentes con tool calling en puesto de trabajo: el soporte nativo de function calling permite conectar el modelo a APIs locales, scripts o automatizaciones en macOS con un consumo de memoria propio de una cuantizacion de 4 bits.
- Copiloto de codigo offline: generacion y explicacion de codigo en entornos sin conexion o con requisitos de privacidad, ejecutando el modelo integramente en el equipo del desarrollador.
- Razonamiento asistido con modo think: tareas de matematicas, logica o planificacion donde el modelo razona antes de responder, utiles para prototipos de investigacion.
- Evaluacion y experimentacion con cuantizacion: comparar la variante oQ3.5e frente a oQ4e, oQ5e y oQ6e en tareas propias para decidir el compromiso calidad/tamano antes de desplegar.
- Procesamiento por lotes en Mac Studio: generacion de resumenes o clasificaciones sobre grandes volumenes de texto aprovechando el tamano reducido del archivo (14,78 GB) y la ejecucion en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente aporta estimaciones basadas en un modelo estadistico (aproximadamente el 99 % de la puntuacion del original, rango del 96 % al 100 %), sin cifras de MMLU, HumanEval, GSM8K ni pruebas equivalentes medidas sobre este archivo.

## Requisitos de hardware

- VRAM/unified memory estimada: el archivo pesa 14,78 GB; se recomienda disponer de al menos 16-20 GB de memoria unificada para cargar los pesos y el contexto, y bastante mas si se usan contextos cercanos a 1.048.576 tokens (el KV cache escala con la longitud). El autor no publica cifras de memoria; esta estimacion es orientativa.
- GPU recomendadas: chips Apple M1 o posteriores (requisito declarado por el autor). No es compatible con GPUs NVIDIA/AMD porque el formato MLX es exclusivo de Apple Silicon.
- Cabe en equipos consumer: si, en Mac con Apple Silicon y memoria unificada suficiente (equipos de 16 GB en adelante, con margen creciente en 32 GB o 64 GB).
- Opciones de despliegue: mlx-lm y aplicaciones construidas sobre mlx-lm. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, que no cargan pesos MLX.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ3.5e (este) | 30B (sin verificar) | 1.048.576 | MLX safetensors, 4,25 bits/param | apache-2.0 | Apple Silicon (mlx-lm) |
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ4e | 30B (sin verificar) | 1.048.576 | MLX safetensors, mayor tamano | apache-2.0 | Apple Silicon (mlx-lm) |
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ5e | 30B (sin verificar) | 1.048.576 | MLX safetensors, mayor tamano | apache-2.0 | Apple Silicon (mlx-lm) |
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ6e | 30B (sin verificar) | 1.048.576 | MLX safetensors, mayor tamano | apache-2.0 | Apple Silicon (mlx-lm) |
| Muse-Glimmer-1.5-30B (original) | 30B (sin verificar) | 1.048.576 | 16 bits, 59,55 GB | apache-2.0 | Segun el fabricante |

Las variantes oQ4e, oQ5e y oQ6e comparten arquitectura, contexto y licencia; la diferencia es el tamano del archivo y la fidelidad esperada (el autor indica que las cuatro rondan el 99 % de la puntuacion del original, con rangos ligeramente mejores en las variantes mayores). No hay datos de rendimiento medido para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- Las cifras de calidad (99 % esperado, 94,4 % de coincidencia de token, drift 34,0) son estimaciones o metricas de fidelidad, no resultados de benchmarks; el propio autor reconoce que no ha ejecutado las pruebas sobre este archivo.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Exclusivo de Apple Silicon: no se puede usar en GPUs NVIDIA, AMD ni en servidores convencionales; no hay versiones GGUF u otras en este repositorio.
- El alcance del recuento de parametros no esta verificado y el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir del nombre "30B".
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluacion publicada de tasas de alucinacion en esta version.
- Sesgos conocidos: no disponibles; al ser una derivacion hereda los del modelo base, que no documenta sesgos.
- Licencia Apache 2.0: permite uso comercial con atribucion y distribucion de avisos, sin restricciones conocidas adicionales.
- En produccion, la ausencia de breakpoints de benchmarks medidos y de datos de latencia recomienda validar en el caso de uso concreto antes de desplegar; ademas, la firma de cuantizacion DoomQuant es propietaria y su reproducibilidad externa no esta documentada.
- Contexto muy largo (1.048.576 tokens): el consumo de memoria del KV cache puede ser considerable y no hay cifras publicadas; conviene medirlo en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ3.5e
- Variante oQ4e: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ4e
- Variante oQ5e: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ5e
- Variante oQ6e: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ6e
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; sin URL directa en la informacion disponible)
- Paper citado: https://arxiv.org/abs/2605.12327
- Paper citado: https://arxiv.org/abs/2606.19558
- Repositorio de evaluacion de cuantizacion: https://github.com/JAYANSHUBADLANI/llm-quantization-tradeoffs
- Referencia de cuantizacion Qwen3.5-4B-GGUF: https://huggingface.co/sliedes/Qwen3.5-4B-GGUF
