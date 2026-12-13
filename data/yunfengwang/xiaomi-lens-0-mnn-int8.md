# yunfengwang/Xiaomi-Lens-0-MNN-int8

## Resumen

Xiaomi-Lens-0-MNN-int8 es una conversión al motor MNN de Xiaomi-Lens-0, un modelo vision-language de 4,6 mil millones de parámetros orientado a visual grounding y segmentación de imágenes. Lo publica el usuario yunfengwang, no el equipo de Xiaomi Research, y su valor está en empaquetar el modelo original en tres grafos MNN con cuantización de pesos int8 para inferencia en CPU sin torch ni transformers: el resultado ocupa 6,2 GB en disco frente a los 18,5 GB en fp32.

El pipeline completo cubre imagen a respuesta textual, cajas delimitadoras (bbox) y máscara de píxeles, con una tabla de embeddings en fp16 y pesos int8 en el resto. Está pensado para despliegue on-device: se ejecuta con la CLI `xiaomi-lens-mnn`, publicada en PyPI, que descarga los pesos en el primer uso y después funciona sin conexión.

Es relevante para quien necesite grounding visual y segmentación en hardware sin GPU, aceptando el compromiso de latencia: en un Apple M5 Pro la inferencia completa tarda unos 73 segundos, con un prefill de 64,46 s y un decode de 0,191 s por token. La licencia Apache 2.0 y la disponibilidad de variantes fp16 e int4 facilitan su evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language con ViT Qwen3.5 y decoder Qwen3.5-4B; grafo MNN incremental con estados explícitos |
| Parametros totales | 4,6 mil millones (según model card del conversor) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con cuantización de pesos por bloques (block 64, asimétrica), activaciones fp32, embeddings fp16; variantes fp16 e int4 publicadas aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (`.mnn` + `.weight`), tabla de embeddings en `.npy` fp16; grafos ONNX disponibles en otro repositorio para reconversión |

## Arquitectura y entrenamiento

El modelo base es un vision-language de grounding y segmentación compuesto por un ViT Qwen3.5 con recuento dinámico de parches, un decoder LLM Qwen3.5-4B con atención GatedDeltaNet (la model card menciona su kernel `conv1d` como cuello de botella en la ruta CPU de torch) y un decoder de máscaras sobre un lienzo fijo de 24×36 con 32 slots. La conversión divide el modelo en tres grafos MNN: `lens_vit.mnn` (353 MB), `lens_mask.mnn` (89 MB) y `lens_llm_decode.mnn` más su fichero de pesos (4,48 GB), con una tabla de embeddings compartida de 1,27 GB en fp16.

No hay información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable es la ingeniería de despliegue: cuantización de solo pesos int8 por bloques, decoder incremental de un token por ejecución de sesión y verificación numérica contra la implementación oficial de torch/HF. En esa verificación, el texto generado y las bbox son idénticos a la referencia; la máscara int8 alcanza un IoU de 0,9970 frente al fp32, con una deriva máxima de logits del decoder de 0,427 en valor absoluto.

## Capacidades

- Generación de texto a partir de imagen: descripción y respuesta a preguntas libres en formato image-text-to-text.
- Visual grounding: localización de instancias descritas en lenguaje natural, devolviendo coordenadas bbox en el formato `<bbox>[x1, y1, x2, y2]</bbox>`.
- Segmentación de píxeles: máscara por instancia con marcador `<|mask|>`, sobre un lienzo fijo de 576×384.
- Instrucciones de grounding mediante `--describe EXPR`, que expande la expresión a la instrucción que el modelo espera; una frase suelta en `--prompt` se responde como caption sin bbox ni máscara.
- Inferencia on-device en CPU sin torch ni transformers, con backend MNN.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, modo thinking, agentes multi-paso, visión de vídeo o audio: no disponible en la información proporcionada.

## Casos de uso

