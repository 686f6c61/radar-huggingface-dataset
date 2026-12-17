# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Mistral NemoChonk-Nano-95B-A7B-Preview (un Mixture-of-Experts de 95.000 millones de parametros totales con 7.000 millones activos) sobre hardware Tenstorrent Blackhole P300x2, concretamente quatro chips en configuracion 1x4 ring. No es un modelo entrenado desde cero: es una adaptacion de inferencia que empaqueta pesos cuantizados en formato `bfloat8_b` con paralelismo experto EP4 y tronco BF16, cargados desde el repositorio upstream de Mistral.

El paquete resuelve un problema de portabilidad: llevar un MoE grande a aceleradores no-GPU con un stack especifico (tt-strata, tensix-runner, tensix-kernels sobre `ttnn==0.83.0`). Incluye scripts de instalacion, configuracion y utilidades de `tt-model-manager` para descargar, servir y verificar el modelo. Es relevante ahora porque demuestra inferencia lossless de un MoE de 95B en hardware Tenstorrent con metricas publicadas de rendimiento y fidelidad respecto a la referencia MXFP4.

El contexto maximo es de 4.224 tokens, es solo texto, soporta un unico usuario simultaneo (`max_num_seqs: 1`) y se encuentra en estado preview, con suites completas de tareas downstream aun no ejecutadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 bloques) |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 4.224 tokens |
| Tipos de cuantizacion | `bfloat8_b` (EP4) con tronco BF16; referencia upstream MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (pesos); Apache-2.0 (scripts y configuracion) |
| Formato de pesos | Store local `bfloat8_b` EP4 (~96 GB en NVMe); pesos cargados desde upstream, no almacenados en el repo |
| Hardware objetivo | Tenstorrent Blackhole P300x2 (4 chips, 1x4 ring, 128 GB GDDR6) |
| Paralelismo | TP4 + EP4 |
| Runtime | `ttnn==0.83.0`, TT-KMD >= 2.11, SFPI 7.96.0 |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95B parametros totales y 7B activos distribuidos en 40 bloques, lo que reduce el coste computacional por token respecto a un denso equivalente. Esta variante de Xylolabs no altera el entrenamiento: se limita a portar los pesos upstream a un formato `bfloat8_b` con paralelismo experto EP4 y tronco en BF16, ejecutado sobre el stack de Tenstorrent (`tt-strata`, `tensix-runner`, `tensix-kernels`).

La innovacion tecnica principal es la cuantizacion "lossless" `bfloat8_b` con EP4, que segun el autor mantiene una fidelidad alta frente a la referencia MXFP4: KL en Wiki de 0,0069 (97,3% top-1), KL en held de 0,0040 (PCC 0,9990) y KL media de 0,0274 sobre 3.060 tokens. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto en modo conversacional y de completado.
- Razonamiento y generacion de codigo heredados del modelo base Mistral (no se detallan capacidades especificas en la informacion disponible).
- Inferencia en modo single-user (`max_num_seqs: 1`) con decodificacion trazada (traced decode) y MTP desactivado.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles; el modelo es solo texto.

## Casos de uso

- Evaluacion de hardware Tenstorrent en laboratorio: el paquete permite medir throughput, TTFT y consumo energetico de un MoE de 95B sobre Blackhole P300x2 con un flujo reproducible (`tt-model pull`, `serve`, `check`).
- Prototipado de asistentes conversacionales de un solo usuario: con 4.224 tokens de contexto es adecuado para dialogos cortos o tareas de completado en entornos de desarrollo.
- Validacion de cuantizacion `bfloat8_b` frente a MXFP4: los scripts permiten reproducir las metricas KL publicadas y verificar la fidelidad del store EP4 antes de integrarlo en produccion.
- Investigacion sobre paralelismo TP4+EP4 en aceleradores no-GPU: la configuracion sirve como referencia para estudiar el reparto de expertos entre cuatro chips Blackhole.
- Generacion de codigo en pipelines internos de baja concurrencia: el modelo puede servir peticiones de completado o generacion de fragmentos en un entorno controlado de un unico usuario.
- Benchmarking de eficiencia energetica: las metricas de 6,50 J/token y 169,7 W permiten comparar el consumo del MoE frente a alternativas en GPU para estudios de sostenibilidad.
- Educacion y demostraciones: el quickstart con `tt-model` facilita mostrar inferencia de un MoE grande en hardware abierto sin infraestructura GPU.

