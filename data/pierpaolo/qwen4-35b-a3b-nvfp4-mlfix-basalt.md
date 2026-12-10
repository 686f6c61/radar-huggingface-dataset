# pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-Basalt

## Resumen

Qwen4-35B-A3B-NVFP4-mlfix-Basalt es un empaquetado cuantizado en NVFP4 del modelo Qwen4-35B-A3B de Alibaba, publicado por el usuario pierpaolo en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, sobre el que se ha fusionado el LoRA Multilingual-Fix de LPFchan, un adaptador de rango 37 que suprime las fugas de caracteres chinos simplificados y las mezclas de escrituras en mas de 60 idiomas no ingleses.

El paquete se distribuye en formato `.basalt`, un contenedor de un solo fichero disenado para el motor de inferencia Basalt, que no aplica LoRAs en tiempo de ejecucion. Por ello, el adaptador se ha fusionado directamente en el tensor BF16 `lm_head.weight` y se ha cuantizado una sola vez a `head_i8`, evitando la doble cuantizacion de la cabeza de salida. El resto de secciones del paquete (expertos NVFP4, `dense_i8`, `hc_fp8`, tabla de n-gramas, MTP, drafter DFlash 2 embebido, vision y tokenizer) se mantienen identicas byte a byte respecto al paquete base.

