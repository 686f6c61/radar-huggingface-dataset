# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix es una version cuantizada de los pesos de Mistral-7B-Instruct-v0.3 preparada por Xylolabs para su ejecucion en aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). No se trata de un modelo nuevo, sino de un empaquetado especifico de los pesos en tiles Tensix con formatos de bloque en coma flotante (block-floating-point), orientado a hardware de inferencia no-GPU.

El modelo base es un transformer denso de 7.000 millones de parametros con 32.000 tokens de contexto, desarrollado por Mistral AI y publicado bajo licencia Apache 2.0. Xylolabs ofrece dos variantes empaquetadas: BFP4 (4,466 GB) con cuantizacion bfloat4_b en atencion y MLP, y BFP8 (7,956 GB) con bfloat8_b en las mismas capas, manteniendo el resto en bf16.

Su relevancia radica en que demuestra la viabilidad de ejecutar modelos de 7B en NPUs Tenstorrent con un impacto de calidad medido (KL medio de 0,03221 para BFP4 y 0,00070 para BFP8 frente a BF16) y con rendimientos de decodificacion medidos en Blackhole, lo que interesa a equipos que evaluan alternativas de hardware a GPUs para inferencia de LLMs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.000 millones (aproximado, segun modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens (segun modelo base) |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), bf16 para el resto de capas |
| Idiomas soportados | Ingles y coreano evaluados en la medicion de KL; el modelo base soporta multiples idiomas (no se detalla la lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas bfp4-packed y bfp8-packed) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Mistral-7B-Instruct-v0.3: un transformer denso con atencion por ventana deslizante, 7.000 millones de parametros y contexto de 32.000 tokens. Xylolabs no reentrena el modelo, sino que aplica una cuantizacion post-entrenamiento en formato block-floating-point (bfp4 y bfp8) a las capas de atencion y MLP, manteniendo el resto en bf16, y empaqueta los pesos como tiles Tensix para su uso en NPUs de Tenstorrent.

La cuantizacion se evalua mediante divergencia KL frente a BF16 sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano, con y sin plantilla de chat). Los resultados reportados son 0,03221 para BFP4 y 0,00070 para BFP8, lo que indica una degradacion muy pequena en el caso BFP8. No se proporcionan datos sobre el proceso de entrenamiento original de Mistral-7B-Instruct-v0.3 en la informacion disponible (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto en modo instruct, con soporte de plantilla de chat.
- Razonamiento y comprension de lenguaje natural segun las capacidades del modelo base Mistral-7B-Instruct-v0.3.
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas de forma independiente en esta ficha).
- Soporte de tool calling y function calling heredado del modelo base v0.3.
- Capacidades multilingues: se evalua en ingles y coreano; el modelo base soporta varios idiomas.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante el runtime tensix-runner y el stack TT-NN.
- Desempaquetado a BF16 para inspeccion o reutilizacion mediante tensix-bfp-gptq.

## Casos de uso

