# Renesas/Mistral-7B-Instruct-v0.3-GGUF

## Resumen

Renesas/Mistral-7B-Instruct-v0.3-GGUF es una distribucion cuantizada de Mistral-7B-Instruct-v0.3 preparada por Renesas para ejecutar el modelo en la NPU NPX6 del SoC R-Car X5H. El repositorio aloja un archivo GGUF en precision W8A8 (cuantizacion Q8_0 con escala por fila, manteniendo `ffn_down` en FP16), generado a partir del GGUF FP16 publicado por `second-state` y verificado contra los mismos pesos con los que se midieron las cifras de rendimiento. El modelo base es un transformer denso de 7.248.023.552 parametros con ventana de contexto de 32.000 tokens.

La relevancia de esta ficha no esta en el modelo en si, sino en la via de despliegue: Renesas publica junto al peso un SDK propietario (NPX_Toolkit 1.0-rc5) que ofrece llama.cpp con backend de NPU (llama-cli, llama-server con API compatible con OpenAI, llama-bench). Las cifras medidas en una instancia NPX6 (12 nucleos, 1066 MHz, batch 1) son de 4,57 tok/s en decodificacion con FP16 y 6,66 tok/s con W8A8, con prefill de 247 y 264 tok/s respectivamente para un prompt de 512 tokens. Es, por tanto, un artefacto de interes para integradores de automocion y sistemas embebidos Renesas, no para servidores GPU convencionales.

El repositorio es pequeno en adopcion (69 descargas, 0 likes, creado el 24 de diciembre de 2026) y su utilizacion practica exige acceso al portal seguro de Renesas con login de myRenesas para descargar el SDK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), segun el modelo base Mistral-7B-Instruct-v0.3 |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.000 tokens en el modelo base; en las pruebas de NPX_Toolkit se ejecuta con `-c 4096` |
| Tipos de cuantizacion | W8A8 (Q8_0 con escala por fila, `ffn_down` en FP16); el FP16 GGUF de referencia no se aloja en este repo |
| Idiomas soportados | no disponible en los metadatos del repositorio (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`w8a8/Mistral-7B-Instruct-v0.3-Q8_0-rowscale.gguf`) |

Otros datos del repositorio: tamano del repo 9,5 GB, pipeline `text-generation`, tags `gguf`, `llama.cpp`, `renesas`, `x5h`, `NPX_Toolkit`, `endpoints_compatible`, `conversational`.

## Arquitectura y entrenamiento

El modelo subyacente es `mistralai/Mistral-7B-Instruct-v0.3`, un transformer decoder-only denso de 7.248.023.552 parametros afinado para instrucciones y con soporte de tool calling en la version 0.3. Renesas no reentrena ni modifica los pesos: su aportacion es la cuantizacion W8A8 y la integracion con el runtime de NPU. La cuantizacion se realizo con la herramienta del SDK:

```text
llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16
```

es decir, pesos en enteros de 8 bits con una escala por fila y la proyeccion `ffn_down` de las capas feed-forward mantenida en FP16 para limitar la perdida de calidad. El GGUF FP16 de partida es `Mistral-7B-Instruct-v0.3-f16.gguf` de `second-state`, fijado al commit `1b61eae` y verificado por SHA-256 (`afd9070b...e9be30`); el archivo W8A8 tiene SHA-256 `e9bf51f2...e4e60d3`.

