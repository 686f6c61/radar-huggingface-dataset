# palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-4.0bpw

## Resumen

paxa-poopeyasr-50m-S4X-RPQ-v1.1-4.0bpw es una version cuantizada a 4,0 bits por peso (bpw) del modelo de reconocimiento automatico del habla paxalabs/paxa-poopeyasr-50m, publicado por palmfuture. El modelo original es un sistema ASR de unos 50 millones de parametros orientado a transcripcion en tailandes e ingles, incluyendo cambios de idioma (code-switching) dentro de una misma locucion, con salida CTC y capacidad de streaming y ejecucion en dispositivo.

La relevancia principal de esta variante es que comprime el modelo base mediante cuantizacion secuencial post-entrenamiento (sequential-ptq) hasta 4,0 bpw con el esquema S4X-RPQ v1.1, basado en trellis y RHT-128 segun los tags del repositorio. El objetivo es reducir el espacio en disco y la memoria necesarios (el repo ocupa unos 0,1 GB) para desplegar ASR en entornos con restricciones de hardware, como moviles o dispositivos embebidos, manteniendo el soporte de tailandes, ingles y code-switching. Es un modelo especializado y de nicho, con pocas descargas (34) y un unico like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR con salida CTC; el tag S4X hace referencia al esquema de cuantizacion, no se especifica la arquitectura de red subyacente) |
| Parametros totales | 26.363.837 (segun metadatos del Hub para los pesos almacenados; el nombre del modelo indica 50M para el modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR, no se especifica ventana de audio en la informacion proporcionada) |
| Tipos de cuantizacion | 4,0 bpw, cuantizacion secuencial post-entrenamiento (sequential-ptq), esquema S4X-RPQ v1.1 con trellis y RHT-128; el tag de 8-bit tambien aparece en el repositorio |
| Idiomas soportados | Tailandes (th) e ingles (en), con soporte de code-switching |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base paxalabs/paxa-poopeyasr-50m: no se especifica si es un transformer, un modelo hibrido u otra arquitectura, ni el numero de capas o dimensiones. Los metadatos indican que la salida es CTC y que el modelo esta pensado para streaming y ejecucion on-device, ademas de soportar tailandes, ingles y cambio de idioma. El nombre del modelo base sugiere del orden de 50 millones de parametros, mientras que los pesos almacenados en este repositorio suman 26.363.837 parametros, cifra coherente con un modelo cuantizado/empaquetado aunque no se detalla la correspondencia exacta.

El proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas) no esta disponible en la informacion proporcionada. Respecto a la variante cuantizada, los tags indican que se ha aplicado cuantizacion secuencial post-entrenamiento (sequential-ptq) con el metodo S4X-RPQ version 1.1 a 4,0 bpw, empleando trellis y rotaciones RHT-128. No se aportan metricas de degradacion de precision respecto al modelo base.

## Capacidades

- Reconocimiento automatico del habla (ASR) y transcripcion speech-to-text en tailandes e ingles.
- Soporte de code-switching: transcripcion de locuciones que alternan tailandes e ingles.
- Salida CTC, adecuada para decodificacion streaming.
- Orientado a ejecucion en dispositivo (on-device), segun los tags del repositorio.
- Modelo cuantizado a 4,0 bpw para reducir huella de memoria y almacenamiento.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido (no aplica a un modelo ASR).

## Casos de uso

