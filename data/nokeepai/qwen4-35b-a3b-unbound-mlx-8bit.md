# nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo Qwen4-35B-A3B-Unbound v2.0, publicada por nokeep labs (cuenta de Hugging Face `nokeepai`) el 7 de diciembre de 2026. Se trata de una variante "uncensored" (sin rechazos de seguridad por capas) de un modelo MoE de la familia Qwen4, con pipeline declarado `image-text-to-text`, es decir, admite entradas de imagen y texto y genera texto. La distribucion esta pensada para Apple Silicon, concretamente para Macs con 96 GB o mas de memoria unificada.

El modelo es relevante porque, dentro del ecosistema abierto, ofrece una conversion autocontenida de pesos BF16 verificados a 8 bits para ejecucion local con `mlx-vlm`, sin necesidad de servidores CUDA. El repositorio pesa 281,2 GB en total (de los cuales 56,67 GiB son pesos) y se distribuye bajo licencia Apache 2.0 con un fichero NOTICE adicional del autor. El tag `100% no disponible` no aplica: el modelo base es rastreable en Hugging Face.

El proposito principal es servir como alternativa de inferencia multimodal y conversacional para desarrolladores que quieren ejecutar el modelo localmente en hardware Apple y con pesos cuantizados, aceptando las implicaciones eticas de una variante que responde a peticiones sensibles sin filtros por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mezcla de Expertos), etiquetado como `qwen4_moe` / `qwen4` |
| Parametros totales | no disponible (el nombre sugiere 35B, pero la model card no confirma el recuento) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos; sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit (pesos y ficheros `model-000XX-of-00012.safetensors` en 8 bits; repo tambien contiene `model-mtp.safetensors`) |
| Idiomas soportados | en, zh, multilingual (segun tags; verificacion en vivo con pruebas en ingles, aleman y ruso) |
| Licencia | Apache 2.0 (con NOTICE adicional del autor; retencion obligatoria segun seccion 4(d)) |
| Formato de pesos | safetensors en 12 shards + `model.safetensors.index.json` + fichero `model-mtp.safetensors`; tokenizer compatible (`tokenizer-compat/`) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `qwen4_moe`, es decir, una arquitectura de mezcla de expertos de la familia Qwen4. El repositorio se presenta como una conversion standalone de los pesos BF16 verificados de `nokeepai/Qwen4-35B-A3B-Unbound` v2.0 al formato MLX en 8 bits, con 29 ficheros verificados (12 shards de pesos, un fichero MTP, tokenizers, configuraciones y plantillas de chat). Incluye un fichero `model-mtp.safetensors` que sugiere soporte de decodificacion especulativa multilinea (multi-token prediction), aunque la model card no detalla su uso.

