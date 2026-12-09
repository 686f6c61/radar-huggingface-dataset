# SonoJot/sonojot-ultra-en-v2

## Resumen

SonoJot Ultra EN v2 es un modelo de reconocimiento automático del habla (ASR) en inglés, derivado por fine-tuning y cuantización del modelo base Qwen/Qwen3-ASR-1.7B-hf de Alibaba Qwen, publicado por el usuario SonoJot. El modelo empaqueta pesos cuantizados en 4 bits (GPTQ) junto con un vocabulario inglés reducido de 96.242 tokens que restaura los 90.975 caracteres ASCII imprimibles, orientado a transcripción de dictado, reuniones y código dictado por voz.

La propuesta del autor no es solo un checkpoint cuantizado, sino un paquete de inferencia con recetas de comité ("U3-Studio" v3.3 por defecto y v3.4g opcional) y decodificadores de estructura del habla (SSD) que combinan las salidas del modelo con lógica de post-procesado para reducir errores de inserción y falsas ediciones. Según la model card, el sistema completo alcanza un WER agregado de 1,407% en dictado y 3,242% en reuniones con la receta por defecto.

Es relevante para desarrolladores que necesitan ASR en inglés con licencia Apache-2.0, bajo consumo de VRAM (unos 5 GB en una RTX 5070 de 12 GB) y latencia de unos 277 ms por clip corto, con throughput efectivo de 16,23x RTFx en la configuración medida por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR (derivada de Qwen3-ASR-1.7B), pesos empaquetados INT8/UINT4-g32 (`sonojot-g2-packed-v1`) |
| Parametros totales | 1.307.746.930 (1,31 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4-bit (calibracion Gram-GPTQ secuencial por capas); pesos empaquetados INT8/UINT4 con grupo de 32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1,404 GB empaquetados), mas JSON de vocabulario, tokenizer, config y recetas |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B-hf, un modelo ASR basado en transformer con encoder de audio y decoder de texto. SonoJot aplica una cuantizacion GPTQ de 4 bits capa por capa, calibrada exclusivamente con 128 clips de audio ingles de dominio publico permisivo (LibriSpeech y AMI con CC BY 4.0, VoxPopuli con CC0-1.0 y componentes de LoquaciousSet con licencias CC BY 3.0, CC BY 4.0 y CC0-1.0). El autor reporta una verificacion de roundtrip bit-exacto en 342 de 342 tensores, con diferencia absoluta maxima de 0,0 en la capa 0.

Una innovacion destacable es el vocabulario inglés de 96.242 filas que restaura 90.975 tokens ASCII imprimibles, incluidos 13.492 tokens de puntuacion tecnica, URL, CLI y correo electronico que se habian eliminado en la revision 1 (80k), lo que segun el autor reduce las inserciones en reuniones un 10,91%. Ademas, el paquete incluye decodificadores "Spoken-Structure Decoders" (ssd_v0.py, ssd_v1.py, ssd_v2.py) y recetas de comite que combinan varios testigos de decodificacion para reducir el WER y las falsas ediciones. Las transcripciones de calibracion se generaron con nvidia/parakeet-tdt-0.6b-v2 y se filtraron por umbral de error frente a la referencia humana. No se detalla en la informacion disponible si hubo RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Reconocimiento automatico del habla en ingles (speech-to-text) con salida de transcripcion.
- Transcripcion de dictado con WER agregado reportado de 1,407% en la receta v3.3 y 1,288% en v3.4g.
- Transcripcion de reuniones multihablante con WER agregado de 3,242% (v3.3) y 3,097% (v3.4g).
- Manejo de vocabulario tecnico, URLs, comandos de consola y correos electronicos gracias al vocabulario ASCII restaurado.
- Decodificacion con comite de multiples modelos/testigos (recetas U3-Studio v3.3 y v3.4g) para mejorar robustez.
- Decodificadores SSD que aplican estructura del habla para reducir falsas ediciones (tasa reportada de 0,000 por cada 1.000 palabras).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles; no se declaran otros idiomas.
- Capacidades especiales: modo de comite opcional "Studio Max" con cuatro testigos; no se declaran vision ni audio generativo.

## Casos de uso

- Dictado profesional y transcripcion de notas de voz: el modelo esta optimizado para dictado en ingles con WER agregado por debajo del 1,5%, adecuado para herramientas de escritura por voz en entornos de productividad.
- Actas de reuniones: con WER agregado de aproximadamente 3,2% en la receta por defecto, puede transcribir conversaciones multihablante y servir de base para resumenes posteriores.
- Subtitulado y transcripcion de contenido audiovisual en ingles: la licencia Apache-2.0 permite integrarlo en pipelines comerciales de generacion de subtitulos.
- Dictado de codigo y comandos: el vocabulario restaurado de 90.975 caracteres ASCII imprimibles y 13.492 tokens de puntuacion tecnica lo hace util para transcribir instrucciones de CLI, rutas y correos electronicos.
- Asistentes de voz integrados en aplicaciones: con unos 5 GB de VRAM y latencia de unos 277 ms por clip corto en una RTX 5070, es viable en estaciones de trabajo con GPU consumer.
- Investigacion en ASR: el paquete incluye recetas, decodificadores y scripts de inferencia que permiten reproducir y comparar configuraciones (v3.3 frente a v3.4g) sobre corpus publicos.
- Preprocesado de audio para pipelines de datos: su throughput efectivo de 16,23x RTFx en la configuracion medida permite transcribir lotes de audio en servidores con GPU de gama media.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente):

