# Xylolabs/Ornith-1.5-9B-tt-model

## Resumen

Ornith-1.5-9B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje ornith-ai/Ornith-1.5-9B sobre hardware Tenstorrent Blackhole (un chip P150 con 32 GB de GDDR6), sirviéndolo mediante un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero, sino un artefacto de inferencia que empaqueta pesos cuantizados en formato bfp4 (bloque de punto flotante de 4 bits empaquetado) junto con scripts de instalación, kernels Tensix y configuración para `tt-model-manager`.

El interés técnico reside en que demuestra la ejecución de un transformer de aproximadamente 9.000 millones de parámetros sobre aceleradores no convencionales (arquitectura Tensix de Tenstorrent), con pesos que ocupan 9,65 GB en `bfp4-packed/` y un stack que combina `ttnn==0.83.0`, `tensix-runner` y `tensix-kernels`. El repositorio incluye perfiles de rendimiento medidos para configuraciones de 1, 2 y 4 chips (p150, p300 y p300x2).

La relevancia actual es acotada pero específica: sirve como referencia para quienes evalúan alternativas de hardware de inferencia fuera del ecosistema NVIDIA, y para equipos que quieran desplegar un modelo de 9B en una TT-QuietBox 2 con un consumo medido de 77,7 W a 131,7 W según la configuración. El modelo base se distribuye bajo licencia MIT, y los scripts del bundle bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ornith-ai/Ornith-1.5-9B); detalles internos no disponibles |
| Parametros totales | 9B (según el nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto en la configuración de servicio |
| Tipos de cuantizacion | bfp4 (bfp4-packed, bloques de punto flotante de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); Apache-2.0 (scripts del bundle y servidor) |
| Formato de pesos | bfp4-packed (9,65 GB), cargados desde Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix (commit `b0c2a7070b5e`) |

## Arquitectura y entrenamiento

El artefacto no documenta la arquitectura interna del modelo base más allá de su naturaleza de transformer de 9B para generación de texto. Lo que sí detalla es la pila de ejecución: `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, con pesos cuantizados a bfp4 empaquetado (9,65 GB) y compilación de kernels TT-NN por longitud de prompt en `.tt-cache` durante el primer arranque.

No se proporciona información sobre el dataset de entrenamiento, el número de tokens, ni si hubo etapas de RLHF o DPO. Tampoco se mencionan innovaciones como decodificación especulativa o atención lineal; de hecho, las mediciones indican "plain decode without MTP" (decodificación simple sin multi-token prediction). El soporte de tool calling se verifica mediante el comando `tt-model check --tools`, pero no se detalla el mecanismo.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas exactos no disponibles).
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`.
- Servidor HTTP compatible con la API de OpenAI, lo que facilita la integración con clientes existentes.
- Ejecución en hardware Tenstorrent Blackhole (P150, p300, p300x2) mediante `tt-model-manager`.
- Modo de servicio de un solo usuario (`max_num_seqs: 1`).
- Capacidades de razonamiento, código o matemáticas: no documentadas en la información disponible.

## Casos de uso

- Inferencia local en hardware Tenstorrent: desplegar un modelo de 9B en una TT-QuietBox 2 (Blackhole p300c, 180 W TDP) usando `tt-model serve`, útil para laboratorios que evalúan aceleradores alternativos a NVIDIA con un consumo medido de 131,7 W en configuración de 2 chips.
- Servicio compatible con OpenAI para prototipos: el servidor HTTP expone una API compatible, de modo que aplicaciones existentes pueden apuntar a `http://localhost:20000` sin cambiar el cliente.
- Evaluación de cuantización bfp4: comparar la calidad y el rendimiento de pesos bfp4-packed frente a otras precisiones en un modelo de 9B, con métricas de TTFT y throughput publicadas.
- Automatización con tool calling: usar `tt-model check --tools` y el soporte de function calling para integrar el modelo en flujos de agentes simples de un solo usuario.
- Benchmarking de escalado multi-chip: los perfiles p150, p300 y p300x2 permiten medir el escalado de throughput (58,05 a 119,62 tokens/s) y TTFT (170,7 a 92,2 ms) al añadir chips.
- Investigación en compilación de kernels: el mecanismo de compilación de kernels TT-NN por longitud de prompt en `.tt-cache` sirve para estudiar el coste de arranque en pilas de inferencia no convencionales.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (medidos en Blackhole p300c, TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 170,7 | 2.999,1 | 58,05 | 77,7 | 1,246 | 1 chip bfp4-packed (d4096: 55,41) |
| p300 | 512 | 128 | 1 | 175,3 | 2.920,0 | 77,74 | 131,7 | 1,485 | 2 chips bfp4-packed (d4096: 77,68) |
| p300x2 | 512 | 128 | 1 | 92,2 | 5.554,3 | 119,62 | 236,2 | 1,807 | 4 chips bfp4-packed (d4096: 118,19) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: los pesos bfp4-packed ocupan 9,65 GB; el chip Blackhole P150 dispone de 32 GB de GDDR6.
- GPU/acelerador recomendado: un chip Tenstorrent Blackhole (P150) como mínimo; configuraciones validadas de 1, 2 y 4 chips (p150, p300, p300x2).
- No cabe en GPU consumer NVIDIA: el artefacto está específicamente compilado para Tensix/Blackhole y no incluye pesos GGUF ni safetensors para CUDA.
- Sistema operativo: Linux x86_64.
- Requisitos de software: TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI 7.96.0 (instalado por `install.sh` en el venv del bundle) y `tt-model-manager`.
- Despliegue: `tt-model pull Xylolabs/Ornith-1.5-9B-tt-model --with-weights` y `tt-model serve Xylolabs/Ornith-1.5-9B-tt-model --port 20000`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones para este artefacto (la etiqueta `vllm` aparece en los tags, pero el servidor documentado es el de `tt-model`).
- Latencia y throughput: TTFT de 170,7 ms (p150), 175,3 ms (p300) y 92,2 ms (p300x2); generación de 58,05, 77,74 y 119,62 tokens/s respectivamente; consumo de 77,7, 131,7 y 236,2 W; eficiencia de 1,246, 1,485 y 1,807 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-tt-model | 9B | 4.224 tokens (por defecto) | Tenstorrent Blackhole (1-4 chips) | MIT (pesos) / Apache-2.0 (scripts) | Hugging Face, 0 descargas, 0 likes |
| ornith-ai/Ornith-1.5-9B | 9B | no disponible | Genérico (según model card del base) | MIT | Hugging Face (modelo base) |
| Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix | 9B | no disponible | Tenstorrent (pesos bfp4) | MIT | Hugging Face (repositorio de pesos) |

No se dispone de datos de rendimiento de calidad ni de modelos comparables de otros fabricantes en la información proporcionada, por lo que no es posible establecer una comparativa de benchmarks frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Servicio de un solo usuario (`max_num_seqs: 1`): no apto para cargas concurrentes sin rediseño.
- Contexto por defecto de 4.224 tokens, reducido frente a modelos actuales de 32K o más.
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial y requiere almacenamiento persistente.
- Requiere Linux x86_64, un chip Tenstorrent Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no es portable a CUDA ni a CPU.
- Licencia MIT en los pesos y Apache-2.0 en los scripts: uso comercial permitido, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que no hay evidencia de rendimiento cognitivo del modelo base en este artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-tt-model
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Pesos empaquetados: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
