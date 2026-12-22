# Sristi101/USTC-codeCave

## Resumen
USTC-codeCave es una familia de modelos de generacion de texto especializados en codigo, desarrollada por el usuario Sristi101 (vinculado a la University of Science and Technology Chittagong) como asistente de programacion ligero para estudiantes universitarios. Se trata de fine-tunes de Qwen2.5-Coder en sus variantes de 1.5B y 3B parametros, orientados a machine learning, deep learning, vision por computador y estructuras de datos y algoritmos.

El modelo se distribuye exclusivamente en formato GGUF cuantizado en Q4_K_M, con el objetivo explicito de ejecutarse de forma offline en portatiles convencionales mediante Ollama y en telefonos moviles mediante aplicaciones GGUF, sin requerir GPU dedicada ni APIs en la nube. La variante de 1.5B ocupa aproximadamente 940 MB y la de 3B unos 1.84 GB.

Su relevancia radica en el nicho concreto al que apunta: un asistente de codigo de bajo consumo de memoria, entrenado con QLoRA sobre un subconjunto filtrado de datasets de codigo abierto, que prioriza la ejecucion local en hardware modesto frente a las capacidades de modelos mucho mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder) |
| Parametros totales | 1.543.714.304 (variante 1.5B); variante 3B derivada de Qwen2.5-Coder-3B-Instruct |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; la model card recomienda 2048 (1.5B) y 4096 (3B) en dispositivos de poca RAM |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen2.5-Coder, un transformer decoder-only con atencion completa y soporte nativo de contexto largo (32.768 tokens en el base). Sobre esa base se aplico un ajuste supervisado (SFT) mediante QLoRA de 4 bits usando Unsloth y TRL, durante 1 epoca, con tasa de aprendizaje coseno de 2e-5 y configuracion LoRA de rango 16 y alpha 32.

El dataset de entrenamiento consta de aproximadamente 8.000 ejemplos deduplicados extraidos de fuentes abiertas de codigo: Magicoder-OSS-Instruct-75K, Magicoder-Evol-Instruct-110K, self-oss-instruct-sc2-exec-filter-50k, python_code_instructions_18k_alpaca y code_instructions_122k_alpaca_style. Los ejemplos se filtraron para cubrir ML/DL, vision por computador, DSA y depuracion, y se anadieron correcciones curadas de PyTorch y OpenCV. El entrenamiento se realizo en una GPU Kaggle Tesla T4 en fp16, y el seguimiento de emisiones se documento con CodeCarbon. No se menciona el uso de RLHF ni DPO.

## Capacidades
- Generacion de codigo en Python y C++, con enfasis en soluciones de estructuras de datos y algoritmos, incluyendo intuicion breve, casos limite y analisis de complejidad temporal y espacial.
- Codigo de machine learning y deep learning: bucles de entrenamiento en PyTorch, precision mixta, uso de Dataset y DataLoader, depuracion de formas y tipos de datos, deteccion de perdidas NaN.
- Vision por computador: preprocesado con OpenCV, transformaciones de torchvision, utilidades de IoU y NMS, redimensionado y deteccion de bordes.
- Explicacion de errores y generacion de hojas de referencia concisas.
- Scripts ligeros en bash y Python.
- Conversacion multiturno (pipeline text-generation con soporte conversacional).
- No se documenta soporte de tool calling, function calling, agentes, vision multimodal ni modo de razonamiento extendido.

