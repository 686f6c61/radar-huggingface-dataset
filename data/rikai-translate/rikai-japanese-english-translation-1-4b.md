# rikai-translate/Rikai-Japanese-English-Translation-1.4B

## Resumen

Rikai Japanese-English Translation 1.4B es un modelo de traduccion bidireccional japones-ingles desarrollado por rikai-translate, obtenido mediante fine-tuning de cyberagent/CAT-Translate-1.4b. Con 1.407.538.944 parametros, esta disenado para ejecutarse completamente offline en dispositivos locales, con variantes cuantizadas que van desde 763 MB (MLX 4-bit) hasta aproximadamente 2,8 GB en fp16. Su propuesta principal es ofrecer calidad de traduccion competitiva con modelos mas grandes (hasta 3,3B y 7B) a una fraccion del coste computacional.

El modelo emplea una arquitectura prefix-LM sobre base Llama, lo que permite aprovechar el precondicionamiento de prefijos para tareas de traduccion sin necesidad de un decoder separado. Segun la evaluacion del autor, iguala o supera a CAT-Translate-3.3B en la mayoria de metricas automaticas (CometKiwi, MetricX-24, COMET-22, BLEU, chrF++) con una velocidad de decodificacion 2,4 veces mayor, y obtiene 66,9 sobre 100 en una evaluacion ciega con juez LLM (Claude Sonnet 5.5), frente a 60,6 de CAT-Translate-1.4B y 63,7 de TranslateGemma-4B.

