# spavl/Ling-3.3-flash-TFQ6-2.65bpw

## Resumen

Ling-3.3-flash-TFQ6-2.65bpw es una cuantizacion de un modelo Mixture-of-Experts (MoE) de 560.000 millones de parametros totales y 25.000 millones activos, derivada del modelo inclusionAI/Ling-3.3-flash. La publica el usuario spavl (con contribuciones de ashhart y cantkow) y esta pensada para TensorFold, un motor de inferencia nativo escrito en Zig y optimizado para Apple Silicon (Metal). El paquete en formato TFQ6 ocupa 187 GB y esta dimensionado para caber en una sola maquina Mac con 256 GB de memoria unificada.

El objetivo de esta version es hacer viable un modelo MoE de escala masiva en hardware Apple consumer y workstation (Mac Studio con M5 Ultra) sin depender de GPUs de datacenter. A cambio, sacrifica precision en los expertos enrutados (2,5 bits por peso) y omite los pesos de vision, por lo que solo soporta texto.

En el momento de la publicacion (26 de diciembre de 2026) el paquete es experimental: la subida de pesos aun estaba en curso y ninguna release estable de TensorFold lo carga todavia; requiere compilar la rama `ling33-tfq6`. Solo soporta ingles y chino, y su licencia es MIT (heredada del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivada de inclusionAI/Ling-3.3-flash; 72 capas con expertos enrutados desde la 4 hasta la 71 (512 expertos por capa) y atencion dispersa (sparse attention) |
| Parametros totales | 560.000 millones (560B) |
| Parametros activos | 25.000 millones (25B) |
| Longitud de contexto | 32.768 tokens configurados en la orden de ejecucion de prueba; no disponible un maximo oficial del modelo base |
| Tipos de cuantizacion | TFQ6 (formato propietario de TensorFold): 2,5 bits en los expertos enrutados, 6 bits en 630 matrices, BF16 sin cuantizar en router, indexer de atencion dispersa, normas y embeddings. Media de ~2,67 bits por parametro |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | TFQ6 (.tffp6) gestionados por `tfq6_manifest.json`; no compatible con otros motores (ni safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 560B parametros totales con 25B activos por token, con enrutado de 512 expertos en cada una de las capas 4 a 71. Esta cuantizacion mantiene intactos en BF16 los componentes criticos (router, indexer de atencion dispersa, normas y embeddings) y solo comprime los expertos (172,3 GB a 2,5 bits) y 630 matrices adicionales (11,1 GB a 6 bits). El total ronda los 2,67 bits por parametro.

La conversion se hizo con la herramienta TFQ en el commit `b937a2f`, en modo rapido directamente desde los pesos FP8 originales y sin datos de calibracion. Las cifras de calidad de la cuantizacion son una relacion senal-ruido de 14,08 dB en los expertos y 33,74 dB en las matrices de 6 bits. El modo exacto alcanzo 14,41 dB en los expertos (una prueba, con unas diez veces mas de tiempo de conversion). El `config.json` conserva los metadatos originales del modelo FP8, de modo que el motor detecta el paquete por las extensiones `.tffp6` y el manifiesto. tensorFold usa decodificacion especulativa con el drafter inclusionAI/Ling-3.3-flash-dspark, lo que multiplica el throughput de generacion respecto a la inferencia sin drafter.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento con modo "pensar" (etiquetas think) activable en tiempo de ejecucion.
- Generacion de codigo (Python, JavaScript) y resolucion de problemas matematicos.
- Seguimiento de instrucciones (20/20 en la prueba del autor).
- Manejo de contexto largo (8/8 en contexto largo en la prueba del autor).
- Funcionamiento en modo chat y compatibilidad con esquemas JSON y llamadas a herramientas (tool calling), requiriendo `libtfgrammar` (documentado en `docs/claude-code.md`).
- Decodificacion especulativa mediante el drafter Ling-3.3-flash-dspark, que no altera el texto generado (identico en 14 prompts de prueba).
- Sin soporte de vision ni video: los pesos de vision no estan incluidos.

## Casos de uso

- Inferencia local de alta capacidad en Apple Silicon: un equipo Mac con 256 GB puede ejecutar un MoE de 560B a 40-66 tok/s en generacion y 430-450 tok/s en lectura, adecuado para desarrolladores que trabajan con datos localizados.
- Razonamiento matematico y problemas de competicion o formulacion: GSM8K con puntuacion 94/100 en 100 preguntas; util en asistencia educativa o resolucion de ejercicios con modo thinking.
- Generacion y revision de codigo: HumanEval 157/164 con thinking y limite de 6.000 tokens; integrable en flujos de autocompletado y generacion de funciones, aunque los casos mas complejos requieren limites de hasta 16.000 tokens.
- Agentes y flujos multi-paso con llamadas a herramientas: soporta tool calling y esquemas JSON (con `libtfgrammar`), apropiado para asistentes tipo Claude Code en local segun la documentacion del repositorio.
- Evaluacion de calidad de cuantizacion: investigacion sobre el impacto de TFQ6 frente al modelo original FP8 en benchmarks (aunque el autor no ha comparado aun).
- Procesamiento de documentos largos (hasta 32k tokens): lectura de hasta 26.216 tokens en 61 segundos, util para analisis de codigo, documentacion o informes extensos reutilizando la cache de prompt.
- Ejecuciones por lotes sin datos de calibracion: los datos medidos a temperatura 0 y diferentes modos muestran estabilidad suficiente para tareas reproducibles.

## Benchmarks y rendimiento

Los datos son del autor, medidos en un Mac Studio con M5 Ultra (64 nucleos GPU, 256 GB), contexto de 32.768 tokens, una peticion simultanea, temperatura 0, salvo indicacion:

| Prueba | Resultado |
|---|---|
| GSM8K (100 preguntas) | 94/100 |
| MMLU (100 preguntas) | 88/100 |
| Seguimiento de instrucciones | 20/20 |
| Contexto largo | 8/8 |
| HumanEval (thinking on, limite 6.000 tokens) | 157/164 |

Sobre HumanEval: las 7 fallos alcanzaron el limite de 6.000 tokens; reintentadas con 16.000 tokens, 5 de las 7 pasaron; las tareas 47 y 116 fallaron en ambos intentos. La puntuacion principal no cuenta reintentos.

Velocidad con drafter (tokens/s, datos de una version anterior, contexto 32k):

| Tarea | Temp. 0, sin thinking, 600 tokens | Temp. 0, con thinking, 800 tokens | Muestreo recomendado, con thinking, 2 ejecuciones |
|---|---:|---:|---:|
| Matematicas | 66 | 60 | 55 y 50 |
| Python | 62 | 59 | 58 y 40 |
| JavaScript | 58 | 47 | 45 y 50 |
| Chat | 35 | 39 | 42 y 40 |

Con la rama actual (32 prompts de hasta 500 tokens): 55 tok/s sin thinking, 52 con thinking y 49 con muestreo recomendado y thinking. Sin drafter: 28-33 tok/s (respuestas identicas en 14 prompts). Lectura de prompt: 430-450 tok/s; un prompt de 6.117 tokens tardo 14 s y uno de 26.216 tokens, 61 s. Memoria: ~21 % de 256 GB libre con el drafter cargado y sin swapping.

## Requisitos de hardware

- VRAM/memoria unificada: 187 GB de pesos en TFQ6; el autor indica que cabe en una Mac de 256 GB con ~21 % libre cargando el drafter.
- GPU/Mac recomendadas: Mac Studio con M5 Ultra (64 nucleos GPU, 256 GB) es el unico hardware validado en el model card. No hay datos para A100, H100 ni RTX 4090.
- En GPU consumer: no cabe (187 GB supera cualquier GPU individual consumer y workstation actual; requeriria offload).
- Despliegue: exclusivamente TensorFold (escrito en Zig); compilar la rama `ling33-tfq6` con Zig 0.17.0 (`zig build native -Doptimize=ReleaseFast`). El servidor se arranca con `tensorfold-native serve`, `--context 32768 --parallel 1 --prompt-cache-gib 8 --loop-guard --temperature 1.0 --top-p 0.95 --top-k 20`, mas `--drafter Ling-3.3-flash-dspark`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 49-66 tok/s con drafter y 28-33 tok/s sin el, segun tarea y modo; lectura de prompt a 430-450 tok/s.
- Latencias de primer token no reportadas; tiempos de lectura completos de 14 s (6k) y 61 s (26k) que dependen de cuantos tokens no esten en cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y motor | Licencia | Estado |
|---|---|---|---|---|---|
| Ling-3.3-flash-TFQ6-2.65bpw | 560B totales / 25B activos | 32.768 configurados | TFQ6; solo TensorFold | MIT | Experimental, subida incompleta a fecha de publicacion |
| inclusionAI/Ling-3.3-flash (base) | 560B / 25B activos | no disponible | FP8 original; safetensors y motor comunitario | MIT | Publicado |
| inclusionAI/Ling-3.3-flash-dspark (drafter) | no disponible | no disponible | peso complementario para decodificacion especulativa | no disponible | Publicado (revision 75169994 o superior) |

No se dispone de suficientes datos para comparar con otros modelos MoE de tamano similar.

## Limitaciones y advertencias

- Paquete experimental y en curso: en la fecha de publicacion la subida de pesos no estaba completa y ninguna release estable de TensorFold carga el pack; hay que compilar una rama especifica que modifica codigo compartido con otros modelos (solo testeada para Ling).
- Solo texto: vision y video no funcionan.
- Thinking puede entrar en bucles; usar `--loop-guard` (el autor documenta un bloqueo en dos tareas HumanEval).
- Salida no determinista incluso a temperatura 0: depende de cuantos tokens haya en la cache de prompt; HumanEval puede variar unos cuantos problemas entre ejecuciones.
- La cuantizacion de expertos a 2,5 bits (14,08 dB SNR) no ha sido comparada con el modelo FP8 original: se desconoce el coste real en calidad.
- Idioma limitado a ingles y chino; el rendimiento en espanol no ha sido evaluado.
- Licencia MIT en la ficha, pero el propio model card no aclara restricciones adicionales del modelo base; verificar antes de uso comercial.
- Compatibilidad nula con motores habituales (vLLM, llama.cpp, Ollama, TGI); `config.json` conserva metadatos FP8 engañosos, por lo que otras herramientas pueden no reconocer correctamente el modelo.
- Los pesos del drafter subidos el 25 de diciembre (hasta `209b980d`) estaban corruptos; usar revision `75169994` o posterior.
- Requiere GPU integrada de Apple Silicon; no se ha probado en GPUs CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spavl/Ling-3.3-flash-TFQ6-2.65bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Proyecto TensorFold: https://github.com/ashhart/TensorFold
- Rama de desarrollo `ling33-tfq6`: https://github.com/spavlenko/TensorFold/tree/ling33-tfq6
- Conversor TFQ: https://github.com/ashhart/TFQ
- PRs base en TensorFold: https://github.com/ashhart/TensorFold/pull/11921 y https://github.com/ashhart/TensorFold/pull/11922
- Perfil de precision del autor: no disponible mas alla del repositorio del modelo
