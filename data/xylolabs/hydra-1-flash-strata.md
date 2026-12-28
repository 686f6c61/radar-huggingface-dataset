# Xylolabs/hydra-1-flash-Strata

## Resumen

hydra-1-flash-Strata es una cuantizacion de pesos de hydra-1-flash, un modelo de mezcla de expertos (MoE) de 321.000 millones de parametros desarrollado originalmente por Perplexity AI. La version Strata la publica Xylolabs y esta calibrada especificamente para ejecutarse en cuatro chips Tenstorrent Blackhole, como los que integra un TT-QuietBox 2 (P300x2). El repositorio ocupa 128,02 GB y genera 25,8 tokens por segundo en ese hardware.

El modelo resuelve un problema de despliegue: permite llevar un MoE de 321.000 millones de parametros a silicio de Tenstorrent mediante cuantizacion mixta de 2 y 3 bits con ajuste de anchuras y codigos sobre 128 fragmentos de 2.048 tokens. La fidelidad respecto a los pesos FP8 originales se mide con divergencia KL media de 0,251 y una coincidencia top-1 del 81,7%. Es relevante ahora porque amplia el ecosistema de inferencia fuera de GPU convencionales a traves de tt-model.

El ambito de uso declarado es limitado: solo texto, un unico usuario y una ventana total de 4.224 tokens que cubre la suma del prompt y la respuesta. Licencia MIT, con atribucion a Perplexity AI como titular del copyright de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun tags del repositorio |
| Parametros totales | 321.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens en total (prompt mas respuesta) en el despliegue Strata |
| Tipos de cuantizacion | Pesos calibrados de 2 y 3 bits; modelo base en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 128,02 GB) |

## Arquitectura y entrenamiento

hydra-1-flash es un transformer de mezcla de expertos con 321.000 millones de parametros totales. La variante Strata no es un reentrenamiento: es una cuantizacion del modelo base de Perplexity AI, con relacion `quantized` declarada en los metadatos. Los pesos originales en FP8 se comprimen a un esquema calibrado de anchuras variables de 2 y 3 bits, con anchuras y codigos ajustados sobre 128 fragmentos de 2.048 tokens que quedan fuera del conjunto de test.

No se proporcionan detalles sobre el corpus de entrenamiento, el numero de tokens vistos, si hubo RLHF o DPO, ni innovaciones como decodificacion especulativa (el benchmark indica explicitamente MTP desactivado). El repositorio hace referencia al repositorio `tensix-bfp-gptq` de Xylolabs como origen del metodo de cuantizacion.

## Capacidades

- Generacion de texto autoregresiva en ingles, segun el benchmark de prosa inglesa.
- Modo conversacional simplicado: un unico usuario, sin gestion multi-turno documentada.
- Sin soporte declarado de tool calling ni function calling.
- Sin soporte declarado de agentes o razonamiento en multiples pasos.
- Sin capacidades multimodales documentadas: el despliegue es solo texto.
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado en hardware Tenstorrent: servir un MoE de 321.000 millones de parametros en un TT-QuietBox 2 sin GPU, usando el flujo `tt-model pull`, `tt-model serve` y `tt-model check`.
- Pruebas de plataforma de inferencia: evaluar el rendimiento y la fidelidad de la cuantizacion calibrar-en-2-y-3-bits contra los pesos FP8 originales con la tabla de KL y top-1 publicada.
- Generacion de prosa corta en ingles: el benchmark se midio con 512 tokens de prompt y 128 de respuesta, un perfil adecuado para resumenes breves o redaccion de parrafos.
- Evaluacion de consumo energetico: con 191,5 W y 7,41 J por token medidos en las tarjetas por cada chip es un banco de pruebas razonable para comparar eficiencia de silicio.
- Reproduccion de investigacion: validar metodologias de cuantizacion de pesos GPTQ/BFP en FP8 con divergencia KL como metrica principal.
- Integracion en flujos de agentes de codigo: el modelo card propone indicar a un agente que ejecute el juego de instrucciones de arranque, util como escenario de despliegue asistido.
- Bases de demostracion privadas: licencia MIT y un unico usuario encajan con demos internas y no con servicios multi-tenant.

