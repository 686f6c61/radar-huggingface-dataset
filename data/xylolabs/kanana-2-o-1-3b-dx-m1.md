# Xylolabs/kanana-2-o-1.3b-DX-M1

## Resumen

kanana-2-o-1.3b-DX-M1 es un paquete de pesos cuantizados en INT8 (formato DXNN v9) del modelo omni-modal `kakaocorp/kanana-2-o-1.3b` de Kakao, preparado por Xylolabs para ejecutarse sobre el acelerador NPU DEEPX DX-M1 mediante el runtime abierto `dx-open-runtime`. Incluye las tres modalidades del modelo base (decodificador de texto, torre de visión y torre de audio) empaquetadas en 431 grafos NPU, con un tamaño de repositorio de 3,0 GB.

El modelo base es un transformer omni-modal de 1,3 mil millones de parámetros que procesa texto, imagen y audio, con la particularidad de estar orientado al idioma coreano junto con inglés. El paquete DX-M1 busca llevar ese modelo a plataformas de borde con NPU dedicada, reduciendo la huella de memoria a 1,212 GiB para el decodificador de texto y alrededor de 0,1 GiB para cada una de las torres de visión y audio.

Es relevante porque demuestra que un modelo multimodal de 1,3B puede cuantizarse a INT8 para NPU con pérdida de calidad medida y publicada frente a FP32: KL de 0,005708 en WikiText-2 y 0,004941 en conversación, con respuestas greedy EN/KO idénticas a BF16 (28/33). Ahora bien, es una ficha de nicho: requiere hardware DX-M1 y compilar el runtime en C++, y el modelo no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer omni-modal (decodificador de texto + torre de visión + torre de audio) |
| Parametros totales | 1,3B (modelo base; el paquete cuantizado no detalla el desglose por torre) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en el empaquetado; el ejemplo de uso fija `--ctx 512` |
| Tipos de cuantizacion | INT8 (DXNN v9), frente a FP32/BF16 del modelo base |
| Idiomas soportados | Coreano e inglés (según etiquetas y benchmarks EN/KO) |
| Licencia | Kanana Open License Agreement (`kanana-open-license`, etiqueta `other`) |
| Formato de pesos | DXNN v9 (431 grafos NPU) + `pack/tokenizer.json`; runtime C++ |
| Libreria | dxrt (dx-open-runtime) |
| Modelo base | kakaocorp/kanana-2-o-1.3b (commit `5112669c1f03`) |
| Tamano del repositorio | 3,0 GB |
| Hardware objetivo | DEEPX DX-M1 (M.2, PCIe 3.0 x4, firmware 2.7.6) |

## Arquitectura y entrenamiento

El modelo base `kakaocorp/kanana-2-o-1.3b` es un transformer omni-modal de 1,3B parámetros con tres componentes: un decodificador de texto autorregresivo, una torre de visión y una torre de audio. Las torres convierten imagen y voz en representaciones que se insertan en la secuencia de entrada del decodificador (la model card del paquete menciona `--embeds` y `--splice-token` para combinar las salidas de `kanana_vis_enc` y `kanana_aud_enc` con el decodificador).

El repositorio de Xylolabs no es un modelo entrenado desde cero, sino un empaquetado de inferencia: cuantización a INT8 de los tres componentes en formato DXNN v9 y compilación de los grafos para la NPU DX-M1. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se describe ninguna innovación arquitectónica específica del modelo base, más allá de que las etiquetas del repositorio indican la relación `quantized` respecto al modelo de Kakao.

La innovación técnica relevante de este paquete es la validación numérica de la cuantización: el autor publica métricas de divergencia frente a FP32 (KL de 0,005708 en WikiText-2 y 0,004941 en chat) y cosenos de similitud de 0,989223 para visión y 0,999251 para audio.

## Capacidades

