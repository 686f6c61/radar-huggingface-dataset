# sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX

## Resumen
NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX es una compilacion MLX para Apple Silicon del modelo Mistral 5 Nano (NemoChonk-95B-A7B), un transformer de mezcla de expertos (MoE) de 95.000 millones de parametros totales con 7.000 millones activos por token. El modelo original lo desarrolla Mistral AI y esta version ha sido podada y cuantizada por el usuario sh0wie combinando REAP (pruning no uniforme de expertos) con cuantizacion MXFP4 nativa de 4 bits y cabecera de decodificacion especulativa MTP.

La relevancia de esta ficha radica en que reduce el modelo de 59,8 GiB en BF16 a 37,8 GiB, permitiendo ejecutarlo en Macs de 48 GB de RAM con una concordancia de tokens del 94,82% frente al modelo completo de 512 expertos. Mantiene los 512 expertos intactos en la cabecera de borrador MTP y aplica un numero adaptativo de expertos por capa (entre 288 y 496 en las 28 capas MoE del tronco, con media de 384). Su contexto declarado llega hasta 512K tokens reales en pruebas de recuperacion multi-aguja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabecera MTP de decodificacion especulativa |
| Parametros totales | 95B (denominacion del modelo base); recuento no verificado en esta ficha |
| Parametros activos | 7B (denominacion A7B del modelo base); 10 expertos activos por token |
| Longitud de contexto | Hasta 512K tokens reales verificados en pruebas de recuperacion multi-aguja (64K a 512K) |
| Tipos de cuantizacion | 4-bit MXFP4 nativo en expertos, 4-bit affine en tronco, Q4 MLX |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors (37,8 GiB de descarga) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 28 capas MoE en el tronco, 512 expertos por capa y 10 expertos activos por token. Esta version aplica poda REAP no uniforme: en lugar de eliminar el mismo numero de expertos en todas las capas, conserva hasta 496 de 512 expertos en las capas iniciales sensibles, poda las capas intermedias hasta 288-352 expertos y deja intactos los 512 expertos de la cabecera MTP de borrador. Los tensores de expertos supervivientes mantienen su cuantizacion MXFP4 nativa sin recuantizar, y el tronco usa cuantizacion affine de 4 bits.

La cabecera MTP (multi-token prediction) actua como borrador para decodificacion especulativa con profundidad 3, manteniendo una aceptacion de 2,40x identica al modelo completo. El modelo requiere el runtime chonkmetal, que lee los recuentos de expertos por capa desde config.json; los runtimes oMLX y mlx-lm esperan un numero uniforme de expertos por capa y no son compatibles con esta variante Flex. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades
- Generacion de texto en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento con modo configurable (reasoning_effort low en los benchmarks).
- Generacion y edicion de codigo: 4/4 en sondas de codigo segun el autor.
- Recuperacion de contexto largo: 12/12 en pruebas multi-aguja entre 64K y 512K tokens reales.
- Decodificacion especulativa MTP con profundidad 3 y aceptacion de 2,40x.
- Soporte multihilo: hasta 8 carriles concurrentes con 290,4 tok/s agregados (36,3 tok/s por carril) en chonkmetal.
- Cache de prefijo multi-turno con tasas de acierto del 99,4% al 99,7% y fork de prefijo GPU zero-copy de 0,32 ms.
- No se menciona soporte explicito de tool calling, function calling, vision, audio ni agentes en la informacion disponible.

## Casos de uso
- Asistente de programacion local en Mac: el modelo mantiene 4/4 en sondas de codigo y alcanza 122,6 tok/s en modo solo coding (135,6 tok/s pico) con chonkmetal en un M4 Max, lo que permite autocompletado y edicion de codigo interactiva sin salir del equipo.
- Procesamiento de repositorios completos: con contexto verificado de 512K tokens reales y 12/12 en recuperacion multi-aguja, puede analizar bases de codigo extensas o documentacion tecnica larga en una sola pasada.
- Servidor multiusuario en Mac de 64 GB o mas: con 4 a 8 carriles concurrentes (259,3 tok/s en 4 carriles, 290,4 tok/s en 8) y cache de prefijo con 99,4-99,7% de acierto, es adecuado para equipos pequenos que comparten un Mac Studio.
- Edicion de codigo asistida: el benchmark de code edit reporta 205,9 tok/s (8,86x AL) en chonkmetal, util para pipelines de revision y refactorizacion automatica.
- Atencion al cliente multilingue: soporta 10 idiomas y contexto largo, permitiendo conversaciones multi-turno con historial extenso y cache de prefijo para reducir latencia en turnos sucesivos.
- Analisis de documentos legales o tecnicos: la ventana de 512K tokens permite ingerir contratos, informes o manuales completos y hacer preguntas sobre ellos con recuperacion exacta verificada.
- Despliegue en Mac de 48 GB: el modelo cabe en ~40,5 GB de RAM con cache KV, lo que habilita inferencia local de un MoE de 95B en hardware de consumo Apple Silicon de gama alta.

## Benchmarks y rendimiento

Rendimiento medido en Apple M4 Max (128 GB, 546 GB/s) con k=10 expertos activos, temperature=0, reasoning_effort=low y cold prefill:

| Runtime | Formato | Solo coding (mediana 4 sondas) | Code edit | 4 carriles | 8 carriles | Cold prefill (3,6K a 28K) |
|---|---|---:|---:|---:|---:|---:|
| chonkmetal (lossless, Metal 3.2 + ANE) | Q4 MLX + MTP-3 | 122,6 tok/s (135,6 pico) | 205,9 tok/s (8,86x AL) | 259,3 tok/s (65,8/carril) | 290,4 tok/s (36,3/carril) | 1.038 a 1.087 tok/s |
| chonkmetal (--turbo) | Q4 MLX + SafeHighK | 138,8 tok/s (153,8 pico) | 210,9 tok/s (8,46x AL) | 246,7 tok/s (62,4/carril) | 308,4 tok/s (38,6/carril) | 1.038 a 1.087 tok/s |
| oMLX v0.8.8 | Q4 MLX + Lightning MTP | 100,7 tok/s (104,0 med5) | 129,7 tok/s (9,46 s) | 118,6 tok/s (32,1/carril) | 171,2 tok/s (23,5/carril) | 622 a 683 tok/s |
| llama.cpp | Q8_0 GGUF + MTP-3 | 57,4 tok/s (2,60x AL) | no disponible | 76,8 tok/s | 100,4 tok/s | ~310 tok/s |

Metricas de calidad frente al modelo completo de 512 expertos:

| Metrica | Valor |
|---|---|
| Concordancia de tokens | 94,82% |
| KL | 0,0193 |
| Sondas de codigo | 4/4 |
| Aceptacion MTP profundidad 3 | 2,40x (igual que el modelo completo) |
| Recuperacion multi-aguja 64K-512K | 12/12 exacta |
| RAM total en 523.321 tokens | 63,0 GB |

## Requisitos de hardware
- VRAM/RAM estimada: ~40,5 GB con cache KV en Mac de 48 GB; 63,0 GB totales para 523.321 tokens de contexto.
- GPU recomendadas: Apple Silicon con Metal 3.2 y ANE (referencia medida en M4 Max de 128 GB y 546 GB/s); requiere Mac de 48 GB minimo y 64 GB o mas para margen amplio.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 48 GB o mas; no esta disenado para GPU NVIDIA.
- Opciones de despliegue: chonkmetal (runtime requerido, lee expertos por capa desde config.json), hmlx para cambio de modelo. oMLX y mlx-lm no son compatibles con esta variante Flex; para esos runtimes existen las variantes uniformes REAP-448 y REAP-384.
- Latencia y throughput: 122,6 tok/s en solo coding, 205,9 tok/s en code edit, 1.038-1.087 tok/s en cold prefill (chonkmetal lossless en M4 Max).
- Pesos activos por token: ~3,6 GB en Q4 MLX (10 expertos activos).

## Comparativa con modelos similares

| Build | Tamano | Mac minimo | Concordancia vs stock | Coding | Runtimes |
|---|---:|---:|---:|---:|---|
| Full 512 (sin podar) | 49,0 GiB | 64 GB | 100,0% | 4/4 | oMLX, mlx-lm, chonkmetal |
| REAP-448 | 43,2 GiB | 64 GB | 94,8% | 4/4 | oMLX, mlx-lm, chonkmetal |
| REAP-384 | 37,4 GiB | 48 GB | 92,3% | 3/4 | oMLX, mlx-lm, chonkmetal |
| REAP-384-Flex (esta ficha) | 37,8 GiB | 48 GB | 94,8% | 4/4 | chonkmetal |

REAP-384-Flex iguala la concordancia de REAP-448 (94,8%) con 5,4 GiB menos, a costa de requerir chonkmetal en lugar de oMLX o mlx-lm. Frente a REAP-384 uniforme gana 0,4 GiB de tamano pero mejora la concordancia del 92,3% al 94,8% y las sondas de codigo de 3/4 a 4/4.

## Limitaciones y advertencias
- Requiere chonkmetal: oMLX y mlx-lm no leen recuentos de expertos no uniformes por capa y fallaran con esta variante.
- Exclusivo de Apple Silicon: los pesos en formato MLX no se ejecutan en GPU NVIDIA ni en CPU x86 sin conversion.
- La poda introduce perdida de calidad: 94,82% de concordancia de tokens y KL 0,0193 frente al modelo completo; no es equivalente al modelo sin podar.
- El modo --turbo de chonkmetal aproxima el borrador y sacrifica precision a cambio de velocidad; el modo por defecto es lossless.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de sesgo en la informacion disponible.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar en produccion.
- El recuento de parametros (95B totales, 7B activos) procede de la denominacion del modelo base y no ha sido verificado en esta ficha.
- No se dispone de informacion sobre soporte de tool calling, agentes o capacidades multimodales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime chonkmetal: https://github.com/eyaltoledano/chonkmetal
- Variante uniforme REAP-448: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q4-MXFP4-MTP-MLX
- Variante uniforme REAP-384: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX
- Build completo sin podar: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Coleccion Mistral 5 Nano: https://huggingface.co/collections/sh0wie/mistral-5-nano-nemochonk-95b-native-mxfp4-mtp-6b24ddad89bc211c33749056
