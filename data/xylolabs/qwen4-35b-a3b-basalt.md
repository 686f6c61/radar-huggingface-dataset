# Xylolabs/Qwen4-35B-A3B-Basalt

## Resumen

Qwen4-35B-A3B-Basalt es un paquete de pesos cuantizados del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por Xylolabs el 19 de diciembre de 2026 y actualizado el 28 de diciembre de 2026. El modelo base es un transformer causal con codificador de vision, de tipo mixto (MoE) con 35B parametros totales y 3B activos, disenado para inferencia eficiente en local y para flujos agenticos de largo horizonte.

Basalt no es un modelo nuevo sino un formato de empaquetado y cuantizacion ("packs") pensado para GPUs NVIDIA Blackwell. Ofrece cuatro variantes: tres con cuantizacion STQ (2.25, 3 y 4 bits por peso) y una en NVFP4 nativo. La variante de 3 bpw ocupa 28,37 GB y la NVFP4 34,25 GB, lo que permite desplegar un modelo de 35B en una unica GPU Blackwell de gama alta con una divergencia KL media de 0,0720 y 0,0558 respectivamente frente al modelo BF16.

Su relevancia radica en que reduce el coste de servir un modelo de 35B con ventana de contexto nativa de 1.000.000 tokens, soporte de imagenes y capacidades agenticas, manteniendo licencia Apache 2.0. El repo completo pesa 120,4 GB porque incluye todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; hibrido de atencion lineal y atencion dispersa, con embeddings n-gram |
| Parametros totales | 35B (denominacion del modelo base) |
| Parametros activos | 3B (modelo MoE, segun la denominacion A3B) |
| Longitud de contexto | 1.000.000 tokens (nativa, modelo base) |
| Tipos de cuantizacion | STQ 2.25 bpw, STQ 3 bpw, STQ 4 bpw, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .basalt (formato propietario de Xylolabs, servido con la herramienta basalt); el modelo base se publica en safetensors para Transformers |

Tamanos de los packs disponibles:

| Variante | Tamano | Wiki KL | Chat KL | Held KL | Mean KL |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-STQ-2.25bpw.basalt | 25,35 GB | 0,1613 | 0,0846 | 0,1464 | 0,1307 |
| Qwen4-35B-A3B-STQ-3bpw.basalt | 28,37 GB | 0,0899 | 0,0426 | 0,0837 | 0,0720 |
| Qwen4-35B-A3B-STQ-4bpw.basalt | 32,40 GB | 0,0537 | 0,0254 | 0,0538 | 0,0443 |
| Qwen4-35B-A3B-NVFP4.basalt | 34,25 GB | 0,0654 | 0,0274 | 0,0747 | 0,0558 |

La divergencia KL se mide frente al modelo base en BF16 (menor es mejor).

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina un transformer causal de tipo MoE con un codificador de vision, y emplea una arquitectura hibrida de atencion lineal y atencion dispersa. Segun la documentacion de Qwen, esta eleccion reduce el consumo de cache KV y acelera la inferencia en secuencias largas, lo que habilita la ventana nativa de 1.000.000 tokens. Ademas integra embeddings n-gram, que mejoran la calidad sin anadir coste computacional ni memoria adicional. El modelo base ha pasado por etapas de preentrenamiento y postentrenamiento; la model card no detalla el numero de tokens ni la composicion del dataset. El repositorio base incluye un modulo de prediccion multi-token (MTP), actualizado el 7 de diciembre de 2026 para acelerar la generacion sin cambiar los pesos del modelo principal.

El paquete Basalt anade dos componentes propios: cuantizacion STQ de los expertos enrutados por debajo de 4,5 bpw (destinada a entornos con memoria limitada) y un backend CUDA sobre NVIDIA Blackwell con decodificacion especulativa DFlash 2 (se puede desactivar con `--spec 0`). El servidor `basalt serve` admite opciones como `--kv nvfp4` (cache KV cuantizada), `--ple-io direct` (lectura de la tabla n-gram desde almacenamiento) y `--vision dynamic`.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 35B con solo 3B parametros activos por token.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Contexto nativo de hasta 1.000.000 tokens para tareas de largo alcance.
- Capacidades agenticas de largo horizonte: el modelo base se describe como orientado a flujos de trabajo de conocimiento sostenidos y tareas multiturno con herramientas.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas de software profesional.
- Eficiencia de tokens mejorada: segun Qwen, requiere menos rondas de interaccion y un razonamiento mas conciso en todos los niveles de esfuerzo.
- Decodificacion especulativa acelerada mediante el modulo MTP del modelo base y DFlash 2 en Basalt.
- Soporte de function calling: no confirmado en la informacion disponible para el modelo base; la model card menciona herramientas integradas solo en el servicio Qwen Cloud.
- Idiomas concretos: no disponible.

