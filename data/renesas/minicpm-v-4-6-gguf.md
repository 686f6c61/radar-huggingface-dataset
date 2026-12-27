# Renesas/MiniCPM-V-4.6-GGUF

## Resumen

Renesas/MiniCPM-V-4.6-GGUF es una recopilación de pesos en formato GGUF del modelo vision-language openbmb/MiniCPM-V-4_6, publicada por Renesas para su ejecución en el NPU NPX6 del SoC R-Car X5H mediante el SDK NPX_Toolkit (una variante de llama.cpp con backend NPU). El repositorio redistribuye una cuantización W8A8 (Q8_0 con row-scale) construida a partir del GGUF FP16 oficial de openbmb y enlaza el archivo FP16 y el codificador visual (mmproj) en el repositorio upstream, con hashes SHA-256 verificables.

El modelo resuelve la inferencia multimodal (image-text-to-text) en hardware automovilístico/embebido de Renesas, con un total de 752.161.600 parámetros según los metadatos del Hub y un repositorio de 0,9 GB. Su relevancia radica en la provisión de métricas medidas sobre placa real (R-Car X5H, 12 núcleos NPX6 a 1066 MHz, batch 1): decodificación de 12,5 tok/s en FP16 y 14,5 tok/s en W8A8, con divergencia KL frente a CPU F32 de 4,0e-05 (FP16) y 0,02 (W8A8). La licencia es Apache-2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLM; se ejecuta con llama.cpp y mmproj separado para el codificador visual) |
| Parametros totales | 752.161.600 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos de ejecución usan `-c 4096` y se reportan pruebas con 2048 tokens en caché) |
| Tipos de cuantizacion | FP16 (F16) y W8A8 (Q8_0 con row-scale, construido con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo y mmproj); el SDK admite FP16 y W8A8 en NPU |

## Arquitectura y entrenamiento

No se proporcionan detalles de la arquitectura interna ni del proceso de entrenamiento en la información disponible (ni número de tokens, ni composición del dataset, ni uso de RLHF/DPO). Lo que sí se especifica es la topología de despliegue: el modelo se ejecuta con llama.cpp y un archivo `mmproj-model-f16.gguf` independiente que contiene el codificador visual, de modo que la entrada de imagen se procesa en un componente separado del decodificador de texto.

La innovación destacable es la integración con NPX_Toolkit 1.0-rc5, un backend NPU para llama.cpp pensado para el NPX6 del R-Car X5H (12 núcleos a 1066 MHz), con soporte de `-fa on` (flash attention), `-nkvo`, `NPX_MEMORY_MB` y un modo `NPX_W8A8=1` que cuantiza a W8A8 en carga. El SDK expone `llama-cli`, `llama-server` con API compatible con OpenAI, `llama-bench` y `llama-mtmd-cli` para entrada de imagen. La cuantización W8A8 del repositorio se verificó contra la ejecución en placa: la perplejidad queda dentro del 2 % o por debajo respecto a la medición de referencia, y las respuestas de chat son correctas.

## Capacidades

