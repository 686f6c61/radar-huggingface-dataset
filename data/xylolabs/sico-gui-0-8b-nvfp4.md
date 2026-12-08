# Xylolabs/Sico-GUI-0.8B-NVFP4

## Resumen

Sico-GUI-0.8B-NVFP4 es una cuantizacion de precision FP4 del modelo multimodal microsoft/Sico-GUI-0.8B, publicada por Xylolabs bajo licencia MIT. El modelo original es un transformer de tipo image-text-to-text orientado a la comprension de interfaces graficas de usuario (GUI), y esta version reduce los pesos a 4 bits manteniendo el proyector visual y los pesos de vision en BF16. Con 852.985.920 parametros totales y un repositorio de 1,0 GB, el checkpoint esta pensado para despliegues con restricciones de memoria.

La relevancia de esta publicacion es doble: por un lado, demuestra la viabilidad de cuantizar a NVFP4 un modelo multimodal pequeno con perdida de calidad controlada (KL medio de 0,071267 en configuracion W4A16); por otro, documenta de forma transparente el proceso de calibracion mediante Full-Hessian Block-OBS e intra-block GPTQ con grupos de 16 pesos. El modelo base pertenece a la familia Qwen (tag `qwen3_5`), lo que condiciona parte de sus capacidades linguisticas y su tokenizador.

El checkpoint esta empaquetado en formato ModelOpt NVFP4 para transformers y vLLM. La aceleracion nativa W4A4 requiere hardware NVIDIA Blackwell, mientras que en Hopper se ejecuta como weight-only FP4 GEMM con activaciones BF16. La model card advierte de que la generacion de texto coherente solo se verifico con dos prompts greedy, lo que limita las garantias de robustez en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen, tag qwen3_5) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), vision y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (se aplica tambien la licencia del modelo base Qwen) |
| Formato de pesos | safetensors (ModelOpt NVFP4, 8-bit en tags) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal que procesa imagenes y texto para generar respuestas, disenado especificamente para tareas de comprension de interfaces graficas. Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento con la herramienta ModelOpt de NVIDIA, usando Full-Hessian Block-OBS combinado con GPTQ intra-bloque y grupos de 16 pesos. Los pesos de vision y el proyector multimodal se mantienen en BF16 para preservar la calidad de representacion visual.

La calibracion se realizo sobre tres conjuntos (WikiText-2, datos de chat y texto held-out), y la model card reporta KL de auto-distribucion frente al modelo BF16 original. No se especifican el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el esquema de cuantizacion NVFP4 con soporte para aceleracion W4A4 en Blackwell y weight-only FP4 en Hopper mediante `HummingNvFp4LinearKernel`.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones en formato chat.
- Comprension de imagenes de interfaces graficas (image-text-to-text) heredada del modelo base.
- Razonamiento multimodal sobre capturas de pantalla y elementos de UI.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en la model card).
- Modo thinking explicito: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo puede interpretar capturas de pantalla de una aplicacion y describir el estado de los elementos visuales, lo que permite generar aserciones en pipelines de QA sin escribir selectores fragiles.
- Asistentes de accesibilidad: dado que procesa imagenes y texto, puede describir la estructura de una pantalla a usuarios con discapacidad visual, integrado en un servicio de escritorio o movil.
- Extraccion de datos de formularios: en un flujo de digitalizacion, el modelo recibe la imagen de un formulario y devuelve los campos rellenados como texto estructurado, aprovechando su entrenamiento especifico en GUI.
- Agentes de automatizacion RPA: combinado con un ejecutor de acciones, puede decidir el siguiente paso a partir de una captura de pantalla, aunque la ausencia de documentacion sobre tool calling obliga a validar esta integracion.
- Despliegue en hardware con memoria limitada: con 0,991 GB de pesos cuantizados, cabe en GPUs de consumo y en entornos edge donde un modelo multimodal en BF16 no seria viable.
- Prototipado rapido de asistentes de soporte tecnico: la ventana de contexto corta (el ejemplo usa 1024 tokens) lo hace adecuado para interacciones breves de diagnostico guiado por capturas de pantalla.
- Investigacion sobre cuantizacion: sirve como referencia reproducible para estudiar la degradacion de calidad de NVFP4 en modelos multimodales pequenos, con metricas KL publicadas.

## Benchmarks y rendimiento

La model card publica metricas de auto-KL frente al modelo BF16 y acuerdos top-1, no benchmarks estandar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4-W4A16 | 0,991 GB | 0,055769 | 87,59% | 0,069118 | 87,63% | 0,088914 | 85,13% | 0,071267 | 17/33 + 3/7 |
| NVFP4-W4A4 | 0,991 GB | 0,191319 | 77,61% | 0,210720 | 78,91% | 0,251014 | 75,06% | 0,217685 | 16/33 + 2/7 |

La comparacion con llama.cpp Q4_K_M (KL medio 0,118215, 20/40 respuestas) situa a la variante W4A16 por delante en fidelidad respecto al BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para los pesos cuantizados, mas overhead de activaciones, cache KV y el proyector visual en BF16; el total practico depende de la longitud de contexto configurada.
- GPU recomendadas: NVIDIA Hopper (H100) para weight-only FP4 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleracion nativa W4A4.
- GPU de consumo: el tamano reducido permite ejecucion en GPUs consumer con suficiente memoria, aunque la model card no certifica modelos concretos.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; transformers como libreria declarada. No se documenta soporte de llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles. La model card solo indica que se ejecuto en Hopper y que genero texto coherente en dos prompts greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-NVFP4 | 852.985.920 | no disponible | NVFP4 (W4A16/W4A4) | MIT | Hugging Face |
| microsoft/Sico-GUI-0.8B (BF16) | 852.985.920 | no disponible | BF16 | MIT | Hugging Face |
| llama.cpp Q4_K_M (referencia de la model card) | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

La comparativa se limita a las alternativas citadas en la documentacion del autor; no se dispone de datos de rendimiento en tareas para establecer una comparacion funcional con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La validacion de calidad se basa en dos prompts greedy; la propia model card senala que el numero de tokens coincidentes antes de divergir del BF16 fue 0 en ambos, lo que indica una garantia muy limitada de comportamiento en generacion libre.
- La variante W4A4 presenta una degradacion notable (KL medio 0,217685, top-1 del 75,06% en held-out) frente a W4A16; no debe asumirse equivalencia entre ambas configuraciones.
- La aceleracion nativa W4A4 solo esta disponible en Blackwell; en otras arquitecturas el rendimiento puede no reflejar las ventajas de la cuantizacion.
- No se declaran idiomas soportados, sesgos conocidos ni tasas de alucinacion; el riesgo de alucinacion en tareas de GUI (elementos inexistentes, coordenadas erroneas) no esta cuantificado.
- La longitud de contexto no se especifica y el ejemplo de despliegue limita `--max-model-len` a 1024, lo que restringe conversaciones multi-turno y documentos largos.
- La licencia MIT del checkpoint convive con la licencia del modelo base Qwen, que puede imponer condiciones adicionales para uso comercial; conviene revisar ambas antes de desplegar.
- El modelo solo ha sido verificado con vLLM 0.34.0 en Hopper; otros motores de inferencia pueden no soportar el formato ModelOpt NVFP4.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Model card del modelo base (commit fijado): https://huggingface.co/microsoft/Sico-GUI-0.8B/blob/38c4a817a311d8c823b45d3f3ef94050acdae9bd/README.md
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4/blob/main/BENCHMARKS.md
