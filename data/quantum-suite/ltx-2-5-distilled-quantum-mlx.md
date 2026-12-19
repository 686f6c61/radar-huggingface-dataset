# quantum-suite/LTX-2.5-Distilled-Quantum-MLX

## Resumen

LTX-2.5-Distilled-Quantum-MLX es una version cuantizada en formato MLX del modelo de generacion de video Lightricks/LTX-2.5, publicada por el usuario quantum-suite. Se trata de un transformer de difusion de 22.000 millones de parametros que genera clips cortos de video con audio sincronizado a partir de un prompt de texto (text-to-video) o de un fotograma inicial y opcionalmente final (image-to-video). La version "Distilled" fija el esquema de muestreo en 8 + 3 pasos, sin prompt negativo ni escala de guiado.

El modelo esta disenado para ejecutarse en Apple silicon a traves de las aplicaciones de Quantum Suite, que gestionan la descarga, la verificacion de hashes y el mantenimiento del modelo en memoria entre clips. El repositorio ofrece tres variantes cuantizadas (q8, q6 y q4) con tamanos almacenados de 41,4 GB, 35,8 GB y 30,2 GB respectivamente, lo que permite ajustar el consumo de memoria residente (entre unos 33 GB y 44 GB) a la capacidad del equipo.

Su relevancia actual radica en que democratiza la inferencia local de un modelo de difusion video+audio de gran tamano en hardware de consumo de Apple, algo poco habitual en modelos de esta escala, aunque con la restriccion de licencia comunitaria de Lightricks y la advertencia de que no es un lanzamiento oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video y audio (checkpoint destilado, con dos conectores de texto); backbone de texto Gemma 4 12B con proyeccion de texto LTX; VAE de video (decoder conv y encoder, mas decoder de difusion oficial), VAE de audio con vocoder y upscaler espacial latente x2 |
| Parametros totales | 22.000 millones (transformer de video y audio) + Gemma 4 12B como backbone de texto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine con group size 64; variantes q8 (8 bits), q6 (6 bits, algunas capas de Gemma a 8 bits) y q4 (mixta: transformer y `q_proj`/`gate_proj` de Gemma a 4 bits, resto de Gemma a 8 bits); conectores, `o_proj` de Gemma, embeddings, norms y VAEs permanecen en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | LTX-2.x Community License Agreement (licencia "other" con aceptacion click-through y Acceptable Use Policy) |
| Formato de pesos | safetensors (MLX), shards de aproximadamente 2 GiB por componente (`model-%05d.safetensors`), sin indice de shards; repo de 111,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion de 22.000 millones de parametros que procesa conjuntamente latentes de video y de audio, acompanado de un backbone de texto Gemma 4 12B con una proyeccion de texto especifica de LTX. El pipeline incluye dos decodificadores de video (un decoder convolucional "Fast" y el decoder de difusion oficial "DiffVAE"), un VAE de audio con vocoder y un upscaler espacial latente x2. La cuantizacion se aplica por capa lineal con MLX affine y group size 64, dejando en bf16 los conectores, la `o_proj` de Gemma, embeddings, norms y los VAEs.

El checkpoint es la version destilada de LTX-2.5, con un esquema de muestreo fijo de 8 + 3 pasos y sin prompt negativo ni escala de guiado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la calidad se verifico con una sonda contra el modelo bf16 oficial (velocidad del transformer en una llamada de denoising; L2 relativo video/audio: q6 0,119/0,043, q4 0,285/0,179, frente al redondeo bf16 de 0,112/0,017) y mediante la visualizacion y escucha de clips con la misma semilla de cada variante, sin reclamar puntuaciones de benchmarks.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio sincronizado.
- Generacion de video a partir de un fotograma inicial y, opcionalmente, un fotograma final (image-to-video).
- Generacion de audio integrada en el clip (voz, musica y efectos) mediante el VAE de audio con vocoder.
- Resolucion de ejemplo 768 x 512, 121 fotogramas a 24 fps.
- Salida con dos decodificadores de video seleccionables por clip: Quality (DiffVAE oficial) y Fast (convolucional).
- Upscaling espacial latente x2 mediante el upscaler incluido.
- Soporte de prompts en ingles unicamente.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento.

## Casos de uso

