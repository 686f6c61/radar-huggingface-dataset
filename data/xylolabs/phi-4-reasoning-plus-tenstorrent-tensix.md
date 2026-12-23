# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix es una cuantización de los pesos de microsoft/Phi-4-reasoning-plus empaquetados en tiles nativos de Tensix para NPUs de Tenstorrent (Wormhole y Blackhole). Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su objetivo es permitir la ejecución del modelo de razonamiento de Microsoft directamente sobre aceleradores Tensix mediante el formato de bloque flotante BFP4/BFP8 y el runtime tensix-runner.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una adaptación de despliegue: mantiene la licencia MIT del original, ofrece un único paquete `bfp4-packed/` de 11,042 GB con MLP en `bfloat4_b`, atención en `bfloat8_b` y resto en `bf16`, con una divergencia media de KL de 0,02118 frente a BF16 medida sobre 14.528 posiciones de texto de referencia en inglés y coreano. El pipeline declarado es text-generation y el idioma soportado en la metadata es inglés.

Al tratarse de una cuantización empaquetada para hardware específico, la ficha se centra en el formato, el rendimiento medido en Blackhole y las restricciones de despliegue, ya que la arquitectura y el entrenamiento subyacentes corresponden al modelo base de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de microsoft/Phi-4-reasoning-plus); pesos empaquetados en tiles Tensix |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP en `bfloat4_b`), BFP8 (`bfloat8_b` en atencion), BF16 en el resto; bloque flotante con empaquetado Tensix |
| Idiomas soportados | en (metadata); el calculo de KL usa texto de referencia en ingles y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` (tiles Tensix); descompresion a BF16 mediante tensix-bfp-gptq |
| Tamano del repositorio | 11,0 GB |
| Tamano del paquete `bfp4-packed/` | 11,042 GB |
| Divergencia media KL a BF16 | 0,02118 (14.528 posiciones, ingles y coreano) |
| Hardware objetivo | Tenstorrent Tensix: Wormhole y Blackhole |
| Runtime | tensix-runner + tensix-kernels sobre TT-NN 0.83.0 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo: cuantiza y empaqueta los pesos de microsoft/Phi-4-reasoning-plus para que se ejecuten sobre la arquitectura Tensix de Tenstorrent. La cuantizacion emplea bloque flotante (block floating point) con dos precisiones: `bfloat4_b` para las capas MLP y `bfloat8_b` para la atencion, dejando el resto de tensores en BF16. El resultado se almacena como tiles Tensix empaquetados en el directorio `bfp4-packed/`, lo que reduce el peso del repositorio a 11,042 GB y evita la conversion en tiempo de carga.

La metodologia de cuantizacion se documenta en el repositorio tensix-bfp-gptq y la calidad se reporta mediante la divergencia KL media frente a la referencia BF16, calculada sobre 14.528 posiciones de texto de referencia en inglés y coreano. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; esos detalles corresponden a la model card de microsoft/Phi-4-reasoning-plus y no se reproducen aqui. Tampoco se describe ninguna innovacion de decodificacion en esta ficha; el autor indica que las mediciones se tomaron con decodificacion trazada simple y MTP desactivado.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Phi-4-reasoning-plus.
- Razonamiento de multiples pasos y modo de pensamiento, segun las capacidades del modelo base (la model card de esta cuantizacion no las detalla).
- Ejecucion nativa en NPUs Tenstorrent Wormhole y Blackhole mediante tiles Tensix empaquetados.
- Descompresion a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.
- Soporte de decodificacion greedy verificada: coincidencia 32/32 con transformers y PCC por capa >= 0,999993.
- Soporte de paralelismo tensorial en el runtime: configuraciones de 1, 2 y 4 chips (TP2 y TP4) medidas en TT-QuietBox 2.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni function calling para esta cuantizacion.

## Casos de uso

- Inferencia de razonamiento en hardware Tenstorrent: desplegar Phi-4-reasoning-plus en un TT-QuietBox 2 con 1, 2 o 4 chips Blackhole usando tensix-runner, aprovechando que el paquete ya esta empaquetado en tiles y no requiere conversion previa.
- Evaluacion de cuantizacion BFP4: comparar la divergencia KL de 0,02118 frente a BF16 en un conjunto de 14.528 posiciones para decidir si la perdida de precision es aceptable en una tarea concreta antes de pasar a produccion.
- Servicio de generacion de texto con restriccion de consumo: en configuracion de 1 chip Blackhole el modelo consume 85,5 W y 1,951 J/token en decodificacion sostenida, lo que lo hace adecuado para entornos con limite termico o de energia estricto.
- Escalado horizontal en inferencia por lotes pequenos: con 2 chips se alcanzan 68,55 tok/s en tg128 y con 4 chips 79,44 tok/s, util para servir peticiones concurrentes con batch 1 en un nodo de cuatro chips.
- Prefill de prompts largos: la tasa de prefill pp512 de 2.360,40 tok/s en un chip y 4.210,72 tok/s en cuatro chips permite procesar contextos de entrada extensos sin cuello de botella en la fase de prefill.
- Integracion en pipelines de investigacion sobre aceleradores abiertos: usar el repositorio como referencia reproducible para estudiar el impacto de BFP4 en capas MLP frente a BFP8 en atencion, con el codigo de tensix-bfp-gptq y tensix-kernels disponible.
- Validacion de portabilidad: descomprimir `bfp4-packed/` a BF16 y ejecutar el modelo en transformers para contrastar salidas greedy (32/32 de coincidencia) antes de migrar una carga de trabajo a Tensix.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada simple, MTP desactivado, tensix-runner de 2026-12-15 para 1 chip y de 2026-12-16 para TP2/TP4, tensix-kernels de 2026-12-14, TT-NN 0.83.0):

| Folder | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.360,40 | 41,10 | 38,03 | 43,80 | 85,5 | 1,951 |
| `bfp4-packed/` | 2 | 3.514,14 | 68,55 | 61,74 | 71,73 | 167,2 | 2,331 |
| `bfp4-packed/` | 4 | 4.210,72 | 79,44 | 65,80 | 84,38 | 263,4 | 3,122 |

Calidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Divergencia media KL a BF16 | 0,02118 |
| Posiciones evaluadas | 14.528 |
| Idiomas de referencia | Ingles y coreano |
| Coincidencia greedy-32 con transformers | 32/32 |
| PCC minimo por capa | >= 0,999993 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores miden rendimiento de inferencia y fidelidad de la cuantizacion, no capacidad del modelo.

## Requisitos de hardware

- Hardware objetivo exclusivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole. No hay soporte documentado para GPU convencionales en esta publicacion.
- Tamano del paquete de pesos: 11,042 GB en `bfp4-packed/`; la descompresion a BF16 ocupa considerablemente mas y no se indica la cifra exacta en la informacion disponible.
- Configuraciones medidas: 1 chip, 2 chips (TP2) y 4 chips (TP4) en TT-QuietBox 2 con Blackhole p300c y limite de placa de 180 W.
- Consumo por configuracion: 85,5 W (1 chip), 167,2 W (2 chips) y 263,4 W (4 chips).
- Eficiencia energetica: 1,951 J/token con 1 chip, 2,331 J/token con 2 chips y 3,122 J/token con 4 chips; el escalado reduce la latencia pero empeora la energia por token.
- Throughput de decodificacion sostenido: 43,80 tok/s (1 chip), 71,73 tok/s (2 chips) y 84,38 tok/s (4 chips); el escalado de 2 a 4 chips aporta solo 12,65 tok/s adicionales.
- Despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0; descarga con `hf download` y ejecucion con `tensix-runner run`.
- No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete; la descompresion a BF16 con tensix-bfp-gptq permitiria, en principio, usar otras herramientas, pero no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Aspecto | Phi-4-reasoning-plus-Tenstorrent-Tensix | microsoft/Phi-4-reasoning-plus (BF16) | Cuantizaciones GGUF/AWQ de Phi-4-reasoning-plus |
|---|---|---|---|
| Parametros | no disponible | no disponible en esta informacion | no disponible en esta informacion |
| Contexto | no disponible | no disponible en esta informacion | no disponible en esta informacion |
| Precision | BFP4 (MLP) + BFP8 (atencion) + BF16 | BF16 | 4-8 bits segun esquema |
| Hardware | Tensix (Wormhole, Blackhole) | GPU/CPU genericos | GPU consumer y CPU |
| Tamano de pesos | 11,042 GB empaquetado | no disponible | no disponible |
| Rendimiento | 43,80 tok/s sostenido en 1 chip Blackhole | no disponible | no disponible |
| Licencia | MIT | MIT | depende del autor de la cuantizacion |
| Disponibilidad | repo de 46 descargas, 0 likes | modelo oficial de Microsoft | amplia en el ecosistema |

La comparativa con cuantizaciones GGUF o AWQ se incluye como categoria generica porque no se dispone de datos concretos de esos paquetes en la informacion proporcionada. La diferencia clave frente a todas ellas es el formato de destino: los tiles Tensix empaquetados solo son consumibles por el runtime de Tenstorrent, mientras que las alternativas estandar apuntan a GPU y CPU.

## Limitaciones y advertencias

- Dependencia de hardware: el paquete solo es utilizable en NPUs Tenstorrent Tensix; no se puede cargar directamente en GPU ni en CPU sin descomprimir a BF16.
- Perdida de precision por cuantizacion: la divergencia KL media de 0,02118 frente a BF16 implica degradacion medible, especialmente en las capas MLP en BFP4; no se reportan evaluaciones de tareas que cuantifiquen el impacto en razonamiento.
- Idioma: la metadata declara unicamente ingles, aunque la evaluacion de KL incluye coreano; no hay garantia de calidad multilingue en produccion.
- Sesgos y alucinacion: no se documentan analisis de sesgo ni tasas de alucinacion en la informacion disponible; al heredar el comportamiento del modelo base, arrastra sus limitaciones, que no se detallan aqui.
- Escalado energetico: pasar de 1 a 4 chips mejora el throughput de 43,80 a 84,38 tok/s pero empeora la energia por token de 1,951 a 3,122 J/token, por lo que el escalado no es energeticamente proporcional.
- Licencia MIT: permisiva para uso comercial, pero el autor pide citar microsoft/Phi-4-reasoning-plus y conserva un archivo NOTICE con las modificaciones; no hay restricciones adicionales documentadas.
- Estado del proyecto: repositorio con 46 descargas y 0 likes, publicado por un proyecto comunitario independiente no afiliado a Tenstorrent Inc.; las mediciones dependen de versiones concretas de tensix-runner, tensix-kernels y TT-NN 0.83.0.
- Marcas registradas: Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; el uso de estos nombres no implica respaldo.
- Ausencia de datos: no se dispone de informacion sobre longitud de contexto, parametros totales, soporte de tool calling ni benchmarks de tareas para esta cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion y descompresion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Detalles de benchmarks: BENCHMARKS.md dentro del repositorio de Hugging Face
