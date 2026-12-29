# netprojects/Qwen4-35B-A3B-pi-adapted-GGUF

## Resumen

Qwen4 35B A3B pi adapted · GGUF es una coleccion de cuantizaciones en formato GGUF derivadas de Qwen/Qwen4-35B-A3B, un modelo MoE de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token. Los ficheros los publica el usuario netprojects a partir del modelo harness-hub/Qwen4-35B-A3B-pi-adapted, en el que se ha fusionado el adaptador pi de Harness Hub sobre los pesos BF16 originales. El objetivo es ofrecer una version lista para llama.cpp y sus derivados en la que no hace falta cargar un adaptador independiente.

La particularidad del adaptador pi es que ajusta el modelo para funcionar como motor detras del agente de programacion pi en tres niveles de esfuerzo de razonamiento (low, high y xhigh). Segun los datos de Harness Hub, medidos sobre el modelo sin cuantizar, la precision se mantiene dentro del ruido respecto al modelo base en cada nivel de esfuerzo, con entre un 9 y un 11 % menos de tokens de salida en Terminal-Bench 2.1 y entre un 19 y un 33 % menos en SWE-bench Pro, ademas de menos llamadas a herramientas por intento resuelto.

El repositorio es relevante porque cubre desde Q2_K (25,2 GB) hasta Q8_0 (60,0 GB), incluye variantes LayerFit-Q2_K_XL, Q3_K_XL y Q4_K_XL, y acompana un fichero de proyeccion multimodal para entrada de imagen. La actualizacion del 22 de diciembre de 2026 reconstruyo todos los ficheros con el adaptador "all-effort" de Harness Hub y anadio los tamanos XL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con soporte multimodal mediante fichero mmproj |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B segun el nombre del modelo |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion de llama-server; el repositorio no declara un maximo oficial |
| Tipos de cuantizacion | Q2_K, LayerFit-Q2_K_XL, Q3_K_M, LayerFit-Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M (legado), Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero mmproj BF16 para vision |
| Modelo base | harness-hub/Qwen4-35B-A3B-pi-adapted (revision a611deb0), a partir de Qwen/Qwen4-35B-A3B (revision e45bb952) |
| Tarea del pipeline | image-text-to-text |
| Tamano del repositorio | 677,2 GB |
| Libreria | gguf (llama.cpp, build b12974 con soporte Qwen4) |

## Arquitectura y entrenamiento

El modelo es un MoE de Qwen4: el adaptador pi entrena 40 proyecciones de atencion y la fusion se realiza como W + (alpha/r)·B·A en float32 sobre los pesos BF16, segun la model card. Los pesos de Qwen4 incluyen MTP (multi-token prediction, segun la propia model card) y la conversion a GGUF se hizo con el conversor de llama.cpp. El adaptador no modifica la parte de vision; el fichero mmproj-BF16 se genera a partir de los pesos de vision originales de Qwen.

Los ficheros se cuantizan con imatrix y se evaluan con llama.cpp b12974 en cinco idiomas y ocho dominios. La version Q4_K_M obtiene una KL media de 0,058 frente al BF16 fusionado y 48/50 en GSM8K; Q3_K_XL, 0,093; Q2_K_XL, 0,152. Los tamanoes XL son un ajuste por capas (LayerFit) orientado a reducir la perdida de calidad en bits bajos. No hay datos publicados sobre el numero de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high y xhigh) mediante `chat_template_kwargs`.
- Generacion y edicion de codigo en un bucle de agente con llamadas a herramientas.
- Tool calling / function calling: se valido el retorno del resultado de una herramienta en cada fichero subido.
- Razonamiento multi-paso orientado a tareas de SWE y benchmark de terminales.
- Entrada de imagen (image-text-to-text) al cargar el mmproj BF16 con `--mmproj` (anade ~1 GB de memoria).
- Multilingue segun la evaluacion KL en cinco idiomas; la lista exacta de idiomas no esta publicada.
- La model card menciona etiquetas think y un modo de razonamiento controlado por esfuerzo.

## Casos de uso

- Agente de programacion automatizado: ejecutar pi o un harness compatible sobre llama-server con el modelo cuantizado, aprovechando que el adaptador reduce un 19-33 % los tokens de salida en SWE-bench Pro y las llamadas a herramientas por intento.
- Revisión de codigo en un CI/CD: servir el modelo con `llama-server` y exponerlo como endpoint OpenAI-compatible para llamar a herramientas de lint, diff o test.
- Resolución de incidencias en terminal: usar el fichero LayerFit-Q3_K_XL o Q4_K_XL en un Mac de 32-48 GB con `--lazy-mode on` para ejecutar agentes sobre logs y comandos.
- Atencion al cliente con contexto largo: la ventana de 32K tokens en el ejemplo permite conversaciones multi-turno con historial, aunque no hay benchmark de calidad conversacional publicado.
- Analisis de capturas e imagenes tecnicas: cargar `mmproj-Qwen4-35B-A3B-BF16.gguf` y usar el pipeline image-text-to-text para describir errores de pantalla, diagramas o tablas.
- Generacion de documentacion y resumenes de repositorios: el modo low/high/xhigh permite ajustar calidad frente a tokens de salida en tareas de transformacion de texto.
- Estudio de cuantizacion con imatrix: el repositorio publica KL por dominio y pruebas GSM8K de 50 preguntas, util para comparar cuantizaciones sobre el mismo modelo base.

