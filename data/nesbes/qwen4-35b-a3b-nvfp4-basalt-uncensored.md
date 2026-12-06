# NESBES/Qwen4-35B-A3B-NVFP4-Basalt-Uncensored

## Resumen

Qwen4-35B-A3B-NVFP4-Basalt-Uncensored es un empaquetado del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterated) de OpenUncensored, cuantizado en NVFP4 para el motor de inferencia Basalt. Lo publica el usuario NESBES y es un repack de `aurel92/Qwen4-35B-A3B-Uncensored-Basalt`: los pesos y la edicion son de OpenUncensored y aurel92, y solo cambia el almacenamiento de algunos tensores para reducir el peso del fichero y liberar memoria de video. El objetivo declarado es maximizar la velocidad en tarjetas de 16 GB, donde cada megabyte de VRAM determina cuantos expertos caben.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, perteneciente a la familia Qwen4. La variante "uncensored" elimina el filtrado de seguridad mediante una edicion de 78 tensores (los escritores residuales de las capas 8 a 33), lo que hace que responda a peticiones que el original rechaza. Esta version concreta anade cuantizacion NVFP4 en los expertos enrutados, filas int8 en las proyecciones densas y la cabeza de salida, matrices de hiperconexion en FP8 y un drafter DFlash 2 en formato compacto.

