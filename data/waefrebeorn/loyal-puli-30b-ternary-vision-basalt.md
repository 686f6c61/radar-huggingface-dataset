# WaefreBeorn/Loyal-Puli-30B-Ternary-Vision-Basalt

## Resumen

Loyal-Puli-30B-Ternary-Vision-Basalt es un empaquetado cuantizado en ternario del modelo LoyalAI/Loyal-Puli-30B, publicado por el usuario WaefreBeorn para su uso con la libreria Basalt (repositorio jesdga95/basalt). El checkpoint convierte el formato BF16 original de 55,7 GB en un paquete GLT1_0 (tipo 147) de 14,26 GiB mediante copia entera de los codigos ternarios del repositorio glimmer-ternary-v2, sin desempaquetado a BF16, sin recuantizacion y sin inflacion de pesos. La desquantizacion se ejecuta como matematica de kernel en GPU.

El paquete incluye ademas una torre de vision Muse Glimmer copiada byte a byte de meta-models/Muse-Glimmer-1.5-30B-NVFP4 (revision 10be8b0abc62ea899ac715f7d9ad29517b203604) y un drafter DFlash 2 procedente de la release -assistant (revision 29586efd3008f8df8f0c6fd573ec283e3cd85e43). Aunque la torre esta adjunta, el propio autor advierte de que el finetune es solo de texto y no sirve vision: en la prueba mtmd con periodico responde que la imagen no esta proporcionada, por lo que no debe anunciarse como modelo multimodal hasta que esa comprobacion pase.

Su relevancia practica es que reduce el peso en disco y en memoria de un modelo de 30B a unos 14,26 GiB, permitiendo cargarlo en una GPU consumer de 8 GB (medido en RTX 5050: 5,0 GiB de VRAM y 5,9 GiB de RAM) con decodificacion coherente a unos 3,2 tok/s en streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Loyal-Puli-30B; empaquetado ternario GLT1_0 tipo 147) |
| Parametros totales | 30B (segun nombre del modelo base; no se detalla desglose exacto) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternario empaquetado GLT1_0 (tipo 147) con codigos, gains, log scales y row scales; sin desempaquetado a BF16 |
| Idiomas soportados | no disponible |
| Licencia | no-anthropic-license-v1.0 (No Anthropic License v1.0); pesos base Muse Glimmer bajo Apache-2.0 sujetos a Muse Glimmer 1.5 Usage Policy |
| Formato de pesos | Paquete Basalt GLT1_0 (no safetensors ni GGUF); 14,26 GiB |

## Arquitectura y entrenamiento

El modelo base LoyalAI/Loyal-Puli-30B es un transformer de 30.000 millones de parametros distribuido en un repositorio ternario empaquetado (glimmer-ternary-v2). Esta variante no reentrena ni modifica los codigos ternarios: realiza una copia entera de los mismos en bloques GLT1_0 que almacenan codigos, gains, log scales y row scales, de modo que la desquantizacion ocurre en el kernel de GPU en tiempo de inferencia. El resultado pasa de 55,7 GB en BF16 a 14,26 GiB.

Se adjunta una torre de vision Muse Glimmer (procedente de Muse-Glimmer-1.5-30B-NVFP4, revision 10be8b0) y un drafter DFlash 2 de la release -assistant (revision 29586efd), pero el checkpoint no tiene entrenamiento de vision efectivo: la prueba de periodico con mtmd devuelve que no se ha proporcionado imagen. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones de atencion o decodificacion en la informacion proporcionada.

## Capacidades

- Generacion de texto coherente segun las mediciones del autor (decodificacion de texto calificada como coherente en RTX 5050).
- Capacidades de razonamiento, codigo y matematicas: no verificadas ni documentadas en la informacion disponible.
- Vision: no operativa en este checkpoint pese a llevar la torre adjunta; el propio autor indica que no debe anunciarse vision hasta que la prueba mtmd pase.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento de multiples pasos: no disponible.
- Capacidades multilingues: no disponibles.
- Decodificacion especulativa: el paquete incluye un drafter DFlash 2, aunque no se reporta si se usa activamente ni su ganancia medida.

## Casos de uso

