# shriyanscherry/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B es un modelo multimodal ("Omni") de Liquid AI que combina un modelo de lenguaje de aproximadamente 1.730 millones de parametros con capacidad de procesar imagenes y audio. Esta ficha corresponde a la réplica en formato GGUF publicada por el usuario `shriyanscherry`, pensada para ejecutar el modelo en local con llama.cpp dentro de la aplicación educativa NoCap, que corre en el dispositivo del estudiante.

La publicación no es un fine-tuning ni una cuantización propia del autor: según la model card, contiene dos archivos copiados byte a byte de la version oficial de Liquid AI (`LiquidAI/LFM3-Omni-2B-GGUF`), con la misma suma SHA-256. Se incluye un archivo de pesos del modelo de lenguaje cuantizado a Q4_K_M (1,1 GB) y un proyector multimodal `mmproj` en Q8_0 (507 MB) necesario para leer imagenes y audio.

Su relevancia practica reside en que permite desplegar un modelo multimodal de ~2B parametros en hardware de consumo mediante llama.cpp, con licencia LFM Open License v1.0. La información disponible sobre arquitectura, contexto y entrenamiento es muy limitada, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con proyector dedicado para imagen y audio; arquitectura del LLM base no detallada) |
| Parametros totales | 1.728.801.600 (~1,73B, según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (LLM) y Q8_0 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (llama.cpp) |

Archivos incluidos en el repositorio:

| Archivo | Tamano | Descripcion |
|---|---|---|
| `LFM3-Omni-2B-Q4_K_M.gguf` | 1,1 GB | Pesos del modelo de lenguaje |
| `mmproj-LFM3-Omni-2B-Q8_0.gguf` | 507 MB | Proyector multimodal (imagen y audio) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del LLM base ni sobre el proceso de entrenamiento. Los metadatos indican un total de 1.728.801.600 parametros y el repositorio incluye un proyector multimodal (`mmproj`) en Q8_0 que habilita la entrada de imagenes y audio, lo cual confirma la naturaleza "Omni" del modelo base `LiquidAI/LFM3-Omni-2B`.

Esta publicacion concreta es una copia sin modificaciones de los archivos oficiales de Liquid AI en formato GGUF, orientada a inferencia con llama.cpp. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO u otras) ni innovaciones tecnicas especificas del autor original.

## Capacidades

- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational`).
- Procesamiento multimodal: lectura de imagenes y audio mediante el proyector `mmproj` (segun la model card).
- Ejecucion local con llama.cpp, incluida la capacidad de correr en dispositivo del usuario.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento ("thinking") u otras capacidades especiales: no disponible.

## Casos de uso

- Aplicaciones educativas en dispositivo: el modelo esta empaquetado para la app NoCap, que ejecuta el modelo en el equipo del estudiante con llama.cpp; encaja en entornos de aprendizaje donde no se quiere depender de la nube.
- Asistencia multimodal sin conexion: al incluir proyector de imagen y audio, permite hacer preguntas sobre fotos o notas de voz directamente en local, util en aulas o entornos sin internet fiable.
- Prototipado rapido de aplicaciones conversacionales: con 1,73B parametros y un archivo GGUF de 1,1 GB, es viable integrar un chatbot en una app de escritorio o movil para pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el Q4_K_M documentado permite medir calidad y velocidad frente a otras cuantizaciones del modelo oficial en un equipo modesto.
- Generacion de descripciones de contenido visual o audio: el proyector `mmproj` Q8_0 habilita transcribir o describir audio e imagenes en flujos automatizados simples.
- Uso privado con datos sensibles: ejecutar el modelo en local evita enviar audio, imagenes o texto a un servidor externo, lo que resulta adecuado en escenarios con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para el LLM en Q4_K_M mas unos 0,5 GB para el proyector multimodal Q8_0; en la practica, alrededor de 2-3 GB considerando buffers y contexto, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo esta pensado para llama.cpp, que funciona tanto en CPU como en GPU.
- Cabe en GPU de consumo: si, por tamano (~1,6 GB en disco) es compatible con tarjetas como RTX 3060/4060 o superiores e incluso con ejecucion en CPU, aunque no hay requisitos oficiales publicados.
- Opciones de despliegue: llama.cpp (formato GGUF con `mmproj` para multimodal); otras opciones (vLLM, Ollama, TGI) no estan documentadas para esta publicacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de fichas comparables en la informacion proporcionada para realizar una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-GGUF (esta publicacion) | ~1,73B | no disponible | Si (imagen y audio via mmproj) | lfm1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-Omni-2B (oficial) | ~1,73B (base) | no disponible | Si | lfm1.0 | Hugging Face (formatos oficiales) |
| Otros modelos ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una copia sin modificaciones de la publicacion oficial de Liquid AI; problemas del modelo original se heredan integramente.
- No se documentan sesgos conocidos, pero al no haber información sobre el dataset de entrenamiento no se puede descartar sesgo.
- Riesgo de alucinacion: como todo LLM de ~2B cuantizado a Q4_K_M, es previsible que tenga mayor tasa de errores que modelos mas grandes, aunque no hay mediciones publicadas.
- Limitaciones de contexto e idioma: no disponibles; verificar en la ficha oficial antes de uso en produccion.
- Restricciones de licencia: LFM Open License v1.0 (`lfm1.0`); revisar los terminos del archivo `LICENSE` antes de cualquier uso comercial, ya que la licencia no es de codigo abierto estandar.
- La cuantizacion Q4_K_M introduce perdida de precision frente a pesos originales, relevante en tareas sensible.
- El repositorio tiene 0 descargas y 0 likes y fue creado en enero de 2027: es una publicacion reciente y sin validacion comunitaria.
- Para uso multimodal en llama.cpp es imprescindible cargar tambien `mmproj-LFM3-Omni-2B-Q8_0.gguf`; sin el, las capacidades de imagen y audio quedan desactivadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shriyanscherry/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Publicacion oficial GGUF: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
- Sitio de Liquid AI: https://www.liquid.ai
- Licencia: archivo `LICENSE` en el repositorio (LFM Open License v1.0)
