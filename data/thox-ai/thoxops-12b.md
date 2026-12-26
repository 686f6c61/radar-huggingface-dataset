# Thox-ai/ThoxOps-12B

## Resumen

ThoxOps-12B es un adaptador QLoRA (rango 8, alpha 16) publicado por Thox-ai sobre el modelo base `google/gemma-4-12b-it`, orientado a tareas de operaciones de dispositivos (device-ops) dentro de la pila propietaria THOX. No es un modelo entrenado desde cero: se trata de un ajuste fino supervisado (SFT) de 240 pasos sobre 246 ejemplos de operaciones, con una pérdida final de 1.7201, distribuido en formato PEFT (adaptador LoRA) junto con una versión fusionada y cuantizada a Q4_K_M en GGUF.

El modelo resuelve un nicho muy concreto: asistencia en operaciones de dispositivos dentro del stack THOX, no como asistente público alineado en seguridad. Su relevancia actual es limitada y de caracter experimental: el conjunto de entrenamiento es muy pequeño (246 ejemplos), no hay resultados de evaluación publicados (no existe resultado THOX GATE49), y la build GGUF está marcada como no verificada para generación completa porque el host de conversión se quedó sin memoria.

El repositorio tiene 7,5 GB, 260 descargas y 0 likes en el momento de la ficha. La arquitectura heredada es la de Gemma 4 12B instruct en modo decoder-only, sin datos disponibles sobre la arquitectura interna concreta ni sobre la longitud de contexto máxima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (rango 8, alpha 16) sobre `google/gemma-4-12b-it` (transformer decoder-only, arquitectura GGUF gemma4-unified) |
| Parametros totales | 12B (modelo base); adaptador LoRA de rango 8, parametros exactos del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (build GGUF fusionada); el adaptador PEFT se distribuye sin cuantizar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma (terminos de licencia Gemma segun metadatos del repo) |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF (`gguf/ThoxOps-12B-q4_k_m.gguf`, 7.381.383.104 bytes, SHA-256 `1dab4efce711fb84efce14a7d934b9b197022f51057d96ecdd30b65ccd682d8e`) |
| Modelo base | `google/gemma-4-12b-it` (pesos de referencia `unsloth/gemma-4-12b-it`) |
| Libreria | `peft` |
| Tamano del repo | 7,5 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA con rango 8 y alpha 16 sobre Gemma 4 12B instruct. El proceso descrito en la model card es: SFT sobre 246 ejemplos de device-ops con 240 pasos de optimizacion y perdida final de 1.7201. No se detallan hiperparametros de cuantizacion del entrenamiento (bits de QLoRA) ni la composicion del dataset mas alla del numero de ejemplos y el dominio (device-ops). No hay informacion sobre RLHF, DPO ni otros estagios posteriores al SFT.

De forma adicional, el autor genero una build GGUF fusionada: el adaptador (rango 8, alpha 16) se fusiona a nivel de tensor en los pesos de precision completa de `unsloth/gemma-4-12b-it`, con 328/328 objetivos LoRA resueltos, se convierte con `convert_hf_to_gguf.py` de llama.cpp y se cuantiza a Q4_K_M. La verificacion realizada en 2026-11-22 confirma que el archivo se parsea como GGUF valido con 667 tensores y arquitectura `gemma4-unified`, y que la dequantizacion coincide con la fuente F16 a coseno >= 0.998 en tensores muestreados. Sin embargo, no se ha completado una generacion completa: el host de conversion tenia un limite de memoria de unos 6 GB y mataba por OOM los cargadores de llama.cpp sobre este archivo de 7,4 GB.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat Gemma (`<start_of_turn>user ... <end_of_turn>` y `<start_of_turn>model`).
- Asistencia en tareas de operaciones de dispositivos (device-ops) dentro del stack THOX, dominio para el que fue ajustado.
- Ajuste ligero basado en LoRA: puede cargarse sobre el modelo base con PEFT sin duplicar los 12B de pesos.
- Capacidades generales heredadas del modelo base `gemma-4-12b-it` (razonamiento, codigo, matematicas), aunque no verificadas en el adaptador.
- Soporte de cuantizacion Q4_K_M para despliegue con llama.cpp mediante la build GGUF fusionada.
- No hay informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la model card del adaptador.
- Capacidades multilingues: solo ingles declarado; no hay datos de otros idiomas.

## Casos de uso