- Anotación asistida de datasets: dada una imagen y una descripción, el modelo devuelve bbox y máscara listas para preetiquetar objetos, lo que reduce el trabajo manual en pipelines de etiquetado; el IoU de 0,9970 frente a la referencia fp32 hace viable el preetiquetado automático.
- Segmentación en dispositivos sin GPU: en estaciones de trabajo o portátiles con CPU, el pipeline MNN int8 evita dependencias de CUDA y mantiene el modelo en 6,2 GB de disco, adecuado para entornos con hardware heterogéneo.
- Búsqueda visual por descripción: localizar todas las instancias que coincidan con una expresión ("a large brown cow standing in the grass") en catálogos de imágenes o archivos fotográficos.
- Control de calidad en líneas de inspección: detectar y delimitar objetos descritos textualmente en imágenes de cámara, con la máscara como salida para medir áreas o comprobar presencia.
- Procesamiento por lotes offline: la CLI descarga los pesos una vez y opera sin conexión, útil en entornos aislados o con requisitos de privacidad donde la imagen no puede salir del equipo.
- Prototipado de aplicaciones de robótica o visión embebida: el formato MNN y los grafos ONNX de reconversión permiten integrar el modelo en runtimes propios y ajustar la precisión (int4, int8, fp16) según el presupuesto de memoria.
- Evaluación comparativa de cuantizaciones: las variantes int4, int8 y fp16 con métricas de IoU publicadas permiten medir el impacto de la cuantización antes de comprometerse con una en producción.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad tipo MMLU, HumanEval o GSM8K. Sí publica latencias medidas en Apple M5 Pro (48 GB), macOS arm64, backend CPU, 15 hilos, con una imagen de 586×394, prompt de 255 tokens (216 de imagen) y 32 tokens generados:

| Etapa | torch fp32 (HF) | ONNX Runtime | MNN fp16 | MNN int8 |
|---|---:|---:|---:|---:|
| Visión | 0,74 s | 1,41 s | 1,80 s | 1,84 s |
| Prefill LLM (255 tok) | 24,78 s | 84,46 s | 70,11 s | 64,46 s |
| Decode LLM (32 tok) | 600,07 s | 10,36 s | 6,74 s | 6,10 s |
| Máscara de píxeles | 0,35 s | 0,15 s | 0,85 s | 0,53 s |
| Extremo a extremo | 625,9 s | 96,4 s | 79,5 s | 73,0 s |
| Decode por token | 18,75 s | 0,324 s | 0,211 s | 0,191 s |

El decode de MNN int8 es unas 98 veces más rápido por token que la ruta CPU oficial de HF, y el extremo a extremo es 8,6 veces más rápido que torch fp32 con un 67 % menos de disco. El prefill es más lento que el de torch porque el decoder MNN es incremental (un token por ejecución de sesión) y ejecuta un bucle de 255 pasos en lugar de un prefill paralelo.

Verificación numérica contra torch/HF:

| Comprobación | int8 | fp16 |
|---|---:|---:|
| Features ViT pre-merge, máx / media abs | 485,5 / 9,7e-2 | 8,4 / 1,3e-3 |
| Features de imagen fusionadas, máx / media abs | 1,095 / 2,8e-3 | 7,2e-3 / 3,6e-5 |
| Logits / hidden del decoder, máx abs en 8 pasos | 0,427 / 0,418 | 1,8e-3 / 1,5e-3 |
| Logits de máscara, máx / media abs | 3,14 / 0,285 | 6,0e-3 / 2,2e-3 |
| Texto y bbox generados vs HF | idénticos | idénticos |
| Máscara de píxeles final vs HF | IoU 0,9970 | IoU 1,0000 |

## Requisitos de hardware