La validacion de precision se hizo con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 x 256 tokens: divergencia KL de 0,00074 para FP16 y 0,0082 para W8A8, con coincidencia del token top-1 del 99,1% y del 97,1% respectivamente. Renesas indica que la perplexidad del archivo W8A8 pre-cuantizado queda dentro del 2% o por debajo respecto a la ejecucion con cuantizacion en carga (`NPX_W8A8=1`). No se documentan en la informacion disponible datos sobre corpus de entrenamiento, tokens vistos ni fases de RLHF/DPO del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta `conversational` en el repo).
- Razonamiento, codigo y matematicas heredados de Mistral-7B-Instruct-v0.3.
- Soporte de tool calling / function calling, caracteristico de la version v0.3 del modelo base.
- Ejecucion de agentes con razonamiento multi-paso, limitada en la practica por el contexto efectivo configurado (4096 tokens en los ejemplos del SDK).
- Capacidades multilingues: no disponibles en los metadatos del repositorio; dependen del modelo base.
- Servidor con API compatible con OpenAI mediante `llama-server` del NPX_Toolkit.
- Modo de cuantizacion en carga (`NPX_W8A8=1`) para obtener W8A8 a partir del FP16 sin archivo pre-cuantizado.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistentes conversacionales a bordo en la plataforma R-Car X5H: el modelo corre sobre la NPU NPX6 con 18 GB de memoria reservada (`NPX_MEMORY_MB=18432`) y expone una API compatible con OpenAI via `llama-server`, lo que permite integrar un asistente de voz o chat dentro de la cabina sin GPU externa.
- Prototipado de funciones de lenguaje en vehiculo: con 247-264 tok/s de prefill para prompts de 512 tokens, la respuesta inicial es subsegundo, adecuada para comandos de voz con prompts cortos.
- Analisis de documentos tecnicos en el borde: con contexto de hasta 4096 tokens en la configuracion probada (y 32.000 en el modelo base si la memoria lo permite), se pueden resumir manuales de servicio o informes de diagnostico en local.
- Automatizacion de pruebas en banco: `llama-bench` del SDK permite medir pp512/tg64 y validar regresiones de rendimiento tras cambios de firmware o de cuantizacion, comparando FP16 frente a W8A8.
- Evaluacion comparativa de modelos sobre hardware Renesas: el Renesas AI Dashboard y este artefacto permiten contrastar modelos de 7B en la misma NPU con metricas de tok/s y divergencia KL.
- Generacion de codigo asistida en entornos de desarrollo embebido: el modelo mantiene la capacidad de codigo de Mistral-7B-Instruct-v0.3 y puede integrarse en herramientas CLI locales via `llama-cli`, aunque el throughput de decodificacion (4,57-6,66 tok/s) limita la productividad en tareas largas.
- Despliegue offline con requisitos de confidencialidad: al ejecutarse integramente en el SoC, los datos no salen del dispositivo, util en entornos industriales o automocion con restricciones de conectividad.

## Benchmarks y rendimiento

Rendimiento medido en una instancia NPX6 NPU (12 nucleos, 1066 MHz), batch 1, con NPX_Toolkit 1.0-rc5 y `llama-bench`:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,57 | 247 | 0,00074 | 99,1% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 6,66 | 264 | 0,0082 | 97,1% |

Con 2048 tokens ya en cache:

| Precision | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---:|
| FP16 | 190 | 3,56 |
| W8A8 | 210 | 4,69 |

