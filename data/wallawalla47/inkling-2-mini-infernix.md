# wallawalla47/Inkling-2-Mini-Infernix

## Resumen

Inkling-2-Mini-Infernix es un artefacto de cuantizacion y empaquetado del modelo multimodal Inkling 2 Mini de Thinking Machines, preparado por el usuario wallawalla47 para el motor de inferencia Infernix, un runtime en C++/CUDA. El paquete reune en un unico fichero de 20,3 GB el modelo de texto, el drafter DSpark, la torre de vision y una tabla de frecuencia de tokens para decodificacion especulativa, con el objetivo de ejecutar el modelo completo en VRAM de una sola RTX 5090 (32 GB).

La conversion es bit-exacta: los expertos enrutados de las capas 0-19 se almacenan en NVFP4 sin modificar y los de las capas 20-23 en MXFP8, mientras que atencion, gates, router, normas y convoluciones conservan sus valores BF16/FP32 originales. Se trata de un trabajo de hobby, segun advierte el propio autor, con soporte experimental y dependiente de una version concreta del motor Infernix.

Su relevancia radica en que demuestra una via practica para servir un modelo MoE multimodal de gran tamano en hardware de consumo Blackwell mediante cuantizacion de baja precision combinada con decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con expertos enrutados y torre de vision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (capas 0-19), MXFP8 (capas 20-23), BF16/FP32 (resto) |
| Idiomas soportados | no disponible (la tabla de ranking cubre ingles, chino, codigo, matematicas y otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix) |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini de Thinking Machines, un modelo MoE multimodal con 24 capas de expertos enrutados (capas 0-19 en NVFP4 y 20-23 en MXFP8), torre de vision y un drafter DSpark integrado para decodificacion especulativa. El artefacto de Infernix preserva los pesos sin cambios y anade una tabla `proposal/token_rank` derivada de 51,7 millones de posiciones de asistente en un corpus ponderado (ingles 50 %, chino 20 %, codigo 15 %, otros idiomas 12 %, matematicas 3 %), construida a partir de WildChat-1M, OpenCodeInstruct y OpenMathInstruct-2.

La innovacion principal del empaquetado es la combinacion de cuantizacion de 4 y 8 bits con decodificacion especulativa: con `--lm-head-draft`, el drafter propone tokens desde una lista corta de los 65.536 tokens mas frecuentes (que cubre el 99,0 % de las posiciones en el conjunto de validacion) y el modelo completo verifica cada token, de modo que la salida no cambia. Opcionalmente se puede anadir un drafter DFlash2 de incoai como companero.

## Capacidades

- Generacion de texto conversacional multimodal (pipeline `image-text-to-text`).
- Comprension de imagenes mediante torre de vision integrada.
- Razonamiento y generacion de codigo (el ranking de tokens cubre codigo con un 99,9 % de cobertura).
- Capacidades matematicas (99,9 % de cobertura en el ranking).
- Soporte multilingue, con enfasis en ingles y chino.
- Decodificacion especulativa mediante DSpark y, opcionalmente, DFlash2.
- Modo de ablacion de rechazos opcional (`--dynamic-ablation on`) mediante sidecar.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo procesa imagenes y texto en una unica RTX 5090, adecuado para prototipos de asistencia visual sin depender de la nube.
- Generacion de codigo asistida: el ranking de tokens cubre codigo al 99,9 %, lo que favorece la decodificacion especulativa en tareas de programacion.
- Razonamiento matematico: la cobertura del 99,9 % en matematicas permite usar `--lm-head-draft` sin degradar la salida.
- Investigacion sobre cuantizacion NVFP4/MXFP8: el artefacto sirve como referencia bit-exacta para estudiar el impacto de la cuantizacion en modelos MoE.
- Evaluacion de decodificacion especulativa: comparar DSpark frente a DFlash2 en prompts cortos y largos con el mismo modelo base.
- Despliegue en estaciones de trabajo con GPU Blackwell: inferencia local de un MoE multimodal con todo el modelo en VRAM.
- Experimentacion con ablacion de rechazos: el sidecar opcional permite estudiar el comportamiento del modelo ante solicitudes sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la cobertura de la lista corta de tokens para decodificacion especulativa:

| Metrica | Valor |
|---|---|
| Cobertura global de la lista de 65.536 tokens | 99,0 % |
| Cobertura en ingles | 99,2 % |
| Cobertura en codigo | 99,9 % |
| Cobertura en chino | 99,7 % |
| Cobertura en matematicas | 99,9 % |
| Cobertura en otros idiomas | 95,8 % |

## Requisitos de hardware

- VRAM: el modelo completo cabe en 32 GB (una RTX 5090), segun el autor.
- GPU recomendada: NVIDIA RTX 5090 (Blackwell) con 32 GB; el artefacto usa NVFP4 y MXFP8, que requieren soporte Blackwell.
- No se documenta compatibilidad con GPUs consumer anteriores ni con A100/H100.
- Motor de despliegue: Infernix (C++/CUDA), compilado desde `main` en el commit `a487ad24f` o posterior, o release de Windows posterior a `windows-2026.11.20`.
- Opciones recomendadas: `--kv-dtype int8` (requiere `main` en `c0e69d556`), `--lm-head-draft` para decodificacion especulativa y `--dynamic-ablation on` para el sidecar de ablacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El autor advierte que es trabajo de hobby, generado en gran parte con IA, y que puede estar incompleto o contener imprecisiones.
- Requiere una version concreta del motor Infernix; builds anteriores no soportan el modelo.
- Depende de hardware Blackwell (RTX 5090); no hay soporte documentado para otras GPUs.
- El formato `.infernix` es propietario y no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- La licencia Apache 2.0 permite uso comercial, pero el artefacto incluye datos derivados de terceros (WildChat-1M, OpenCodeInstruct, OpenMathInstruct-2) con sus propias licencias (ODC-BY 1.0, CC BY 4.0).
- Riesgo de alucinacion no evaluado en la informacion disponible.
- La lista de idiomas soportados no esta documentada.
- El sidecar de ablacion de rechazos modifica el comportamiento del modelo y debe usarse con cautela en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Inkling-2-Mini-Infernix
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Herramienta de corpus de frecuencia: https://github.com/Wallawalla47/Infernix/tree/main/tools/freq_corpus
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
