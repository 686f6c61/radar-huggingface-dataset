# youyouyouyou/syki-ghost

## Resumen

syki-ghost es un modelo de autocompletado inline (ghost text) para japones, derivado por fine-tuning y compresion de `sbintuitions/sarashina2.2-0.5b` (MIT). Lo publica el autor `youyouyouyou` y lo cuantiza `youshinh`, y esta disenado exclusivamente para integrarse en syki, un editor Markdown nativo de Windows escrito en Rust y WebView2. Su proposito no es la generacion libre de texto, sino predecir la siguiente frase mientras el usuario escribe en japones y mostrarla en gris para confirmarla con la tecla Tab.

El modelo parte de una arquitectura transformer de 416,8 millones de parametros y se comprime mediante poda estructurada de capas (de 24 a 16), recorte del vocabulario japones a 24.000 tokens, destilacion de conocimiento sobre datos abiertos y sinteticos con Unlikelihood Loss, y cuantizacion imatrix IQ3_XXS. El resultado es un unico fichero GGUF de 178,21 MB que se ejecuta en CPU con 4 hilos a una latencia P50 de 85 ms, con un consumo de memoria en torno a 300 MB y un arranque en frio de unos 470 ms.

Su relevancia actual radica en que demuestra que un modelo de prediccion de texto util y con privacidad total (100 % local) cabe en un portatil sin GPU. En una evaluacion propia de 500 prompts japoneses y de CLI alcanza una tasa de salida limpia del 97,2 % en crudo y del 98,8 % con las salvaguardas de syki v0.1.2 o superior, con cero bucles en ese segundo modo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de sarashina2.2-0.5b, podado de 24 a 16 capas) |
| Parametros totales | 416.851.200 (modelo base); el fichero GGUF cuantizado ocupa 178,21 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (valor recomendado en los comandos de ejemplo) |
| Tipos de cuantizacion | IQ3_XXS con imatrix (unico fichero publicado) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de `sbintuitions/sarashina2.2-0.5b`. El proceso de compresion combina cuatro tecnicas: poda estructurada de capas (de 24 a 16), recorte del vocabulario japones a 24.000 tokens, destilacion de conocimiento sobre datos abiertos y sinteticos con Unlikelihood Loss, y cuantizacion imatrix IQ3_XXS. El autor declara que el entrenamiento, la destilacion y la calibracion de la cuantizacion se hicieron exclusivamente con datos abiertos y sinteticos.

No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion principal no es arquitectonica sino de ingenieria: la combinacion de poda, recorte de vocabulario, destilacion y cuantizacion agresiva produce un modelo de 178 MB que mantiene una tasa de prediccion limpia del 97,2 % en crudo sobre 500 prompts, con latencia P50 de 85 ms en CPU de 4 hilos.

## Capacidades

- Prediccion de texto inline (ghost text) en japones: sugiere la continuacion de la frase que el usuario esta escribiendo.
- Generacion de texto corto: el uso previsto limita la salida a unos 24 tokens con parada en salto de linea.
- Inferencia en CPU sin GPU: latencia P50 de 85 ms y media de 111 ms con 4 hilos.
- Despliegue local con privacidad total: no requiere envio de datos a servidores externos.
- Compatibilidad con la API `/v1/completions` de `llama-server` (endpoints compatibles con OpenAI).
- Integracion con las salvaguardas de syki v0.1.2 o superior (repeat_penalty 1.05 y proteccion contra bucles y truncamientos).
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Autocompletado en el editor syki: el modelo se conecta al endpoint local de `llama-server` y devuelve la continuacion en gris mientras el usuario escribe japones, confirmandose con Tab; es adecuado por su latencia P50 de 85 ms, imperceptible al teclado.
- Escritura de notas confidenciales sin conexion: al ejecutarse 100 % en local con unos 300 MB de RAM, permite predecir texto en entornos air-gapped o con documentos sensibles sin enviar nada fuera del equipo.
- Portatiles sin GPU: con `-ngl 0 -t 4` funciona en cualquier CPU moderna de 4 hilos, por lo que sirve para equipos de gama baja o de empresa sin acelerador grafico.
- Integracion en herramientas de linea de comandos: el benchmark incluye prompts de CLI, de modo que puede usarse para predecir comandos o rutas en terminales japonesas.
- Generacion de borradores rapidos en japones: con temperatura 0, repeat_penalty 1,05 y max_tokens 24, produce continuaciones cortas y coherentes utiles para redactar frases iniciales.
- Despliegue con aceleracion opcional: con `-ngl 99` en Vulkan o CUDA se puede reducir aun mas la latencia en equipos con GPU, manteniendo el mismo fichero de 178 MB.
- Prototipado de asistentes de escritura local-first: sirve como componente de prediccion en aplicaciones de notas que prioricen privacidad y arranque rapido (unos 470 ms en frio).

