# the-mitre-corporation/BUSTA-BB-Qwen3-1.7B-GGUF

## Resumen

BUSTA-BB-Qwen3-1.7B es un modelo de lenguaje especializado en ingeniería inversa de bajo nivel, desarrollado por The MITRE Corporation. Concretamente, se trata de un ajuste fino de Qwen3-1.7B entrenado para predecir los valores de los registros de entrada de un bloque básico x86-64: dado el desensamblado del bloque y un estado de registro de salida deseado, el modelo devuelve predicciones estructuradas de los valores de entrada y etiqueta cada registro como conocible o desconocible. Esta ficha corresponde a la conversión GGUF del modelo original en bfloat16, publicada para su uso con llama.cpp y herramientas derivadas.

El modelo resuelve un problema concreto del análisis de binarios: inferir qué valores de entrada producen un estado de salida dado en un fragmento de código máquina. Para ello se aplicó un post-entrenamiento con Group Relative Policy Optimization (GRPO) sobre el modelo base. La variante Qwen3-1.7B es la más ligera del par BUSTA-BB, junto con una variante basada en NVIDIA Nemotron 3 Nano 30B-A3B.

La relevancia de esta ficha radica en su formato de distribución: las cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q8_0 y F16) permiten ejecutar el modelo en hardware de consumo, algo poco habitual en modelos orientados a análisis de binarios. El modelo tiene 1.720.574.976 parámetros y está publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0, F16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1.720.574.976 parámetros, y se ajustó mediante Group Relative Policy Optimization (GRPO), una técnica de optimización por refuerzo. El objetivo de entrenamiento puntúa las predicciones de registros de entrada y las etiquetas conocible/desconocible. La variante Nemotron del par BUSTA-BB empleó GRPO con adaptación de bajo rango (LoRA), pero la variante Qwen3-1.7B, de la que deriva esta conversión, no indica el uso de LoRA en la información disponible.

Los datos de entrenamiento del artículo proceden de ejecuciones emuladas de bloques básicos extraídos de binarios Portable Executable (PE) de Windows del corpus Assemblage. Las particiones de entrenamiento, validación y prueba son disjuntas por función de origen. El conjunto de datos preparado para su distribución contiene 17.801 ejemplos (15.243 de entrenamiento, 2.076 de validación y 482 de prueba) provenientes de 31 binarios fuente con licencias permisivas. La conversión a GGUF se realizó con llama.cpp en el commit `0a59041` mediante `convert_hf_to_gguf.py` y `llama-quantize`; los pesos no se modifican salvo en el formato numérico.

## Capacidades

- Predicción de valores de registros de entrada para un bloque básico x86-64 dado su desensamblado y un estado de salida deseado.
- Etiquetado de cada registro devuelto como conocible o desconocible, indicando cuándo varios valores de entrada son consistentes con el mismo estado de salida.
- Generación de salidas estructuradas con predicciones de registros.
- Modo de razonamiento activado por defecto en la plantilla de chat; puede suprimirse con `enable_thinking=False` en `transformers` o con la opción equivalente de llama.cpp.
- Soporte de conversación multi-turno mediante plantilla de chat.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Análisis de malware: dado el desensamblado de un bloque básico sospechoso y el estado de registro de salida observado, el modelo predice qué valores de entrada lo producen, lo que ayuda a reconstruir rutas de ejecución y condiciones de activación.
- Ingeniería inversa de binarios PE: el modelo permite formular hipótesis sobre los valores de registro necesarios para alcanzar un estado concreto, útil al analizar funciones sin documentación.
- Generación de casos de prueba para emuladores: las predicciones de registros de entrada sirven como semillas para construir entradas que ejerciten bloques básicos concretos en un emulador.
- Investigación en razonamiento sobre programas: el modelo está pensado para estudiar cómo los LLM razonan sobre comportamiento de bajo nivel, con un conjunto de datos de evaluación reproducible.
- Automatización de triaje en análisis de binarios: integrado en un pipeline que desensambla bloques y consulta al modelo, permite priorizar bloques con estados de salida interesantes.
- Docencia en seguridad y análisis de binarios: al ejecutarse en hardware de consumo con la cuantización Q4_K_M (1,11 GB), facilita demostraciones prácticas de inferencia de estado en bloques x86-64.
- Evaluación comparativa de modelos pequeños: sirve como referencia de ajuste fino con GRPO en una tarea de dominio acotado frente a modelos base como Qwen3-1.7B.

