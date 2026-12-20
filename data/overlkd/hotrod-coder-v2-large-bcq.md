# overlkd/HOTROD-CODER-v2-Large-BCQ

## Resumen

HOTROD-CODER v2 Large (BCQ) es una cuantizacion de alta precision del modelo Qwen/Qwen4-35B-A3B, publicada por OVERLKD Studio bajo el identificador overlkd/HOTROD-CODER-v2-Large-BCQ. Se trata de un modelo de generacion de texto orientado a programacion y uso general, distribuido en un formato propietario de cuantizacion denominado BCQ que requiere un cargador compatible (el motor HOT ROD del propio autor). No es un modelo nuevo entrenado desde cero, sino una compresion del checkpoint base de Qwen que asigna una media de 2,838 bits por peso de experto enrutado y ocupa 12,609 GiB de pesos residentes, frente a los 12,009 GiB de la variante original v2.

La relevancia de esta ficha reside en su enfoque: demuestra que un modelo MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos puede ejecutarse en hardware de consumo modesto, concretamente una AMD BC-250 con 16 GB de GDDR6 compartida mediante Vulkan (Mesa RADV) en Linux. El modelo declara un limite de contexto de hasta 1.048.576 posiciones para texto (incluida la salida generada) y 65.536 posiciones cuando se combina con entrada de imagen.

La evaluacion publicada por el autor es una medida de divergencia KL media respecto a Qwen en BF16 de 0,0461 sobre posiciones de tokens de asistente, unicamente cuantizando los expertos enrutados. El propio autor advierte que esta metrica no establece una mejora fiable en precision de tareas de codigo ni en latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B; cuantizacion BCQ con tabla de n-gramas |
| Parametros totales | 35.000 millones (heredados del modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones (heredados del modelo base, sufijo A3B) |
| Longitud de contexto | Hasta 1.048.576 posiciones en texto (incluida salida); 65.536 posiciones combinadas con imagen |
| Tipos de cuantizacion | BCQ (media de 2,838 bits por peso de experto enrutado); requiere cargador compatible |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (50 archivos de modelo, con tabla de n-gramas adyacente a los shards); no es safetensors ni GGUF estandar |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) del modelo Qwen4-35B-A3B, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Sobre ese checkpoint, OVERLKD aplica una cuantizacion BCQ que cuantiza exclusivamente los pesos de los expertos enrutados, dejando el resto de componentes en mayor precision. La media resultante es de 2,838 bits por peso de experto enrutado, lo que reduce el peso residente a 12,609 GiB.

El formato BCQ comparte estructura con la variante original HOTROD-CODER v2: 50 archivos de modelo, una tabla de n-gramas que debe mantenerse junto a los shards y verificacion de integridad mediante `sha256sum --strict --check SHA256SUMS`. El motor HOT ROD v1.4.2 incorpora decodificacion especulativa mediante MTP (multi-token prediction), activada por defecto en modo Auto, que puede liberar el estado de borrador a medida que crece el contexto. La entrada de imagen es opcional y requiere un proyector de vision F16 externo de Unsloth (899.283.200 bytes, SHA-256 `3805de49141d2695d7d399ec67766b9f9d9b5f7b00050c1f3e78b3793be77ac6`), suministrado con `--vision`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si el modelo base recibio RLHF o DPO. Los datos de entrenamiento corresponden al checkpoint Qwen4-35B-A3B original y no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de proposito general en ingles y aleman.
- Programacion y generacion de codigo, segun la orientacion declarada del modelo (tag `coding`).
- Razonamiento de multiples pasos y sesiones de agente con contexto creciente, segun las pruebas del motor HOT ROD.
- Recuperacion de informacion en contextos muy largos (hasta 1.048.576 posiciones en texto), con la advertencia del autor de que los prompts largos son costosos y la recuperacion puede fallar.
- Entrada de imagen opcional mediante proyector de vision externo, con limite combinado de 65.536 posiciones.
- Decodificacion especulativa MTP para acelerar la generacion en modo Auto.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible; el autor indica que los permisos y la ejecucion de herramientas los controla el cliente.
- No se documenta modo de razonamiento con etiquetas think ni capacidades de audio.

## Casos de uso

- Asistencia de programacion en local: el modelo puede generar y completar codigo en un equipo con GPU de consumo (por ejemplo, una AMD BC-250 con 16 GB de GDDR6 compartida) gracias a sus 12,609 GiB de pesos residentes y su cuantizacion BCQ de 2,838 bits por experto enrutado.
- Analisis de repositorios y ficheros extensos: con hasta 1.048.576 posiciones de contexto en texto, es adecuado para tareas de recuperacion y resumen sobre documentos muy largos, siempre que se acepte el coste de prefill elevado que advierte el autor.
- Sesiones de agente con contexto creciente: el motor HOT ROD libera el estado de borrador MTP a medida que crece el contexto, lo que permite mantener conversaciones indexadas de larga duracion; en una prueba con 535.548 posiciones cacheadas se midieron 244,39 tokens/s de prefill fresco y 37,31 tokens/s de decodificacion.
- Generacion de codigo en pipelines de desarrollo: el modelo puede integrarse en flujos de revision o generacion de parches, aunque el autor recomienda revisar y probar el codigo generado antes de usarlo.
- Procesamiento de documentacion tecnica bilingue ingles-aleman: al declarar soporte para en y de, es util en entornos de documentacion o atencion tecnica en esos dos idiomas.
- Experimentacion con cuantizacion extrema en MoE: sirve como referencia para investigadores que estudian el impacto de cuantizar solo los expertos enrutados, con una divergencia KL media de 0,0461 frente a BF16.
- Escenarios con entrada de imagen: mediante el proyector de vision F16 opcional, puede abordar tareas de descripcion o interpretacion de imagenes dentro del limite combinado de 65.536 posiciones, aunque el autor no detalla la calidad en estas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

