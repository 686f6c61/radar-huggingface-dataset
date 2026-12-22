# RishTheFish/Qwen4-35B-A3B-C6-Mac

## Resumen

Qwen4-35B-A3B-C6-Mac es una distribucion cuantizada y empaquetada del modelo Qwen4-35B-A3B de Qwen, adaptada especificamente para ejecutarse en Macs con Apple Silicon. El autor, RishTheFish, ha desarrollado un formato de pesos propio (`modellab-qwen4-text-v2`) acompanado de un runtime en MLX que permite cargar y ejecutar el modelo en equipos con 24 GB de memoria unificada, algo inviable con los pesos BF16 originales (103,41 GiB en disco). La cuantizacion C6 reduce el peso en disco un 71,2%, hasta 29,77 GiB, y el pico de memoria del proceso un 42,4%.

El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos (A3B), orientado a generacion de texto. La relevancia de esta ficha radica en que demuestra una via practica para ejecutar modelos MoE de gran tamano en hardware de consumo Apple, con decodificacion especulativa mediante cache de expertos y staging en SSD interno, alcanzando 13,38 tokens/s en un M5 MacBook Air de 24 GB. No obstante, el formato es propietario y requiere el runtime suministrado: los cargadores estandar de MLX, Transformers y GGUF no pueden abrirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | C6 (formato propietario `modellab-qwen4-text-v2`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `modellab-qwen4-text-v2` (propietario, 29,77 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales, de los cuales se activan 3.000 millones por token. El autor no detalla en la model card los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO); esa informacion corresponde a la documentacion oficial de Qwen y no esta incluida en esta ficha.

La innovacion principal de esta distribucion es el formato C6, que reduce los pesos de texto de 103,41 GiB (BF16) a 29,77 GiB. El runtime en MLX incorpora cache de expertos y staging de pesos desde SSD interno, lo que permite mantener el proceso por debajo de 3,25 GiB de RAM pico en sesiones de chat completadas. El servidor local expone un subconjunto de Chat Completions en `http://127.0.0.1:8941/v1`, procesa una solicitud a la vez y usa decodificacion greedy. No soporta herramientas ni entradas de imagen.

## Capacidades

- Generacion de texto en modo chat de un solo turno y multi-turno (el servidor procesa una peticion cada vez).
- Razonamiento y respuesta a preguntas generales, con calidad medida en MMLU-Pro (140/280 en el subconjunto de desarrollo, frente a 141/280 del BF16 original).
- Ejecucion local en Apple Silicon sin conexion a servicios en la nube.
- API local compatible con un subconjunto de Chat Completions (texto unicamente).
- Clientes incluidos: terminal (`qwen-mac ask`), Python (`qwen_client.py`), servidor HTTP y app opcional de macOS.
- No soporta tool calling, function calling ni agentes multi-paso en esta version.
- No soporta vision, audio ni entradas multimodales.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de chat local en MacBook Air de 24 GB: el modelo cabe en 3,25 GiB de RAM pico con el runtime C6, lo que permite mantener conversaciones privadas sin enviar datos a la nube. Adecuado para usuarios que priorizan privacidad y no disponen de GPU dedicada.
- Prototipado de aplicaciones de texto en macOS: el servidor local en `127.0.0.1:8941/v1` expone un subconjunto de Chat Completions que se puede consumir desde Python con `qwen_client.py`, ideal para integrar generacion de texto en scripts y herramientas internas.
- Evaluacion de modelos MoE en hardware de consumo: investigadores pueden medir calidad (MMLU-Pro) y rendimiento (tokens/s) de un MoE de 35B en un equipo de 24 GB, comparando con el BF16 original sin necesidad de descargar los checkpoints completos.
- Generacion de texto offline en entornos con conectividad limitada: al ejecutarse integramente en local, el modelo sirve para redaccion, resumenes y respuesta a preguntas en escenarios sin acceso a internet.
- Educacion y formacion en inferencia de LLM: el paquete incluye instalador, verificacion de checksums y benchmark, lo que facilita demostrar conceptos de cuantizacion, cache de expertos y staging en SSD en un entorno reproducible.
- Procesamiento por lotes de texto en local: aunque el servidor es secuencial, el cliente Python permite automatizar tareas de generacion de texto sobre ficheros locales, con la limitacion de una solicitud simultanea.

## Benchmarks y rendimiento

| Metrica | Qwen4 BF16 original | C6 | Cambio |
|---|---:|---:|---:|
| Pesos de texto en disco | 103,41 GiB | 29,77 GiB | 71,2% menor |
| Memoria pico del proceso (64 in, 16 out) | 4,04 GiB | 2,33 GiB | 42,4% menor |
| Velocidad de decodificacion (512 in, 128 out) | 0,182 tokens/s | 2,637 tokens/s | 14,5x |
| MMLU-Pro subconjunto de desarrollo (opcion multiple) | 141/280 | 140/280 | 1 acierto menos |

Pruebas adicionales en un M5 MacBook Air de 24 GB:

| Prueba | Resultado |
|---|---|
| Memoria unificada total | 24 GB (probado); 16 GB pendiente de probar |
| RAM pico del proceso | 3,25 GiB en cuatro sesiones de chat completadas |
| RAM disponible recomendada | 7,375 GiB (workspace pequeno) |
| Test corto tras carga | 13,38 tokens/s; 2,79 s hasta primer texto; mediana de 3 respuestas |
| Test de 30 minutos con transferencias de ficheros | 5,65 tokens/s; mediana de 22 respuestas comparables |

Las pruebas de velocidad usaron 512 tokens de entrada y 128 de salida por respuesta medida. La comparacion de 14,5x midio una respuesta por modelo tras cargar desde el mismo SSD externo, con cache de expertos desactivada; la implementacion BF16 ejecutaba comprobaciones adicionales. La ejecucion larga no cumplio el objetivo de cero crecimiento de swap y dos sesiones de chat se detuvieron por presion de memoria.

## Requisitos de hardware

- VRAM/RAM: 24 GB de memoria unificada probados; 16 GB es experimental. RAM libre mas respaldada por fichero recomendada: 7,375 GiB (workspace pequeno) u 8,125 GiB (estandar). Por debajo de 7,375 GiB el chat avisa pero intenta arrancar.
- GPU recomendadas: Apple Silicon (M5 MacBook Air de 24 GB probado). No se mencionan GPU NVIDIA.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon y al menos 24 GB de memoria unificada; 16 GB sin confirmar.
- Almacenamiento: SSD rapido con unos 36 GiB libres para el modelo y la sobrecarga de descarga. El staging de pesos externos en el disco interno usa 16,875 GiB temporalmente y requiere otros 64 GiB libres; se puede forzar `--storage in-place` para evitar la copia extra, a costa de menor velocidad.
- Despliegue: runtime propietario en MLX suministrado en el ZIP (`qwen35-mac-preview.zip`), con servidor local, cliente Python, cliente de terminal y app opcional de macOS. Los cargadores estandar de MLX, Transformers y GGUF no pueden abrir este formato.
- Latencia y throughput: 2,79 s hasta primer texto y 13,38 tokens/s en test corto; 5,65 tokens/s en ejecucion de 30 minutos con transferencias de ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-C6-Mac | 35B totales / 3B activos | no disponible | 140/280 MMLU-Pro; 13,38 tokens/s en M5 24 GB | Apache 2.0 | Hugging Face, formato propietario |
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | 141/280 MMLU-Pro; 0,182 tokens/s en M5 24 GB | Apache 2.0 | Hugging Face, safetensors |
| Alternativas cuantizadas en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otras alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico punto de comparacion documentado es el modelo base BF16, que ofrece un acierto mas en MMLU-Pro pero requiere 103,41 GiB en disco y es 14,5x mas lento en el mismo hardware.

## Limitaciones y advertencias

- Formato propietario: los cargadores estandar de MLX, Transformers y GGUF no pueden abrir el layout `modellab-qwen4-text-v2`; es obligatorio usar el decoder suministrado. Esto limita la portabilidad a otros entornos.
- Plataforma unica: solo funciona en Macs con Apple Silicon, Python 3.12 nativo arm64 y alimentacion por corriente alterna. No hay soporte para Linux, Windows ni GPU NVIDIA.
- 16 GB experimental: solo se ha probado en 24 GB; el comportamiento en 16 GB no esta validado.
- Presion de memoria: en la prueba de 30 minutos dos sesiones de chat se detuvieron por presion de memoria y no se alcanzo el objetivo de cero crecimiento de swap. El rendimiento cae de 13,38 a 5,65 tokens/s bajo carga de E/S.
- Sin tool calling ni multimodalidad: el servidor solo admite texto, sin herramientas ni imagenes, y procesa una solicitud a la vez con decodificacion greedy.
- API local sin autenticacion: el servidor no requiere API key; debe mantenerse el puerto en loopback.
- Calidad ligeramente inferior: el formato C6 pierde un acierto en MMLU-Pro (140/280 frente a 141/280 del BF16).
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible; aplican los riesgos habituales de un modelo de 35B.
- Idiomas y sesgos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero la documentacion tecnica completa (metodologia, pruebas y limitaciones) aun no se ha publicado.
- Version preview: el paquete esta fijado a la revision `v0.1.0-preview.2`, lo que indica que la API y el formato pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/RishTheFish/Qwen4-35B-A3B-C6-Mac
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/RishTheFish21/qwen35-mac
- Resultados medidos: https://github.com/RishTheFish21/qwen35-mac/blob/main/RESULTS.md
- Instalacion en Mac: https://github.com/RishTheFish21/qwen35-mac#install
- Uso sin la app (terminal, Python y HTTP): https://github.com/RishTheFish21/qwen35-mac#use-c6-without-the-app
- Contribuir resultados: https://github.com/RishTheFish21/qwen35-mac/blob/main/CONTRIBUTING.md
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
- Carpeta C6 con pesos y tokenizer: https://huggingface.co/RishTheFish/Qwen4-35B-A3B-C6-Mac/tree/main/c6
- Runtime ZIP: https://huggingface.co/RishTheFish/Qwen4-35B-A3B-C6-Mac/resolve/main/runtime/qwen35-mac-preview.zip?download=true