## Benchmarks y rendimiento

Resultados del artículo (tabla 1) sobre 635 ejemplos retenidos del conjunto de prueba. La tasa válida mide cuántas veces el output se parsea correctamente; la cobertura es el porcentaje de registros esperados que el modelo predice; las tres últimas columnas son la precisión en valores conocibles, en etiquetas conocible/desconocible y en valores desconocibles. Las cifras se midieron sobre el modelo en precisión completa, no sobre estas cuantizaciones.

| Modelo | Valido | Cobertura | Valor conocible | Etiquetas | Valor desconocible |
| --- | ---: | ---: | ---: | ---: | ---: |
| Qwen3-1.7B (base) | 97,2% | 77,8% | 73,2% | 59,5% | 6,3% |
| BUSTA-BB-Qwen3-1.7B | 94,1% | 89,4% | 85,3% | 72,8% | 10,2% |
| Nemotron-3-Nano (base) | 72,0% | 68,3% | 63,3% | 58,4% | 9,3% |
| BUSTA-BB-Nemotron-3-Nano | 99,8% | 99,5% | 95,2% | 91,2% | 11,8% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,11 GB con Q4_K_M, 1,26 GB con Q5_K_M, 1,83 GB con Q8_0 y 3,45 GB con F16 (tamaños de archivo; la VRAM real incluye overhead del contexto y de llama.cpp).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. En entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones, incluidas GPUs de gama baja con 4-6 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y herramientas compatibles con GGUF. La model card indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (valor conocible) | Licencia | Disponibilidad |
| --- | ---: | --- | ---: | --- | --- |
| BUSTA-BB-Qwen3-1.7B (esta ficha, GGUF) | 1.720.574.976 | no disponible | 85,3% | apache-2.0 | Hugging Face |
| BUSTA-BB-Nemotron-3-Nano | 30B-A3B (MoE) | no disponible | 95,2% | licencia NVIDIA Nemotron Open Model | Hugging Face |
| Qwen3-1.7B (base) | 1.720.574.976 | no disponible | 73,2% | apache-2.0 | Hugging Face |
| Nemotron-3-Nano (base) | 30B-A3B (MoE) | no disponible | 63,3% | licencia NVIDIA Nemotron Open Model | Hugging Face |

## Limitaciones y advertencias

- La evaluación cubre únicamente bloques básicos individuales de binarios PE de Windows; el rendimiento en otras arquitecturas, en ejecución multi-bloque y en programas completos no se ha medido en el artículo.
- El modelo puede omitir registros, devolver salidas mal formadas o producir predicciones incorrectas; la tasa de respuestas válidas del ajuste fino (94,1%) es inferior a la del modelo base (97,2%).
- La precisión en valores de registros desconocibles es baja (10,2%), por lo que no debe confiarse en esa categoría sin verificación.
- La cuantización es con pérdida; las cifras de evaluación corresponden al modelo en precisión completa, no a los archivos GGUF. La model card indica que la generación greedy de Q4_K_M y del modelo bfloat16 coincidió token a token en una misma prompt, pero no se ofrecen métricas agregadas de las cuantizaciones.
- El modelo está orientado a investigación sobre razonamiento de comportamiento de bajo nivel; no se documenta su uso en producción ni en tareas generales.
- Idioma limitado al inglés.
- Riesgo de alucinación en predicciones de registros: el modelo etiqueta explícitamente lo desconocible, pero puede generar valores plausibles incorrectos.
- Licencia Apache-2.0 para el ajuste fino y el modelo base Qwen3-1.7B; la variante Nemotron tiene condiciones adicionales de la licencia NVIDIA Nemotron Open Model, no aplicables a esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Qwen3-1.7B-GGUF
- Modelo base (bfloat16): https://huggingface.co/the-mitre-corporation/BUSTA-BB-Qwen3-1.7B
- Modelo base original Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante Nemotron: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Dataset BUSTA-BB-Execution: https://huggingface.co/datasets/the-mitre-corporation/BUSTA-BB-Execution
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Articulo (arXiv:2610.36288): https://arxiv.org/abs/2610.36288
- Licencia NVIDIA Nemotron Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
