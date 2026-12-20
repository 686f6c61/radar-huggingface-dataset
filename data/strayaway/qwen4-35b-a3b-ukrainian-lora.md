# strayaway/Qwen4-35B-A3B-Ukrainian-LoRA

## Resumen

Qwen4-35B-A3B-Ukrainian-LoRA es un adaptador LoRA desarrollado por el usuario strayaway sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos. Su objetivo es corregir la calidad del ucraniano generado por el modelo base: elimina surzhyk (mezcla ucraniano-ruso), calcos linguisticos, caracteres chinos sueltos y palabras con escritura mixta, y mejora el seguimiento de instrucciones de formato y longitud.

El adaptador se publica en formato PEFT (safetensors) y tambien como archivos GGUF para su uso con llama.cpp junto a los GGUF del modelo base. La evaluacion del autor muestra mejoras notables en ucraniano (67,0% frente a 62,5% en Global-MMLU ucraniano; 43 victorias frente a 6 en naturalidad linguistica en una comparacion ciega con juez LLM), manteniendo el rendimiento en matematicas y codigo con modo thinking activado. Es relevante para desarrolladores que despliegan Qwen4-35B-A3B en productos dirigidos a usuarios ucranianos y necesitan prosa natural sin degradar las capacidades de codigo o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B en el modelo base; el adaptador LoRA ocupa ~40 MB (r=16, alpha=16) |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue con llama.cpp |
| Tipos de cuantizacion | GGUF (UD-IQ3_S, UD-Q4_K_XL para el base); adaptador en f16 GGUF y safetensors |
| Idiomas soportados | Ucraniano (uk), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (Unsloth y estandar) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA SFT con Unsloth sobre `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`, con rango 16, alpha 16, learning rate 2e-4, 2 epocas y longitud de secuencia 4096. Las capas LoRA se aplican unicamente a las proyecciones de atencion y DeltaNet; quedan excluidas las capas de expertos MoE, expertos compartidos, vision y MTP (multi-token prediction). El adaptador no modifica la cabeza MTP, por lo que la decodificacion especulativa del modelo base sigue funcionando.

El dataset consta de 2.695 ejemplos (2.562 de entrenamiento y 133 de validacion): aproximadamente un 75% en ucraniano (dialogos, ediciones de correccion de calcos, textos largos, pares de control de longitud y respuestas paso a paso) y un 25% en ingles (replay de codigo de `ise-uiuc/Magicoder-OSS-Instruct-75K` y tareas de CLI). Los datos ucranianos son sinteticos, generados con LLM y filtrados mediante un comprobador automatico de calcos y surzhyk, ademas de auditorias manuales y con LLM. El dataset no se ha publicado.

## Capacidades

- Generacion de texto en ucraniano natural, sin surzhyk ni calcos, y en ingles.
- Razonamiento matematico (GSM8K) y generacion de codigo (HumanEval) con rendimiento practicamente identico al base cuando el modo thinking esta activado.
- Modo thinking (etiquetas think) heredado del modelo base, necesario para mantener el rendimiento en programacion.
- Seguimiento mejorado de instrucciones de formato y longitud: respuestas mas concisas y ajustadas a lo solicitado.
- Capacidades de vision y tool calling heredadas del modelo base Qwen4-35B-A3B, aunque las capas de vision no se han entrenado en el adaptador.
- Decodificacion especulativa mediante la cabeza MTP del modelo base, sin interferencias del adaptador.
- Multilingue limitado a ucraniano e ingles.

## Casos de uso

- Atencion al cliente en ucraniano: el adaptador produce respuestas naturales sin surzhyk ni calcos, con seguimiento estricto de formato y longitud, adecuado para chatbots multi-turno con contexto de hasta 32.768 tokens.
- Redaccion y correccion de textos ucranianos: el modelo puede reescribir textos eliminando calcos (`являється`, `на протязі`, `приймати участь`) y errores de mezcla de alfabetos, util para editores y agencias de contenido.
- Generacion de codigo en produccion: con el modo thinking activado, HumanEval pass@1 se mantiene en 93,3% (frente a 95,1% del base), lo que permite integrarlo en pipelines de CI/CD con tool calling.
- Traduccion y localizacion ingles-ucraniano: soporte nativo de ambos idiomas en el mismo modelo, util para documentacion tecnica y contenido de producto.
- Asistentes de programacion en entornos ucranianos: CLI tasks y code replay en el entrenamiento permiten usar el modelo en herramientas de terminal y agentes de codigo.
- Razonamiento matematico y resolucion de problemas: GSM8K se mantiene en 98,0% sin thinking y 96,0% con thinking, adecuado para tutores educativos en ucraniano.
- Procesamiento de documentos largos: ventana de 32.768 tokens para resumen y analisis de textos extensos en ucraniano con calidad de prosa mejorada.