- Subtitulado en tiempo real de reuniones bilingues tailandes-ingles: el modelo puede integrarse en un pipeline de captura de audio y decodificacion CTC en streaming para generar subtitulos con cambios de idioma dentro de una misma frase.
- Transcription de atencion al cliente en call centers de Tailandia: permite procesar grabaciones o llamadas en vivo donde los operadores mezclan tailandes e ingles (terminos tecnicos, nombres de producto) con un modelo de baja huella de memoria.
- Dictado en aplicaciones moviles: su tamano reducido (repo de 0,1 GB a 4,0 bpw) y su orientacion on-device lo hacen apto para integrar dictado por voz sin depender de la nube.
- Indexacion y busqueda de contenido audiovisual: transcripcion masiva de videos o podcasts en tailandes para generar indices de texto buscables, aprovechando la cuantizacion para reducir costes de almacenamiento en el servidor.
- Asistentes de voz embebidos en dispositivos IoT o edge: el modelo puede ejecutarse en hardware con poca memoria para comandos de voz en tailandes o ingles, siempre que la latencia del hardware lo permita (no se han publicado datos de latencia).
- Generacion de subtitulos accesibles para television y plataformas locales: transcripcion de contenido con mezcla de idiomas para cumplir requisitos de accesibilidad en el mercado tailandes.
- Prototipado de investigacion en ASR multilingue: como punto de partida para experimentos de fine-tuning o evaluacion de tecnicas de cuantizacion (S4X-RPQ) en modelos ASR pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de WER (word error rate), ni comparativas de precision frente al modelo base, ni mediciones de latencia o throughput para esta variante cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 26,36 millones de parametros cuantizados a 4,0 bpw, los pesos ocupan aproximadamente 13 MB, por lo que la memoria necesaria es muy baja; el consumo real dependera del runtime y del buffer de audio.
- GPU recomendadas: no se especifican. Por tamano, el modelo es apto para cualquier GPU consumer, e incluso para CPU y dispositivos embebidos, segun la orientacion on-device indicada en los tags.
- Cabe en GPU consumer: si, por tamano (repo de 0,1 GB) cabe en cualquier GPU consumer moderna; no se detallan modelos concretos.
- Opciones de despliegue: el repositorio usa PyTorch y safetensors; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI (ninguno de estos runtimes es habitual para un modelo ASR CTC de este tipo). El acceso es restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones antes de descargar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos de ASR tailandes-ingles cuantizados. La unica comparacion directa posible es con el modelo base:

| Modelo | Parametros | Cuantizacion | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-4.0bpw | 26.363.837 (pesos almacenados; base de ~50M) | 4,0 bpw (S4X-RPQ v1.1) | th, en | CC BY-SA 4.0 | Restringido (gated) |
| paxalabs/paxa-poopeyasr-50m | No disponible | No cuantizado (no especificado) | th, en | No disponible en la informacion proporcionada | No disponible |

No se identifican en la informacion proporcionada otros modelos comparables.

## Limitaciones y advertencias

- Riesgo de degradacion por cuantizacion: al tratarse de una cuantizacion post-entrenamiento a 4,0 bpw, puede haber perdida de precision en la transcripcion (WER superior al modelo base); no se han publicado mediciones que lo cuantifiquen.
- Cobertura linguistica limitada: solo tailandes e ingles; no se garantiza el rendimiento en otros idiomas ni en acentos o variedades dialectales no representadas en el entrenamiento.
- Sesgos: no se dispone de informacion sobre sesgos demograficos, acentos o dominio de entrenamiento del modelo base.
- Riesgo de alucinacion en transcripcion: como todo modelo ASR, puede generar texto plausible pero incorrecto en audio ruidoso o con habla solapada; no hay datos de robustez.
- Restricciones de licencia: CC BY-SA 4.0 obliga a atribuir el autor y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios o con la incorporacion en sistemas cerrados.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede complicar pipelines automatizados.
- Madurez y soporte: 34 descargas y 1 like; comunidad muy pequena y sin garantias de mantenimiento.
- Ausencia de datos de rendimiento: no hay benchmarks publicados, ni latencia, ni comparativas con el modelo base, lo que dificulta evaluar su viabilidad en produccion.
- Modelo de nicho: orientado a ASR tailandes-ingles con streaming; otras capacidades (generacion de texto, razonamiento, codigo, tool calling) no estan soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-4.0bpw
- Modelo base: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Articulo referenciado en los tags (arXiv:2612.05198): https://arxiv.org/abs/2612.05198 (identificador tomado de los metadatos; no se ha verificado su contenido)