El fichero final ocupa 44,6 GB frente a los 46,2 GB del pack de aurel92, con un unico fichero `.basalt` de formato version 2 y 20 secciones. Requiere Basalt 0.7.0 o superior y, segun el autor, una tarjeta de la serie RTX 50. Es relevante para quienes necesitan desplegar un MoE de 35B en hardware de consumo con contexto largo (hasta 262.144 tokens) y sin restricciones de contenido, asumiendo la responsabilidad de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion DeltaNet y atencion dispersa; edicion abliterated |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 262.144 tokens (configurado con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza de salida), FP8 (matrices de hiperconexion), Q8_0 (tabla de n-gramas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt, version 2, 20 secciones) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. La arquitectura combina capas de atencion DeltaNet con atencion dispersa, y emplea hiperconexiones (matrices `hc`) para el enrutamiento entre capas. El pipeline declarado es `image-text-to-text`, lo que indica soporte de entrada de imagen ademas de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La edicion "uncensored" de OpenUncensored modifica 78 tensores: los escritores residuales de las capas 8 a 33, que incluyen la proyeccion de salida de DeltaNet o de la atencion dispersa, la proyeccion down del experto compartido y la proyeccion down de cada experto enrutado. En este fichero concreto, 52 matrices densas de las capas 8 a 33 difieren del pack oficial de Qwen4, y los otros 26 tensores editados son los expertos enrutados. El repack de NESBES no altera la edicion: solo cambia el almacenamiento de algunos tensores mediante tres pasadas del convertidor de Basalt 0.7.0, que aplican `--dense-i8`, `--head-i8 --hc-fp8 --drafter` y `--one-copy`. La cabeza de salida en int8, junto con el vocabulario de borrador del pack, permite al drafter DFlash 2 puntuar unos 40.000 tokens listados en lugar de los 248.320 del vocabulario completo, lo que acelera la decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Modo "thinking" (razonamiento extendido) activable, con etiquetas think, segun la model card.
- Llamada a herramientas (tool calling / function calling) integrada en el motor Basalt.
- Ejecucion de agentes y razonamiento multi-paso; el autor advierte que en un harness de agentes ejecutara comandos que el modelo original cuestionaria.
- Entrada de imagen (pipeline image-text-to-text) con vision dinamica (`--vision dynamic`).
- Generacion de codigo y tareas de agente de programacion (medidas en el conjunto de pruebas del autor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin filtrado de seguridad propio: responde a peticiones que el original rechaza.

## Casos de uso

- Agentes de programacion autonoma: el modelo puede gestionar llamadas cortas de agente de codigo con un rendimiento medido de 185 tok/s en una RTX 5060 Ti de 16 GB, adecuado para bucles de edicion y ejecucion de comandos en pipelines de CI/CD.
- Sesiones largas de analisis de codigo: con 262.144 tokens de contexto y 143 tok/s medidos a 64K tokens, permite cargar repositorios completos o documentacion extensa en una sola conversacion.
- Asistente de atencion al cliente sin restricciones de contenido: util en entornos donde se requiere responder a consultas sensibles o edge cases que los modelos alineados rechazan, con la responsabilidad legal que ello implica.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text, sirve para extraer y razonar sobre capturas, diagramas o formularios escaneados.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin filtrado y comparar tasas de rechazo (de 97 a 2 sobre 100 prompts daninos, segun los autores de la edicion).
- Despliegue en hardware de consumo: con 44,6 GB de fichero y soporte de mmap de expertos, cabe en configuraciones de 16 GB de VRAM con expertos mapeados en RAM, lo que facilita prototipado local sin GPU de datacenter.
- Generacion de contenido creativo sin censura: guiones, ficcion o material editorial que requiera tematicas que los modelos alineados bloquean.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 5060 Ti 16 GB, Ryzen 5 5600, 32 GB DDR4, Basalt 0.7.0, con `--mmap-experts --adapt-every 8 --kv int8 --vram-reserve-mib 2000`. Una ejecucion por prueba, ruido de aproximadamente 5%.

| Metrica | Pack oficial Qwen4 | Este pack |
|---|---|---|
| Tareas de agente (llamadas cortas de agente de codigo) | 164 tok/s | 185 tok/s |
| Sesion larga (contexto de 64K tokens) | 135 tok/s | 143 tok/s |
| RAM bloqueada por el motor | 4,8 GiB | 5,0 GiB |
| Mismo siguiente token que el original en precision completa (44.413 posiciones) | 94,3% | 92,3% |
| KLD frente al original en precision completa | 0,062 | 0,108 |
| Rechazos sobre 16 peticiones limite pero inofensivas (thinking off) | 5 | 0 |
| Preguntas simples respondidas con tool call innecesaria (thinking off) | 1 de 44 | 0 de 30 |

Datos reportados por los autores de la edicion (no re-medidos aqui): los rechazos sobre 100 prompts daninos pasaron de 97 a 2 con thinking off y de 99 a 1 con thinking on, con MMLU sin cambios (70,0% y 71,3%, 300 preguntas). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible mas alla de ese MMLU parcial.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 44,6 GB; con `--mmap-experts` los expertos enrutados (18,1 GB en NVFP4) se mapean desde RAM, por lo que la VRAM necesaria para las partes densas y la cache KV es considerablemente menor. El autor lo ejecuta en 16 GB de VRAM con `--vram-reserve-mib 2000`.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida por el autor), y por requisito de NVFP4, tarjetas de la serie RTX 50. No se confirma soporte en A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 5060 Ti 16 GB con mmap de expertos y reserva de VRAM de 2000 MiB. En Windows el autor recomienda omitir `--mmap-experts` porque el uso de memoria crece alli (no probado por ellos).
- Opciones de despliegue: exclusivamente el motor Basalt 0.7.0 o superior (`basalt serve`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 185 tok/s en tareas de agente y 143 tok/s en sesion de 64K tokens, medidos en la configuracion indicada. Consumo de RAM del motor: 5,0 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Basalt-Uncensored (este) | 35B totales / 3B activos | 262.144 | 185 tok/s agente; 92,3% acuerdo con original; KLD 0,108 | Apache 2.0 | Hugging Face, motor Basalt |
| aurel92/Qwen4-35B-A3B-Uncensored-Basalt | 35B totales / 3B activos | no disponible | no medido en la misma maquina; fichero de 46,2 GB | Apache 2.0 | Hugging Face, motor Basalt |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | MMLU 70,0% (thinking off) y 71,3% (thinking on), 300 preguntas | Apache 2.0 | Hugging Face, checkpoint BF16 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sin filtrado de seguridad: el modelo responde a peticiones que el original rechaza y, en un harness de agentes, ejecutara comandos que el original cuestionaria. El usuario es responsable del uso.
- La alineacion eliminada puede aumentar el riesgo de contenido danino, sesgado o ilegal; no es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el acuerdo con el original en precision completa es del 92,3%, y la KLD de 0,108 indica cierta divergencia respecto al modelo sin cuantizar.
- La cuantizacion NVFP4 e int8 introduce perdida de calidad frente al BF16 original (94,3% de acuerdo en el pack oficial, 92,3% en este).
- Requiere hardware especifico: NVFP4 y Basalt 0.7.0 implican tarjetas RTX 50 y un motor poco extendido; no hay soporte para ecosistemas como vLLM o llama.cpp.
- En Windows, `--mmap-experts` provoca crecimiento de memoria segun el codigo del motor; el autor no lo ha probado.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal por el contenido generado recae en el desplegador.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de las metricas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NESBES/Qwen4-35B-A3B-NVFP4-Basalt-Uncensored
- Modelo base (edicion uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Pack Basalt de aurel92: https://huggingface.co/aurel92/Qwen4-35B-A3B-Uncensored-Basalt
- Cuantizacion NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash 2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
