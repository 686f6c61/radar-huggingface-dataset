# nokeepai/Qwen4-35B-A3B-Unbound-Strata

## Resumen

Qwen4-35B-A3B-Unbound v2.0 (Strata) es una conversion independiente de pesos completos publicada por nokeep labs a partir del checkpoint BF16 verificado de `nokeepai/Qwen4-35B-A3B-Unbound` v2.0, que a su vez deriva del modelo base `Qwen/Qwen4-35B-A3B`. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 20.480.395.008 parametros de pesos en el Hub (34,9 B nominales segun el nombre "35B-A3B", con unos 3 B activos por token) orientado a tareas de imagen-texto-a-texto, con vision, tablas PLE de stock, cabezal MTP para decodificacion especulativa y tokenizador incluidos.

La particularidad del modelo es su ajuste de alineamiento: nokeep labs aplica un pipeline propietario de edicion de pesos y post-entrenamiento que reduce los rechazos por politica de seguridad ("uncensored"), mantenimiento el rendimiento en codigo, tool calling y vision sin coste adicional en tiempo de ejecucion. La release Strata anade un formato propio de cuantizacion en tres niveles (Compact, Balanced, Ultra) mas un modulo MTP, lo que permite desplegarlo en GPUs de 24 GB o en memoria unificada, algo inviable con los 105,87 GiB del BF16 original.

Es relevante ahora porque combina tres factores poco habituales: licencia Apache-2.0 con NOTICE (uso comercial permitido), despliegue en hardware de consumo gracias a las cuantizaciones Strata y una ventana de contexto y capacidades multimodales heredadas del modelo base Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo transformer; nombre de modelo 35B-A3B; vision y MTP incluidos |
| Parametros totales | 20.480.395.008 (pesos de metadatos del Hub); ~34,9 B nominales segun nomenclatura |
| Parametros activos | ~3 B por token (segun la nomenclatura A3B; no se publica desglose oficial) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Strata Compact (10,70 GiB), Balanced (21,08 GiB), Ultra (26,15 GiB); GGUF con imatrix v2.0; FP8; NVFP4; MLX-4bit |
| Idiomas soportados | Ingles, chino y multilingue (la card cita pruebas en ingles, aleman y japones) |
| Licencia | Apache-2.0 con fichero NOTICE (atribucion recomendada en APIs alojadas) |
| Formato de pesos | `.strata` (formato propio), GGUF, safetensors (BF16/FP8/NVFP4), MLX-4bit; tablas PLE en GGUF Q4/Q8_0 |

## Arquitectura y entrenamiento

El modelo es una variante MoE del Qwen4-35B-A3B con 20.480.395.008 parametros en los pesos publicados. Mantiene intactos los componentes del modelo base: torre de vision, tablas PLE (positional language embeddings) en version stock, tokenizador y un cabezal MTP (multi-token prediction) de 357,8 MiB destinado a decodificacion especulativa. La release Strata no reentrena el modelo: convierte directamente los pesos BF16 verificados de `Qwen4-35B-A3B-Unbound` v2.0 a un formato binario de cuantizacion propio, con SHA-256 verificables y sin modificar las tablas PLE ni el tokenizador (la card indica que son bit-exact respecto al stock).

El post-entrenamiento de la linea Unbound lo realiza nokeep labs mediante un pipeline propietario de edicion de pesos y alineamiento; no se publican recetas, datos de entrenamiento ni volumen de tokens. La verificacion en vivo reportada es una prueba de humo 3/3 (ingles, aleman, japones) a 63,6 tok/s con PLE, vision y tokenizador intactos. Los 16 benchmarks matched en BF16 y las tablas de 10 idiomas se remiten a la card del modelo BF16, no a esta.

## Capacidades

- Generacion de texto y razonamiento general, con niveles heredados del Qwen4 base.
- Generacion y edicion de codigo, con soporte de tool calling y function calling (la card del FP8 cita Tool-Eval-Bench 205/218).
- Capacidades multimodales: pipeline `image-text-to-text`, con torre de vision funcional y `Vision.strata` en el paquete MTP.
- Modo de decodificacion especulativa mediante cabezal MTP de 357,8 MiB.
- Soporte multilingue: ingles, chino y cobertura multilingue, con pruebas de humo en aleman y japones.
- Cumplimiento de instrucciones sensibles o daninas sin rechazos por capas de seguridad (rasgo declarado del ajuste Unbound).
- Agentes multi-paso y uso de herramientas: heredado del Qwen4 base, aunque no se aportan evaluaciones especificas en esta card.
- Etiquetas think: la card no menciona si el modo de razonamiento extendido esta activo en esta conversion.

## Casos de uso