## Benchmarks y rendimiento

| Benchmark | Base | v1.0 (LoRA) |
|---|---:|---:|
| Global-MMLU ucraniano (200 muestras, solo letra de respuesta) | 62,5% | 67,0% |
| GSM8K (primeras 150), sin thinking | 98,0% | 98,0% |
| GSM8K (primeras 150), con thinking | 98,0% | 96,0% |
| HumanEval pass@1, con thinking | 95,1% | 93,3% |
| HumanEval pass@1, sin thinking | 92,7% | 84,8% |

Comparacion ciega con juez LLM (Gemini) sobre 56 prompts en ucraniano, respuestas barajadas como A/B:

| Criterio | v1.0 | Base | Empate |
|---|---:|---:|---:|
| Global | 38 | 17 | 1 |
| Ucraniano natural | 43 | 6 | 7 |
| Calidad de contenido | 23 | 23 | 10 |

Los benchmarks se obtuvieron con prompts personalizados a traves de llama.cpp, no con lm-evaluation-harness, por lo que solo son comparables entre las dos columnas, no con leaderboards publicos.

## Requisitos de hardware

- VRAM estimada: el base en `UD-IQ3_S` ocupa 27,7 GB; el adaptador LoRA anade aproximadamente 40 MB.
- GPU recomendadas: el autor probo con iGPU Radeon 780M y DDR5-5600 mediante llama.cpp con Vulkan, obteniendo ~26 tok/s en prosa ucraniana y ~35 tok/s en codigo y matematicas en ingles; prefill de ~320 tok/s con 2-5K tokens. Para el modelo base de 35B se requieren GPUs con al menos 24-32 GB de VRAM (A100, H100, RTX 4090) segun cuantizacion.
- Cabe en consumer GPU solo con cuantizaciones agresivas (UD-IQ3_S) y memoria unificada o iGPU con suficiente RAM; no cabe en GPUs consumer de 16 GB.
- Opciones de despliegue: llama.cpp con `--lora` y `--jinja`; PEFT/transformers sobre el base; Unsloth para fine-tuning adicional.
- Latencia y throughput: el adaptador cuesta ~3% de velocidad de decodificacion por el computo adicional; en prosa ucraniana el total es ~7% mas lento por menor aceptacion de la cabeza MTP; en codigo y matematicas en ingles la aceptacion MTP no cambia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Ukrainian-LoRA (este) | Adaptador ~40 MB sobre 35B/3B | 32.768 en despliegue | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Ukrainian-GGUF (fusionado) | 35B/3B fusionado en UD-Q4_K_XL | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros adaptadores ucranianos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Programacion sin thinking degradada: HumanEval cae 8 puntos porcentuales (15 tareas perdidas frente a 2 ganadas) porque el adaptador favorece respuestas cortas, que sin thinking pueden convertirse en one-liners comprimidos con errores. Para programar, activar thinking o usar el modelo base.
- Menos tablas y encabezados por defecto: 0 de 26 respuestas frente a 10 de 26 del base, aunque sigue generandolos cuando se piden.
- Riesgo de alucinacion: puede inventar hechos, por ejemplo normas legales ucranianas; verificar nombres, leyes y cifras.
- Prosa ucraniana ~7% mas lenta que el base por menor aceptacion de la cabeza MTP.
- El dataset de entrenamiento no se ha publicado y los datos ucranianos son sinteticos, con el sesgo que ello implica.
- Capacidades de vision y tool calling heredadas del base pero no entrenadas en el adaptador; el comportamiento en esas tareas no esta evaluado.
- Solo ucraniano e ingles; no hay soporte verificado para otros idiomas.
- El GGUF estandar (convertido con `convert_hf_to_gguf.py`) no ha sido probado; todos los resultados usan la variante Unsloth.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strayaway/Qwen4-35B-A3B-Ukrainian-LoRA
- Modelo fusionado GGUF: https://huggingface.co/strayaway/Qwen4-35B-A3B-Ukrainian-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset de replay de codigo: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
