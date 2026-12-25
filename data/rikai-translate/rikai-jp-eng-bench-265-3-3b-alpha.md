# rikai-translate/rikai-jp-eng-Bench-265-3.3B-alpha

## Resumen

Rikai jp<->eng Bench 265 3.3B alpha es un modelo de traduccion bidireccional japones-ingles desarrollado por rikai-translate, afinado a partir de cyberagent/CAT-Translate-3.3b. Su objetivo es ofrecer traduccion de calidad competitiva con CAT-Translate-7B en menos de la mitad de parametros, con especial enfasis en ejecucion local y sin conexion (on-device).

El modelo emplea una arquitectura tipo Llama con enmascarado prefix-LM para traduccion, con 3.355.609.600 parametros en 3.3B. Se distribuye en fp16 (safetensors), cuantizaciones MLX de 4 y 8 bits, y GGUF Q8_0 y Q4_K_M, de modo que la variante 4-bit ocupa 2.1 GB y puede ejecutarse en llama.cpp, MLX y transformers. Esta bajo licencia MIT.

Su relevancia actual radica en que combina calidad de traduccion cercana a modelos mas grandes (73.4/100 en un juez LLM ciego, empatando con CAT-Translate-7B) con un tamano reducido y licencia permisiva, lo que facilita el despliegue en portatiles sencillos, Apple Silicon y entornos con GPU de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con prefix-LM (enmascarado de prefijo) para traduccion |
| Parametros totales | 3.355.609.600 (3.3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16; MLX 8-bit affine (grupo 64), MLX 4-bit affine (grupo 64); GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16), MLX, GGUF |

## Arquitectura y entrenamiento

El modelo parte de cyberagent/CAT-Translate-3.3b mediante fine-tuning. Es un transformer decoder-only de tipo Llama adaptado a traduccion bidireccional con una tecnica de prefix-LM: el prompt del traductor se marca con una mascara de prefijo para que la atencion del modelo quede condicionada por la direccion e instrucciones de traduccion. Segun la model card, el modelo se decodifica con esa mascara de prefijo.

El entrenamiento incluyo datos de 26 dominios que cubren conversacion empresarial, interpretacion judicial, medicina (EJMMT), articulos y frases de FLORES-200, WMT23, WMT24++, Tatoeba, NTREX-128 y manga OpenMantra. El conjunto de evaluacion de 1.550 elementos con referencias humanas se cribo contra el entrenamiento mediante shingles de 12 caracteres, evitando contaminacion. Ademas, el autor indica que el modelo se entreno con un juez LLM (Claude Sonnet 5.5), lo que explica la buena puntuacion en esa metrica de evaluacion.

## Capacidades

- Traduccion bidireccional japones -> ingles e ingles -> japones, incluyendo documentos completos y lineas sueltas.
- Adaptacion a multiples dominios: empresarial, legal, medico, tecnico, manga, noticias, comercio electronico y redes sociales.
- Decodificacion con mascara de prefix-LM para controlar la direccion de la traduccion.
- Ejecucion offline en dispositivos locales mediante llama.cpp, MLX y transformers.
- Uso conversacional segun las etiquetas del modelo (chat template de tipo conversacional).
- Compatibilidad con text-generation-inference y endpoints (segun etiquetas del Hub).
- No se mencionan capacidades de codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Traduccion de documentacion en tiempo real sin conexion: el modelo puede ejecutarse en un portatil con quantizacion de 4 bits (2.1 GB) para traducir documentos japoneses e ingleses en entornos sin acceso a la red.
- Subtitulado y localizacion de contenido audiovisual: el soporte de documentos completos y de dominios como noticias, discursos y redes sociales permite traducir lineas de guion o subtitulos con contexto local.
- Atencion al cliente bilingue japones-ingles: con la variante conversacional y el entrenamiento en dialogo empresarial, puede procesar conversaciones multi-turno entre clientes y agentes.
- Traduccion de documentos medicos y legales: los datos de EJMMT y interpretacion judicial indican capacidad en registros formales; util para hospitales, despachos y organismos publicos con requisitos de privacidad (procesamiento local).
- Preservacion y traduccion de manga: el dominio OpenMantra manga pages sugiere utilidad en editoriales y proyectos de fansubbing que trabajan linea a linea.
- Aplicaciones moviles y embebidas: con 4-bit MLX de 1.9 GB o GGUF Q4_K_M de 2.1 GB, puede integrarse en aplicaciones de traduccion offline en dispositivos Apple o de gama media.
- Procesamiento por lotes de corpus en investigacion: usando safetensors fp16 en GPU para traducir grandes corpus japones-ingles con licencia MIT, sin restricciones comerciales.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Metrica | rikai 3.3B alpha | rikai 1.4B | rikai 0.8B | CAT-0.8B | CAT-1.4B | CAT-3.3B-beta | CAT-3.3B | CAT-7B |
|---|---|---|---|---|---|---|---|---|
| 26-domain gate, CometKiwi (sube) | 0.8458 | 0.8425 | 0.8384 | 0.8304 | 0.8353 | 0.8420 | 0.8430 | 0.8430 |
| 26-domain gate, MetricX-24-QE error (baja) | 2.67 | 2.75 | 2.85 | 3.29 | 3.04 | 2.89 | 2.76 | 2.78 |
| 26-domain gate, MetricX-24 error (baja) | 3.00 | 3.16 | 3.34 | 3.83 | 3.51 | 3.31 | 3.14 | 3.14 |
| 26-domain gate, COMET-22 (sube) | 0.8671 | 0.8632 | 0.8568 | 0.8455 | 0.8513 | 0.8582 | 0.8616 | 0.8645 |
| 26-domain gate, BLEU (sube) | 24.66 | 23.88 | 22.02 | 21.13 | 19.41 | 23.14 | 23.22 | 26.07 |
| 26-domain gate, chrF++ (sube) | 39.48 | 38.33 | 36.88 | 35.62 | 35.31 | 38.06 | 38.31 | 40.17 |
| Blind 500, CometKiwi (sube) | 0.8063 | 0.8081 | 0.8020 | 0.7944 | 0.7992 | 0.8064 | 0.8046 | 0.8061 |
| Blind 500, MetricX-24-QE (1 - err/25, sube) | 0.8715 | 0.8684 | 0.8586 | 0.8391 | 0.8493 | 0.8562 | 0.8604 | 0.8663 |
| Blind 500 en->ja, MetricX-24-QE (sube) | 0.8482 | 0.8475 | 0.8436 | 0.8101 | 0.8279 | 0.8286 | 0.8428 | 0.8503 |
| LLM judge (Sonnet 5.5), 0-100 (sube) | 73.4 | 66.9 | 60.3 | 58.5 | 60.6 | 70.4 | 71.6 | 73.4 |
| LLM judge, % errores criticos (baja) | 2.0% | 3.8% | 6.2% | 7.4% | 7.8% | 3.2% | 2.0% | 1.4% |
| Velocidad de decodificacion, tok/s (M4 Pro, 8-bit MLX, sube) | 61 | 147 | 217 | 218 | 146 | 61 | 61 | 28 |

