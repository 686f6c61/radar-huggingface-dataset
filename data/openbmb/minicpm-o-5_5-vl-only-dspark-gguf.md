# openbmb/MiniCPM-o-5_5-VL-only-DSpark-gguf

## Resumen

MiniCPM-o-5_5-VL-only-DSpark-GGUF es la versión cuantizada en formato GGUF (llama.cpp) del checkpoint borrador DSpark de la familia MiniCPM-o 5.5, publicado por OpenBMB. No es un modelo autónomo: es un modelo de decodificación especulativa (draft model) de 389.235.457 parámetros, entrenado para emparejarse de forma exacta con el modelo objetivo MiniCPM-o-5.5 y su tokenizador, de modo que el modelo principal pueda verificar varias propuestas por paso y acelerar la inferencia sin alterar la salida final.

La pieza DSpark aporta 5 capas de borrador que consumen estados ocultos de las capas [3, 11, 19, 27, 35] del objetivo y proponen hasta 15 tokens por pasada de forward. El checkpoint original está en BF16 y esta publicación lo ofrece cuantizado para su uso con llama.cpp, con la arquitectura `dflash` y la cabeza Markov de DSpark, que requieren una compilación específica de llama.cpp.

Su relevancia ahora: permite acelerar la inferencia de un modelo multimodal de nivel edge (texto y visión, con tool calling) en hardware de consumo, un escenario en el que el margen de latencia es crítico. La licencia Apache 2.0 y los formatos GGUF lo hacen directamente desplegable en entornos locales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador (DSpark, arquitectura llama.cpp `dflash` con cabeza Markov); 5 capas de borrador |
| Parametros totales | 389.235.457 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del objetivo MiniCPM-o-5.5; en los ejemplos `-c 8192`) |
| Tipos de cuantizacion | GGUF cuantizado; en el ejemplo de uso se distribuye `dspark-MiniCPM-o-5_5-VL-only-Q8_0.gguf`; el autor recomienda `Q8_0` / `Q6_K` y «el quant más pequeño que quepa» |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint base en BF16 |
| Tokens propuestos por forward | 15 |
| Capas de estado oculto objetivo usadas | [3, 11, 19, 27, 35] |
| Modelo objetivo | openbmb/MiniCPM-o-5_5 |
| Modelo base | openbmb/MiniCPM-o-5_5-VL-only-DSpark |
| Tamaño del repositorio | 3,6 GB |

## Arquitectura y entrenamiento

DSpark es un borrador de decodificación especulativa con 5 capas y 389.235.457 parámetros que lee estados ocultos intermedios del modelo objetivo en las capas 3, 11, 19, 27 y 35 y propone un bloque de hasta 15 tokens por pasada de forward, que el objetivo verifica. Según la model card, requiere una compilación de llama.cpp con la arquitectura `dflash` y la cabeza Markov de DSpark, y debe emparejarse obligatoriamente con el MiniCPM-o 5.5 objetivo y su tokenizador.

El entrenamiento generó las respuestas con el propio modelo objetivo MiniCPM-o-5.5 a partir de una mezcla de prompts multimodales: 2 millones de secuencias de origen, 6 épocas, optimizador AdamW y función objetivo compuesta por CE + L1 + pérdida de confianza. La cuantización del borrador solo afecta a la longitud de aceptación y nunca a la salida, por lo que el autor indica que se elija el quant más pequeño que quepa.

## Capacidades

- Generación de texto y comprensión de visión como borrador emparejado de MiniCPM-o-5.5; no funciona de forma independiente.
- Decodificación especulativa de hasta 15 tokens propuestos por forward, con verificación por el modelo objetivo.
- Soporte de tool calling y función de llamada a través del objetivo MiniCPM-o-5.5 (etiquetado `tool-calling` en el repo).
- No soporta modo duplex: «Only for Text and Vision, Not for Duplex mode».
- Idiomas: inglés y chino (`en`, `zh`).
- Uso con proyectores de visión (`vision/MiniCPM-o-5_5-vision-F16.gguf`) en `llama-cli` y `llama-server`.
- Integración con la API compatible de endpoints y con servidores multimodales (`--mmproj`, `--image`, `--jinja`).
- Cabe señalar que el repo no incluye capacidades de audio, ni modo think, ni multi-turno autónomo propio.

## Casos de uso