- Generacion de clips promocionales cortos con sonido: a partir de un prompt en ingles se obtiene un video de 121 fotogramas a 24 fps con audio, util para prototipos de anuncios o piezas de redes sociales sin salir del equipo local.
- Prototipado de videojuegos y animacion: usar image-to-video con un fotograma inicial y final para generar transiciones o animaciones de fondo con audio ambiente en fases de preproduccion.
- Storyboarding y previsualizacion audiovisual: generar planos de prueba con dialogo o musica para validar ritmo y encuadre antes de rodar o renderizar en produccion.
- Creacion de contenido en local con privacidad: al ejecutarse en Apple silicon mediante Quantum Suite, los prompts y los clips no salen del equipo, adecuado para material confidencial.
- Generacion de fondos y b-roll con audio para edicion: clips cortos con sonido ambiente que se pueden integrar en montajes y luego reescalar con el upscaler x2.
- Pruebas de investigacion sobre difusion video+audio: la disponibilidad de tres niveles de cuantizacion (q8, q6, q4) permite estudiar el impacto de la cuantizacion en la calidad de video y audio con la misma semilla.
- Demostraciones interactivas en aplicaciones de escritorio: la integracion con Quantum Suite mantiene el modelo residente entre clips, lo que reduce la latencia percibida en sesiones de generacion iterativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una sonda de calidad frente al modelo bf16 oficial (L2 relativo de la velocidad del transformer en una llamada de denoising):

| Variante | L2 relativo video | L2 relativo audio |
|---|---|---|
| bf16 (redondeo) | 0,112 | 0,017 |
| q6 | 0,119 | 0,043 |
| q4 | 0,285 | 0,179 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: q8 unos 44 GB activos en memoria residente; q6 unos 38 GB; q4 unos 33 GB (estimacion, no medida).
- Pico de proceso medido (q8, 768 x 512, 121 fotogramas, con sonido): 24,9 GB en una primera peticion en frio; unos 59 GB con el modelo caliente residente (44 GB) y una peticion en ejecucion. q6 unos 53 GB en el mismo caso caliente; q4 unos 48 GB (estimacion).
- GPU recomendadas: Apple silicon de gama alta; las mediciones se hicieron en un M3 Ultra. No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple silicon con memoria unificada suficiente (al menos 48-64 GB para q4/q6/q8 en el caso caliente).
- Opciones de despliegue: biblioteca MLX y las aplicaciones de Quantum Suite (que descargan la variante, verifican tamanos y hashes y mantienen el modelo residente). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-Distilled-Quantum-MLX (q8/q6/q4) | 22B transformer + Gemma 4 12B | no disponible | sin benchmarks publicados; sonda L2 frente a bf16 | LTX-2.x Community License | Hugging Face, MLX para Apple silicon |
| Lightricks/LTX-2.5 (bf16 oficial) | 22B transformer + Gemma 4 12B | no disponible | referencia bf16 | LTX-2.x Community License | Hugging Face, 71,1 GB |
| Otras alternativas de text-to-video open source | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia LTX-2.x Community License Agreement es gratuita solo por debajo de 10 millones de USD de ingresos anuales del usuario y sus afiliados; por encima se requiere licencia de pago de Lightricks. El uso de una entidad comercial con impacto en usuarios finales o con fines de ingresos tambien requiere licencia de pago, y no se permite transferir el modelo a dicha entidad sin ella.
- Se aplica la Acceptable Use Policy de Lightricks a todo uso; el contenido generado debe etiquetarse como generado por maquina y no se deben eliminar ni eludir marcas de agua, procedencia, divulgacion latente ni funciones de seguridad.
- No es un lanzamiento oficial de Lightricks ni esta respaldado por la empresa.
- Solo soporta prompts en ingles.
- El esquema destilado es fijo (8 + 3 pasos) y no admite prompt negativo ni escala de guiado, lo que limita el control fino sobre el resultado.
- La variante q4 presenta mayor deriva en detalle fino y musica respecto a q6 y q8.
- No hay benchmarks publicados; el rendimiento solo se ha validado con una sonda y revision visual/auditiva.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, pero al ser un modelo generativo de video y audio existe riesgo de contenido incoherente o no fiel al prompt.
- Requiere hardware Apple silicon con memoria unificada elevada; no hay soporte documentado para otras plataformas.
- El repositorio ocupa 111,7 GB y las variantes se almacenan por separado; es necesario descargar solo la variante deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/LTX-2.5-Distilled-Quantum-MLX
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Transformer destilado (upstream): https://huggingface.co/Lightricks/LTX-2.5/blob/69ecadd4932572caf956135d41cbcdbd697aa442/diffusion_models/ltx-2.5-22b-distilled-transformer-bf16.safetensors
- Text encoder (upstream): https://huggingface.co/Lightricks/LTX-2.5/blob/69ecadd4932572caf956135d41cbcdbd697aa442/text_encoders/gemma4-12b-with-proj-ltx-2.5-bf16.safetensors
- Licencia: https://huggingface.co/quantum-suite/LTX-2.5-Distilled-Quantum-MLX/blob/main/LICENSE
- Acceptable Use Policy: https://static.lightricks.com/legal/ltx-acceptable-use-policy.pdf
- Contacto de licencias: licensing@ltx.io