## Benchmarks y rendimiento

Datos publicados por el autor sobre Blackhole P300x2 (4 chips, 1x4 ring, 180 W/chip), batch 1, traced decode, MTP off, `ttnn 0.83.0`:

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 0,93 s | 550,5 tok/s | 26,1 tok/s | 169,7 W | 6,50 |

Notas adicionales de rendimiento:

- Variante d4096: 21,3 tok/s y 164,5 W, con 24,96 GiB por chip.
- Fidelidad frente a MXFP4 nativo (3.060 tokens): KL en Wiki 0,0069 (97,3% top-1), KL en held 0,0040 (PCC 0,9990), KL media 0,0274.
- Verificacion: 10/10 checks de OpenAI pasan.
- Tiempo de carga: ~55 s una vez empaquetado el store.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 4 chips Blackhole P300x2 en anillo 1x4, 128 GB GDDR6 totales; store local `bfloat8_b` EP4 de ~96 GB en NVMe para el primer arranque (salvo que se pase `--store`).
- GPU recomendadas: no aplica; el paquete esta disenado exclusivamente para Tenstorrent Blackhole P300x2 (2x p300c). No es ejecutable en A100, H100 ni RTX 4090 con este stack.
- Compatibilidad con consumer GPU: no disponible en la informacion proporcionada.
- Opciones de despliegue: `tt-model` (tt-model-manager) con `pull`, `serve`, `check` y `stop`; stack `ttnn==0.83.0`, `tt-strata`, `tensix-runner`, `tensix-kernels`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (instalado por `install.sh` si el host difiere).
- Latencia y throughput: TTFT 0,93 s con ISL 512; 550,5 tok/s en prefill; 26,1 tok/s en generacion; 169,7 W y 6,50 J/token en el perfil p300x2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model | 95B totales / 7B activos | 4.224 | Tenstorrent Blackhole P300x2 | 26,1 tok/s tg; 550,5 tok/s pp; 6,50 J/tok | Mistral 5 Ecosystem Open-Weight (pesos) + Apache-2.0 (scripts) | HF (Xylolabs) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | GPU (referencia MXFP4) | no disponible | Mistral 5 Ecosystem Open-Weight | HF (Mistral) |

No se dispone de datos de benchmarks ni de rendimiento de terceros para incluir en la comparativa. No disponible informacion sobre alternativas comparables en el mismo hardware.

## Limitaciones y advertencias

- Requiere exactamente 4 chips Blackhole en anillo 1x4 (2x p300c, 128 GB GDDR6); no funciona en otra configuracion.
- El primer arranque empaqueta un store local `bfloat8_b` EP4 de ~96 GB en NVMe, salvo que se pase `--store`.
- Solo texto, un unico usuario simultaneo (`max_num_seqs: 1`) y contexto limitado a 4.224 tokens.
- Estado preview: las suites completas de tareas downstream no se han ejecutado.
- La licencia de los pesos es la Mistral 5 Ecosystem Open-Weight License, con restricciones de uso comercial que deben revisarse antes de produccion; los scripts y la configuracion son Apache-2.0.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; deben asumirse los del modelo base Mistral.
- El proyecto es independiente y no esta afiliado ni patrocinado por Tenstorrent Inc.; Blackhole y Tensix son marcas de Tenstorrent.
- La fidelidad frente a MXFP4 se ha medido sobre 3.060 tokens; no se han publicado evaluaciones exhaustivas de calidad en tareas abiertas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- tt-strata: https://github.com/XylolabsInc/tt-strata/tree/0d78eee0fd35166f28b01c9dab0198c9fa37d7d0
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/c8c51c386f0ecc502a1105d4c5311db225e69774
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/fbc29ef6ad18b1bbc89cb3a51f976b248697f061
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