## Casos de uso
- Asistencia en asignaturas de algoritmos: el modelo genera soluciones en Python y C++ con explicacion de complejidad, adecuado para estudiantes que necesitan respuestas rapidas sin conexion en un portatil de 8 GB de RAM.
- Depuracion de codigo PyTorch en el aula: permite pegar errores de formas, tipos de datos o perdidas NaN y obtener correcciones concretas, gracias a que el ajuste se filtro especificamente para ML/DL.
- Practicas de vision por computador: genera utilidades de preprocesado OpenCV y torchvision (redimensionado, deteccion de bordes, IoU/NMS) que el estudiante puede ejecutar y validar localmente.
- Entorno de desarrollo integrado en VS Code: se integra como endpoint local de Ollama en extensiones como Continue o Cline, ofreciendo autocompletado y chat de codigo sin coste de API.
- Uso en movil sin conexion: la variante 1.5B Q4_K_M (~940 MB) se ejecuta en aplicaciones GGUF como PocketPal AI en telefonos con 4-8 GB de RAM, util para consultas rapidas de sintaxis o algoritmos fuera de casa.
- Generacion de scripts auxiliares: creacion de scripts bash o Python para tareas cotidianas de estudiante (procesado de ficheros, automatizacion sencilla) con temperatura baja (0.1-0.2) para reducir invenciones de argumentos de libreria.
- Prototipado docente en entornos sin GPU: al caber en CPU con llama-cpp-python, sirve para demostraciones en laboratorios con hardware limitado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM para inferencia: aproximadamente 940 MB para la variante 1.5B Q4_K_M y 1.84 GB para la 3B Q4_K_M, mas la memoria del contexto (la model card advierte que usar 32.768 tokens consume varios GB adicionales).
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una Tesla T4, pero la inferencia esta pensada para CPU y GPUs de consumo.
- Cabe en GPU de consumo: si, en cualquier GPU con 2-4 GB de VRAM disponibles; tambien funciona en CPU pura (n_gpu_layers=0 en llama-cpp-python).
- Opciones de despliegue: Ollama (recomendado, con Modelfile incluido), llama-cpp-python, aplicaciones GGUF moviles (PocketPal AI), extensiones de VS Code que consuman endpoints de Ollama (Continue, Cline).
- Ajustes de rendimiento sugeridos: OLLAMA_FLASH_ATTENTION=1 y OLLAMA_KV_CACHE_TYPE=q8_0 para portatiles de 8 GB; contexto de 2048 en 1.5B y 4096 en 3B.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| USTC-codeCave 1.5B / 3B | 1.5B y 3B | 32.768 (base); 2048-4096 recomendado | Apache 2.0 | GGUF Q4_K_M | Fine-tune QLoRA de Qwen2.5-Coder orientado a estudiantes |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo base; cobertura general de codigo sin filtro tematico |
| Qwen2.5-Coder-3B-Instruct | 3B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo base de la variante 3B |
| DeepSeek-Coder-1.3B-Instruct | 1.3B | 16.384 | DeepSeek License | safetensors, GGUF | Alternativa ligera de codigo con licencia mas restrictiva |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias
- El modelo esta ajustado sobre un dataset pequeno (~8.000 ejemplos), por lo que su cobertura fuera de ML/DL, vision y DSA sera limitada en comparacion con el Qwen2.5-Coder base.
- Riesgo de alucinacion en APIs y argumentos de librerias: la propia model card recomienda temperatura de 0.1-0.2 y verificar todo el codigo generado con pruebas unitarias o comprobaciones de formas.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Contexto: aunque el base soporta 32.768 tokens, el uso practico recomendado es de 2048-4096 por consumo de memoria; contextos mayores degradan el rendimiento en hardware modesto.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen2.5-Coder conviene revisar las condiciones del modelo base.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no es adecuado para pipelines que requieran function calling estructurado.
- El repositorio tiene 0 likes y 1.214 descargas en el momento de la consulta; no hay evidencia publica de validacion externa ni benchmarks.
- La model card incluye un aviso explicito de que el codigo generado debe ejecutarse y probarse antes de entregar tareas o desplegar proyectos.

## Enlaces
- Hugging Face: https://huggingface.co/Sristi101/USTC-codeCave
- Ollama: https://ollama.com
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- PocketPal AI: no disponible (enlace no incluido en la model card)
- Paper o blog del modelo: no disponible