El modelo base (Qwen4-35B-A3B-Unbound) es el que contiene los datos de entrenamiento y su naturaleza "unbound" implica que se ha eliminado o reducido el entrenamiento con rechazos de seguridad por capas. La model card de esta version cuantizada no describe el corpus de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO. Tampoco se documenta en esta ficha tecnica el procesador multimodal (`Qwen4Processor`), del que si se indica que permanece intacto y que el comportamiento se ha verificado con `mlx-vlm` en 3 de 3 pruebas en vivo.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`).
- Procesamiento de entradas de imagen y texto (multimodal, `Qwen4Processor` intacto).
- Razonamiento, codigo y matematicas: no disponible en detalle en esta model card (se remite a la model card principal BF16 para los 16 benchmarks).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: en, zh y multilingual; verificacion en vivo en ingles, aleman y ruso.
- Capacidad especial: variante "uncensored" que responde a peticiones sensibles o daninas sin rechazos de seguridad por capas.
- Compatibilidad con el ecosistema Apple: `mlx-vlm` y `mlx_lm` (estimado por el formato, no listado explicitamente).

## Casos de uso

- Inferencia local en Macs con 96 GB o mas de memoria unificada: el modelo esta disenado para ejecutarse en Apple Silicon con `mlx-vlm`; un desarrollador puede lanzar generacion desde linea de comandos con `python -m mlx_vlm.generate --model ./unbound-mlx-8bit`. Es adecuado porque la cuantizacion 8-bit reduce el peso a 56,67 GiB, dentro del presupuesto de un Mac Studio de 96 GB o superior.
- Investigacion en alineacion y seguridad: al responder sin rechazos de seguridad, el modelo sirve como sujeto de pruebas para estudiar la eficacia de filtros externos y sistemas de moderacion de aplicaciones.
- Generacion creativa y escritura asistida: el ejemplo de la model card ("Write a four-line scene in which a ferry arrives too early") muestra el uso como generador creativo multilingue (ingles, aleman, ruso, chino), util para guiones y narracion donde los rechazos de capa estorban.
- Prototipado multimodal: al mantener intacto el procesador `Qwen4Processor` con pipeline `image-text-to-text`, sirve para experimentar con descripcion de imagen, VQA y dialogos sobre imagenes en local sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye SHA-256 de todos los ficheros y remite a los 16 benchmarks BF16 del modelo base; util para medir la perdida de calidad introducida por la cuantizacion 8-bit frente al BF16.
- Chat conversacional orientado a desarrolladores: la plantilla de chat (`chat_template.jinja`) y la tokenizacion compatible permiten integrarlo en aplicaciones conversacionales propias sin reentrenamiento.
- Despliegue de API tokenizada gestionada por el autor: la model card ofrece la posibilidad de consumir el modelo a traves de la API de pago de nokeep (`nokeep.ai/qwen4-35b-private-uncensored-api`), util si no se dispone de hardware Apple con 96 GB.

## Benchmarks y rendimiento

La model card del fichero cuantizado no publica cifras de benchmarks propias; remite a la ficha del modelo base BF16 (`nokeepai/Qwen4-35B-A3B-Unbound`) para "los 16 benchmarks BF16 emparejados, tablas de chat en 10 idiomas y el desglose por categoria de `unboundBench v3`". No se han publicado resultados de benchmarks en la informacion disponible para esta version MLX-8bit.

## Requisitos de hardware

- VRAM equivalente: 56,67 GiB de pesos en 8-bit sobre memoria unificada de Apple Silicon (no es VRAM dedicada DE GPU, sino memoria unificada del sistema).
- Recomendacion del autor: Macs con 96 GB o mas de memoria unificada (la propia model card indica "96 GB+ unified memory").
- GPU compatibles: Apple Silicon con memoria unificada >= 96 GB. No se detallan modelos concretos de AMD, NVIDIA ni AMD Radeon.
- Cabida en GPU consumer: no aplica; el repositorio esta disenado para MLX en Apple Silicon, no para CUDA/ROCm. En una Mac de 96 GB cabe con margen para contexto y KV cache.
- Opciones de despliegue: `mlx-vlm` (verificado en vivo con 3/3 en ingles, aleman y ruso), y por extension del formato `mlx_lm`; no se menciona vLLM, llama.cpp, Ollama, TGI ni TensorRT-LLM.
- Latencia y throughput: no disponibles; la model card no reporta tokens por segundo.
- Nota: dimensiones reales de los shards en el repo: 12 shards de 2,21 a 5,00 GiB cada uno + `model-mtp.safetensors` de 870,4 MiB + tokenizers y configs.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de la misma familia Qwen4 ni de la misma combinacion (MoE multimodal + uncensored + MLX 8-bit) con datos suficientes para construir una tabla. Se recomienda emplear la ficha del modelo base BF16 y los benchmarks `unboundBench v3` como referencia; no se dispone de cifras para comparar con alternativas como Qwen3-30B-A3B o similares.

## Limitaciones y advertencias

- El modelo "sigue instrucciones daninas": la propia model card advierte de que `Qwen4-35B-A3B-Unbound v2.0` responde a indicaciones sensibles o daninas sin rechazos de seguridad por capas. Es imprescindible mantener moderacion independiente y comprobaciones de aprobacion en la aplicacion antes de exponerlo a usuarios finales o de conectarle herramientas.
- Se recomienda verificar aptitudes de razonamiento y codigo en la version 8-bit frente al BF16 de base; la ficha no proporciona comparativa de degradacion por cuantizacion.
- Idioma y contexto: los idiomas declarados son ingles, chino y "multilingual"; no se documentan idiomas ibericos ni el impacto en ellos. La longitud de contexto no esta publicada.
- Sesgos: no se documentan analisis de sesgos en la model card; la naturaleza "uncensored" y el corpus de entrenamiento no detallado implican riesgos elevados de sesgos de contenido sensible.
- Licencia: Apache 2.0, pero la model card exige conservar el fichero NOTICE conforme a la seccion 4(d) de Apache 2.0. El uso comercial y el alojamiento de APIs se permiten explicitamente, aunque el autor agradece la atribucion ("Qwen4-35B-A3B-Unbound v2.0 by nokeep").
- Hardware: el modelo no puede ejecutarse en GPUs con CUDA sin conversion adicional; el repositorio esta en formato MLX (no GGUF, no safetensors estandar de Hugging Face que sirva directamente para `transformers`), y el pipeline `image-text-to-text` requiere `mlx-vlm`.
- Advertencia de seguridad vigente en la propia model card: la variante cuantizada ha sido verificada en vivo solo en 3 pruebas (ingles, aleman y ruso) y no se han publicado resultados de benchmarks de esta version.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio del autor: https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=q4_unbound_v2
- API gestionada del modelo: https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- X (nokeepai): https://x.com/nokeepai
- X (nikshepsvn): https://x.com/nikshepsvn
- X (mad3man0): https://x.com/mad3man0
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
- Perfil de Hugging Face del autor: https://huggingface.co/nokeepai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