## Benchmarks y rendimiento

Fidelidad respecto a los pesos FP8 originales, medida en chip sobre 180 posiciones con 272 a 496 tokens de contexto previo:

| Pesos | Tamano | KL WikiText | KL chat | KL held-out | KL medio (rango 95%) | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Calibrado, 2 y 3 bits | 128,02 GB | 0,444 | 0,174 | 0,135 | 0,251 (0,164 a 0,338) | 81,7% |

Rendimiento en TT-QuietBox 2 (P300x2), un usuario, MTP desactivado, boost de CPU host desactivado, prosa en ingles:

| Prompt | Respuesta | TTFT | Velocidad de prompt | Generacion | Potencia | J/token | Memoria por chip |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 512 | 128 | 2,43 s | 210,3 tok/s | 25,83 tok/s | 191,5 W | 7,41 | 30,4 GiB |

Tras 4.096 tokens generados: 25,70 tok/s y 193,0 W. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras pruebas de capacidad en la informacion disponible.

## Requisitos de hardware

- Memoria: 30,4 GiB por chip en el despliegue de referencia; el repositorio de pesos ocupa 128,02 GB en disco.
- Hardware preferido: cuatro chips Tenstorrent Blackhole, concretamente un TT-QuietBox 2 (P300x2), con un limite de 180 W por chip.
- GPU convencionales: no compatible; no hay soporte declarado para CUDA ni para llama.cpp, vLLM u Ollama.
- Despliegue: tt-model (`tt-model pull`, `tt-model serve` en el puerto 20000, `tt-model check`) junto al paquete `Xylolabs/hydra-1-flash-Strata-tt-model`, que descarga los pesos en el primer arranque.
- Latencia: TTFT de 2,43 s para un prompt de 512 tokens; 210,3 tok/s en prefill y 25,83 tok/s en decodificacion, con 25,70 tok/s tras 4.096 tokens.
- Consumo: 191,5 W a 7,41 J/token, con 193,0 W en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| hydra-1-flash-Strata | 321B MoE (base) | 4.224 tokens en el despliegue | 25,83 tok/s, KL medio 0,251 | MIT | Tenstorrent Blackhole, 128,02 GB |
| hydra-1-flash (base) | 429.496.729.600 | no disponible aqui | no disponible aqui | MIT (segun este repositorio) | pesos FP8 originales |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar con otros MoE de tamano similar.

## Limitaciones y advertencias

- Ventana total de 4.224 tokens: el prompt y la respuesta comparten el limite, lo que descarta tareas de contexto largo.
- Un solo usuario: no esta documentado el soporte de concurrencia ni de peticiones en lote.
- Solo texto: sin vision, audio ni entradas multimodales.
- Riesgo de alucinacion: pertinente, ya que un KL medio de 0,251 respecto al modelo original y una coincidencia top-1 del 81,7% implican una deriva medible en la distribucion de tokens.
- Enfoque en ingles: no hay datos de calidad para otros idiomas.
- Compatibilidad restringida a Tenstorrent Blackhole; no implementa un backend CUDA estándar.
- Metadatos incompletos: el repositorio no declara idiomas ni parametros activos.
- Licencia MIT aplicable a los pesos con copyright de Perplexity AI; se recomienda revisar NOTICE para obtener atribuciones adicionales.
- Proyecto de comunidad independiente: no esta afiliado ni patrocinado por Tenstorrent Inc., cuyos nombres comerciales aparecen citados como marcas de terceros.

## Enlaces

- Repositorio de pesos: https://huggingface.co/Xylolabs/hydra-1-flash-Strata
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Paquete de despliegue: https://huggingface.co/Xylolabs/hydra-1-flash-Strata-tt-model
- Herramienta de inferencia: https://github.com/tenstorrent/tt-model-manager
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos citados en el repositorio: BENCHMARKS.md, LICENSE, NOTICE