La version actual es la v3.2, publicada el 8 de diciembre de 2026, que corrige el detector `zh_hant` para amortiguar 1.099 tokens que antes se colaban en chino tradicional por variantes arcaicas Kangxi codificadas en Big5/HKSCS. El modelo es relevante porque combina un modelo MoE de ultima generacion con correcciones multilingues sin perdida de capacidades declarada, y se ofrece bajo licencia Apache 2.0 con pesos cuantizados listos para servir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con MTP y drafter DFlash 2 |
| Parametros totales | 35.000 millones (aproximado, segun denominacion Qwen4-35B) |
| Parametros activos | 3.000 millones (aproximado, segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos), `dense_i8`, `head_i8`, `hc_fp8` |
| Idiomas soportados | en, de, fr, it, pl, ru, el, ar, he, ja, ko, zh, th, hi, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (contenedor de un solo fichero para el motor Basalt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. Incluye un modulo MTP (multi-token prediction) y un drafter de decodificacion especulativa DFlash 2 embebido, que acelera la generacion al proponer varios tokens por paso. El paquete tambien incluye pesos de vision y tokenizer, lo que sugiere capacidades multimodales, aunque la model card no detalla la composicion del dataset de entrenamiento del modelo base ni el numero de tokens vistos.

Sobre esa base se ha aplicado el LoRA Multilingual-Fix v3.2 de LPFchan, un adaptador de rango factorizado 37 (17,67 MiB) que actua exclusivamente sobre `output.weight` (`lm_head.weight`) y que no anade latencia en inferencia. Su funcion es amortiguar los logits de tokens que provocan fugas de chino simplificado, mezclas de escrituras y aparicion injustificada de palabras inglesas en lenguas no inglesas. En la version v3.2, el detector `zh_hant` amortigua 1.099 tokens a -4,8125 (1.087 tokens simplificados que Big5/HKSCS codifica como variantes Kangxi arcaicas, mas 12 tokens de kana y shinjitai), manteniendo intacto el uso legitimo de chino tradicional y cantonés. El autor declara que no hay perdida de capacidad en MMLU, GSM8K ni MMLU-Pro. En esta ficha, el LoRA se ha fusionado en el tensor BF16 de la cabeza de salida y se ha cuantizado una unica vez a `head_i8`, preservando el resto de secciones del paquete base sin modificacion.

## Capacidades

- Generacion de texto multilingue en 15 idiomas declarados, con supresion reforzada de fugas de chino simplificado y mezclas de escrituras.
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo y matematicas, con la salvedad de que la model card no aporta benchmarks propios.
- Capacidades multimodales (vision) por la presencia de pesos de vision en el paquete, aunque no se detalla su alcance.
- Decodificacion especulativa mediante MTP y drafter DFlash 2 embebido, orientada a reducir latencia.
- Preservacion de prestamos linguisticos y terminos tecnicos en ingles dentro de textos en otros idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multilingue: el modelo puede gestionar conversaciones en aleman, frances, italiano, arabe, japones o coreano sin las fugas de caracteres chinos que afectaban al modelo base, lo que reduce respuestas corruptas en produccion.
- Traduccion y localizacion de contenido: la correccion del detector `zh_hant` evita que terminos simplificados como `手机` o `网站` aparezcan en textos destinados a Taiwan o Hong Kong, un fallo critico en localizacion profesional.
- Generacion de codigo en pipelines: al conservar las capacidades del modelo base y no degradar MMLU ni GSM8K, puede integrarse en asistentes de programacion y revision automatizada, aunque requiere el motor Basalt.
- Procesamiento de documentos con vision: la presencia de pesos de vision permite extraer y resumir informacion de imagenes o PDF escaneados en entornos multilingues.
- Despliegue en infraestructura con VRAM limitada: la cuantizacion NVFP4 de los expertos reduce el peso del paquete a unos 34,4 GB, lo que facilita servirlo en GPUs de 48 GB o en configuraciones multi-GPU consumer.
- Sistemas de chat para comunidades linguisticas diversas: cubre 15 idiomas con especial cuidado en la separacion entre chino simplificado, tradicional y cantonés, util para plataformas con audiencias de Asia Oriental.
- Investigacion sobre cuantizacion: el paquete documenta con hashes SHA-256 cada seccion y su procedencia, lo que lo convierte en un artefacto reproducible para estudiar el impacto de NVFP4 y de la fusion de LoRAs en la cabeza de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma que el LoRA Multilingual-Fix no provoca perdida de capacidad en MMLU, GSM8K ni MMLU-Pro segun el autor, pero no se aportan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete ocupa 34.396.851.560 bytes (aproximadamente 34,4 GB), por lo que se necesita al menos esa cantidad de VRAM o memoria unificada, mas overhead del motor Basalt y de la cache KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para despliegue comodo; en GPUs de 48 GB el paquete cabe ajustadamente.
- GPUs consumer: una RTX 4090 de 24 GB no puede alojar el paquete completo en VRAM; seria necesario reparto entre varias GPUs o memoria del sistema, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: exclusivamente el motor Basalt, dado que el formato `.basalt` es propietario de ese runtime. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada, aunque la presencia de MTP y del drafter DFlash 2 sugiere optimizacion para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-mlfix-Basalt | 35B totales / 3B activos | no disponible | Apache 2.0 | `.basalt` | Cuantizado NVFP4 con LoRA multilingue fusionado |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin correccion multilingue |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | Apache 2.0 | `.basalt` | Paquete NVFP4 base sin LoRA |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador rango 37 | no aplica | no disponible | safetensors (PEFT) | LoRA de correccion multilingue, requiere runtime con soporte de adaptadores |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento frente a modelos de otros desarrolladores.

## Limitaciones y advertencias

- El formato `.basalt` solo es compatible con el motor Basalt, lo que limita la portabilidad frente a safetensors o GGUF y ata el despliegue a un runtime concreto.
- La correccion multilingue actua solo sobre la cabeza de salida; no corrige sesgos ni errores en las capas internas del modelo base.
- El ajuste del detector `zh_hant` podria amortiguar en exceso tokens validos en contextos muy especificos de chino tradicional o cantonés, aunque el autor afirma que el uso legitimo se mantiene.
- No se han publicado benchmarks independientes del paquete cuantizado; las afirmaciones de ausencia de perdida de capacidad provienen del autor del LoRA.
- Riesgo de alucinacion inherente al modelo base, no mitigado por este empaquetado.
- La model card no detalla la longitud de contexto soportada, lo que dificulta planificar casos de uso con documentos largos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4 y del LoRA de LPFchan antes de un uso comercial.
- El tamano del repositorio (137,6 GB) incluye versiones historicas; el fichero activo es de aproximadamente 34,4 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-Basalt
- Paquete Basalt base: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Writeup y demo interactiva del LoRA: https://lost.plus/qwen4-lora?lang=en