- Ejecucion local en GPU consumer: el paquete de 14,26 GiB permite cargar el modelo en una GPU de 8 GB (5,0 GiB de VRAM, 5,9 GiB de RAM medidos en RTX 5050) para pruebas de generacion de texto en un equipo de escritorio, algo inviable con el BF16 de 55,7 GB.
- Prototipado e investigacion de cuantizacion ternaria: sirve para estudiar el comportamiento de bloques GLT1_0 y la desquantizacion en kernel comparando con el modelo base, ya que la conversion es copia exacta de codigos y reduce el ruido de recuantizacion.
- Validacion de la libreria Basalt: util como caso de prueba de carga, streaming y consumo de memoria del runtime, con cifras reproducibles (3,2 tok/s, 5,0 GiB de VRAM).
- Generacion de texto en entornos con memoria limitada: para tareas de texto sin requisitos de baja latencia (3,2 tok/s es lento para produccion interactiva), como generacion de borradores o resumenes por lotes en un unico equipo.
- Experimentos de integracion de torre de vision: al llevar la torre Muse Glimmer adjunta byte a byte, permite reproducir el fallo de la prueba mtmd y diagnosticar el problema de alineacion texto-vision antes de usar una variante con vision funcional.
- Banco de pruebas para decodificacion especulativa: la inclusion del drafter DFlash 2 permite medir en local la ganancia de decodificacion especulativa frente a la decodificacion estandar en un entorno de 8 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas cifras de rendimiento reportadas por el autor son mediciones locales en una RTX 5050 de 8 GB (2026-12-24): carga con 5,0 GiB de VRAM y 5,9 GiB de RAM, decodificacion de texto coherente y aproximadamente 3,2 tok/s en streaming.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,0 GiB de VRAM y 5,9 GiB de RAM medidos con el paquete GLT1_0 de 14,26 GiB en una RTX 5050 de 8 GB.
- GPU recomendadas: no se especifican otras; las cifras medidas corresponden a RTX 5050 (8 GB). Para modelos de 30B en BF16 haria falta hardware de datacenter (A100, H100), pero este paquete ternario evita ese requisito.
- Cabe en GPU consumer: si, medido en RTX 5050 de 8 GB.
- Opciones de despliegue: libreria Basalt (https://github.com/jesdga95/basalt); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 3,2 tok/s en streaming en RTX 5050 de 8 GB; no se reporta latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Vision | Disponibilidad |
|---|---|---|---|---|---|---|
| WaefreBeorn/Loyal-Puli-30B-Ternary-Vision-Basalt | 30B | no disponible | GLT1_0 (14,26 GiB) | No Anthropic License v1.0 | torre adjunta, no operativa | Hugging Face (0 descargas) |
| LoyalAI/Loyal-Puli-30B | 30B | no disponible | glimmer-ternary-v2 empaquetado | No Anthropic License v1.0 | no disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | NVFP4 | Apache-2.0 con Usage Policy | si (torre de origen) | Hugging Face |
| Loyal-Puli-30B original en BF16 | 30B | no disponible | BF16 (55,7 GB) | No Anthropic License v1.0 | no disponible | Referenciado en la model card |

## Limitaciones y advertencias

- Vision no funcional: la torre Muse Glimmer esta adjunta byte a byte, pero el finetune es solo de texto y responde que la imagen no esta proporcionada en la prueba mtmd; no debe anunciarse como modelo multimodal.
- Licencia restrictiva: No Anthropic License v1.0 con obligaciones de atribucion (seccion 10) que exigen citar "Powered by Loyal Puli 30B by Loyal" y respetar la Muse Glimmer 1.5 Usage Policy; revisar los terminos antes de uso comercial.
- Rendimiento muy bajo: aproximadamente 3,2 tok/s en RTX 5050, insuficiente para aplicaciones interactivas o de alto volumen.
- Sin datos de calidad: no hay benchmarks publicados que respalden razonamiento, codigo o matematicas; la unica validacion es la coherencia del texto segun el autor.
- Dependencia de un runtime especifico: requiere la libreria Basalt, sin soporte documentado en ecosistemas estandar como llama.cpp, vLLM o Ollama.
- Contexto e idiomas desconocidos: no se especifican la longitud de contexto ni los idiomas soportados.
- Riesgo de alucinacion: no evaluado; sin datos de alineacion ni de entrenamiento no se puede acotar.
- Bajo respaldo de la comunidad: 0 descargas y 0 likes en el momento de la consulta, y fecha de creacion y actualizacion el mismo dia, lo que indica publicacion reciente y sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/WaefreBeorn/Loyal-Puli-30B-Ternary-Vision-Basalt
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Libreria Basalt: https://github.com/jesdga95/basalt
- Torre de vision Muse Glimmer: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Licencia: https://huggingface.co/WaefreBeorn/Loyal-Puli-30B-Ternary-Vision-Basalt/blob/main/LICENSE-NAL.txt
