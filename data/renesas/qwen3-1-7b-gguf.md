# Renesas/Qwen3-1.7B-GGUF

## Resumen

Renesas/Qwen3-1.7B-GGUF es una redistribución en formato GGUF del modelo Qwen3-1.7B de Alibaba Qwen, publicada por Renesas para ejecutarse en la NPU NPX6 del SoC R-Car X5H mediante su SDK NPX_Toolkit. El repositorio no contiene pesos nuevos: aloja una cuantización W8A8 (Q8_0 con escala por fila, manteniendo `ffn_down` en FP16) generada a partir del GGUF FP16 publicado por ggml-org.

El modelo base tiene 2.031.739.904 parámetros (≈1,7B en la nomenclatura comercial) y sigue la arquitectura transformer densa de la familia Qwen3, orientada a generación de texto y conversación. El interés de esta publicación es su utilidad para desarrollo embebido: permite ejecutar un LLM de 1,7B en la NPU del R-Car X5H con una API compatible con OpenAI a través de `llama-server`, con métricas medidas en placa (19,4 tok/s en decodificación con W8A8 y 958 tok/s de prefill para un prompt de 512 tokens).

Es relevante en el contexto actual de inferencia en el borde (edge), donde evaluar modelos ligeros cuantizados sobre aceleradores dedicados del sector de automoción y electrónica embebida es una necesidad creciente. La licencia Apache 2.0 del modelo upstream se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | FP16 (GGUF externo de ggml-org) y W8A8 (Q8_0 con escala por fila, `ffn_down` en FP16) |
| Idiomas soportados | no disponibles (metadatos del Hub sin idiomas declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3-1.7B-f16.gguf`, `Qwen3-1.7B-Q8_0-rowscale.gguf`) |

## Arquitectura y entrenamiento

Esta publicación es un artefacto de cuantización y empaquetado, no un entrenamiento propio. El modelo subyacente es Qwen/Qwen3-1.7B, un transformer denso de la familia Qwen3. La model card de Renesas no detalla la composición del dataset, el número de tokens de entrenamiento ni las técnicas de alineamiento (RLHF/DPO) del modelo upstream; esos datos corresponden a la documentación de Qwen y no aparecen en la información disponible.

La innovación técnica relevante está en el flujo de despliegue: el SDK NPX_Toolkit es un fork de llama.cpp con backend para la NPU NPX6 del R-Car X5H, y la cuantización W8A8 se produce con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`. El archivo W8A8 también puede generarse al vuelo cargando el FP16 con la variable `NPX_W8A8=1`. Se documenta la verificación de fidelidad frente a CPU en FP32 mediante divergencia KL y coincidencia de top-token.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y código: heredados del modelo base Qwen3-1.7B, aunque la model card de Renesas no los enumera explícitamente.
- Servidor con API compatible con OpenAI mediante `llama-server` de NPX_Toolkit, lo que habilita integración con clientes estándar.
- Ejecución en NPU NPX6 del R-Car X5H (una instancia, 12 núcleos, 1066 MHz) con `llama-cli` y `llama-bench`.
- Soporte de `-c 4096` en los ejemplos (ventana de contexto configurable en inferencia).
- Tool calling, agentes y multilingüismo: no detallados en la model card de esta publicación; deben consultarse en la del modelo base Qwen/Qwen3-1.7B.

## Casos de uso

- Inferencia en borde sobre hardware Renesas: desplegar el modelo en la NPU NPX6 del R-Car X5H para tareas de generación de texto embebida, sin GPU discreta, alcanzando 14,2 tok/s (FP16) y 19,4 tok/s (W8A8) con batch 1.
- Asistentes conversacionales a bordo en sistemas de automoción: usar `llama-server` con API compatible con OpenAI para integrar el modelo en un sistema de infoentretenimiento sobre el SoC, comprobando primero los requisitos de memoria (`NPX_MEMORY_MB=18432` en los ejemplos).
- Evaluación comparativa de precisión en NPU: reproducir los experimentos de divergencia KL frente a CPU F32 (0,00012 en FP16 y 0,014 en W8A8) para decidir qué precisión usar en producción.
- Prototipado rápido en placa: validar el flujo completo con `llama-cli` y comprobar la detección de la NPU con `./start-llama-cli.sh --list-devices` antes de escalar a otras tareas.
- Benchmarking de rendimiento embebido: usar `llama-bench` (pp512/tg64 y con caché de 2048 tokens) para medir prefill y decodificación en el dispositivo y ajustar parámetros.
- Verificación de integridad de artefactos en una cadena de suministro: comprobar los SHA-256 documentados en la model card antes de desplegar en placa.

## Benchmarks y rendimiento

Rendimiento medido por Renesas sobre una instancia de NPU NPX6 (12 núcleos, 1066 MHz), batch 1, con NPX_Toolkit 1.0-rc5:

| SDK | Precisión | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | KL vs CPU F32 | Same top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 14,2 | 1028 | 0,00012 | 100,0 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 19,4 | 958 | 0,014 | 95,5 % |

Con 2048 tokens ya en caché: FP16, prefill 645 y decode 7,99 tok/s; W8A8, prefill 621 y decode 9,46 tok/s. La exactitud se midió con `llama-perplexity --kl-divergence` frente a CPU en F32 (6 × 256 tokens).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- GPUs genéricas: no aplica; el artefacto está pensado para la NPU NPX6 del R-Car X5H. No hay requisitos de VRAM documentados para GPU.
- Dispositivo objetivo: R-Car X5H con NPU NPX6 (una instancia de 12 núcleos a 1066 MHz) y xOS v4.32.
- Memoria: los ejemplos usan `NPX_MEMORY_MB=18432` (18 GB) como reserva de memoria para la NPU.
- Cabe en GPU de consumo: no disponible (no se documenta ejecución en GPU; el GGUF es compatible con llama.cpp estándar, pero no hay cifras).
- Opciones de despliegue: NPX_Toolkit (`llama-cli`, `llama-server` con API compatible con OpenAI, `llama-bench`, `llama-quantize`), disponible en el portal seguro de Renesas con login myRenesas.
- Latencia y throughput: 19,4 tok/s de decodificación en W8A8 y 958 tok/s de prefill (prompt de 512 tokens) en NPX6; con contexto de 2048 tokens en caché, decodificación de 9,46 tok/s (W8A8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Qwen3-1.7B-GGUF | 2,03B | no disponible | 19,4 tok/s decode, 958 tok/s prefill (W8A8, NPX6) | Apache 2.0 | Hub, SDK con login myRenesas |
| ggml-org/Qwen3-1.7B-GGUF | 2,03B | no disponible | FP16 de origen; cifras en NPX6 según model card | Apache 2.0 | Hub público |
| Qwen/Qwen3-1.7B | 2,03B | no disponible | no disponible aquí | Apache 2.0 | Hub |

Los tres comparten los mismos pesos base; la diferencia es el formato (GGUF FP16 frente a GGUF W8A8) y el previsualizado/medición específica en hardware Renesas.

## Limitaciones y advertencias

- Esta publicación es una copia cuantizada de Qwen3-1.7B; su calidad está acotada por la del modelo base, y la cuantización W8A8 reduce ligeramente la fidelidad (KL 0,014 frente a 0,00012 en FP16; 95,5 % de coincidencia de top-token).
- Sesgos y riesgo de alucinación: no documentados en esta model card; deben evaluarse antes de producción.
- Idiomas y contexto: los metadatos del Hub no declaran idiomas y la longitud de contexto soportada no está documentada en esta publicación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero hay que revisar las condiciones del SDK NPX_Toolkit, que se distribuye por portal seguro con login y puede tener términos propios distintos de la licencia del modelo.
- Dependencia de hardware/SDK: la ejecución medida requiere el R-Car X5H, xOS v4.32 y el driver de la NPU cargado; fuera de ese entorno el modelo solo se puede usar como GGUF estándar con llama.cpp, sin las cifras aquí reportadas.
- El repositorio no incluye el FP16: los ejemplos descargan `Qwen3-1.7B-f16.gguf` desde ggml-org en un commit concreto (`daeb8e2`), lo que introduce una dependencia externa.
- El SDK está en fase 1.0-rc5 (release candidate); la estabilidad de la API no está garantizada.
- La cuantización W8A8 se construye con `ffn_down` en FP16, por lo que el tamaño del archivo no es un Q8 puro.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Qwen3-1.7B-GGUF
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- GGUF FP16 de ggml-org (commit `daeb8e2`): https://huggingface.co/ggml-org/Qwen3-1.7B-GGUF/blob/daeb8e2d528a760970442092f6bf1e55c3b659eb/Qwen3-1.7B-f16.gguf
- Space NPX_Toolkit: https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Documentación de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
