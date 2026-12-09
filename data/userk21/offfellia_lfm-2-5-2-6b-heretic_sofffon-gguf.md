# Userk21/OFFFELLIA_LFM-2.5-2.6B-heretic_Sofffon.gguf

## Resumen

OFFFELLIA_LFM-2.5-2.6B-heretic_Sofffon.gguf es una publicacion de pesos en formato GGUF alojada en Hugging Face por el usuario Userk21. El nombre sugiere una derivacion del modelo LFM-2.5 de 2.6B parametros (familia Liquid Foundation Model de Liquid AI), posiblemente sometida a un proceso de "abliteracion" o "desbloqueo" (heretic) y posteriormente cuantizada a GGUF. No obstante, la model card publicada no contiene informacion tecnica sobre el modelo en si: el contenido del README corresponde integramente a la documentacion de un fork de llama.cpp, no a la ficha del modelo.

El repositorio ocupa 8.6 GB, un tamano considerable para un modelo de 2.6B parametros, lo que sugiere la presencia de multiples ficheros de cuantizacion o pesos en precision alta. El pipeline no esta declarado, la licencia no esta disponible y no se especifican idiomas soportados. El modelo tiene cero descargas y cero likes en el momento de la consulta, y fue creado el 9 de diciembre de 2026.

La relevancia de esta ficha es limitada: se trata de una publicacion sin documentacion tecnica verificable. Cualquier evaluacion rigurosa requeriria acceso a la model card original del modelo base LFM-2.5-2.6B y a los detalles del proceso de modificacion aplicado, datos que no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere LFM-2.5, familia Liquid Foundation Model) |
| Parametros totales | 2.6B (inferido del nombre del repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el script de ejemplo de llama.cpp usa `-c 120000`, pero no es un dato del modelo) |
| Tipos de cuantizacion | GGUF; el nombre del fichero de ejemplo menciona Q6_K, pero no se confirma que el repo contenga esa unica cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 8.6 GB |

## Arquitectura y entrenamiento

No disponible. La model card no describe la arquitectura del modelo, los datos de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF, DPO o similares. El nombre "LFM-2.5" apunta a la familia Liquid Foundation Model de Liquid AI, cuyos modelos base emplean arquitecturas hibridas con capas de atencion y componentes de tipo SSM/convolucionales, pero esta afirmacion no puede confirmarse con la informacion proporcionada.

El sufijo "heretic" es habitual en la comunidad para designar modelos a los que se ha aplicado un proceso de abliteracion (eliminacion de la direccion de rechazo en el espacio de activaciones) con el objetivo de reducir las negativas del modelo ante ciertas peticiones. El sufijo "Sofffon" no tiene significado documentado en la informacion disponible. No se detalla el procedimiento de cuantizacion ni la herramienta empleada (llama.cpp, quantize, etc.).

## Capacidades

- Generacion de texto: capacidad esperada de un modelo de 2.6B parametros, pero no verificada en la informacion disponible.
- Razonamiento y codigo: no disponible.
- Soporte de tool calling / function calling: no disponible para el modelo; el README menciona flags `--tools all` y `--agent` del servidor de llama.cpp, que son opciones del runtime, no del modelo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible. El README menciona `--reasoning on` como flag del servidor, no como caracteristica confirmada del modelo.
- Efecto de la abliteracion: si se confirma el proceso "heretic", cabria esperar una reduccion de rechazos, pero no hay datos que lo verifiquen.

## Casos de uso

