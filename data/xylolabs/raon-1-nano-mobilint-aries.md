# Xylolabs/Raon-1-nano-Mobilint-ARIES

## Resumen

Raon-1-nano-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo KRAFTON/Raon-1-nano, preparado por Xylolabs Inc. para ejecutarse sobre la NPU Mobilint ARIES (MLA100). Raon-1-nano es un modelo denso de KRAFTON AI con 1,5B de parametros efectivos (3,1B totales, incluyendo una tabla de embeddings por capa de 1,5B), disenado para seguir instrucciones, mantener contexto conversacional y llamar herramientas en coreano e ingles. Su relevancia ahora radica en que demuestra el despliegue de un LLM moderno sobre aceleradores NPU de bajo consumo con cuantizacion W8A16O16 y una perdida de calidad minima frente a FP32.

La arquitectura es hibrida de atencion lineal y atencion completa: 18 capas de atencion lineal Raon Delta Attention (RDA) y 6 capas de atencion completa MLA (multi-head latent attention). Soporta de forma nativa hasta 262.144 tokens de contexto y se publica bajo licencia Apache 2.0. El paquete de Xylolabs compila el modelo con `aries-open-compiler` para el runtime `aries-open-runtime` y el driver `aries-open-driver` v1.15.0, lo que permite inferencia local en hardware NPU dedicado en lugar de GPU.

