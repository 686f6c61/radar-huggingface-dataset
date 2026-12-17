# TeraLab-it/Titanium-1.0-GGUF

## Resumen

Titanium 1.0 GGUF es la version cuantizada en formato GGUF de Titanium 1.0, un modelo de lenguaje desarrollado por TeraLab (Italia) a partir de Gemma 4 E4B de Google DeepMind, sobre el que se ha fusionado un adaptador LoRA propio (342 pares LoRA, rango 16, alpha 32) entrenado en bfloat16. El resultado es un modelo de ~7.518 millones de parametros orientado a ejecucion local y en dispositivo ("on-device"), con enfasis en razonamiento explicito (modo de pensamiento profundo mediante etiquetas think) y soporte para italiano e ingles.

La publicacion en GGUF busca facilitar el despliegue en telefonos (PocketPal AI), portatiles y equipos de sobremesa mediante llama.cpp, Ollama y LM Studio, sin necesidad de conexion a internet una vez descargado el archivo. El repositorio contiene una unica cuantizacion Q4_K_M de 5,3 GB, pensada para dispositivos con al menos 8 GB de RAM.

Su relevancia actual radica en que demuestra el flujo completo de adaptacion de un modelo base de Google con LoRA y su posterior cuantizacion para inferencia en el borde, con licencia Apache 2.0 tanto del modelo base como del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E4B (modelo base: google/gemma-4-E4B-it) con adaptador LoRA fusionado |
| Parametros totales | 7.518.069.290 (~7,5 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,66 bits por peso) |
| Idiomas soportados | Italiano (it) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` (Gemma 4 de Google DeepMind, licencia Apache 2.0) y le aplica un adaptador LoRA de TeraLab con 342 pares LoRA, rango 16 y alpha 32. El adaptador se fusiona en bfloat16 mediante el script `export_universal_edge.py` del repositorio de Titanium en GitHub. Posteriormente, el modelo fusionado se convierte a GGUF con `convert_hf_to_gguf.py` y se cuantiza a Q4_K_M con `llama-quantize` (build b13435 de llama.cpp).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el adaptador. La innovacion tecnica destacable es el modo de razonamiento explicito ("Deep Thinking"), en el que el modelo genera un razonamiento interno delimitado por etiquetas think antes de producir la respuesta final, comportamiento heredado del modelo base y preservado tras la fusion del adaptador.

## Capacidades

- Generacion de texto conversacional en italiano e ingles.
- Razonamiento explicito mediante modo de pensamiento profundo (etiquetas think), que permite separar el proceso de razonamiento de la respuesta final.
- Razonamiento multi-paso y resolucion de problemas, gracias al modo de pensamiento.
- Ejecucion completamente offline en dispositivo tras la descarga del archivo GGUF.
- Compatibilidad con endpoints y herramientas del ecosistema llama.cpp: llama-server, Ollama, LM Studio y PocketPal AI.
- Soporte de plantilla de chat Jinja (`--jinja` en llama-server).
- Capacidades de vision y audio: no disponibles en esta version GGUF (el proyector de vision y audio no esta incluido).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en movil: mediante PocketPal AI en Android o iOS, el modelo permite mantener conversaciones multi-turno sin conexion a internet, siempre que el dispositivo tenga al menos 8 GB de RAM y unos 6 GB de almacenamiento libre. Es adecuado por su tamano reducido (5,3 GB en Q4_K_M) y su licencia permisiva.
- Razonamiento asistido en portatil sin GPU dedicada: con llama-server o LM Studio, el modelo puede resolver problemas de logica o matematicas paso a paso usando el modo de pensamiento, con una velocidad estimada de 6-7 tokens por segundo en CPU de escritorio (Intel i5-13400F).
- Prototipado de aplicaciones de IA local para desarrolladores: la compatibilidad con Ollama (`ollama run hf.co/TeraLab-it/Titanium-1.0-GGUF:Q4_K_M`) y con la API de llama-server en localhost:8080 permite integrar el modelo en pipelines de desarrollo sin coste de API ni dependencia de la nube.
- Procesamiento de texto en italiano: el adaptador de TeraLab esta orientado al italiano, por lo que el modelo es adecuado para tareas de redaccion, resumen o clasificacion de documentos en ese idioma en entornos con requisitos de privacidad (datos que no salen del dispositivo).
- Educacion y experimentacion con modelos cuantizados: el repositorio documenta el proceso completo de fusion de LoRA y cuantizacion, lo que lo convierte en una referencia practica para investigadores que quieran replicar el flujo con otros adaptadores.
- Despliegue en entornos con recursos limitados: al caber en equipos de sobremesa y portatiles sin GPU, el modelo sirve para aplicaciones internas de empresa donde no se justifica el coste de infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta version GGUF. La model card indica explicitamente que los benchmarks de Titanium 1.0 se midieron sobre el modelo original (no cuantizado) y no sobre este archivo; ademas, dichos resultados no se incluyen en la informacion proporcionada.

El unico dato de rendimiento disponible es la velocidad de generacion estimada en CPU de escritorio (Intel i5-13400F): aproximadamente 6-7 tokens por segundo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q4_K_M ocupa 5,3 GB; se recomienda un dispositivo con al menos 8 GB de RAM (la model card advierte de que en telefonos con menos de 8 GB la aplicacion puede ir lenta o cerrar el modelo).
- Almacenamiento: aproximadamente 6 GB libres para la descarga y carga del modelo.
- GPU recomendadas: no se especifican GPU concretas en la informacion disponible; el modelo esta pensado para ejecucion en CPU y en dispositivos moviles.
- Cabe en GPU de consumo: no hay datos especificos, pero con 5,3 GB de pesos en Q4_K_M es compatible con GPU de consumo con al menos 6-8 GB de VRAM (dato inferido del tamano del archivo, no confirmado por la model card).
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`), Ollama, LM Studio y PocketPal AI (Android/iOS).
- Latencia y throughput: ~6-7 tokens por segundo en CPU Intel i5-13400F; sin datos para GPU ni para moviles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos comparables (contexto, rendimiento) que permitan una comparativa rigurosa. Como referencia estructural, el modelo base es Gemma 4 E4B de Google DeepMind (Apache 2.0), del que Titanium 1.0 se diferencia por el adaptador LoRA de TeraLab orientado al italiano y al razonamiento explicito. No se han encontrado en la informacion disponible alternativas cuantizadas equivalentes con datos verificables para comparar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Solo texto: esta version GGUF no incluye el proyector de vision ni de audio, por lo que no admite imagenes ni audio.
- Cuantizacion Q4_K_M: la compresion a 4-6 bits por peso puede producir respuestas ligeramente distintas a las del modelo en precision completa; los benchmarks del modelo original no son directamente aplicables a este archivo.
- Idiomas limitados: solo italiano e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Contexto: no se especifica la longitud de contexto soportada, lo que supone un riesgo para planificar aplicaciones con ventanas largas.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos del adaptador ni del modelo base en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero se debe respetar la atribucion a TeraLab y a Google DeepMind (Gemma 4, Apache 2.0).
- Rendimiento en moviles: en telefonos con menos de 8 GB de RAM la aplicacion puede volverse lenta o cerrar el modelo; la velocidad en CPU de escritorio es de solo 6-7 tokens por segundo, insuficiente para aplicaciones interactivas exigentes.
- Repositorio recien creado (0 descargas y 0 likes en el momento de la consulta): no hay validacion comunitaria ni informes independientes de calidad.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/TeraLab-it/Titanium-1.0-GGUF
- Modelo original (adaptador): https://huggingface.co/TeraLab-it/Titanium-1.0
- Sitio web del proyecto: https://tera-lab.it/titanium
- Repositorio GitHub: https://github.com/maxpy9/teralab-titanium
- Script de exportacion: https://github.com/maxpy9/teralab-titanium/blob/main/edge/export_universal_edge.py
- llama.cpp: https://github.com/ggml-org/llama.cpp
