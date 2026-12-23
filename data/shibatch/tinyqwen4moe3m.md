# shibatch/tinyqwen4moe3m

## Resumen

Tiny Qwen4 moe with MTP es un modelo de generacion de texto de escala experimental desarrollado por el usuario shibatch. Se trata de una implementacion propia de la arquitectura Qwen4 en modo mixture-of-experts (MoE), entrenada desde inicializacion aleatoria sobre el dataset TinyStories (cuentos infantiles en ingles). El modelo cuenta con 3.352.568 parametros en el backbone y un drafter NextN adicional de 797.696 parametros para decodificacion especulativa (MTP).

No es un checkpoint oficial de Qwen ni un modelo ajustado por instrucciones: su proposito es servir como banco de pruebas para verificar caracteristicas arquitectonicas concretas (Gated DeltaNet, Qwen Sparse Attention, PLE de bigramas/trigramas, flujos residuales con compuerta y MTP) en un entorno de entrenamiento reproducible y de bajo coste. Su relevancia radica en que permite auditar y reproducir estas innovaciones de arquitectura con un modelo diminuto, validando paridad entre Hugging Face y GGUF, y midiendo el comportamiento de la decodificacion especulativa sobre un presupuesto de seleccion dispersa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, Qwen Sparse Attention, cuatro flujos residuales con compuerta y PLE de bigramas/trigramas |
| Parametros totales | 3.352.568 en el backbone; 797.696 adicionales en el drafter NextN (total aproximado 4,15 millones) |
| Parametros activos | 8 expertos enrutados (top-2) mas 1 experto compartido; PLE de 386.304 parametros activo en la capa 2 |
| Longitud de contexto | 512 tokens de texto |
| Tipos de cuantizacion | GGUF F16 (variante Features-MTP); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (Hugging Face) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El backbone emplea Gated DeltaNet con compuertas de salida sigmoideas, Qwen Sparse Attention (QSA) que selecciona como maximo 192 tokens de grupos completos de cuatro tokens mas una cola parcial dentro de un contexto de 512 tokens, y cuatro flujos residuales con compuerta. La capa MoE combina ocho expertos enrutados con seleccion top-2 y un experto compartido. Ademas, la capa 2 incorpora PLE nativo de bigramas/trigramas con 386.304 parametros. El drafter NextN de 797.696 parametros habilita decodificacion especulativa mediante MTP (multi-token prediction).

El entrenamiento se realizo desde inicializacion aleatoria sobre el split completo de entrenamiento de TinyStories: 2.119.489 filas y 205.475 actualizaciones, durante una epoca. No se indica uso de RLHF ni DPO. La perdida autoregresiva en held-out fue de 1,395 (perplejidad 4,03). El repositorio incluye artefactos de auditoria (epoch_audit.json, features.json, parity.json, validation.json, samples.json) para reproducir las pruebas de caracteristicas y verificar la paridad entre Hugging Face y GGUF.

## Capacidades

- Generacion de texto en ingles orientada a continuacion de cuentos infantiles.
- Razonamiento y codigo: no disponibles; el modelo no esta ajustado por instrucciones.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Decodificacion especulativa mediante MTP con el drafter NextN (en la variante GGUF).
- Seleccion dispersa de contexto mediante QSA (maximo 192 tokens seleccionados dentro de 512).
- Modo de pensamiento o vision/audio: no disponibles.

## Casos de uso

- Investigacion de arquitecturas MoE a escala minima: el modelo permite validar el comportamiento de Gated DeltaNet, QSA y PLE con un coste de entrenamiento e inferencia muy bajo, util para prototipar antes de escalar.
- Verificacion de decodificacion especulativa (MTP): sirve para medir la tasa de aceptacion de borradores (151/415 tokens, 36,4% en las cinco pruebas greedy reportadas) y comprobar que la secuencia generada es identica con MTP activado y desactivado.
- Auditoria de paridad Hugging Face/GGUF: los artefactos parity.json y validation.json permiten comprobar que la implementacion en Transformers y en llama.cpp producen resultados equivalentes.
- Docencia y divulgacion sobre transformers dispersos: al ser un modelo de ~4 millones de parametros totales, se puede ejecutar en cualquier portatil y explicar en vivo el flujo de enrutamiento de expertos y la seleccion QSA.
- Pruebas de ablacion de componentes: features.json incluye ablaciones de PLE/QSA, aislamiento de rutas recurrentes y de flujos residuales con compuerta, y pruebas de MTP por encima del presupuesto de seleccion dispersa.
- Generacion de continuaciones de cuentos en ingles como demo interactiva: mediante el endpoint `/completion` de llama-server con prompts tipo "Once upon a time".
- Replicacion de experimentos de entrenamiento: el epoch_audit.json registra shards de entrada, bloques empaquetados y el checkpoint final con el numero esperado de pasos del optimizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son:

| Metrica | Valor |
|---|---|
| Perdida AR en held-out | 1,395 |
| Perplejidad en held-out | 4,03 |
| Tasa de aceptacion de borradores MTP (5 pruebas greedy) | 151/415 tokens (36,4%) |
| Equivalencia de secuencias greedy con MTP on/off | Identica en las pruebas realizadas |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F16 (pesos de ~4,15 millones de parametros, aproximadamente 8 MB en F16, mas overhead de contexto y runtime). El tamano del repo se reporta como 0,0 GB.
- GPU recomendadas: cualquier GPU consumer, incluso integradas; el modelo cabe en CPU.
- Cabe en consumer GPU: si, en cualquier RTX, GTX o iGPU moderna; tambien en Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: Transformers (via example_generate.py), llama.cpp / llama-server (revision probada b74d39007538b9785dba36efee303149a0acb4f6) con `--spec-type draft-mtp --spec-draft-n-max 3 -c 512`. vLLM, Ollama y TGI no estan documentados para este modelo.
- Latencia y throughput estimados: no disponibles; el autor indica que la prueba de MTP verifica el uso del drafter, no garantiza aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| shibatch/tinyqwen4moe3m | ~4,15 M (backbone + drafter) | 512 | MIT | MoE con QSA, Gated DeltaNet, PLE y MTP; solo ingles; entrenado en TinyStories |
| Modelos TinyStories tipicos (p. ej. GPT-Neo pequeño entrenado en TinyStories) | 1-33 M | 256-1024 | Variable | Denso, sin MoE ni decodificacion especulativa; no disponibles en la informacion proporcionada |
| Qwen oficial (familia Qwen) | 0,5 B - 100+ B | 32 K - 1 M | Apache 2.0 / otras | Checkpoints oficiales ajustados por instrucciones; no comparables en escala ni proposito |

No se dispone de datos de benchmarks comparativos publicados para este modelo frente a alternativas.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no es un checkpoint oficial de Qwen ni un modelo ajustado por instrucciones; no debe usarse en produccion para tareas generales.
- Entrenado exclusivamente en TinyStories (cuentos infantiles en ingles): el vocabulario y el estilo estan sesgados hacia ese dominio; el rendimiento fuera de el sera muy pobre.
- Solo ingles; no soporta otros idiomas.
- Contexto limitado a 512 tokens, con seleccion dispersa QSA de como maximo 192 tokens, lo que restringe tareas que requieran recuperar informacion lejana.
- Riesgo de alucinacion y de generar texto incoherente fuera del dominio de cuentos; no hay datos sobre tasas de alucinacion.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para ello por su escala y dominio.
- La decodificacion especulativa MTP solo esta disponible en la variante GGUF; el generador autoregresivo original en Transformers funciona sin los tensores `mtp.*`.
- La tasa de aceptacion de borradores (36,4%) no implica aceleracion; el autor lo senala explicitamente.
- La paridad HF/GGUF y las pruebas de MTP se validaron con una revision concreta de llama.cpp (b74d39007538b9785dba36efee303149a0acb4f6); otras revisiones pueden comportarse de forma distinta.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/shibatch/tinyqwen4moe3m
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Artefactos del repositorio (referenciados en la model card): features.json, samples.json, training.json, parity.json, validation.json, epoch_audit.json, example_generate.py, requirements.txt, verify_qwen4_features.py
- Repositorio llama.cpp (revision probada b74d39007538b9785dba36efee303149a0acb4f6): https://github.com/ggerganov/llama.cpp