El artefacto pesa 3,65 GB y utiliza 1,45 GiB de DRAM en la NPU, con un rendimiento medido de 24,41 tokens por segundo, TTFT de 963 ms para 128 tokens y un consumo de 21,75 W (0,891 J/token) sobre una MLA100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida: 18 capas de atencion lineal RDA (gated delta-rule) + 6 capas de atencion completa MLA |
| Parametros totales | 3,1B (incluye tabla de embeddings por capa de 1,5B) |
| Parametros activos | 1,5B efectivos (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | W8A16O16 (Global8) en formato `.mxqpack`; el modelo base ofrece GGUF, MLX y LiteRT-LM |
| Idiomas soportados | Ingles, coreano y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (Mobilint ARIES); el modelo base en safetensors, GGUF, MLX y LiteRT-LM |

## Arquitectura y entrenamiento

Raon-1-nano emplea una arquitectura densa hibrida que combina 18 capas de Raon Delta Attention (RDA), una atencion lineal con regla delta con puertas separadas de borrado y escritura y estado recurrente de tamano fijo, con 6 capas de atencion completa MLA. Esta combinacion reduce el coste computacional de la atencion lineal en la mayoria de capas mientras preserva la recuperacion precisa de informacion a traves de las capas de atencion completa, lo que habilita ventanas de contexto de hasta 262.144 tokens.

La model card del modelo base no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; estos datos figuran como no disponibles en la informacion proporcionada. El paquete de Xylolabs es una cuantizacion W8A16O16 (Global8) del modelo base, compilada con `aries-open-compiler` (`bb081d17`) y validada contra el simulador funcional de host con coincidencia bit a bit en los logits en silicio (0 ULP).

## Capacidades

- Generacion de texto en ingles y coreano, con capacidades multilingues adicionales.
- Seguimiento de instrucciones y continuidad conversacional multi-turno.
- Llamada a herramientas (tool calling) dentro de conversaciones, orientada a tareas de oficina y control movil.
- Razonamiento de multiples pasos y uso en flujos de agente.
- Ventana de contexto larga de hasta 262.144 tokens.
- Despliegue en dispositivo: el modelo base esta disponible en GGUF, MLX y LiteRT-LM, y este paquete en `.mxqpack` para NPU ARIES.

## Casos de uso

- Atencion al cliente en coreano e ingles: conversaciones multi-turno con 262.144 tokens de contexto permiten mantener historial extenso sin truncar, adecuado para soporte con conocimiento de producto largo.
- Asistentes de oficina con tool calling: el modelo puede invocar funciones para calendario, correo o gestion documental en entornos de productividad.
- Control de dispositivos moviles por voz o texto: el soporte nativo de tool calling encaja con escenarios de automatizacion de acciones en el telefono.
- Inferencia local en edge con NPU ARIES: el despliegue en MLA100 con 21,75 W permite ejecutar un LLM de 3,1B en dispositivos con presupuesto termico y electrico reducido.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir o consultar contratos, manuales o informes extensos sin fragmentar.
- Aplicaciones multilingues coreano-ingles: traduccion asistida, atencion bilingue y generacion de contenido en ambos idiomas.
- Prototipado con agentes de codigo: el flujo de inicio rapido con `aries-rt` y el comando `pack-llm` permite a agentes de programacion desplegar el modelo sobre hardware NPU en pocos pasos.

## Benchmarks y rendimiento

Calidad frente a FP32 en WikiText-2 (256 tokens) y prompts de chat, segun la model card:

| Metrica | Valor |
|---|---|
| Wiki KL | 0,0013 |
| Wiki top-1 | 96,5% |
| Delta PPL | +0,10% |
| Chat KL | 0,0044 |
| Chat top-1 | 96,1% |
| QA | 8/8 |
| Parity en silicio | 0-ULP (bit a bit frente al simulador) |
| Throughput (MLA100) | 24,41 tok/s |
| TTFT@128 | 963 ms |
| Consumo | 21,75 W |
| Eficiencia | 0,891 J/token |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este paquete ni para el modelo base.

## Requisitos de hardware

- NPU Mobilint ARIES (MLA100), interfaz PCIe 4.0 x8, firmware 1.2.8.
- DRAM de NPU: 1,45 GiB; tamano del paquete en disco: 3,65 GB.
- Host de referencia de las mediciones: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- Software: `aries-rt` v0.1.5 o superior (versiones anteriores rechazan ciertos textos en hindi, bengali y vietnamita y coreano descompuestos), `aries-open-runtime` (`4497e291`) y `aries-open-driver` 1.15.0.
- Despliegue: exclusivamente mediante el runtime `aries-rt` sobre NPU ARIES; no es compatible con vLLM, llama.cpp, Ollama ni TGI al estar orientado al formato `.mxqpack`.
- Latencia y throughput medidos en MLA100 con decodificacion greedy: 24,41 tok/s y TTFT@128 de 963 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raon-1-nano-Mobilint-ARIES | 3,1B (1,5B efectivos) | 262.144 | Apache 2.0 | `.mxqpack` para NPU MLA100 |
| KRAFTON/Raon-1-nano (base) | 3,1B (1,5B efectivos) | 262.144 | Apache 2.0 | safetensors, GGUF, MLX, LiteRT-LM |

No se dispone de datos de rendimiento de la model card frente a modelos comparables de tamano similar, por lo que la comparacion de calidad queda como no disponible.

## Limitaciones y advertencias

- La cuantizacion W8A16O16 introduce una degradacion medida de +0,10% en perplejidad y 96,1% de top-1 en chat; aunque pequena, existe.
- El modelo esta optimizado para coreano e ingles; las capacidades multilingues en otras lenguas no estan garantizadas.
- Las versiones de `aries-rt` anteriores a v0.1.5 rechazan algunos textos en hindi, bengali y vietnamita y coreano descompuestos; es obligatorio actualizar el runtime.
- El paquete solo funciona sobre NPU Mobilint ARIES (MLA100); no hay ruta de ejecucion en GPU generica desde este artefacto.
- Licencia Apache 2.0 con proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint, Inc.
- Riesgo de alucinacion propio de los LLM densos de este tamano, no cuantificado en la informacion.
- Los datos de sesgo del modelo base no estan publicados en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Mobilint-ARIES
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio `aries-open-compiler`: https://github.com/XylolabsInc/aries-open-compiler
- Repositorio `aries-open-runtime`: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio `aries-open-driver`: https://github.com/XylolabsInc/aries-open-driver
- Repositorio `npu-benchmarks`: https://github.com/XylolabsInc/npu-benchmarks
- Web de KRAFTON AI: https://krafton.ai/en/
- Discord de KRAFTON AI: https://discord.gg/sDG7mmZPnc
- Referencia arXiv: arxiv:2605.28207