| Metrica | EN96K standalone | v3.3 por defecto (2 modelos + SSD v1) | v3.4g Studio Max (4 testigos + SSD v2) |
|---|---:|---:|---:|
| VoiceCodeBench CTEM (%) | 83,81% | 86,37% | 87,11% |
| VoiceCodeBench Fold-1 CTEM (%) | no disponible | 84,35% | 85,16% |
| VoiceCodeBench TSR (%) | no disponible | 53,33% | 55,67% |
| WER dictado (agregado) | 1,684% | 1,407% | 1,288% |
| WER reuniones (agregado) | 3,506% | 3,242% | 3,097% |
| AMI-SDM-500 WER | 28,430% | 24,204% | 22,600% |
| EDACC-500 WER | 12,660% | 12,226% | 12,125% |
| FLEURS en_us WER | 4,725% | 4,619% | 4,598% |
| Tasa de falsas ediciones SSD (por 1.000 palabras) | no disponible | 0,000 | 0,000 |

Latencia y VRAM medidas por el autor en 10 clips publicos (44,925 s de audio, RTX 5070 de 12 GB):

| Modo | Latencia media por clip | RTFx efectivo | VRAM pico del dispositivo | Delta frente a v3.3 |
|---|---:|---:|---:|---:|
| v3.3 por defecto (2 modelos) | 276,8 ms | 16,23x | 5167 MiB | linea base |
| v3.4g medido (10 clips) | 334,4 ms | 13,43x | 5167 MiB | +57,7 ms (+20,83%) |
| v3.4g esperado (tasas dev800) | 311,6 ms | 14,42x | 5167 MiB | +34,8 ms (+12,58%) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5.167 MiB de pico en el dispositivo y 4,541 GiB de pico en PyTorch, medidos por el autor en una RTX 5070 de 12 GB con la receta v3.3.
- GPU recomendadas: RTX 5070 de 12 GB (medida por el autor); se espera funcionamiento en GPUs consumer con al menos 6-8 GB de VRAM, aunque no se aportan medidas para otros modelos.
- Cabe en GPU consumer: si, segun la medicion del autor en RTX 5070; no se dispone de datos para GPUs de gama de entrada.
- Opciones de despliegue: el paquete incluye scripts de inferencia y recetas propias (inference_recipe.json, ssd_v0.py, ssd_v1.py, ssd_v2.py, recipes/u3_studio_selector.py). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 276,8 ms de latencia media por clip y 16,23x RTFx efectivo en la configuracion v3.3; 334,4 ms y 13,43x RTFx en v3.4g medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| SonoJot Ultra EN v2 | 1,31 B | no disponible | ASR ingles cuantizado 4-bit con recetas de comite | Apache-2.0 | Hugging Face (53 descargas) |
| Qwen/Qwen3-ASR-1.7B-hf (base) | 1,7 B (nominal) | no disponible | ASR multilingue de Qwen | Apache-2.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v2 | 0,6 B | no disponible | ASR ingles (usado para generar transcripciones de calibracion) | CC BY 4.0 | Hugging Face |

No se dispone de resultados de benchmarks comparativos directos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Es un modelo ASR: no genera texto libre, razonamiento ni codigo; su uso esta acotado a transcripcion.
- Los benchmarks y metricas de latencia son reportados por el autor, no verificados de forma independiente; deben tratarse con cautela en produccion.
- El WER en dominios dificiles sigue siendo alto: AMI-SDM-500 reporta 22,600% en la mejor configuracion y EDACC-500 un 12,125%.
- La cuantizacion GPTQ de 4 bits puede introducir degradaciones no capturadas por las metricas reportadas; se recomienda validar sobre el dominio propio.
- La receta v3.4g incrementa la latencia entre un 12,58% y un 20,83% frente a v3.3 segun las mediciones del autor.
- La calibracion se realizo con corpus publicos permisivos; no se detalla el comportamiento sobre acentos no representados en LibriSpeech, AMI, VoxPopuli o LoquaciousSet.
- Licencia Apache-2.0: permite uso comercial, pero se deben respetar las atribuciones de los corpus de calibracion citados (CC BY 3.0, CC BY 4.0, CC0-1.0).
- Riesgo de alucinacion en transcripcion: no se aportan metricas especificas de inserciones de texto no presentes en el audio, aunque el autor reporta una tasa de falsas ediciones SSD de 0,000 por 1.000 palabras.
- El modelo tiene 53 descargas y 0 likes en el momento de la ficha, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SonoJot/sonojot-ultra-en-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Modelo usado para transcripciones de calibracion: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Corpus LoquaciousSet: https://huggingface.co/datasets/speechbrain/LoquaciousSet
- Paper de LoquaciousSet: T. Parcollet et al., "Loquacious Set: 25,000 Hours of Transcribed and Diverse English Speech Recognition Data for Research and Commercial Use", Interspeech 2025 (no se proporciona URL directa en la informacion disponible).