- Generación de texto autorregresiva en coreano e inglés.
- Comprensión de imágenes (torre de visión; el usuario puede consultar capacidades concretas como OCR o VQA solo si el modelo base las documenta, no disponibles aquí).
- Comprensión de audio y voz; la model card reporta un WER end-to-end de 0,00 % en una muestra de LibriSpeech de 11,065 s.
- Razonamiento y código: los benchmarks del paquete incluyen una categoría `code+math` con KL de 0,004862 frente a FP32, lo que indica que el modelo base se evalúa también en esas tareas.
- Conversación multi-turno: se evalúa con 281 filas de chat y KL específico para continuaciones y prefill (0,002913, 100 % top-1).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles explícitamente.
- Modo thinking: no disponible.
- Despliegue en NPU de borde con tres programas separados (`dxm1_new_rt`, `kanana_vis_enc`, `kanana_aud_enc`).

## Casos de uso

- **Asistente de voz en dispositivos de borde**: el paquete incluye la torre de audio con 0,107 GiB de memoria NPU y un WER del 0,00 % frente a FP32 en la muestra de LibriSpeech, lo que permite transcripción y respuesta conversacional local en hardware DX-M1 sin GPU ni conexión a la nube.
- **Descripción de imágenes en kioscos o cámaras industriales**: la torre de visión consume 0,100 GiB y se evalúa con 4 imágenes COCO (coseno 0,989223). Para un dispositivo empotrado con NPU, es un flujo viable de image captioning o comprobación visual con latencia controlada.
- **Chat multilingüe coreano-inglés en aplicaciones móviles o de automoción**: el modelo cubre EN/KO y el decodificador funciona con 1,212 GiB (2,269 GiB con prefill), encajando en un SoC con NPU dedicada para asistentes embebidos.
- **Atención al cliente local con datos privados**: al ejecutarse en NPU sobre el dispositivo, el texto y el audio nunca salen del entorno, lo que sirve para sectores con requisitos de confidencialidad (sanitario, financiero) con un presupuesto de memoria de ~1,3 GiB.
- **Procesamiento de audio en tiempo casi real**: con 19,12 tok/s de decodificación y TTFT de 840,68 ms en DX-M1 M.2, se pueden transcribir y resumir notas de voz o audio de reuniones en bucle continuo siempre que las longitudes se mantengan cerca de los 512 tokens usados en el ejemplo.
- **Prototipado de pipelines multimodales de bajo consumo**: el autor publica datos cruzados de NPU en `npu-benchmarks`, lo que permite comparar DX-M1 con otros aceleradores antes de fijar hardware para productos de borde.
- **Evaluación de cuantización INT8 para modelos multimodales**: las métricas KL y coseno publicadas sirven de referencia a equipos que necesiten justificar la degradación aceptable al pasar de FP32 a INT8 en una NPU.
- **Generación de código asistida en dispositivos sin GPU**: aunque no se publican números de HumanEval/GSM8K, la métrica de KL sobre código y matemáticas (0,004862) sugiere que la cuantización preserva las distribuciones; no obstante, la ventana de contexto efectiva (alrededor de 512 tokens en el ejemplo) limita pegar código extenso.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al paquete INT8 en DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), sobre un Ryzen 5 9600X con 64 GB DDR5 y Ubuntu 26.04.1 LTS, con `dxm1-open 3.2.2`:

| Metric | Value |
|---|---:|
| Memoria DX-M1 | 1,212 GiB texto (2,269 GiB con prefill), 0,100 GiB visión, 0,107 GiB audio |
| TTFT / decodificación de texto | 840,68 ms / 19,12 tok/s |
| KL en WikiText-2 frente a FP32 | 0,005708 (94,96 % top-1, PPL 35,597) |
| KL en chat frente a FP32 | 0,004941 (93,95 % top-1) |
| KL en continuación/prefill | 0,002913 (100,0 % top-1) |
| KL en código y matemáticas | 0,004862 |
| Respuestas greedy EN/KO (`--prefill`) | 28/33 (BF16: 28/33) |
| Coseno de visión / audio frente a FP32 | 0,989223 (4 imágenes COCO) / 0,999251 (139 tokens) |
| WER audio-a-texto end-to-end | 0,00 % (coincidencia exacta con FP32) |

Estos datos provienen de 4.088 filas de WikiText-2, 281 filas de chat, 33 prompts EN/KO y una locución de LibriSpeech de 11,065 s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparativas con modelos de referencia en la información disponible.

## Requisitos de hardware

