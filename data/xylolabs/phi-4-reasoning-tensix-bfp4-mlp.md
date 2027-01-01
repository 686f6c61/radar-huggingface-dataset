# Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tensix-BFP4-MLP es una version cuantizada de microsoft/Phi-4-reasoning, distribuida por Xylolabs y empaquetada como tiles Tensix para aceleradores Tenstorrent (Wormhole y Blackhole). El objetivo no es ofrecer un checkpoint generico, sino pesos listos para ejecutarse en la ruta de software tt-metal/ttnn con kernels propios (tensix-runner y tensix-kernels), lo que reduce la friccion de portar un modelo de razonamiento a hardware no convencional.

La cuantizacion emplea formato de bloque de punto flotante (block floating point): capas MLP en `bfloat4_b`, atencion en `bfloat8_b` y el resto en `bf16`. El repo ocupa 11,0 GB empaquetado, con un error medio de KL respecto a BF16 de 0,01581 medido sobre 14.528 posiciones en ingles y coreano.

Es relevante porque demuestra que un modelo de razonamiento expuesto con etiquetas think puede ejecutarse en NPUs Tensix con decodificacion trazada a velocidades de decenas de tokens por segundo en una sola tarjeta, algo poco comun en el ecosistema de aceleradores alternativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de microsoft/Phi-4-reasoning), con cuantizacion block floating point selectiva |
| Parametros totales | No disponible de forma verificada en la informacion proporcionada (el nombre de la familia indica 14b; el recuento de parametros no se ha verificado) |
| Parametros activos | No disponible (no es MoE, segun la arquitectura base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en `bf16`; empaquetado en tiles Tensix (`bfp4-packed/`) |
| Idiomas soportados | Ingles (declarado `en`); la medicion de KL incluye tambien texto en coreano |
| Licencia | MIT (hereda la del modelo base) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`), con unpack opcional a BF16 |

## Arquitectura y entrenamiento

Esta publicacion es un derivado cuantizado del modelo de razonamiento Phi-4-reasoning de Microsoft, no un entrenamiento nuevo. La cuantizacion se aplica por tipo de bloque dentro de la red: las capas MLP usan `bfloat4_b`, las proyecciones de atencion `bfloat8_b`, y el resto se mantiene en `bf16`, lo que concentra la perdida de precision en las matrices con menor sensibilidad perceptual en el modelo. Los pesos se reorganizan como tiles Tensix empaquetados para que el runtime tt-metal (ttnn) los consuma sin reempaquetado en tiempo de carga.

El proceso de cuantizacion proviene del proyecto tensix-bfp-gptq, que permite ademas desempaquetar los pesos a BF16 para inspeccion o rerunning. El autor reporta una verificacion de fidelidad: con decodificacion greedy de 32 tokens, la salida coincide 32/32 con transformers y la correlacion de Pearson por capa (PCC) se mantiene por encima de 0,999992 respecto al modelo original. No se detalla en la informacion disponible el dataset exacto de calibracion ni el esquema de optimizacion (GPTQ u otra variante mas alla del nombre del proyecto).

## Capacidades

- Generacion de texto y razonamiento con modo extendido mediante etiquetas think, heredado de Phi-4-reasoning.
- Escritura y depuracion de codigo y resolucion de problemas matematicos, coherente con la familia Phi-4.
- Soporte de conversaciones multi-turno con prompts de sistema, segun el esquema estandar de transformers para el modelo base.
- Ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante tensix-runner y kernels tt-metal/ttnn.
- Decodificacion trazada (traced decode) con alta coincidencia numerica respecto a la implementacion de referencia en BF16.
- Compatibilidad con la ruta de software tt-forge y con el runtime oTensix, donde el modelo aparece con el alias `phi4-reasoning:14b`.
- Soporte de tool calling o function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Inferencia de razonamiento en hardware Tenstorrent: desplegar un modelo de razonamiento con calidad cercana a BF16 en una o varias tarjetas Blackhole (TT-QuietBox 2), aprovechando los 38,85 tok/s de decode en un chip o 78,86 tok/s en cuatro con un consumo medido de 91 a 249 W. Es el caso optimo para entornos que buscan eficiencia energetica (2,19-3,29 J/token) frente a GPUs.
- Investigacion en cuantizacion block floating point: utilizar los pesos desempaquetables a BF16 con tensix-bfp-gptq para estudiar el impacto de `bfloat4_b` frente a `bfloat8_b` por bloco de la red, con un error KL documentado de 0,01581 como referencia reproducible.
- Evaluacion de portabilidad a NPUs: servir de punto de partida para medir tiempos de compilacion de kernels, coste de prefill y escalado multichip en arquitecturas Wormhole o Blackhole antes de adoptarlas en produccion.
- Sistemas de generacion de codigo en entornos con restricciones de potencia: con 41,60 tok/s sostenidos en un solo chip Blackhole y 180 W de limite de placa, es viable integrar el modelo en un backend de asistencia de codigo con presupuesto termico reducido.
- Experimentos academicos de razonamiento: el modo think y la coincidencia greedy 32/32 con transformers permiten replicar resultados de Phi-4-reasoning en entornos de investigacion sin GPU, siempre que haya hardware Tensix disponible.
- Prototipado en el runtime oTensix: el alias `phi4-reasoning:14b` simplifica pruebas de agentes y flujos multi-turno sobre kernels ya compilados y trazados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de conocimiento (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Los unicos datos numericos son los de fidelidad y rendimiento de inferencia sobre Blackhole:

| Metrica | 1 chip | 2 chips | 4 chips |
|---|---:|---:|---:|
| Prefill pp512 (tok/s) | 1.587,08 | 3.425,86 | 4.198,00 |
| Decode tg128 (tok/s) | 38,85 | 65,48 | 78,86 |
| Decode d4096 (tok/s) | 35,96 | 58,80 | 65,37 |
| Decode sostenido tg (tok/s) | 41,60 | 70,28 | 75,80 |
| Consumo (W) | 91,2 | 165,2 | 248,9 |
| Energia (J/tok) | 2,194 | 2,351 | 3,285 |

Mediciones realizadas en Blackhole p300c (limite de placa de 180 W), batch 1, decodificacion trazada sin MTP, con tensix-runner de diciembre de 2026 y tt-NN 0.83.0. Fidelidad reportada: KL media a BF16 de 0,01581 sobre 14.528 posiciones, coincidencia greedy 32/32 con transformers y PCC por capa mayor o igual a 0,999992.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole. El modelo no esta pensado para GPUs convencionales; la informacion disponible no describe una ruta de ejecucion en CUDA.
- Consumo de memoria: el repo empaquetado ocupa 11,0 GB; la informacion disponible no indica la VRAM o memoria de dispositivo necesaria al cargar los tiles, y el recuento de parametros no se ha verificado. Cualquier cifra de VRAM seria especulativa.
- Configuraciones de placa: 1, 2 y 4 chips Blackhole p300c con limite de 180 W por placa.
- Rendimiento esperado: entre 38,85 y 78,86 tok/s de decode en batch 1 segun numero de chips; prefill de 1.587 a 4.198 tok/s para pp512.
- Orientaciones de despliegue: tensix-runner (repositorio XylolabsInc/tensix-runner), tensix-kernels (v0.4.0), tt-metal/ttnn 0.83.0 y el runtime oTensix.
- Consideracion de arranque: la primera ejecucion compila los kernels y tarda mas de lo normal; conviene precargar los kernels en tiempo de provisionado.
- Conversiones opcionales: unpack a BF16 mediante tensix-bfp-gptq para inspeccion o comparacion con transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-Tensix-BFP4-MLP | No verificado (familia 14b) | No disponible | Tenstorrent Tensix (Wormhole/Blackhole) | MIT | Hugging Face, repo de 11,0 GB |
| microsoft/Phi-4-reasoning (BF16 original) | Familia 14b | No disponible | GPU, CPU, otros | MIT | Hugging Face |
| Phi-4-reasoning empaquetado para oTensix (`phi4-reasoning:14b`) | Familia 14b | No disponible | oTensix | MIT | Runtime oTensix |
| Otras variantes cuantizadas BFP del mismo autor (`bfp4-bf16`, `bfp4`) | Familia 14b | No disponible | Tensix, BF16 en hosts | MIT | Mismo repositorio |

La comparativa se limita a las alternativas proporcionadas en la informacion; no hay datos de modelos rivales externos (formato BFP, mismo hardware o tamano comparable) mas alla del archivo BENCHMARKS.md referenciado en la model card, que no se ha incluido en la informacion disponible.

## Limitaciones y advertencias

- Fidelidad no perfecta: la cuantizacion `bfloat4_b` en MLP introduce un error KL medio de 0,01581 respecto a BF16, perceptible en tareas sensibles.
- Coincidencia verificada solo en decodificacion greedy de 32 tokens; no hay garantia de paridad en generaciones largas ni con muestreo estocastico.
- Idioma: declarado solo ingles; la evaluacion de KL incluye coreano, pero no se documenta soporte oficial ni rendimiento en castellano.
- Riesgo de alucinacion: heredado del modelo base de razonamiento; el modo think genera cadenas internas largas que no conviene exponer tal cual a usuarios finales.
- Requiere hardware Tenstorrent; no es un checkpoint utilizable directamente en GPU sin una conversion adicional no documentada en la informacion disponible.
- El recuento de parametros no esta verificado y el tamano del repo (11,0 GB) corresponde a pesos empaquetados, no a una estimacion fiable de memoria en dispositivo.
- Licencia MIT con NOTICE de modificaciones; aunque permite uso comercial, conviene conservar las atribuciones a Microsoft y a Xylolabs.
- Proyecto comunitario: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Adopcion incipiente en el Hub (20 descargas, 0 likes en el momento de la consulta); el soporte dependera de la evolucion de tensix-runner y tensix-kernels.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime oTensix: https://github.com/XylolabsInc/oTensix
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-tenstorrent-tensix/
- Referencia de benchmarks del autor: BENCHMARKS.md en el propio repositorio del modelo