- **Asistencia en operaciones de dispositivos dentro de THOX**: el adaptador fue entrenado especificamente sobre 246 ejemplos de device-ops, por lo que es adecuado para responder consultas y guiar acciones sobre dispositivos dentro de la pila THOX con confirmacion humana.
- **Prototipado de flujos de operacion con PEFT**: cargar el adaptador sobre `google/gemma-4-12b-it` con `PeftModel.from_pretrained` permite experimentar con el ajuste sin gestionar un modelo completo de 12B aparte.
- **Despliegue local con llama.cpp**: la build GGUF Q4_K_M de 7,4 GB permite ejecutar inferencia en un host con suficiente RAM, usando `llama-cli` o integraciones compatibles con llama.cpp.
- **Integracion en pipelines internos de THOX con guardrails**: el modelo esta pensado para desplegarse detras de los guardrails de THOX, que filtran y confirman las respuestas antes de ejecutar acciones.
- **Generacion de documentacion tecnica de operaciones**: el modelo puede redactar instrucciones y respuestas sobre procedimientos de operacion de dispositivos en ingles, con revision humana obligatoria.
- **Pruebas de concepto de ajuste fino de bajo coste**: sirve como referencia de un pipeline QLoRA (rango 8, alpha 16, 240 pasos) reproducible y evaluable para equipos que quieran replicar el proceso.
- **Evaluacion comparativa de adaptadores**: util para contrastar el comportamiento de un SFT pequeno frente al modelo base sin ajustar en tareas de device-ops.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultado THOX GATE49 publicado para este adaptador, y no se han reportado metricas de MMLU, HumanEval, GSM8K ni de otro tipo.

## Requisitos de hardware

- **VRAM/RAM para el adaptador PEFT**: el adaptador se carga junto con el modelo base de 12B; el repo pesa 7,5 GB y el archivo GGUF Q4_K_M mide 7.381.383.104 bytes (unos 7,4 GB). La VRAM exacta para inferencia del modelo base no esta disponible en la informacion proporcionada.
- **GPU recomendadas**: no disponibles en la informacion; no se especifican GPU concretas (A100, H100, RTX 4090, etc.).
- **Consumer GPU**: no hay datos que confirmen si cabe en GPU consumer; el autor documento que un host con limite de memoria de unos 6 GB no pudo cargar el GGUF de 7,4 GB.
- **Opciones de despliegue**: PEFT + Transformers (`PeftModel.from_pretrained` sobre `google/gemma-4-12b-it`) y llama.cpp sobre el archivo `gguf/ThoxOps-12B-q4_k_m.gguf`. No se publica build de Ollama, ni datos de vLLM o TGI.
- **Latencia y throughput**: no disponibles.
- **Requisito minimo documentado**: host con mas de 6 GB de RAM para cargar el GGUF Q4_K_M, ya que el host de conversion se quedaba sin memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThoxOps-12B | 12B base + adaptador LoRA rango 8 | No disponible | Safetensors (PEFT) y GGUF Q4_K_M | Gemma | Ajuste SFT de 246 ejemplos en device-ops; sin evaluacion publicada |
| `google/gemma-4-12b-it` | 12B | No disponible en la informacion | Safetensors / GGUF (segun distribucion) | Gemma | Modelo base instruct; capacidades generales, sin ajuste de device-ops |
| Adaptadores LoRA de dominio (generico) | Variable sobre base 7B-13B | Variable | PEFT / GGUF | Segun base | Categoria comparable; no hay alternativas concretas identificadas en la informacion |

No se dispone de mas alternativas comparables en la informacion proporcionada. El unico punto de comparacion directo es `google/gemma-4-12b-it`, del que este modelo hereda arquitectura, licencia y capacidades base.

## Limitaciones y advertencias

- **Conjunto de entrenamiento muy pequeno**: 246 ejemplos y 240 pasos implican un alcance muy estrecho (device-ops); hay que verificar las salidas antes de actuar sobre ellas, como advierte el propio autor.
- **Sin resultados de evaluacion**: no hay resultado THOX GATE49 ni benchmarks publicados, por lo que no existe evidencia cuantitativa del rendimiento del ajuste.
- **Build GGUF no verificada para generacion**: el archivo se parsea correctamente y la dequantizacion coincide a coseno >= 0.998, pero no se ha completado una generacion completa con llama.cpp; tratar como no verificada hasta que se haga esa comprobacion.
- **Uso previsto restringido**: no es un asistente publico alineado en seguridad; debe desplegarse detras de los guardrails de THOX. Queda fuera de alcance el control desatendido de dispositivos fisicos sin paso de confirmacion.
- **Idioma**: solo ingles declarado; no hay informacion sobre rendimiento en otros idiomas.
- **Licencia**: terminos de la licencia Gemma declarados en los metadatos; revisar el texto completo antes de uso comercial y cumplir sus restricciones.
- **Sin publicacion en Ollama**: la build GGUF es una compilacion de staging privada; no se publica build de Ollama.
- **Sesgos y alucinacion**: no hay informacion especifica sobre sesgos; al ser un SFT de bajo rango sobre un modelo base, el riesgo de alucinacion del base puede persistir y no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxOps-12B
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Pesos de referencia citados en el adaptador: https://huggingface.co/unsloth/gemma-4-12b-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Repositorio llama.cpp (conversion y cuantizacion): https://github.com/ggerganov/llama.cpp