- **NPU objetivo**: DEEPX DX-M1 (factor M.2, PCIe 3.0 x4, firmware 2.7.6). El paquete no está pensado para GPU.
- **Memoria en DX-M1**: 1,212 GiB para el decodificador de texto (2,269 GiB con prefill), 0,100 GiB para visión y 0,107 GiB para audio; en total, alrededor de 1,42 GiB de memoria NPU si se usan las tres modalidades.
- **Repositorio y almacenamiento**: el paquete ocupa 3,0 GB en disco, más las dependencias de compilación.
- **Host**: el entorno de referencia usa un Ryzen 5 9600X con 64 GB de DDR5; no se especifican mínimos de CPU o RAM para el host.
- **Cabe en GPU de consumo**: no aplica, porque el artefacto es DXNN v9 y no lecturas GGUF o safetensors; no hay ruta documentada de ejecución en GPU.
- **Despliegue**: compilación de los programas `dxm1_new_rt`, `kanana_vis_enc` y `kanana_aud_enc` contra la etiqueta `cpp-runtime-3.2.2` de `dx-open-runtime` (`g++ -O3 -std=c++20 -march=native -fopenmp`). No hay entradas documentadas para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: TTFT de 840,68 ms y 19,12 tok/s de decodificación de texto en DX-M1 M.2 con 128 tokens de entrada y 128 de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Hardware / formato |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-DX-M1 (este) | 1,3B | no disponible (ejemplo con `--ctx 512`) | Texto, visión, audio | Kanana Open License | DX-M1, INT8 DXNN v9 |
| kakaocorp/kanana-2-o-1.3b (base) | 1,3B | no disponible | Texto, visión, audio | Kanana Open License | FP32/BF16 (formatos no especificados aquí) |
| Otros modelos omni-modales de 1-2B | no disponible | no disponible | Texto, visión, audio | no disponible | no disponible |

La comparativa se limita al modelo base de Kakao; la información disponible no incluye otros modelos de la misma categoría ni resultados de benchmarks de referencia que permitan comparar el rendimiento del paquete cuantizado con alternativas.

## Limitaciones y advertencias

- **Dependencia de hardware exclusiva**: el paquete está compilado en DXNN v9 para la NPU DEEPX DX-M1; no existe ruta de ejecución en CPU o GPU con los artefactos publicados.
- **Compilación manual**: el uso requiere clonar `dx-open-runtime`, fijar la etiqueta `cpp-runtime-3.2.2` y compilar tres binarios C++ con OpenMP.
- **Contexto limitado en el ejemplo**: la ejecución de referencia usa `--ctx 512` y `--max-new 128`; la ventana máxima no se documenta en la información disponible.
- **Cuantización con pérdida**: aunque las métricas de KL son bajas, el 94,96 % de top-1 en WikiText-2 y el 93,95 % en chat implican una divergencia no nula frente a FP32; el coseno de visión (0,989223) es el indicador más débil del conjunto.
- **Idiomas**: cobertura confirmada de coreano e inglés; el comportamiento en castellano no está documentado.
- **Sesgos**: no se publica información sobre sesgos ni análisis de robustez; al ser un modelo orientado a coreano e inglés, es probable que el rendimiento sea desigual en otros idiomas.
- **Alucinación**: no hay evaluación publicada de alucinación; en tareas de visión y audio conviene aplicar validación externa.
- **Licencia**: Kanana Open License Agreement (`other`, `kanana-open-license`); hay que leer el archivo `LICENSE` antes de uso comercial, ya que las condiciones no se resumen en la ficha.
- **Procedencia**: proyecto comunitario independiente; la model card explicita que no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd. No confundir con un modelo oficial de Kakao o de DEEPX.
- **Madurez**: 0 descargas y 0 likes en el momento de la consulta; sin señales de uso en producción.
- **Reproducibilidad**: los benchmarks provienen de un entorno concreto (Ubuntu 26.04.1 LTS, firmware 2.7.6, `dxm1-open 3.2.2`); los números pueden variar con otras versiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DX-M1
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Commit del modelo base referenciado: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Driver de referencia: https://github.com/XylolabsInc/dx-open-driver
- Datos cruzados de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio relacionado con los métodos de cuantización (según la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks y recibos multimodales: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Licencia y avisos: `LICENSE` y `NOTICE` dentro del repositorio de Hugging Face