## Benchmarks y rendimiento

Datas de la model card del autor:

| Metrica | Q2_K | Q2_K_XL (LayerFit) | Q3_K_XL (LayerFit) | Q4_K_M | Q4_K_XL | Q5_K_M | Q6_K | Q8_0 |
|---|---|---|---|---|---|---|---|---|
| Tamano del fichero | 25,2 GB | 28,0 GB | 30,9 GB | 35,2 GB | 38,8 GB | 41,0 GB | 51,3 GB | 60,0 GB |
| KL frente a BF16 (8 dominios) | – | 0,152 | 0,093 | 0,058 | – | – | – | – |
| GSM8K (aciertos sobre 50) | – | – | – | 48 | – | – | – | – |
| Memoria pico con 16K de contexto | 15 GB | 18 GB | 20 GB | 24 GB | 25 GB | 26 GB | 30 GB | 38 GB |

Las metricas KL y GSM8K se midieron con llama.cpp b12974; el autor advierte que el test de GSM8K de 50 preguntas es demasiado pequeno para diferencias de uno o dos aciertos. No se han publicado resultados de benchmarks comparativos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria en el test del autor con 16K de contexto: 15 GB (Q2_K), 18 GB (Q2_K_XL y Q3_K_M), 20 GB (Q3_K_XL), 24 GB (Q4_K_M), 25 GB (Q4_K_XL), 26 GB (Q5_K_M), 30 GB (Q6_K) y 38 GB (Q8_0).
- El autor indica compatibilidad con Mac de 24 GB (Q2_K), 32 GB (Q2_K_XL y Q3_K_XL), 48 GB (Q4_K_M, Q4_K_XL y Q6_K) y 64 GB (Q8_0). Q4_K_XL se recomienda en un Mac de 48 GB.
- Con `--lazy-mode on` la tabla de n-gramas reside en SSD, por lo que el requisito de memoria es menor que el tamano del fichero.
- El mmproj BF16 anade aproximadamente 1 GB de memoria.
- Despliegue: llama-server / llama.cpp b12974 o posterior con soporte Qwen4. No se mencionan soportes en vLLM, TGI, Ollama ni el formato general de GPU de consumo; las cifras de memoria no especifican arquitectura, por lo que no se puede confirmar el rendimiento en RTX 4090, A100 o H100.
- Latencia y throughput: no disponibles. El autor no publica tokens/s.
- Configuracion de ejemplo: `llama-server -m Qwen4-35B-A3B-pi-adapted-Q4_K_XL.gguf --mmproj mmproj-Qwen4-35B-A3B-BF16.gguf --jinja --lazy-mode on -ngl 99 -c 32768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-pi-adapted-GGUF | 35B totales / 3B activos | 32K en el ejemplo | GGUF Q2_K a Q8_0, XL | apache-2.0 | Hub (21.856 descargas) |
| harness-hub/Qwen4-35B-A3B-pi-adapted | 35B / 3B activos | no disponible | safetensors BF16 | no disponible en la informacion | Hub |
| netprojects/Qwen4-35B-A3B-GGUF | 35B / 3B activos | no disponible | GGUF | no disponible en la informacion | Hub |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | no disponible | no disponible | no disponible en la informacion | Hub |

No hay otros modelos comparables documentados en la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks publicados (Terminal-Bench 2.1 y SWE-bench Pro) corresponden al modelo sin cuantizar y los reporta Harness Hub; el autor de los GGUF no ha evaluado los ficheros cuantizados en esos benchmarks.
- La evaluacion de calidad de las cuantizaciones se limita a KL frente a BF16 en 8 dominios con 512 tokens de ventana y a 50 preguntas de GSM8K; puede no reflejar rendimiento en tareas largas de agente.
- La cuantizacion Q2_K (25,2 GB) no tiene datos de KL ni de GSM8K publicados.
- Q3_K_XL, Q2_K_XL, Q4_K_XL y el resto de XL no tienen prueba de GSM8K en la tabla, salvo Q4_K_M.
- Requiere una build de llama.cpp con soporte Qwen4 explicito (se uso b12974); versiones anteriores pueden no cargar los pesos o fallar.
- Los idiomas soportados no estan declarados; la evaluacion multilingual se limita a cinco idiomas en la prueba de KL.
- El adaptador pi no modifica las capacidades de vision; el fichero mmproj procede del repo base sin adaptar.
- La licencia apache-2.0 se declara para este repositorio; las condiciones del modelo base Qwen4 y del adaptador no aparecen en la informacion disponible.
- El repo pesa 677,2 GB por la suma de todas las cuantizaciones; descargar el conjunto completo exige un disco grande.
- Riesgo de alucinacion inherente a modelos de codigo: la model card no reporta tasas de alucinacion ni filtros de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Modelo pi-adapted en BF16: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GGUF de Qwen4 sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Agente pi: https://github.com/earendil-works/pi
- Rama de ficheros antiguos: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF/tree/older-files