Su relevancia actual radica en la combinacion de licencia MIT, soporte multiformato (safetensors, GGUF, MLX) y un rendimiento por parametro destacado en un nicho concreto (traduccion ja-en) donde los modelos grandes suelen ser inviables en entornos locales o con restricciones de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Prefix-LM basada en Llama (fine-tuning de cyberagent/CAT-Translate-1.4b) |
| Parametros totales | 1.407.538.944 (aproximadamente 1,4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (safetensors), GGUF Q8_0 y Q4_K_M, MLX 8-bit affine (group size 64), MLX 4-bit affine (group size 64) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de cyberagent/CAT-Translate-1.4b, un modelo de traduccion basado en Llama, y se somete a un fine-tuning adicional por parte de rikai-translate. La etiqueta `prefix-lm` indica que el modelo utiliza un esquema de prefix-LM, en el que la secuencia fuente actua como prefijo condicionante y la generacion se realiza sobre la parte objetivo. En la evaluacion se menciona explicitamente que el modelo se decodifica con una mascara de prefijo ("prefix mask"), lo que confirma el uso de este mecanismo en inferencia.

El autor indica que el modelo fue entrenado tambien con un juez LLM (Claude Sonnet 5.5), lo que sugiere un proceso de optimizacion o filtrado guiado por evaluacion automatica. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO. Si se detalla que los datos de entrenamiento fueron cribados contra el conjunto de evaluacion mediante shingles de 12 caracteres para evitar contaminacion.

## Capacidades

- Traduccion bidireccional japones-ingles (ja→en y en→ja) en modo offline.
- Generacion de texto condicionada por prefijo (prefix-LM), orientada a tareas de traduccion.
- Ejecucion en multiples runtimes: transformers, llama.cpp (via GGUF) y MLX (Apple Silicon).
- Capacidad conversacional segun los tags del Hub (`conversational`).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion de documentos confidenciales en local: el modelo puede traducir contratos, informes medicos o textos legales sin enviar datos a servicios en la nube, gracias a que funciona completamente offline con pesos de 931 MB en Q4_K_M.
- Traduccion en dispositivos de borde: con la variante MLX 4-bit de 763 MB, puede integrarse en aplicaciones de escritorio o moviles Apple Silicon para traduccion en tiempo real de correos, mensajes o interfaces.
- Localizacion de contenido web y e-commerce: los benchmarks del autor incluyen dominios de anuncios, e-commerce, noticias y resenas de usuarios (WMT23), lo que respalda su uso en pipelines de localizacion de fichas de producto y resenas.
- Traduccion de dialogo empresarial y atencion al cliente: el conjunto de evaluacion BSD business dialogue sugiere buen comportamiento en conversaciones multi-turno de negocio, adecuado para chats de soporte ja-en.
- Traduccion de manga y contenido editorial: la evaluacion incluye OpenMantra manga pages y WMT24++ parrafos literarios, lo que indica cierta robustez en texto creativo y dialogos informales.
- Interpretacion judicial y medica: los conjuntos court interpreting y EJMMT medical forman parte de la evaluacion, por lo que el modelo es candidato para asistencia en traduccion de alta sensibilidad donde la privacidad es critica.
- Procesamiento por lotes en servidores modestos: con 147 tok/s en un M4 Pro (8-bit MLX), puede servir volumenes medios de traduccion en una sola GPU consumer o incluso en CPU con llama.cpp.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion publicada por el autor en la model card. La "26-domain gate" comprende 1.550 items con referencias humanas en 26 conjuntos (820 ja→en, 730 en→ja). El conjunto "Blind 500" es una evaluacion ciega de 500 items (350 ja→en, 150 en→ja) puntuada por Claude Sonnet 5.5.

| Metrica | Rikai 1.4B | Rikai 0.8B | CAT-0.8B | CAT-1.4B | CAT-3.3B-β | CAT-3.3B | CAT-7B |
|---|---|---|---|---|---|---|---|
| 26-domain gate, CometKiwi ↑ | 0,8425 | 0,8384 | 0,8304 | 0,8353 | 0,8420 | 0,8430 | 0,8430 |
| 26-domain gate, MetricX-24-QE error ↓ | 2,75 | 2,85 | 3,29 | 3,04 | 2,89 | 2,76 | 2,78 |
| 26-domain gate, MetricX-24 error ↓ | 3,16 | 3,34 | 3,83 | 3,51 | 3,31 | 3,14 | 3,14 |
| 26-domain gate, COMET-22 ↑ | 0,8632 | 0,8568 | 0,8455 | 0,8513 | 0,8582 | 0,8616 | 0,8645 |
| 26-domain gate, BLEU ↑ | 23,88 | 22,02 | 21,13 | 19,41 | 23,14 | 23,22 | 26,07 |
| 26-domain gate, chrF++ ↑ | 38,33 | 36,88 | 35,62 | 35,31 | 38,06 | 38,31 | 40,17 |
| Blind 500, CometKiwi ↑ | 0,8081 | 0,8020 | 0,7944 | 0,7992 | 0,8064 | 0,8046 | 0,8061 |
| Blind 500, MetricX-24-QE (1 − err/25) ↑ | 0,8684 | 0,8586 | 0,8391 | 0,8493 | 0,8562 | 0,8604 | 0,8663 |
| Blind 500 en→ja, MetricX-24-QE ↑ | 0,8475 | 0,8436 | 0,8101 | 0,8279 | 0,8286 | 0,8428 | 0,8503 |
| LLM judge (Sonnet 5.5), 0–100 ↑ | 66,9 | 60,3 | 58,5 | 60,6 | 70,4 | 71,6 | 73,4 |
| LLM judge, errores criticos ↓ | 3,8% | 6,2% | 7,4% | 7,8% | 3,2% | 2,0% | 1,4% |
| Velocidad decodificacion, tok/s (M4 Pro, 8-bit MLX) ↑ | 147 | 217 | 218 | 146 | 61 | 61 | 28 |

Observaciones: Rikai 1.4B lidera todas las metricas automaticas de la 26-domain gate frente a CAT-Translate-1.4B y CAT-0.8B, y empata o supera a CAT-3.3B en CometKiwi, MetricX-24-QE y COMET-22. En el juez LLM queda por debajo de CAT-3.3B (70,4) y CAT-7B (73,4), pero con una tasa de errores criticos del 3,8%, inferior a la de CAT-1.4B (7,8%). El autor tambien reporta una comparacion con TranslateGemma-4B (63,7 en el juez LLM), aunque no se incluye en la tabla principal.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB en fp16, 1,5 GB en GGUF Q8_0 o MLX 8-bit, y 931 MB en GGUF Q4_K_M o 763 MB en MLX 4-bit.
- GPU recomendadas: el modelo cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin necesidad de sharding. Tambien funciona en Apple Silicon via MLX.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; en cuantizacion 4-bit incluso en GPUs integradas o dispositivos con 1 GB de memoria dedicada.
- Opciones de despliegue: transformers, llama.cpp (GGUF Q8_0 / Q4_K_M), MLX (8-bit y 4-bit), text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: 147 tok/s en decodificacion con MLX 8-bit en un Apple M4 Pro, segun el autor. No se publican datos de latencia ni throughput en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (juez LLM, 0–100) | Licencia | Formatos |
|---|---|---|---|---|---|
| Rikai Japanese-English Translation 1.4B | 1,4B | No disponible | 66,9 | MIT | safetensors, GGUF, MLX |
| CAT-Translate-1.4B | 1,4B | No disponible | 60,6 | No disponible | No disponible |
| CAT-Translate-3.3B | 3,3B | No disponible | 71,6 | No disponible | No disponible |
| TranslateGemma-4B | 4B | No disponible | 63,7 | No disponible | No disponible |
| Rikai Japanese-English Translation 0.8B | 0,8B | No disponible | 60,3 | MIT | safetensors, GGUF, MLX |

Rikai 1.4B se posiciona como la mejor opcion por parametro en traduccion ja-en segun las metricas del autor: supera a CAT-Translate-1.4B y a TranslateGemma-4B en el juez LLM pese a tener menos parametros que este ultimo, y se acerca a CAT-Translate-3.3B en metricas automaticas con menos de la mitad de parametros y 2,4 veces mas velocidad de decodificacion.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado sobre datos de dominios concretos (negocio, medico, judicial, manga, noticias), puede mostrar sesgo hacia esos registros.
- Riesgo de alucinacion: el juez LLM reporta un 3,8% de traducciones con errores criticos en el conjunto ciego de 500 items, lo que implica que aproximadamente 1 de cada 26 traducciones contiene un error grave.
- Limitaciones de contexto o idioma: solo soporta japones e ingles; no se especifica la longitud maxima de contexto, lo que supone un riesgo para documentos largos sin validacion previa.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, modificacion y redistribucion, con la obligacion de incluir el aviso de copyright.
- Caveats para produccion: las metricas de evaluacion son autoinformadas por el autor y el juez LLM es Claude Sonnet 5.5, no evaluacion humana independiente; el modelo base CAT-Translate-1.4b tiene licencia no disponible en la informacion proporcionada, lo que conviene verificar antes de un despliegue comercial; el rendimiento en dominios fuera de los 26 conjuntos evaluados no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/rikai-translate/Rikai-Japanese-English-Translation-1.4B
- Repositorio de la familia Rikai Bench 265 1.4B: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-1.4B
- Variante 0.8B: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-0.8B
- Variante 3.3B alpha: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-3.3B-alpha
- Resultados por dominio: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-1.4B/blob/main/per_domain_results.md
- Modelo base: https://huggingface.co/cyberagent/CAT-Translate-1.4b
- Paper referenciado (arXiv:2606.21413): https://arxiv.org/abs/2606.21413