Notas: el conjunto "26-domain gate" consta de 1.550 elementos con referencias humanas (820 ja->en y 730 en->ja). El blind 500 es un conjunto de 500 elementos ciegos (350 ja->en, 150 en->ja) evaluado por un juez LLM. En el conjunto ciego 500, CometKiwi de rikai 3.3B alpha (0.8063) es ligeramente inferior al de rikai 1.4B (0.8081). En BLEU y chrF++, CAT-7B supera a rikai 3.3B alpha.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6.7 GB en fp16; ~3.6 GB en Q8_0/MLX 8-bit; ~2.1 GB en Q4_K_M/MLX 4-bit (~1.9 GB).
- GPU recomendadas: A100, H100 o RTX 4090 para fp16 en produccion; GPU de 8 GB o Apple Silicon para cuantizaciones.
- Cabe en GPU de consumo: si, en RTX 3060/4060 de 8 GB o superiores con cuantizacion; tambien en Apple Silicon con MLX.
- Opciones de despliegue: llama.cpp (GGUF Q8_0/Q4_K_M), MLX (Apple Silicon), transformers (safetensors), text-generation-inference y endpoints compatibles del Hub.
- Latencia y throughput estimados: 61 tok/s en M4 Pro con decodificacion MLX 8-bit; throughput para GPU no disponible. La model card indica que la decodificacion es 2,2 veces mas rapida que CAT-Translate-7B (28 tok/s frente a 61 tok/s en M4 Pro).

## Comparativa con modelos similares

| Modelo | Parametros | Formato principal | Licencia | Idiomas | Juez LLM (0-100) | Notas |
|---|---|---|---|---|---|---|
| rikai 3.3B alpha | 3.3B | safetensors/MLX/GGUF | MIT | ja, en | 73.4 | Mejor puntuacion a su tamano; 61 tok/s en M4 Pro |
| CAT-Translate-3.3B | 3.3B | no disponible | no disponible | ja, en | 71.6 | Mismo tamano, 2,2 veces mas lento en M4 Pro |
| CAT-Translate-7B | ~7B | no disponible | no disponible | ja, en | 73.4 | Mejores BLEU/chrF++; 28 tok/s en M4 Pro |
| rikai 1.4B | 1.4B | safetensors/MLX/GGUF | MIT | ja, en | 66.9 | 147 tok/s en M4 Pro |
| rikai 0.8B | 0.8B | safetensors/MLX/GGUF | MIT | ja, en | 60.3 | 217 tok/s en M4 Pro |

## Limitaciones y advertencias

- El identificador incluye "alpha", lo que sugiere version preliminary; se recomienda validar en produccion antes de adoptar.
- Solo soporta japones e ingles; no hay capacidades multilingues adicionales.
- Exclusiones de contexto por tamano de documento o limite de tokens no documentadas: la longitud de contexto no esta publicada.
- Riesgo de alucinacion propio de modelos de traduccion: el 2,0% de traducciones tienen errores criticos segun el juez LLM, con 1,4% para CAT-7B, ligeramente mejor.
- En BLEU y chrF++ frente a CAT-7B hay una pequena brecha a favor de este ultimo (24,66 frente a 26,07 en BLEU; 39,48 frente a 40,17 en chrF++).
- Sesgos: no se detallan sesgos concretos en la model card; el juez LLM empleado para el entrenamiento puede introducir sesgos en la evaluacion.
- Licencia MIT permite uso comercial sin restricciones, aunque se debe conservar el aviso de copyright.
- Requiere usar la mascara de prefix-LM y el prompt recomendado para reproducir los resultados; otros prompts pueden degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-3.3B-alpha
- Resultados por dominio: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-3.3B-alpha/blob/main/per_domain_results.md
- Variante 1.4B: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-1.4B
- Variante 0.8B: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-0.8B
- Modelo base: https://huggingface.co/cyberagent/CAT-Translate-3.3b
- Paper referenciado en etiquetas: arXiv:2606.21413
