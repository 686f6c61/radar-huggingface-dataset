# openbmb/MiniCPM5-15B-A2.5B-Q4_K_M-LCO-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB (ModelBest), disenado especificamente para agentes que se ejecutan en dispositivo (on-device). El modelo forma parte de la serie MiniCPM5 y apunta a un publico que necesita inferencia local en telefonos y ordenadores personales, manteniendo la privacidad de los datos del usuario. Combina un total de parametros elevado con solo 2.500 millones de parametros activos por token, lo que permite un equilibrio entre capacidad y velocidad de decodificacion en hardware limitado.

La ficha que nos ocupa corresponde a la version cuantizada Q4_K_M repackada en formato GGUF con soporte de prediccion de expertos (LCO), pensada para ejecutarse mediante `llama.cpp-omni`, un fork especifico que no es compatible con `llama.cpp` estandar. El modelo base destaca por su densidad de capacidad: segun el autor, supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y ocupa el primer puesto entre modelos de menos de 20B en el indice AA-Index.

La relevancia actual del modelo radica en dos factores: por un lado, la promesa de razonamiento de nivel medalla de oro en olimpiadas matematicas (IMO/CMO) ejecutandose localmente; por otro, su integracion con arneses de agentes como Codex, Claude Code, DeepSeek Harness y WorkBuddy, lo que lo posiciona como una alternativa practica para flujos de trabajo agenticos sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, transformer |
| Parametros totales | 9.637.124.320 (aprox. 9,6B segun safetensors; el nombre comercial indica 15B) |
| Parametros activos | 2.500 millones (2,5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (esta version); Q3_gud disponible en variante separada; modelo completo en precision original |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repackado para `llama.cpp-omni`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Mezcla de Expertos (MoE) dispersa sobre una base transformer, con 2,5B de parametros activos por token sobre un total que el autor denomina 15B (aunque el recuento real en safetensors es de aproximadamente 9,6B). La innovacion tecnica mas destacada es la incorporacion de entrenamiento nativo de prefetch-routing, construido sobre la base de LES 1.0, que mejora la precision de prediccion de expertos en aproximadamente un 11% de media. Esta prediccion se empaqueta dentro del propio archivo GGUF como un pequeno predictor entrenado que ayuda a precargar los siguientes expertos, algo especialmente relevante para la inferencia por streaming desde almacenamiento en dispositivos con RAM limitada.

En cuanto a los datos de entrenamiento, la model card referencia un conjunto de datasets propios de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets especificos de SFT y RL para agentes sugiere un post-entrenamiento orientado a tareas agenticas y de razonamiento. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional y razonamiento general.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en la CMO 2026 (123/126) y puntuacion de 32 en autoevaluacion de la IMO 2026, por encima del corte de medalla de oro (29).
- Capacidades de agente de codigo y de trabajo general, compatible con arneses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de tool calling / function calling (segun los tags del modelo).
- Soporte de contexto largo (tag `long-context`), aunque la longitud exacta no se detalla.
- Capacidades multilingues limitadas a ingles y chino.
- Optimizado para inferencia en dispositivo (on-device) en telefonos y PCs.
- Predictor de expertos integrado para prefetch en inferencia por streaming.

## Casos de uso

- Agentes de codigo en local: el modelo puede integrarse en arneses como Claude Code o Codex para asistir en tareas de programacion sin enviar codigo propietario a la nube, manteniendo la confidencialidad del repositorio.
- Asistente personal en telefono: con la version Q3_gud y el modo de ahorro de memoria de `llama.cpp-omni`, el modelo cabe en un iPhone y puede gestionar conversaciones multi-turno y tareas agenticas con datos privados sin salir del dispositivo.
- Razonamiento matematico asistido: dado su rendimiento en CMO/IMO, resulta adecuado para tutoria de matematicas de nivel competitivo o para verificacion de demostraciones en entornos educativos.
- Automatizacion de tareas de oficina en portatil: en un MacBook con al menos 16 GB de memoria, la version Q4_K_M permite ejecutar un agente de trabajo general (redaccion, resumen, gestion de archivos) de forma completamente local.
- Procesamiento de documentos largos: gracias al soporte de contexto largo, puede resumir o extraer informacion de contratos, informes o articulos extensos en ingles o chino sin depender de APIs externas.
- Despliegue en entornos con requisitos de soberania del dato: organizaciones que no pueden enviar informacion a servicios en la nube pueden ejecutar el modelo en estaciones de trabajo locales con llama.cpp-omni en modo memoria mapeada.
- Prototipado de agentes multi-paso: su soporte de tool calling y su entrenamiento con datasets de agentes lo hacen util para construir pipelines de razonamiento multi-paso en local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primer puesto entre modelos de menos de 20B segun el autor |
| CMO 2026 (final oficial) | 123/126 | Certificacion de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Por encima del corte de medalla de oro (29) |
| Decodificacion en iPhone 18 Pro Max (sin restriccion de memoria) | 52 tokens/s | Segun el autor |
| Decodificacion en iPhone 18 Pro Max (aprox. 3 GB de memoria) | 30 tokens/s | Modo de ahorro de memoria |
| Mejora de precision del predictor de expertos | ~11% de media | Frente a LES 1.0 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: al menos 16 GB de memoria para la version Q4_K_M en modo de maxima velocidad (memory-mapped); el tamano del repo es de 9,2 GB.
- Para iPhone y dispositivos con memoria restringida se recomienda la version Q3_gud, que segun el autor opera con aproximadamente 3 GB de memoria.
- GPU recomendadas: no se especifican en la informacion disponible; el enfoque del modelo es on-device (CPU/SoC de telefonos y portatiles), no centros de datos.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el diseno apunta a MacBooks y telefonos mas que a GPUs dedicadas.
- Opciones de despliegue: `llama.cpp-omni` (obligatorio para esta version LCO; no funciona con `llama.cpp` estandar). Para `llama.cpp` estandar debe usarse la version `MiniCPM5-15B-A2.5B-GGUF`.
- Modos de ejecucion en `llama.cpp-omni`: "Memory saver" (streaming de expertos desde almacenamiento con cache pequena en memoria) y "Fastest" (memory-map del archivo completo).
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restriccion de memoria; 30 tokens/s con unos 3 GB de memoria.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | ~9,6B (nominal 15B) / 2,5B | no disponible | Apache 2.0 | Primer puesto en AA-Index entre modelos <20B segun el autor; medalla de oro CMO 2026 |
| Qwen3.6-35B-A3B | 35B / 3B | no disponible | no disponible | Superado por MiniCPM5 en capacidad global segun el autor, con menos de la mitad de parametros |
| Qwen3.5-35B-A3B | 35B / 3B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Gemma-4-26B-A4B-it | 26B / 4B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| LFM2.5-24B-A2B | 24B / 2B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Nemotron-Lightning-30B-A3B | 30B / 3B | no disponible | no disponible | Incluido en el radar comparativo del autor |

Los datos de rendimiento relativo provienen exclusivamente de la model card del autor y no se han verificado de forma independiente en la informacion disponible.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La longitud de contexto exacta no se especifica en la informacion disponible, a pesar del tag `long-context`.
- Esta version GGUF requiere `llama.cpp-omni` y no funciona con `llama.cpp` estandar; usar la version `MiniCPM5-15B-A2.5B-GGUF` para ese caso.
- El recuento real de parametros en safetensors (~9,6B) difiere del nombre comercial (15B); conviene tenerlo en cuenta al planificar recursos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible; los resultados en IMO 2026 son autoevaluacion del autor, no una evaluacion oficial.
- Los benchmarks comparativos (AA-Index, radar de capacidades) proceden del propio autor y no se han verificado de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento referenciados.
- El rendimiento en produccion dependera en gran medida del modo de ejecucion elegido (memory saver frente a fastest) y de la memoria disponible en el dispositivo.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Q4_K_M-LCO-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Version GGUF para llama.cpp estandar: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Version Q3_gud para dispositivos con poca memoria: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Q3_gud-LCO-GGUF
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Fork llama.cpp-omni: https://github.com/tc-mb/llama.cpp-omni
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Paper adicional (arxiv:2602.09003): https://arxiv.org/abs/2602.09003
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