La unica metrica de evaluacion publicada es la divergencia KL media respecto a Qwen en BF16 sobre posiciones de tokens de asistente, con los expertos enrutados cuantizados:

| Metrica | HOTROD-CODER v2 Large (BCQ) | HOTROD-CODER v2 original (BCQ) |
|---|---|---|
| Divergencia KL media (BF16, posiciones de asistente) | 0,0461 | 0,0521 |
| Pesos residentes | 12,609 GiB | 12,009 GiB |

El autor advierte explicitamente que esta medida no establece una mejora fiable en precision de tareas de codigo ni en latencia.

Mediciones de rendimiento del motor HOT ROD v1.4.2 en una AMD BC-250 (16 GB GDDR6 compartida, Vulkan/Mesa RADV, Linux):

| Escenario | Prefill fresco | Decodificacion |
|---|---|---|
| Sesion de texto indexada con 535.548 posiciones cacheadas (limite de motor 1.048.576) | 244,39 tokens/s | 37,31 tokens/s |

## Requisitos de hardware

- VRAM estimada para inferencia: 12,609 GiB de pesos residentes, mas memoria de runtime para contexto y, opcionalmente, entrada de imagen.
- GPU de referencia del autor: AMD BC-250 con 16 GB de GDDR6 compartida, mediante Vulkan (Mesa RADV) en Linux.
- No se documenta compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090) ni con CUDA en la informacion disponible.
- Cabe en GPU de consumo con al menos 16 GB de memoria compartida o dedicada, segun la configuracion de referencia.
- Opciones de despliegue: exclusivamente el motor HOT ROD (v1.4.2 o superior) con cargador compatible con BCQ; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 244,39 tokens/s de prefill fresco y 37,31 tokens/s de decodificacion en la prueba citada con 535.548 posiciones cacheadas; el autor indica que la memoria de contexto, la configuracion de GPU y la velocidad de almacenamiento afectan al rendimiento.
- La tabla de n-gramas se lee desde disco, lo que introduce dependencia del almacenamiento.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| HOTROD-CODER v2 Large (BCQ) | 35B / ~3B | 1.048.576 (texto); 65.536 con imagen | Apache 2.0 | BCQ (cargador propietario) | Hugging Face, 219 descargas |
| HOTROD-CODER v2 (BCQ) | 35B / ~3B | No disponible | Apache 2.0 | BCQ | Hugging Face |
| Qwen4-35B-A3B (base) | 35B / ~3B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Pesos originales del modelo base | Hugging Face (Qwen/Qwen4-35B-A3B) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada. La unica comparacion cuantitativa disponible es la divergencia KL media frente a Qwen en BF16 (0,0461 para Large frente a 0,0521 para la variante original v2).

## Limitaciones y advertencias

- La evaluacion publicada mide divergencia KL, no precision en tareas; el autor reconoce que no demuestra mejora en precision de codigo ni en latencia.
- Los prompts largos son costosos de procesar y la recuperacion de informacion en contextos extensos puede fallar, segun el propio autor.
- El codigo generado debe revisarse y probarse antes de usarlo en produccion.
- Los permisos y la ejecucion de herramientas dependen del cliente, no del modelo.
- El formato BCQ exige un cargador compatible (motor HOT ROD); no es interoperable con vLLM, llama.cpp, Ollama ni TGI.
- La tabla de n-gramas debe mantenerse junto a los shards y se lee desde disco, lo que afecta al despliegue y al rendimiento.
- El soporte de imagen requiere descargar un proyector de vision F16 externo de Unsloth y verificar su SHA-256.
- Idiomas declarados limitados a ingles y aleman; no se documenta soporte de castellano.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion medido ni datos de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse LICENSE y NOTICE para la revision upstream, las modificaciones y la atribucion.
- El modelo tiene 219 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/overlkd/HOTROD-CODER-v2-Large-BCQ
- Variante original HOTROD-CODER v2 (BCQ): https://huggingface.co/overlkd/HOTROD-CODER-v2-BCQ
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de instalacion HOT ROD v1.4.2: https://github.com/ronnyplayplace-bot/overlkd-hot-rod/blob/v1.4.2/INSTALL.md
- Cliente Pi y extension de navegador opcional: https://github.com/ronnyplayplace-bot/overlkd-hot-rod/blob/v1.4.2/client/README.md
- Resultados y limitaciones (UPDATE6): https://github.com/ronnyplayplace-bot/overlkd-hot-rod/blob/v1.4.2/UPDATE6.md
- Guia de instalacion HOT ROD v1.3.0: https://github.com/ronnyplayplace-bot/overlkd-hot-rod/blob/v1.3.0/INSTALL.md
- Mediciones de velocidad y limitaciones v1.3.0: https://github.com/ronnyplayplace-bot/overlkd-hot-rod/blob/v1.3.0/INSTALL.md#measurements
- Proyector de vision F16 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/3260a77d6f04ad2a5b227b1915b6a1d148140fad/mmproj-F16.gguf
- Juegos de demostracion: https://overlkd.com/hotrod/