## Benchmarks y rendimiento

Evaluacion propia del autor con 500 prompts japoneses y de CLI, `llama.cpp b12818`, 4 hilos de CPU, `temperature=0.0`, `max_tokens=24`, `stop=["\n"]`:

| Modo | Tasa limpia | Bucles | Vacios | Truncamientos sin resolver | Latencia (CPU 4 hilos) |
|---|---|---|---|---|---|
| Modelo en crudo (repeat_penalty=1.0, sin posprocesado) | 486/500 (97,2 %) | 2 (0,4 %) | 3 (0,6 %) | 5 (1,0 %) | P50 85 ms / media 111 ms |
| Con salvaguardas de syki v0.1.2+ (repeat_penalty=1.05 + proteccion de bucles y limites) | 494/500 (98,8 %); 99,8 % de limpieza visible | 0 (0,0 %) | 5 (1,0 %) | 1 (0,2 %) | P50 85 ms / media 111 ms |

Ademas, el autor reporta un arranque en frio de aproximadamente 470 ms, un consumo de memoria en CPU de unos 300 MB y un tamano de fichero de 178 MB. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; en CPU consume aproximadamente 300 MB de RAM.
- GPU recomendadas: opcional, cualquier GPU compatible con Vulkan o CUDA mediante `-ngl 99`; no se especifican modelos concretos.
- GPU de consumo: cabe en cualquier GPU de consumo, aunque el diseno esta orientado a CPU.
- CPU: funciona con 4 hilos; latencia P50 de 85 ms y media de 111 ms.
- Opciones de despliegue: `llama-server` de llama.cpp (endpoint `/v1/completions`), integracion nativa en syki v0.1.2+.
- Arranque en frio: aproximadamente 470 ms.
- Contexto de ejecucion recomendado: `-c 2048`, `-t 4` en CPU o `-ngl 99` en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de autocompletado en la informacion proporcionada. Como referencia estructural, el modelo base es `sbintuitions/sarashina2.2-0.5b` (MIT, japones, 416,8 M de parametros), del que este deriva por poda, recorte de vocabulario, destilacion y cuantizacion.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| syki-ghost | 416,8 M (base) | 2048 | MIT | GGUF IQ3_XXS (178 MB) | Especializado en ghost text japones, CPU-first |
| sarashina2.2-0.5b (base) | 416,8 M | no disponible | MIT | safetensors | Modelo general japones del que deriva |
| Otros modelos de autocompletado | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- Especializado exclusivamente en japones; no se documenta soporte de otros idiomas.
- Uso previsto limitado a ghost text y generacion corta (unos 24 tokens, parada en salto de linea); no es adecuado para generacion larga ni razonamiento complejo.
- Tasa de bucles del 0,4 % en crudo sin salvaguardas; requiere repeat_penalty 1,05 o las protecciones de syki v0.1.2+ para eliminarlos.
- Puede producir salidas vacias (0,6-1,0 % en el benchmark) y truncamientos sin resolver (1,0 % en crudo, 0,2 % con salvaguardas).
- Riesgo de alucinacion en las continuaciones sugeridas, aunque el alcance corto de la prediccion lo acota.
- No se documentan sesgos especificos; al derivar de un modelo japones, puede heredar sesgos del corpus original.
- Licencia MIT, que permite uso comercial, pero el modelo esta disenado y optimizado para syki; su uso fuera de ese entorno requiere configuracion manual.
- Un unico fichero cuantizado (IQ3_XXS); no hay versiones en otros formatos o precisiones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/youyouyouyou/syki-ghost
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b
- Repositorio syki: https://github.com/youshinh/syki
- Descarga del GGUF: https://huggingface.co/youshinh/syki-ghost/resolve/main/syki-ghost-v3.1-IQ3_XXS.gguf
- Video de presentacion (EN): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
- Releases de syki: https://github.com/youshinh/syki/releases/latest
