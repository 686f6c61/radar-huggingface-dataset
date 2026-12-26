# sidhrth/BI-1s

## Resumen

BI-1s (Better Intelligence 1 Small) es un modelo de vision-lenguaje compacto desarrollado por sidhrth ("Have an Idea") para la plataforma Better Intelligence, orientado a inferencia local y offline en dispositivos moviles y de borde. Es un ajuste fino de LiquidAI/LFM2.5-VL-1.6B (revision 919fde3d022e3f90a4716006f993938ee8c2eb97), un modelo de 1,2B parametros con esqueleto hibrido LFM2.5 de convolucion corta y GQA, mas una torre de vision SigLIP2.

Su relevancia radica en que distribuye artefactos listos para ejecucion en CPU con un pico de memoria medido inferior a 2 GB de RAM: un GGUF Q4_K_M de 697 MiB junto a un proyector multimodal mmproj Q8_0 de 556 MiB, y un paquete unico LiteRT-LM INT4 de aproximadamente 1,05 GiB. Incluye una correccion propia ("Fix B") que desplaza el pixel_unshuffle 2x2 dentro del codificador de vision de LiteRT para evitar recortes del cuarto superior de la imagen.

El modelo esta pensado para asistentes conversacionales con entrada de imagen y texto en Android, no para cargas de servidor. La model card no documenta idiomas soportados ni resultados de benchmarks publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida LFM2.5 (convolucion corta + GQA) con torre de vision SigLIP2; multimodal vision-lenguaje |
| Parametros totales | 1,2B en el esqueleto LFM2.5 (tamano no verificado del recuento de parametros del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (contexto verificado en las pruebas documentadas; -c 2048 / --max-num-tokens 2048) |
| Tipos de cuantizacion | GGUF Q4_K_M (con imatrix) y Q8_0 para el proyector mmproj; LiteRT-LM INT4; adaptador PEFT LoRA en bf16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (other), heredada de LiquidAI/LFM2.5-VL-1.6B |
| Formato de pesos | GGUF, safetensors (adaptador LoRA), LiteRT-LM (.litertlm) |

## Arquitectura y entrenamiento

La base es LiquidAI/LFM2.5-VL-1.6B, que combina un esqueleto de lenguaje LFM2.5 de 1,2B parametros con convolucion corta y atencion de consultas agrupadas (GQA), junto a una torre de vision SigLIP2. BI-1s anade un adaptador LoRA multimodal y reempaqueta el resultado en GGUF con cuantizacion Q4_K_M generada con imatrix y en un unico fichero LiteRT-LM INT4 con la torre de vision integrada.

El entrenamiento se documento en tres fases. La fase 1 (SFT de texto) uso 8.100 filas curadas de BID v1.0 mas filas de identidad, con computo BF16, QLoRA 4-bit NF4, torre de vision congelada y 507 pasos; la model card reporta eval_loss de 0,5948 y eval_mean_token_accuracy de 0,8413, con las etiquetas think eliminadas de los datos. La fase 2 (SFT multimodal vision+texto) empleo 1.500 registros, con la torre de vision congelada en bfloat16 nativo y train_loss de 0,5377 / eval_loss de 0,3454. La fase 3 (identidad y anclaje) anadio 320 filas mixtas de identidad y anclas para fijar la identidad del asistente con y sin prompt de sistema, con train_loss de 0,6639.

Una innovacion tecnica destacada es la llamada "Fix B": en el codificador de vision de LiteRT el pixel_unshuffle 2x2 se mueve dentro del propio codificador para que no se produzca un recorte del cuarto superior; las pruebas de vision incluyen OCR en el cuarto inferior ("BOTTOM 42") para confirmar cobertura de fotograma completo.

## Capacidades

- Generacion de texto conversacional con identidad de asistente controlada, con y sin prompt de sistema.
- Razonamiento basico en modo texto; las etiquetas think fueron eliminadas durante el SFT, por lo que no se espera un modo de pensamiento explicito.
- Comprension de imagenes mediante torre SigLIP2: identificacion de color dominante, OCR centrado y en el cuarto inferior, reconocimiento de formas geometricas y conteo de objetos (5/5 comprobaciones de vision superadas en GGUF).
- Entrada de imagenes y texto con pipeline image-text-to-text.
- Ejecucion offline en dispositivo, sin llamadas a la nube.
- Compatibilidad con llama.cpp (llama-mtmd-cli, llama-completion) y LiteRT-LM >= 0.20.0.
- Tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Audio: no disponible en la informacion.

## Casos de uso

- Asistente movil offline para consultas visuales: el paquete BI-1s-int4.litertlm permite describir una foto capturada en Android sin conexion, dentro de un presupuesto de 1.623 MiB de pico de RSS documentado.
- Lectura de documentos sencillos por OCR en movil: las comprobaciones de OCR centrado y en el cuarto inferior confirman que el modelo capta texto en distintas zonas de la imagen, adecuado para leer letreros, recibos o etiquetas.
- Aplicaciones de accesibilidad: describir escenas, identificar formas y contar objetos en una imagen, con pico de memoria de 1.213 MiB en GGUF sobre CPU.
- Resumen de texto o reescritura de mensajes en local: la fase de SFT de texto con 8.100 filas curadas apunta a tareas breves de composicion y reformulacion conversacional.
- Escenarios con privacidad estricta: el procesamiento totalmente local evita enviar imagenes o texto a servicios en la nube, apropiado para entornos personales o de campo sin conectividad.
- Integracion en apps Android mediante LiteRT-LM: la distribucion incluye una app de referencia (Better Intelligence) y un fichero unico compatible con litert-lm >= 0.20.0, lo que simplifica el empaquetado en proyectos moviles.
- Prototipado con llama.cpp en escritorio o borde: los dos ficheros GGUF (decoder Q4_K_M y proyector mmproj Q8_0, 1.253 MiB combinados) permiten evaluar el modelo fuera de Android con llama-mtmd-cli.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si documenta verificaciones funcionales y consumo de memoria:

| Runtime y formato | Pruebas de texto | Pruebas de vision | Pico de RSS (VmHWM) | Dentro de 2 GB |
|---|---:|---:|---:|---|
| GGUF (llama.cpp + mmproj) | 4/4 | 5/5 | 1.213,43 MiB | Si |
| LiteRT-LM (BI-1s-int4.litertlm) | 4/4 | 5/5 | 1.623,45 MiB | Si |

Las mediciones se hicieron en CPU con contexto de 2.048 tokens y cache de pesos en disco para LiteRT-LM. No se reportan latencia, throughput ni metricas de calidad frente a modelos de referencia.

## Requisitos de hardware

- Inferencia en CPU documentada: pico de 1.213,43 MiB de RSS con GGUF (llama.cpp + mmproj) y de 1.623,45 MiB con LiteRT-LM, ambos por debajo de 2.048 MiB de RAM.
- Exitencia en dispositivos moviles y de borde sin GPU discreta: el diseno apunta a telefonos Android y ejecucion offline; la model card no recomienda GPU concretas.
- GPU recomendadas (A100, H100, RTX 4090, etc.): no disponible; no se han documentado pruebas en GPU.
- Cabe en consumer GPU: probablemente cualquier GPU con al menos 2-3 GB de VRAM segun los tamanos de fichero (697 MiB + 556 MiB en GGUF), pero no esta verificado ni documentado.
- Opciones de despliegue: GGUF con llama.cpp (llama-mtmd-cli, llama-completion), LiteRT-LM >= 0.20.0 con el paquete .litertlm, y adaptador PEFT LoRA en safetensors. No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Descarga: el repo ocupa 2,5 GB; los ficheros GGUF combinados pesan 1.314.005.184 B (1.253,1 MiB) y el .litertlm 1.103.462.400 B (1.052,3 MiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| BI-1s | 1,2B (LFM2.5 + SigLIP2) | 2.048 tokens verificados | LFM Open License v1.0 | GGUF, .litertlm, LoRA safetensors | Ajuste fino de LFM2.5-VL-1.6B; enfocado a movil y menor de 2 GB de RAM; sin benchmarks publicos |
| LiquidAI/LFM2.5-VL-1.6B | 1,6B (LFM2.5 + SigLIP2) | no disponible | LFM Open License v1.0 | safetensors | Modelo base del que deriva BI-1s; licencia y arquitectura compartidas |
| Alternativas de tamano similar: no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos proporcionados sobre otros VLM de borde comparables |

La unica comparacion con datos verificables es con el modelo base: BI-1s anade el adaptador LoRA de las tres fases de SFT, cuantiza en Q4_K_M e INT4 y aporta la correccion Fix B para LiteRT, a costa de una ventana de contexto verificada de solo 2.048 tokens.

## Limitaciones y advertencias

- Ventana de contexto verificada de solo 2.048 tokens; fuera de ese limite no hay pruebas ni garantias.
- Sin resultados de benchmarks publicos: no se puede evaluar su calidad frente a otros VLM sin pruebas propias.
- Idiomas soportados no declarados; el uso multilingue no esta verificado.
- No hay evidencia de tool calling, function calling ni razonamiento multi-paso.
- Riesgo de alucinacion no cuantificado; el ajuste fino se hizo con datasets pequenos (8.100, 1.500 y 320 filas), por lo que la cobertura de dominios es estrecha.
- Sesgos conocidos: no disponible en la informacion.
- Licencia LFM Open License v1.0 ("other"): conviene revisar las condiciones de uso comercial y de redistribucion del fichero LICENSE, heredadas de LiquidAI/LFM2.5-VL-1.6B, antes de desplegar en produccion.
- La model card reporta que el adaptador LoRA se entreno con torre de vision congelada; las mejoras de biomasa visual se limitan a las 1.500 muestras de la fase 2.
- Las mediciones de memoria son de CPU con contexto de 2.048 tokens; con contextos mayores o en otros runtimes el pico de RSS puede variar.
- El tamano de parametros del repo figura sin verificar y no debe usarse para inferir VRAM.
- El proyecto depende de LiteRT-LM >= 0.20.0 y de llama.cpp con soporte mmproj; versiones antiguas pueden no cargar los artefactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sidhrth/BI-1s
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Web de Better Intelligence: https://haveanidea.co/
- App Better Intelligence para Android: https://play.google.com/store/apps/details?id=com.aistudio.betterintelligence.mobile
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