- Inferencia local en hardware de consumo: un modelo de 2.6B en GGUF puede ejecutarse en GPU de gama media o incluso en CPU con llama.cpp, lo que lo hace adecuado para prototipos offline en portatiles. La viabilidad concreta depende de la cuantizacion disponible en el repo.
- Experimentacion con modelos abliterados: util para investigadores que estudian el efecto de la abliteracion en el comportamiento de rechazo y en la calidad general del modelo, comparando contra el modelo base.
- Despliegue en entornos sin conectividad: el README del fork de llama.cpp enfatiza la compilacion 100% offline, lo que encaja con escenarios de laboratorio aislado o sistemas air-gapped.
- Generacion de texto asistida en local: tareas de redaccion, resumen o clasificacion en entornos donde no se desea enviar datos a la nube, siempre que la calidad del modelo base sea suficiente.
- Evaluacion comparativa de cuantizaciones: el tamano del repo (8.6 GB) sugiere varias variantes; util para medir la degradacion entre niveles de cuantizacion en un modelo pequeno.
- Base para fine-tuning posterior: al ser un modelo de 2.6B, es manejable para ajuste fino en una sola GPU, aunque la licencia no disponible impide confirmar si el uso comercial esta permitido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Para un modelo de 2.6B parametros, una cuantizacion Q4 requeriria del orden de 1,5-2 GB de pesos mas overhead de contexto; una Q6_K, en torno a 2,2-2,5 GB. Estas cifras son estimaciones genericas para ese tamano, no datos confirmados del repo.
- GPU recomendadas: no disponible. Por tamano, cabria en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y GPUs de datacenter (A100, H100) sin problema, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 2.6B, pero no confirmado.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y potencialmente otros runtimes compatibles con GGUF. El README incluye un comando de ejemplo para `llama-server` con flags como `-ngl 99`, `--n-cpu-moe 99`, `-c 120000`, `-ctk q8_0`, `-ctv q8_0` y `-fa on`, pero dichos flags corresponden a la configuracion del fork, no a requisitos del modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OFFFELLIA_LFM-2.5-2.6B-heretic_Sofffon | 2.6B (inferido) | no disponible | no disponible | GGUF | Hugging Face (0 descargas) |
| Modelo base LFM-2.5-2.6B (Liquid AI) | 2.6B | no disponible en esta ficha | no disponible en esta ficha | safetensors / GGUF | Hugging Face |
| Qwen2.5-3B | 3B | 32K (tipico) | Apache 2.0 (tipico) | safetensors, GGUF | Hugging Face |
| Llama-3.2-3B | 3B | 128K (tipico) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |

Nota: los datos de los modelos comparables son orientativos y no proceden de la informacion proporcionada en esta busqueda; deben verificarse en sus fichas oficiales antes de usarse en produccion. La comparativa de rendimiento no puede establecerse porque no hay benchmarks publicados para el modelo descrito.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: la model card no describe arquitectura, entrenamiento, datos ni evaluacion. No es posible validar el modelo antes de usarlo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Tratar como no apto para produccion hasta verificar la licencia del modelo base y del proceso de derivacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; sin benchmarks no puede cuantificarse.
- Efecto de la abliteracion: si el sufijo "heretic" implica abliteracion, es probable una reduccion de rechazos ante peticiones sensibles, con posible degradacion de la coherencia y del alineamiento. No hay evaluacion publicada.
- Sesgos conocidos: no documentados. Al desconocerse los datos de entrenamiento, no puede evaluarse el sesgo.
- Limitaciones de contexto e idioma: no documentadas. El flag `-c 120000` del ejemplo de llama.cpp no debe interpretarse como la ventana de contexto real del modelo.
- Repositorio sin traccion: 0 descargas y 0 likes; sin comunidad que haya validado los pesos. Riesgo de ficheros corruptos o mal etiquetados.
- El contenido del README no corresponde al modelo: es documentacion de un fork de llama.cpp, lo que dificulta la trazabilidad y sugiere un empaquetado descuidado.
- Fecha de creacion futura (2026-12-09) respecto a la mayoria de referencias del ecosistema: conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Userk21/OFFFELLIA_LFM-2.5-2.6B-heretic_Sofffon.gguf
- DOI asociado: https://doi.org/10.57967/hf/12320
- llama.cpp (upstream): https://github.com/ggml-org/llama.cpp
- ggml: https://github.com/ggml-org/ggml
- Blog de llama.cpp v1.0.0: https://huggingface.co/blog/ggml-org/llama-cpp-v1
- Documentacion de operaciones de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/ops.md
- API REST de llama-server: https://github.com/ggml-org/llama.cpp/issues/9291
- API de lib llama: https://github.com/ggml-org/llama.cpp/issues/9289
