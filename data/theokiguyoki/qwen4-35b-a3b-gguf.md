# theokiGuyOKI/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la cuantizacion en formato GGUF del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y empaquetado para llama.cpp por el usuario theokiGuyOKI. Se trata de un modelo de arquitectura MoE (mixture of experts) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que permite un equilibrio entre capacidad y coste de inferencia. El modelo acepta entradas de texto, imagen y video, y genera texto.

La relevancia de esta publicacion radica en que pone a disposicion de la comunidad un modelo multimodal de gran tamano en cuantizaciones Q4_K_M y Q5_K_M listas para ejecutar en llama.cpp, sin necesidad de infraestructura de GPU de datacenter. La arquitectura `qwen4exp` incorpora ademas una tabla de embeddings n-gram PLE y tensores de prediccion multi-token (MTP), lo que lo situa en la estela de las tecnicas recientes de decodificacion especulativa y eficiencia en inferencia.

La licencia Apache-2.0 del modelo base facilita su uso comercial, aunque el repo de cuantizacion no documenta los idiomas soportados ni los datos de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4exp`), transformer con mezcla de expertos |
| Parametros totales | ~35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (los ejemplos de llama.cpp usan `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M (mmproj en F16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Segun la model card del repo de cuantizacion, la arquitectura se denomina `qwen4exp` e incluye una tabla de embeddings n-gram PLE (probablemente un mecanismo de embedding adicional sobre n-gramas) y tensores de prediccion multi-token (MTP), que habilitan decodificacion especulativa. El modelo es multimodal: procesa texto, imagen y video como entrada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La cuantizacion se realizo con llama.cpp (commit `d521ac5`) mediante conversion de safetensors a BF16 y posterior cuantizacion, sin uso de imatrix y sin fine-tuning ni edicion de pesos. Solo se publican las variantes Q4_K_M, Q5_K_M y el proyector de vision F16; no hay BF16, Q8, Q3 ni variantes IQ en esta release.

## Capacidades

- Generacion de texto y razonamiento general.
- Procesamiento de imagenes (image-text-to-text) mediante el proyector de vision F16.
- Procesamiento de video como entrada multimodal.
- Soporte de decodificacion especulativa mediante tensores MTP (dependiente de la version de llama.cpp y sus flags).
- Capacidades multilingues: no documentadas en la informacion disponible.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.

## Casos de uso

- **Analisis de documentos con imagenes:** el modelo puede recibir capturas, diagramas o paginas escaneadas junto con una pregunta en texto y devolver una respuesta razonada, gracias a su pipeline image-text-to-text y al proyector de vision F16.
- **Descripcion y resumen de video:** al aceptar video como entrada, puede generar resumenes o descripciones de clips, util para indexacion de contenido audiovisual o moderacion.
- **Asistente local con privacidad:** al ejecutarse en llama.cpp, permite desplegar un asistente multimodal en hardware propio sin enviar datos a la nube, adecuado para entornos con requisitos de confidencialidad.
- **Prototipado de aplicaciones multimodales:** la disponibilidad de cuantizaciones Q4_K_M y Q5_K_M facilita iterar rapidamente en el desarrollo de apps que combinan texto e imagen sin depender de APIs externas.
- **Generacion asistida en entornos con VRAM limitada:** la naturaleza MoE permite mantener los expertos en CPU (`--n-cpu-moe`) y descargar solo las capas activas en GPU, lo que habilita su uso en equipos de gama alta de consumo.
- **Investigacion en eficiencia de inferencia:** la inclusion de tensores MTP y embeddings PLE lo convierte en un banco de pruebas para estudiar decodificacion especulativa y arquitecturas MoE multimodales en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada:** Q4_K_M ocupa 33,6 GiB en disco; Q5_K_M, 38,2 GiB. Al ser MoE, todos los pesos deben estar cargables, aunque solo una fraccion se activa por token.
- **GPU recomendadas:** para cargar la totalidad de los pesos en GPU se necesita al menos una GPU con 40-48 GB (A100 40GB, A6000, L40S) o varias GPU. Con `--n-cpu-moe` se puede repartir parte de los expertos en CPU y usar GPU de menor VRAM.
- **Consumer GPU:** no cabe completo en una RTX 4090 (24 GB). Es viable con descarga parcial de expertos a CPU (`--n-cpu-moe 40`), a costa de latencia.
- **Opciones de despliegue:** llama.cpp (`llama-cli`, `llama-server`) con soporte para `qwen4exp` (aproximadamente v1.1.1+). Requiere incluir `--mmproj` para vision.
- **Latencia y throughput:** no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- **Sesgos:** no documentados; al no conocerse la composicion del dataset de entrenamiento, no se pueden evaluar sesgos especificos.
- **Alucinacion:** riesgo inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- **Contexto e idiomas:** la longitud de contexto no esta documentada y los idiomas soportados no se especifican. Los ejemplos de uso fijan `-c 8192`, lo que sugiere que este valor es seguro pero no necesariamente el maximo.
- **Licencia:** Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B por si difiere en la practica.
- **Caveats de produccion:** requiere una build de llama.cpp con soporte `qwen4exp`; las versiones anteriores no cargaran el modelo. No se incluyen variantes de alta precision (BF16/Q8) ni imatrix, lo que limita el ajuste fino de calidad. El repo tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del proceso de cuantizacion.
- **Formato:** al ser GGUF, no es directamente compatible con vLLM o TGI sin conversion previa.

## Enlaces

- Repo de cuantizacion: https://huggingface.co/theokiGuyOKI/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/theokiGuyOKI
