# Xylolabs/Qwen3-1.7B-ctx1024-CoreML

## Resumen
Qwen3-1.7B-ctx1024-CoreML es una conversión a formato Core ML del modelo Qwen3-1.7B de Alibaba (Qwen), realizada por Xylolabs. Está empaquetada específicamente para ejecutarse en la Apple Neural Engine (ANE) de Apple Silicon mediante el runtime xyloNPU, con pesos cuantizados a 8 bits que ocupan 2,1 GB en el repositorio.

El modelo resuelve un problema muy concreto: desplegar un LLM de 1.700 millones de parámetros en hardware Apple sin GPU dedicada ni nube, aprovechando la Neural Engine y el desacoplamiento del backend de inferencia. Frente a los modelos originales en PyTorch o a las conversiones GGUF (pensadas para CPU/GPU), esta versión ofrece latencia muy baja: 68 ms hasta el primer token y 24 tokens por segundo en un Mac mini con M4, con un consumo estimado de 0,21 J por token generado.

Es relevante ahora porque el ecosistema Apple Silicon demanda alternativas a llama.cpp que exploten la eficiencia energética y el rendimiento de la ANE, y porque Qwen3-1.7B es una familia densa de 1.7B orientada a razonamiento y código, con calidad competitiva frente a modelos del doble de tamaño. La penalización de esta build concreta es el contexto: solo 1.024 tokens combinados entre el prompt y la respuesta, lo que la limita a tareas de una sola interacción corta. Existe una variante hermana, Qwen3-1.7B-CoreML, con 2.048 tokens de contexto y latencia inferior.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, base Qwen/Qwen3-1.7B) |
| Parámetros totales | 1.700 millones |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (prompt + respuesta combinados) |
| Tipos de cuantización | 8 bits (pesos) |
| Idiomas soportados | No disponible (la model card no los enumera; incluye evaluaciones en inglés y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage, formato de Apple para Neural Engine) |

## Arquitectura y entrenamiento
El modelo base es Qwen3-1.7B, un transformer de decodificación autorregresiva con atención causal estándar (no hay MoE ni arquitectura híbrida). La conversión de Xylolabs preserva las capas y el vocabulario originales y aplica cuantización de 8 bits sobre los pesos para empaquetarlos en el formato Core ML que el compilador de macOS traduce a operaciones ejecutables por la Neural Engine.

La información proporcionada no detalla el pipeline de entrenamiento del original (presupuesto de tokens, mezcla de dataset, fases de RLHF/DPO), por lo que esos datos no están disponibles. Lo que sí se documenta es la validación estructural de la conversión: la divergencia KL frente al modelo original en FP32 es de 0,0010 en WikiText-2 y 0,0009 en Wikipedia en coreano, con coincidencia del token más probable del 98,6 % y 98,2 % respectivamente. La inferencia que expone xyloNPU ejecuta un decodificado avaricioso (argmax) y omite el paso de razonamiento interno del modelo (las etiquetas think de Qwen3). El texto de la card describe la conversión como un proceso de cuantización, aunque el repositorio de Xylolabs hace referencia al algoritmo "tensix-bfp-gptq" en las URLs de sus assets; no hay más detalles técnicos disponibles.

## Capacidades
- Generación de texto en modo chat, con soporte de conversación de un solo turno corto (contexto total de 1.024 tokens).
- Modelo base orientado a razonamiento y código, aunque en esta build el paso de razonamiento interno está desactivado: xyloNPU responde directamente en decodificado avaricioso.
- Multilingüe (el modelo base Qwen3 cubre numerosos idiomas; la validación incluye inglés y coreano), pero sin listado oficial de idiomas en la card.
- Tool calling y function calling: la card no lo declara explícitamente; se hereda del modelo base, pero no se documenta soporte en el runtime.
- Agentes y razonamiento multi-paso: no recomendable en esta build por la ventana de 1.024 tokens y la omisión del modo razonamiento.
- Ejecución local en Apple Silicon con API compatible con OpenAI (`xylo-npu serve` expone `/v1`).

## Casos de uso
- Asistente de autocompletado o respuestas rápidas para aplicaciones de escritorio macOS: con latencia de primer token de 68 ms y 24 tok/s en un Mac mini M4, es apto para autocompletar formularios, resúmenes breves o FAQs en una app nativa con requisito de baja latencia y sin red.
- Preguntas cortas de dominio en entornos air-gapped: al ejecutarse íntegramente en la Neural Engine, sin acceso a internet, sirve para consultas internas en organizaciones que no pueden enviar datos a la nube, siempre que la interacción quepa en 1.024 tokens.
- Clasificación y etiquetado de texto breve en pipelines locales: el modelo genera una etiqueta o categoría en respuesta corta; la ventana reducida no es problema porque el prompt y la salida son de pocos tokens.
- Extracción estructurada de campos simples: dado un fragmento corto (por ejemplo, un título y un párrafo), el modelo puede devolver un JSON escueto, útil para herramientas de escritorio en Apple Silicon.
- Generación de snippets de código cortos en editores y plugins de macOS: el modo avaricioso y la baja latencia permiten sugerencias de una o dos líneas sin salir del editor, aunque no sustituye a modelos de código más grandes para tareas complejas.
- Evaluación y prototipado de flujos de IA on-device para desarrolladores Apple: xyloNPU expone un servidor compatible con OpenAI, lo que facilita sustituir en desarrollo un endpoint en la nube por este modelo local para pruebas de integración, sin cambios en el código cliente.
- Punto de consulta para benchmarks de energía en dispositivos: la card detalla 0,21 J por token, por lo que el modelo sirve de referencia reproducible en estudios de eficiencia energética de IA on-device en Apple Silicon.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se documentan métricas de fidelidad de la cuantización y de rendimiento de inferencia:

| Métrica | Valor | Condiciones |
|---|---|---|
| KL divergence vs. FP32 (WikiText-2) | 0,0010 | ANN en Neural Engine, cuantización 8 bits |
| KL divergence vs. FP32 (Wikipedia coreano) | 0,0009 | ANN en Neural Engine, cuantización 8 bits |
| Coincidencia del token más probable (WikiText-2) | 98,6 % | ANN en Neural Engine |
| Coincidencia del token más probable (coreano) | 98,2 % | ANN en Neural Engine |
| Latencia hasta el primer token | 68 ms | Mac mini M4, pregunta corta |
| Throughput de generación | 24 tokens/s | Mac mini M4 |
| Consumo por token generado | 0,21 J | Mac mini M4 |
| Arranque en frío / en caliente | ~50 s / ~12 s / ~2 s a partir del tercer arranque | macOS prepara el modelo en cada inicio |

## Requisitos de hardware
- Plataforma: Apple Silicon obligatoriamente, con macOS 15 o posterior; la card exige el runtime xyloNPU v0.4.0 o superior y Rust 1.100 o posterior para compilarlo.
- Espacio en disco: unos 8,5 GB libres, la mayor parte destinados a las copias que macOS compila para la Neural Engine (el paquete descargado ocupa 2,1 GB).
- VRAM/ANE: no se especifica tamaño de memoria unificada mínimo; se ha validado en un Mac mini con chip M4.
- Cabe en un Mac consumer de Apple Silicon (M1 en adelante, no verificado en chip M1); no aplica a GPU. NVIDIA/AMD (no es un GGUF ni un formato CUDA).
- Opciones de despliegue: runtime xyloNPU (`xylo-npu run` para CLI y `xylo-npu serve` para servidor compatible con OpenAI en `http://127.0.0.1:8000/v1`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Rendimiento estimado: 68 ms hasta el primer token y 24 tokens/s en Mac mini M4; sin datos de otras máquinas.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-ctx1024-CoreML | 1.700 M | 1.024 tokens (prompt + respuesta) | Core ML / Apple Neural Engine | Apache-2.0 | Hugging Face (430 descargas) | 68 ms TTFT, 24 tok/s en M4 |
| Xylolabs/Qwen3-1.7B-CoreML | 1.700 M | 2.048 tokens | Core ML / Apple Neural Engine | Apache-2.0 | Hugging Face | "Más rápido en todas las longitudes", pesos idénticos |
| Qwen/Qwen3-1.7B (original) | 1.700 M | Contexto nativo de Qwen3 (no disponible en la info) | PyTorch / CUDA, CPU | Apache-2.0 | Hugging Face | Requiere GPU o CPU; no optimizado para ANE |
| Conversiones GGUF de Qwen3-1.7B | 1.700 M | Depende de la build | GGUF / llama.cpp (CPU, Metal) | Apache-2.0 | Comunidad | Menor eficiencia energética que ANE; sin datos comparativos |

## Limitaciones y advertencias
- Ventana de contexto muy pequeña: 1.024 tokens entre prompt y respuesta combinados, lo que impide tareas de varios turnos o con documentos largos.
- Modo avaricioso forzado: xyloNPU elige siempre el token más probable y omite el paso de razonamiento interno del modelo (las etiquetas think de Qwen3), lo que reduce la calidad en tareas de razonamiento o código frente al Qwen3 original.
- Sin soporte documentado para tool calling, function calling ni agentes; no se recomienda para flujos multi-paso.
- Dependencia exclusiva de Apple Silicon y macOS 15+; no hay alternativa para Linux, Windows o GPU NVIDIA.
- PDE compilación en cada arranque de macOS: el primer inicio tarda unos 50 s y requiere espacio libre de 8,5 GB.
- Alucinación: como cualquier modelo de 1.7B, puede inventar datos en preguntas factuales, agravado por la ausencia de razonamiento explícito; la card no reporta pruebas de robustez.
- Idiomas: no se publica lista de idiomas soportados; las evaluaciones de fidelidad son en inglés y coreano, y no hay verificación para español ni otras lenguas.
- Licencia Apache-2.0 permite uso comercial y modificación sin regalías, pero el texto NOTICE debe conservarse (referido en la card).
- Solo 430 descargas y 0 likes: no hay señales de validación comunitaria; conviene revisar el repo del autor y su política de mantenimiento antes de integrarlo en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-ctx1024-CoreML
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante con 2.048 tokens: https://huggingface.co/Xylolabs/Qwen3-1.7B-CoreML
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-ctx1024-coreml/
- Runtime xyloNPU: https://github.com/XylolabsInc/xyloNPU
- Repositorio de cuantización / assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://github.com/XylolabsInc/xyloNPU (ruta relativa `./BENCHMARKS.md` de la model card)
- Aviso de licencia: ruta relativa `./NOTICE` de la model card