- Generación de texto y descripción de imágenes (pipeline image-text-to-text); los ejemplos de la model card usan la instrucción "Describe the image in one sentence.".
- Conversación multimodal por turnos (etiqueta `conversational`).
- Inferencia en NPU embebida mediante `llama-mtmd-cli` y `llama-server` con API compatible con OpenAI.
- Soporte de cuantización en tiempo de carga a W8A8 (`NPX_W8A8=1`) además del archivo Q8_0 pre-cuantizado.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes, thinking mode o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia visual en vehículo: el modelo puede describir imágenes capturadas por cámaras del vehículo (por ejemplo, con `--image photo.jpg -p "Describe the image in one sentence."`) ejecutándose íntegramente en el NPU del R-Car X5H, sin depender de conectividad externa.
- Automoción embebida con requisitos de latencia predecible: con 12,5-14,5 tok/s de decodificación en batch 1 y prefill de 105-106 tok/s para 512 tokens, es adecuado para tareas de interacción breve donde la predecibilidad importa más que el rendimiento bruto.
- Inspección de escenas o documentos en el borde: el modelo puede recibir una imagen y devolver una descripción textual que alimente un pipeline local de registro o alertas, usando la API compatible con OpenAI de `llama-server`.
- Clasificación y etiquetado de imágenes en dispositivos con memoria limitada: el repositorio completo ocupa 0,9 GB y el SDK permite fijar el presupuesto de memoria con `NPX_MEMORY_MB=18432`, lo que facilita ejecutar el modelo en un SoC con memoria compartida.
- Integración en pipelines de desarrollo: el archivo W8A8 se puede reconstruir localmente a partir del FP16 oficial con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16` y validarse contra el SHA-256 publicado, lo que permite auditar la cadena de cuantización antes de desplegar.
- Banco de pruebas de cuantización en silicio: `llama-bench` con `-p 512 -n 64 -r 4` y `-d 2048` permite comparar FP16 frente a W8A8 en la placa con métricas de perplejidad y divergencia KL frente a CPU F32.
- Evaluación comparativa de modelos VLM en NPU: la model card remite al Renesas AI Dashboard para comparar este modelo con otros soportados por la misma plataforma.

## Benchmarks y rendimiento

Métricas medidas en un NPX6 del R-Car X5H (12 núcleos, 1066 MHz), batch 1, con NPX_Toolkit 1.0-rc5:

| SDK | Precisión | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 12,5 | 105 | 4,0e-05 | 99,7 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 14,5 | 106 | 0,02 | 94,5 % |

Con 2048 tokens ya en caché:

| Precisión | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---:|
| FP16 | 106 | 9,16 |
| W8A8 | 108 | 10,2 |

Mediciones con `llama-bench` (pp512 para prefill y tg64 para decode) y `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 x 256 tokens. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Renesas R-Car X5H con NPU NPX6 (12 núcleos a 1066 MHz); el SDK se compiló y probó sobre la placa con xOS v4.32 y requiere que el driver del NPU esté cargado.
- Memoria: los comandos de referencia usan `NPX_MEMORY_MB=18432`; el repositorio ocupa 0,9 GB y el peso total declarado es de 752.161.600 parámetros, por lo que el archivo W8A8 y el mmproj F16 caben holgadamente en ese presupuesto.
- GPU de consumo (RTX 4090, A100, H100): no disponible; la model card no documenta ejecución en GPU, solo en el NPU del R-Car X5H.
- Software de soporte: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`), distribuido por el portal seguro de Renesas Gen5 R-Car X5x SW AI con login myRenesas. Proporciona `start-llama-cli.sh`, `start-llama-mtmd-cli.sh`, `start-llama-server` (API compatible con OpenAI) y `start-llama-bench.sh`.
- Opciones de despliegue en otros entornos (vLLM, Ollama, TGI): no disponibles en la información proporcionada.
- Latencia y throughput: decodificación de 12,5 tok/s (FP16) y 14,5 tok/s (W8A8) en batch 1; con 2048 tokens en caché baja a 9,16 y 10,2 tok/s respectivamente; prefill de 105-108 tok/s.
- Opciones de ejecución empleadas en los ejemplos: `-fa on -t 4 -nkvo --no-mmap -c 4096` (y `-c 4096` sin `--no-mmap` en el caso W8A8).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card remite al Renesas AI Dashboard para comparar este modelo con otros soportados por la misma plataforma, pero no incluye valores concretos.

| Modelo | Parámetros | Contexto | Precisión evaluada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/MiniCPM-V-4.6-GGUF | 752.161.600 | no disponible | FP16 y W8A8 | Apache-2.0 | Hugging Face (repo de 0,9 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; la model card no publica evaluaciones de calidad ni de fidelidad de las descripciones.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe.
- Longitud de contexto: no declarada; los ejemplos usan `-c 4096` y las mediciones de caché llegan a 2048 tokens, por lo que no hay garantía documentada más allá de esos valores.
- La cuantización W8A8 introduce degradación medible: divergencia KL de 0,02 frente a 4,0e-05 en FP16 y coincidencia de top token del 94,5 % frente al 99,7 %. Para tareas sensibles a la exactitud conviene usar FP16.
- El SDK NPX_Toolkit se descarga desde un portal seguro con login myRenesas y está etiquetado como release candidate (`1.0-rc5`), con pruebas declaradas solo sobre xOS v4.32 en R-Car X5H.
- El archivo FP16 y el mmproj no están en este repositorio: se enlazan en openbmb/MiniCPM-V-4_6-gguf en un commit concreto (`ac0c3e0`). Hay que descargar esa revisión exacta para reproducir las métricas.
- El repositorio tiene 110 descargas y 0 likes, con creación el 2026-12-24 y actualización el 2026-12-26: es un artefacto muy reciente y con validación comunitaria escasa.
- Licencia Apache-2.0 en este repositorio y en el modelo base declarado; conviene verificar las condiciones del SDK NPX_Toolkit, que se distribuye por separado y no bajo la licencia del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/MiniCPM-V-4.6-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4_6
- Pesos GGUF oficiales (FP16 y mmproj): https://huggingface.co/openbmb/MiniCPM-V-4_6-gguf
- Commit medido de los pesos FP16 y mmproj: https://huggingface.co/openbmb/MiniCPM-V-4_6-gguf/blob/ac0c3e0252360919973176bf63a2dbffdc67d6bd/MiniCPM-V-4_6-F16.gguf
- mmproj F16 en el commit medido: https://huggingface.co/openbmb/MiniCPM-V-4_6-gguf/blob/ac0c3e0252360919973176bf63a2dbffdc67d6bd/mmproj-model-f16.gguf
- Space del SDK NPX_Toolkit: https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guía de inicio del SDK: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Portal seguro de Renesas (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