## Casos de uso

- Atencion al cliente automatizada: con una ventana de 1.000.000 tokens, el modelo puede mantener conversaciones e hilos de soporte muy largos sin truncar historial, y la cuantizacion de 3 bpw permite servirlo en una sola GPU.
- Analisis de documentos extensos con imagenes: el pipeline image-text-to-text permite procesar PDFs escaneados, informes con graficos o capturas de pantalla en una misma pasada.
- Asistentes de codigo en frontend y videojuegos: Qwen destaca en desarrollo visual y creativo, y Basalt reduce el coste por inferencia al ejecutar solo 3B parametros activos.
- Agentes que ejecutan tareas multiturno con herramientas: el modelo base esta disenado para horizontes largos y reduce el numero de rondas de interaccion, lo que abarata los pipelines agenticos.
- Despliegue local en estaciones de trabajo con GPU Blackwell: la variante NVFP4 de 34,25 GB encaja en una GPU Blackwell de gama alta y permite atencion con cache KV tambien en NVFP4.
- Evaluacion y comparativa de cuantizaciones: investigadores pueden comparar las variantes STQ 2.25, 3 y 4 bpw con sus valores de KL frente a BF16 usando los mismos prompts.
- Inferencia de baja latencia en entornos con memoria limitada: la variante STQ 2.25 bpw de 25,35 GB reduce el requisito de VRAM a costa de mayor divergencia KL (0,1613 en Wiki).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en el texto disponible; remite a un archivo BENCHMARKS.md del repositorio. Los unicos datos de calidad publicados son las divergencias KL frente al modelo BF16:

| Variante | Mean KL |
|---|---:|
| STQ 2.25 bpw | 0,1307 |
| STQ 3 bpw | 0,0720 |
| NVFP4 | 0,0558 |
| STQ 4 bpw | 0,0443 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Las variantes Basalt estan disenadas para GPUs NVIDIA Blackwell; no se documenta compatibilidad con generaciones anteriores.
- VRAM estimada: 25,35 GB para STQ 2.25 bpw, 28,37 GB para STQ 3 bpw, 32,40 GB para STQ 4 bpw y 34,25 GB para NVFP4, solo pesos; hay que sumar cache KV (cuantizable a NVFP4) y activaciones, por lo que los requisitos reales son mayores.
- GPU recomendadas: GPUs NVIDIA Blackwell (por ejemplo, B200 o RTX 5090), segun la model card.
- Opciones de despliegue: servidor `basalt serve` con las opciones `--kv nvfp4`, `--ple-io direct`, `--vision dynamic` y `--spec 0`. El modelo base admite Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esos frameworks no consumen el formato .basalt.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Basalt | 35B totales, 3B activos | 1.000.000 tokens | Apache 2.0 | Packs .basalt, 120,4 GB el repo | Cuantizacion STQ/NVFP4, solo Blackwell |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1.000.000 tokens | Apache 2.0 | safetensors, Transformers, vLLM, SGLang, TokenSpeed | Referencia BF16; mayor huella de memoria |
| Otras cuantizaciones GGUF del modelo base | no disponible | no disponible | no disponible | no disponible | No se han encontrado en la informacion proporcionada |

No se dispone de comparaciones con modelos de la misma categoria y tamano distintas del base en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en GPUs NVIDIA Blackwell y con el servidor `basalt`, por lo que no es portable a otros entornos sin reconversion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los valores KL muestran una degradacion medible frente al BF16, mayor en STQ 2.25 bpw (0,1307 de KL medio).
- Las variantes por debajo de 4,5 bpw en los expertos enrutados estan pensadas para entornos con memoria limitada; la propia model card lo advierte.
- Idiomas soportados y sesgos no estan documentados en la informacion disponible.
- La ID de descargas (1.750) y likes (1) indican un uso comunitario bajo; hay menos validacion publica que en el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repo y la licencia del modelo base.
- El formato .basalt y la herramienta `basalt` son propietarios de Xylolabs; la dependencia de una herramienta de terceros para servir los pesos es un riesgo para produccion.
- La decodificacion especulativa DFlash 2 puede afectar a la reproducibilidad; se recomienda `--spec 0` cuando se necesiten salidas deterministas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de despliegue Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-basalt/
- Repositorio basalt: https://github.com/jesdga95/basalt
- Blog de Qwen4-Max (contexto de la arquitectura): https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Licencia Apache 2.0: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Basalt/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Basalt/blob/main/NOTICE
- Benchmarks: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Basalt/blob/main/BENCHMARKS.md