- Asistente multimodal de bajo coste: el modelo procesa imagenes junto a texto con la torre de vision intacta y puede responder sobre capturas, diagramas o documentos escaneados en un tier Compact de 10,70 GiB apto para GPUs de 24 GB.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y la verificacion Tool-Eval-Bench 205/218 (formato FP8) permiten integrarlo en agentes que consultan repositorios, ejecutan tests y generan parches.
- Atencion al cliente automatizada multi-turno: la reduccion de rechazos permite gestionar conversaciones con peticiones sensibles sin friccion, aunque exige moderacion adicional propia (ver advertencias).
- Despliegue de APIs alojadas con cuantizacion NVFP4 o FP8 en B200, H100 o RTX 5090: los tamanos de 43,70 GiB (NVFP4) y 56,04 GiB (FP8) caben en una sola GPU de gama alta y la licencia Apache-2.0 permite ofrecer servicio comercial.
- Evaluacion de seguridad y red-teaming: el modelo responde a prompts que otros asistentes rechazan, lo que lo hace util para generar conjuntos de datos adversarios y probar filtros de moderacion antes de exponerlos a produccion.
- Inferencia local en Apple Silicon: la variante MLX-4bit de 30,45 GiB se ejecuta en Mac con 48 GB o mas de memoria unificada, ideal para desarrollo offline con vision incluida.
- Investigacion sobre decodificacion especulativa: el cabezal MTP de 0,35 GiB permite medir el impacto de MTP con los pesos cuantizados Strata sin necesidad de cargar el BF16 de 105,87 GiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card remite los 16 benchmarks matched en BF16 y las tablas de 10 idiomas a la card del modelo base. Como dato de rendimiento en tiempo de ejecucion, la verificacion en vivo de Strata reporta 63,6 tok/s en la prueba de humo 3/3.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,70 GiB (Strata Compact), 21,08 GiB (Balanced), 26,15 GiB (Ultra); GGUF de 23,8 a 55,9 GiB segun cuantizacion; FP8 56,04 GiB; NVFP4 43,70 GiB; MLX-4bit 30,45 GiB; BF16 105,87 GiB.
- GPU recomendadas: 2x H100 80 GB, 1x H200 o B200 para BF16; 1x H100/H200/B200 para FP8; 1x B200, RTX 5090 o RTX PRO 6000 para NVFP4.
- Cabe en GPU de consumo: si, con Strata Compact (10,70 GiB) o Balanced (21,08 GiB) en RTX 4090/5090 de 24 GB; GGUF con offload de PLE a CPU en 24 GB+.
- Opciones de despliegue: vLLM (verificado en FP8 y NVFP4), llama.cpp, runtime Strata propio del autor, Transformers para BF16 y MLX para Apple Silicon.
- Latencia y throughput estimados: 63,6 tok/s en la prueba de humo Strata; no se publica latencia por peticion ni throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2.0 (Strata, este) | 20,48 B en Hub / ~35B-A3B | No disponible | Smoke 63,6 tok/s; Tool-Eval-Bench 205/218 (FP8) | Apache-2.0 + NOTICE | HF (Strata, GGUF, FP8, NVFP4, MLX-4bit, BF16) |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | ~35B-A3B | No disponible | 16 benchmarks matched en BF16 (en su card) | Apache-2.0 + NOTICE | HF, 105,87 GiB |
| Qwen/Qwen4-35B-A3B (stock) | ~35B-A3B | No disponible | No disponible en esta ficha | No disponible | HF |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF | ~35B-A3B | No disponible | 13 Base + 7 Paired quants probados | Apache-2.0 + NOTICE | HF, 23,8-55,9 GiB |

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas o sensibles sin rechazos por capas de seguridad; la propia card advierte de que hay que mantener moderacion independiente y controles de aprobacion antes de exponerlo a usuarios finales o conectar herramientas.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni tasas de alucinacion; en tareas criticas hay que validar las salidas.
- Licencia Apache-2.0 con NOTICE: el uso comercial esta permitido, pero exige conservar el fichero NOTICE (seccion 4(d) de Apache-2.0) y se pide atribucion a "Qwen4-35B-A3B-Unbound v2.0 by nokeep" en APIs alojadas.
- Algoritmos de edicion de pesos y recetas de post-entrenamiento no se publican, por lo que no es auditable como se elimino el comportamiento de rechazo.
- La longitud de contexto no se indica en la informacion disponible; hay que consultar la card del modelo base antes de usarlo en tareas de contexto largo.
- El formato `.strata` es propietario del autor: requiere su runtime o helper de descarga, no es compatible con vLLM o llama.cpp sin conversión previa.
- Las cuantizaciones Compact y Ultra modifican la precision respecto al BF16; no se publican curvas de degradacion por benchmark.
- La release Strata no incluye evaluaciones propias mas alla del smoke test; los datos de calidad deben tomarse de la card BF16.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variante MLX-4bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Sitio del autor: https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=q4_unbound_v2
- API alojada: https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