Metodo: `llama-bench` pp512 (prefill) y tg64 (decode), `-at f16 -fa on -t 4 -mmp 0`. La precision se midio con `llama-perplexity --kl-divergence` contra CPU en F32 sobre 6 x 256 tokens.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU NPX6 del SoC Renesas R-Car X5H. Las pruebas indican 18.432 MB de memoria reservada (`NPX_MEMORY_MB=18432`), con lo que un archivo FP16 de 7,2B parametros (~14,5 GB en pesos) y el W8A8 (~7,5-9,5 GB segun el repo) entran en el presupuesto de memoria.
- No es un artefacto pensado para GPU de consumo; Renesas lo ejecuta con el backend NPU de su fork de llama.cpp. En una RTX 4090 (24 GB) un GGUF Q8_0 equivalente de 7B cabria, pero no es el escenario soportado.
- Software obligatorio: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, SHA-256 `f098788c...96d7d3c`), descargado desde el portal seguro de Renesas con login myRenesas, construido y probado sobre xOS v4.32 con el driver de NPU cargado.
- Herramientas incluidas en el SDK: `start-llama-cli.sh`, `start-llama-server.sh` (API OpenAI-compatible), `start-llama-bench.sh`, `llama-quantize`.
- Throughput: 4,57 tok/s (FP16) y 6,66 tok/s (W8A8) en decodificacion; el W8A8 supone un 45,7% mas de velocidad de decodificacion a costa de mayor divergencia KL (0,0082 frente a 0,00074).
- No se dispone de datos de latencia para batch mayor que 1 ni para configuraciones multi-instancia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en NPX6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Mistral-7B-Instruct-v0.3-GGUF (W8A8) | 7,25B denso | 32.000 (modelo base); 4096 en pruebas | 6,66 tok/s decode, 264 tok/s prefill | Apache 2.0 | Publico en HF; SDK con login myRenesas |
| mistralai/Mistral-7B-Instruct-v0.3 (FP16) | 7,25B denso | 32.000 | No medido en esta NPU con pesos originales | Apache 2.0 | Publico en HF |
| second-state/Mistral-7B-Instruct-v0.3-GGUF (F16) | 7,25B denso | 32.000 | 4,57 tok/s decode, 247 tok/s prefill (en NPX6) | Apache 2.0 | Publico en HF, commit `1b61eae` |

La comparativa relevante es entre las precisiones del mismo modelo sobre la misma NPU. No se han publicado en la informacion disponible resultados frente a otros modelos de 7B en el mismo hardware; Renesas remite al Renesas AI Dashboard para comparaciones entre modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en el repositorio; hereda los del modelo base Mistral-7B-Instruct-v0.3.
- Riesgo de alucinacion: inherente a un modelo de 7B; la cuantizacion W8A8 incrementa la divergencia KL frente a F32 (0,0082 frente a 0,00074) y reduce la coincidencia del token top-1 al 97,1%, por lo que puede degradar tareas sensibles a la precision numerica.
- Rendimiento bajo: 4,57-6,66 tok/s de decodificacion en batch 1 con una instancia NPX6. Con 2048 tokens en cache la decodificacion cae a 3,56 tok/s (FP16) y 4,69 tok/s (W8A8). No sirve para generacion larga interactiva a velocidad humana sin optimizaciones adicionales.
- Contexto efectivo: aunque el modelo base admite 32.000 tokens, los comandos documentados usan `-c 4096`; las cifras de rendimiento con cache de 2048 tokens muestran una caida notable, asi que el contexto largo no debe darse por gratuito.
- Dependencia de SDK propietario: el uso en NPU exige descargar NPX_Toolkit desde el portal seguro de Renesas con cuenta myRenesas; no es un flujo totalmente abierto pese a la licencia Apache 2.0 de los pesos.
- Verificacion de integridad: es necesario comprobar los SHA-256 publicados (`afd9070b...e9be30` para FP16, `e9bf51f2...e4e60d3` para W8A8) y fijar las revisiones de los repositorios (`1b61eae` en second-state, `3e4b584` en Renesas), ya que las ramas principales pueden cambiar.
- Adopcion muy baja: 69 descargas y 0 likes; no hay evidencia comunitaria de despliegues en produccion ni de incidencias reportadas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo `LICENSE` del repo y las condiciones del SDK de Renesas, que se rige por sus propios terminos.
- Idiomas: no hay lista publicada en el repositorio; la cobertura multilingue depende del modelo base y no se garantiza para castellano u otros idiomas distintos del ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Mistral-7B-Instruct-v0.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- GGUF FP16 de referencia: https://huggingface.co/second-state/Mistral-7B-Instruct-v0.3-GGUF/blob/1b61eaebc05628c996532ffb676c6f209824216a/Mistral-7B-Instruct-v0.3-f16.gguf
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guia de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