- Aceleración de inferencia local de MiniCPM-o-5.5 en equipos de consumo: cargar el borrador Q8_0 junto al objetivo Q4_K_M con `--spec-type draft-dspark` reduce la latencia de generación manteniendo exactamente la misma salida verificada.
- Servidores multimodales de visión por imagen: con `llama-server --mmproj ... --image image.jpg`, el borrador acelera la respuesta a descripciones y preguntas sobre imágenes en aplicaciones de OCR o assistencia visual en local.
- Asistentes de escritorio offline con tool calling: al integrar el objetivo con el borrador en un servidor local, se obtienen respuestas más rápidas en agentes que llaman a funciones sin depender de la nube.
- Evaluación comparativa de pipelines de decodificación especulativa: usar el borrador DSpark para medir longitudes de aceptación por dominio (visión, texto, contexto largo) y elegir el cuant más adecuado.
- Despliegue en edge/embebido con memoria limitada: el borrador cuantizado ocupa poco más de 3,6 GB en el repo y Q8_0/Q6_K caben junto al objetivo en GPUs de gama media.
- Pruebas de integración de llama.cpp con arquitectura `dflash`: validar builds personalizados y medir throughput con y sin `-md` en entornos de CI de modelos.
- Traducción y generación bilingüe EN/ZH en local: el borrador no altera el multilingüismo del objetivo, así que sirve para escenarios de chat técnico entre ambos idiomas.

## Benchmarks y rendimiento

Longitud de aceptación (tokens de finalización totales divididos por pasos de verificación especulativa), con `max_new_tokens=8192`:

| Dominio | Accept Length (sin thinking) | Accept Length (con thinking) |
|---|---|---|
| MMMU | 4.82 | 4.81 |
| MathVista | 5.77 | 5.64 |
| CharXiv reasoning | 5.41 | 5.29 |
| OCRBench | 4.86 | 6.07 |
| MM-Arena | 9.78 | 5.70 |
| Arena (texto) | 4.18 | 4.90 |
| HumanEval | 8.18 | 5.12 |
| LongBench | 5.05 | 3.70 |
| GraphWalks | 5.16 | 5.01 |

No se han publicado resultados de benchmarks del modelo objetivo en esta ficha; la tabla anterior mide únicamente la eficiencia del borrador.

## Requisitos de hardware

- VRAM estimada del borrador: unos 0,4 GB en Q8_0/Q6_K (389 M de parámetros); el repo completo ocupa 3,6 GB.
- VRAM total depende del objetivo MiniCPM-o-5.5 en Q4_K_M más el proyector de visión F16; no se especifica cifra exacta en la información disponible.
- GPU recomendadas: no disponible en la documentación; por tamaño, cabe en GPUs de consumo como RTX 4090 y tarjetas con 8-16 GB para el conjunto objetivo + borrador + proyector.
- Opciones de despliegue: `llama-cli` y `llama-server` con `--spec-type draft-dspark`, `--mmproj` y `-md`; requiere una build de llama.cpp con arquitectura `dflash` y la cabeza Markov de DSpark.
- Comandos de ejemplo del autor: `-ngl 99 -ngld 99 -fa on -c 8192 --jinja --port 8080`.
- Latencia y throughput: no disponible como cifra absoluta; las longitudes de aceptación de la tabla anterior indican cuántos tokens se verifican por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-5_5-VL-only-DSpark-GGUF | 389.235.457 (borrador, 5 capas) | no disponible | Borrador especulativo GGUF | Apache 2.0 | Hugging Face, llama.cpp |
| MiniCPM-o-5_5-VL-only-DSpark (BF16) | 389.235.457 | no disponible | Borrador especulativo base | Apache 2.0 | Hugging Face |
| MiniCPM-o-5_5 (objetivo) | no disponible en esta información | no disponible | Modelo multimodal objetivo | no disponible en esta información | Hugging Face |
| MiniCPM-o-5_5-gguf (objetivo cuantizado) | no disponible en esta información | no disponible | Objetivo GGUF emparejado | no disponible en esta información | Hugging Face |

No se han identificado en la información disponible otros borradores especulativos comparables para MiniCPM-o-5.5.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona emparejado con MiniCPM-o-5.5 y su tokenizador; un emparejamiento incorrecto produce resultados inválidos.
- No soporta modo duplex: «Only for Text and Vision, Not for Duplex mode».
- Requiere una build específica de llama.cpp con la arquitectura `dflash` y la cabeza Markov; las builds estándar no lo cargan.
- La cuantización del borrador solo afecta a la longitud de aceptación, nunca a la salida; no usar el borrador para evaluar la calidad final del objetivo.
- Idiomas limitados a inglés y chino (`en`, `zh`).
- La model card advierte de que las salidas son texto generado por patrones estadísticos y pueden ser inexactas, sesgadas u ofensivas, y manipuladas por jailbreaks.
- Las respuestas sobre política, salud, finanzas y derecho no están revisadas por expertos y no deben tratarse como consejo profesional.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se entrega «AS IS», sin garantías.
- No hay cifras publicadas de contexto máximo ni de throughput absoluto en la información disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/openbmb/MiniCPM-o-5_5-VL-only-DSpark-gguf
- Modelo base BF16: https://huggingface.co/openbmb/MiniCPM-o-5_5-VL-only-DSpark
- Modelo objetivo MiniCPM-o-5.5: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Objetivo GGUF: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Paper DSpark: https://arxiv.org/abs/2607.05147
- llama.cpp: https://github.com/ggml-org/llama.cpp