- Inferencia en NPUs Tenstorrent en entornos de borde o centros de datos: el modelo se ejecuta directamente sobre Blackhole (TT-QuietBox 2) con 1, 2 o 4 chips, lo que permite desplegar un 7B instruct sin GPU y con consumo medido de 82 W (1 chip BFP4) a 208 W (4 chips).
- Servicio de chat y asistencia conversacional: el modelo base soporta plantilla de chat y contexto de 32.000 tokens, adecuado para conversaciones multi-turno en ingles y coreano.
- Evaluacion de cuantizacion en produccion: las dos variantes (BFP4 y BFP8) permiten comparar calidad (KL 0,03221 vs 0,00070) y rendimiento (72,07 vs 43,47 tok/s en decodificacion tg128 con 1 chip) para elegir el compromiso adecuado.
- Despliegue con paralelismo de tensor (TP): con 2 chips Blackhole se alcanzan 5.706,69 tok/s en prefill pp512 y 125,54 tok/s en decodificacion tg128, util para servir peticiones concurrentes de mayor carga.
- Prototipado de pipelines de generacion de codigo y tool calling: el modelo base v0.3 soporta function calling, lo que permite integrarlo en agentes que invocan herramientas en flujos de desarrollo.
- Investigacion en hardware alternativo: el paquete sirve como referencia reproducible (con commits concretos de tensix-runner y tensix-kernels sobre TT-NN 0.83.0) para estudios de eficiencia energetica (0,995 J/tok en BFP4 con 1 chip).
- Generacion de texto en coreano: la evaluacion de KL incluye Wikipedia en coreano, lo que respalda su uso en aplicaciones en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. Los unicos datos de rendimiento son de inferencia en hardware Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.276,13 | 72,07 | 69,33 | 82,47 | 82,0 | 0,995 |
| bfp8-packed | 1 | 2.160,43 | 43,47 | 38,73 | 53,81 | 86,3 | 1,605 |
| bfp4-packed | 2 | 5.706,69 | 125,54 | 108,36 | 133,62 | 149,3 | 1,118 |
| bfp4-packed | 4 | 8.029,99 | 124,11 | 119,51 | 126,84 | 208,0 | 1,640 |

Ademas, se reporta una coincidencia de generacion greedy-32 con transformers de 31/32 en 1 chip BFP4 y 32/32 en 2 chips BFP4 y 1 chip BFP8, con PCC por capa >= 0,999987.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (no GPU). El modelo no esta pensado para ejecutarse en CUDA.
- Tamano en disco: 4,466 GB para bfp4-packed y 7,956 GB para bfp8-packed (pesos empaquetados); el repo completo ocupa 11,9 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole (TT-QuietBox 2, p300c con limite de 180 W por placa).
- Consumo: 82,0 W (1 chip BFP4), 86,3 W (1 chip BFP8), 149,3 W (2 chips BFP4), 208,0 W (4 chips BFP4).
- Despliegue: tensix-runner (runtime de Xylolabs) con tensix-kernels sobre TT-NN 0.83.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Desempaquetado a BF16: herramienta tensix-bfp-gptq (python -m tensix_bfp.packed unpack).
- Latencia y throughput: ver tabla de benchmarks (72,07 tok/s en decodificacion tg128 con 1 chip BFP4; 125,54 tok/s con 2 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix (BFP4) | 7B | 32.000 | bfloat4_b / bf16 | NPU Tenstorrent | Apache 2.0 |
| Xylolabs Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix (BFP8) | 7B | 32.000 | bfloat8_b / bf16 | NPU Tenstorrent | Apache 2.0 |
| mistralai/Mistral-7B-Instruct-v0.3 (original) | 7B | 32.000 | bf16 | GPU / CPU | Apache 2.0 |

No se dispone de datos de benchmarks de calidad ni de comparativas con otras cuantizaciones (GPTQ, AWQ, GGUF) en la informacion proporcionada. La comparativa con el modelo base se limita a la divergencia KL reportada (0,03221 en BFP4 y 0,00070 en BFP8 frente a BF16).

## Limitaciones y advertencias

- El modelo esta empaquetado en formato de tiles Tensix y no es directamente cargable con transformers, vLLM, llama.cpp u Ollama; requiere tensix-runner y el stack TT-NN.
- La cuantizacion BFP4 introduce una degradacion medible (KL 0,03221 frente a 0,00070 en BFP8); en tareas sensibles a precision conviene evaluar BFP8.
- Los datos de rendimiento se han medido con batch 1, decodificacion trazada sin MTP y commits concretos de software; el rendimiento puede variar con otras versiones o configuraciones.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.
- No se detallan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma especificas en la informacion disponible; deben consultarse en la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el fichero NOTICE.
- El numero de descargas (103) y likes (0) indica una adopcion muy limitada, lo que reduce la probabilidad de soporte comunitario y de incidencias resueltas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del autor: BENCHMARKS.md (dentro del repositorio del modelo)