- Inferencia en CPU: el backend MNN no requiere GPU; los pesos int8 suman 6,2 GB en disco y se cargan en RAM al ejecutar.
- RAM: la model card indica que la variante int4 (4,1 GB) consume aproximadamente 1 GB más de RAM en pico porque MNN expande los pesos de 4 bits al cargar; para int8 no se especifica la cifra exacta.
- GPU recomendadas: no disponible; la publicación está orientada a CPU y no documenta rutas CUDA ni Metal.
- ¿Cabe en GPU de consumo? No disponible para esta conversión; el modelo base de 4,6 B en fp32 ocuparía unos 18,5 GB, por lo que en consumer GPU requeriría cuantización, pero no se documenta ese despliegue.
- Opciones de despliegue: CLI `xiaomi-lens-mnn` vía `uvx` (PyPI, versión probada 0.1.3), runtime MNN, y grafos ONNX para reconversión; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 73,0 s extremo a extremo y 0,191 s por token de decode en Apple M5 Pro con 15 hilos; el prefill de 255 tokens tarda 64,46 s, por lo que prompts largos penalizan fuertemente la latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xiaomi-Lens-0-MNN-int8 | 4,6 B | no disponible | MNN int8 (6,2 GB) | Apache 2.0 | IoU 0,9970 vs HF; 73,0 s extremo a extremo en CPU |
| Xiaomi-Lens-0-MNN-fp16 | 4,6 B | no disponible | MNN fp16 (10,5 GB) | Apache 2.0 | IoU 1,0000 vs HF; misma salida de texto y bbox |
| Xiaomi-Lens-0-MNN-int4 | 4,6 B | no disponible | MNN int4 (4,1 GB) | Apache 2.0 | IoU 0,986 en 5 imágenes vs fp16; ~1 GB más de RAM en pico |
| Xiaomi-Lens-0 (base) | 4,6 B | no disponible | torch/HF fp32 (18,5 GB) | no disponible en la información proporcionada | Referencia de calidad; CPU muy lenta (625,9 s extremo a extremo) |

No se dispone de datos de benchmarks de calidad ni de comparación con modelos de grounding de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Deriva de la máscara: el int8 difiere de la referencia en un 0,03 % de píxeles (IoU 0,9970); las features ViT pre-merge muestran una deriva absoluta máxima de 485,5, aunque solo afectan al decoder de máscaras.
- Sensibilidad al formato del prompt: una frase suelta en `--prompt` se responde como caption sin bbox ni máscara; hay que usar `--describe` para grounding.
- Latencia alta en CPU: 73 s extremo a extremo y 64,46 s de prefill para 255 tokens; no apto para aplicaciones interactivas en tiempo real sin GPU.
- Lienzo de máscara fijo de 576×384 con 24×36 parches y 32 slots: imágenes fuera de esa geometría se reescalan, y más de 32 instancias simultáneas quedan fuera del diseño.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Sesgos y riesgo de alucinación: no documentados en la información proporcionada; como modelo generativo, puede producir descripciones o cajas incorrectas, por lo que conviene validar en producción.
- Es una conversión de terceros, no oficial de Xiaomi Research; el mantenimiento depende del autor del repositorio y la model card no detalla el dataset de entrenamiento ni las evaluaciones de calidad del modelo base.
- Licencia Apache 2.0 declarada, que permite uso comercial, pero conviene verificar la licencia del modelo base (`SeerRay-Lab/Xiaomi-Lens-0`) antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yunfengwang/Xiaomi-Lens-0-MNN-int8
- Variante fp16: https://huggingface.co/yunfengwang/Xiaomi-Lens-0-MNN-fp16
- Variante int4: https://huggingface.co/yunfengwang/Xiaomi-Lens-0-MNN-int4
- Grafos ONNX para reconversión: https://huggingface.co/yunfengwang/Xiaomi-Lens-0-onnx
- Modelo base referenciado en la model card: https://huggingface.co/SeerRay-Lab/Xiaomi-Lens-0
- Paquete en PyPI: https://pypi.org/project/xiaomi-lens-mnn/
- Motor MNN: https://github.com/alibaba/MNN
