# qrv0/mnsm-memnls-70m-enwik8

## Resumen

Memory-NLS 70M es un modelo de lenguaje a nivel de byte desarrollado por el usuario qrv0 (atribuido a triadlang) que implementa la arquitectura Memory-Nonlinear State Model (MNSM). A diferencia de los transformers convencionales, la mezcla de secuencias no se basa en atencion, sino en una ecuacion de campo de Schrodinger no lineal con memoria auxiliar multi-escala. El modelo tiene 71.069.184 parametros, una dimension de modelo de 768, 10 capas y una longitud maxima de secuencia de 1024 tokens, con un vocabulario de 256 simbolos (byte-level).

El modelo se entrena sobre enwik8 (aproximadamente 100 MB de texto de Wikipedia en flujo de bytes) durante 50.000 pasos en una unica NVIDIA RTX 4060 Laptop GPU en 3,1 horas. Su hallazgo principal es la estabilidad de la trayectoria de optimizacion: alcanza una perplejidad de validacion final de 4,27 sin colapsos catastroficos, mientras que un transformer de forma equivalente colapso en el paso 28.000 y termino en 4,87. El autor enmarca el trabajo dentro de una metodologia "structural-realist" y no como una competicion de benchmarks.

Es relevante ahora como ejemplo de arquitectura SSM alternativa a la atencion, con mecanismos anti-colapso basados en retardo de memoria temporal y regularizacion estocastica FDT, entrenable en hardware de consumo. La licencia es propietaria "source-available", no open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Memory-Nonlinear State Model (MNSM), derivada de ecuacion de Schrodinger no lineal; no usa atencion |
| Parametros totales | 71.069.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 (max_seq_len) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | TriadLang Proprietary Source-Available License (no open source, todos los derechos reservados) |
| Formato de pesos | safetensors (repo de 0,3 GB) |

Otros parametros de arquitectura: d_model = 768, n_layers = 10, n_heads (modos de memoria) = 12, ffn_mult = 5, vocab_size = 256 (byte-level), Lambda (no linealidad) = -0,5, suma de lambda (acoplamiento de memoria total) = 0,3, rango de nu = [0,5, 10,0].

## Arquitectura y entrenamiento

La primitiva de mezcla de secuencias deriva de una ecuacion de campo de Schrodinger no lineal con memoria auxiliar multi-escala, no de atencion. La actualizacion de memoria de campo auxiliar `∂t y_j = ν_j(ρ - y_j)` es matematicamente equivalente a la actualizacion de estado diagonal de S4/S5/Mamba/RWKV. La arquitectura completa anade auto-interaccion no lineal (`Λ|Ψ|²`), anti-colapso mediante retardo de memoria temporal y regularizacion estocastica bloqueada por FDT (fluctuation-dissipation theorem). El vocabulario es byte-level (256 simbolos), lo que evita tokenizacion y permite procesar flujos de bytes arbitrarios.

El entrenamiento se realizo sobre enwik8 (~100 MB de Wikipedia en bytes) durante 50.000 pasos con longitud de secuencia 1024, batch size 8, optimizador AdamW (beta = 0,9 / 0,95, weight decay 0,01), learning rate con schedule coseno de 3e-4 a 3e-5 con 500 pasos de warmup, precision mixta bfloat16, semilla 42, en una NVIDIA RTX 4060 Laptop GPU durante 3,1 horas. La perplejidad de validacion final fue 4,27 (minimo 3,86 en el paso 48.000, 96% del entrenamiento), con loss de train final 1,3226 y loss de validacion final 1,4510 (gap train-val de 0,13). No se registraron eventos catastroficos durante el entrenamiento. El autor compara con un transformer de forma equivalente (70M) que sufrio colapso catastrofico en el paso 28.000 (val_ppl pico 27,17) y termino en 4,87.

## Capacidades

- Generacion de texto a nivel de byte en ingles, con decodificacion autoregresiva (temperature y top_k configurables).
- Modelado de secuencias sobre flujos de bytes sin tokenizador, lo que permite manejar cualquier entrada UTF-8.
- Memoria auxiliar multi-escala con actualizacion temporal (retardo de memoria) que aporta contexto extendido dentro de la ventana de 1024 tokens.
- No dispone de tool calling, function calling ni soporte de agentes (no mencionado en la model card).
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades de vision ni audio.
- Capacidad multilingue limitada: solo ingles segun los metadatos (los bytes permiten otros idiomas, pero el entrenamiento es exclusivamente enwik8 en ingles).
- Inferencia en PyTorch puro con safetensors; requiere cargar `modeling.py` desde el repositorio.

## Casos de uso

- Investigacion en arquitecturas SSM alternativas a la atencion: el modelo sirve como referencia reproducible para estudiar la equivalencia entre la actualizacion de estado diagonal de S4/S5/Mamba/RWKV y la ecuacion de campo de Schrodinger no lineal, con un script de entrenamiento y evaluacion publicados.
- Estudio de estabilidad de optimizacion: permite reproducir la trayectoria monotona frente al colapso catastrofico de un transformer equivalente, util para analizar fenomenos de anti-colapso en el paisaje de optimizacion.
- Modelado de flujos de bytes y compresion: al operar a nivel de byte con perplejidad 4,27 en enwik8, puede usarse como modelo base para experimentos de compresion de texto o modelado de secuencias binarias.
- Generacion de texto en ingles para prototipos de bajo coste: con 71M de parametros y 0,3 GB de pesos, se puede ejecutar en una GPU de consumo (RTX 4060 o superior) para generar continuaciones de texto con temperature y top_k ajustables.
- Educacion y divulgacion tecnica: el codigo y la model card documentan el mapeo entre fisica de campos no lineales y SSMs, util para cursos o talleres sobre arquitecturas de estado.
- Evaluacion de licencias y modelos source-available: como ejemplo de modelo con licencia propietaria no open source, sirve para analisis de cumplimiento en entornos corporativos.
- Benchmark de perplejidad en enwik8: util como punto de comparacion para modelos byte-level de ~70M en tareas de modelado de lenguaje.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad de validacion final | 4,27 |
| Perplejidad de validacion minima | 3,86 (paso 48.000, 96% del entrenamiento) |
| Loss de train final | 1,3226 |
| Loss de validacion final | 1,4510 |
| Gap train-val | 0,13 |
| Eventos catastroficos durante entrenamiento | Ninguno |
| Transformer equivalente 70M (comparacion del autor) | Colapso en paso 28.000 (val_ppl pico 27,17), final 4,87 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que la comparacion con el transformer es "diferenciacion, no competicion" y que el hallazgo estructural es la forma de la trayectoria (monotona frente a catastrofica), no el numero final de perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 0,3 GB en safetensors (71M parametros en bfloat16/float32 segun almacenamiento). Con activaciones y contexto de 1024 tokens, la inferencia cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: NVIDIA RTX 4060 Laptop GPU (la usada para entrenamiento), cualquier RTX 30/40 series, A100 o H100 para lotes grandes. Cabe en GPUs de consumo.
- Cabe en consumer GPU: si, en cualquier GPU con al menos 2-4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660, etc.).
- Opciones de despliegue: inferencia en PyTorch puro cargando `modeling.py` y `model.safetensors` desde el repositorio. No hay conversiones publicadas a GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. El entrenamiento de 50.000 pasos con batch 8 y secuencia 1024 tardo 3,1 horas en una RTX 4060 Laptop, lo que da una referencia aproximada de coste computacional, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Memory-NLS 70M (este) | 71.069.184 | 1024 | MNSM (SSM no lineal, byte-level) | Propietaria source-available | Hugging Face (qrv0/mnsm-memnls-70m-enwik8) |
| Transformer 70M equivalente (mencionado por el autor) | ~70M | 1024 | Transformer | no disponible | no disponible (solo referencia en la model card) |
| Mamba / S4 / S5 / RWKV (familia SSM) | variable (desde ~70M hasta miles de millones) | variable | SSM diagonal-state | Apache 2.0 / MIT en la mayoria | Hugging Face, GitHub |

No se dispone de datos de benchmarks comparativos con Mamba, S4, S5 o RWKV en la informacion proporcionada. La unica comparacion numerica es con el transformer equivalente del autor (perplejidad final 4,87 frente a 4,27), sin datos de contexto, licencia ni disponibilidad de ese transformer.

## Limitaciones y advertencias

- Licencia propietaria "TriadLang Proprietary Source-Available License": no es open source, todos los derechos reservados. El codigo es publico solo como prueba de autoria. No se permite uso comercial sin autorizacion expresa; verificar terminos antes de cualquier despliegue en produccion.
- Entrenado exclusivamente en enwik8 (ingles, ~100 MB de Wikipedia en bytes). El rendimiento en otros dominios, idiomas o formatos es desconocido y probablemente pobre.
- Ventana de contexto limitada a 1024 tokens (bytes), insuficiente para tareas que requieran contexto largo.
- Vocabulario byte-level de 256 simbolos: la generacion puede producir secuencias UTF-8 invalidas; el ejemplo de la model card usa `errors="replace"` al decodificar.
- Riesgo de alucinacion no evaluado; no hay datos de benchmarks de fidelidad factual.
- No soporta tool calling, agentes, vision ni audio.
- La model card incluye afirmaciones metodologicas ("structural-realist", correspondencia con cosmologia y neurociencia) que no son resultados empiricos verificables; tratarlas como marco interpretativo del autor, no como evidencia.
- El autor indica explicitamente que no es una competicion de benchmarks; la comparacion con el transformer es de diferenciacion, no de rendimiento absoluto.
- No hay conversiones a GGUF ni soporte en llama.cpp/Ollama/vLLM; el despliegue requiere cargar codigo Python personalizado (`modeling.py`), lo que anade superficie de riesgo y complejidad operativa.
- El repositorio tiene 22 descargas y 0 likes en el momento de la consulta; comunidad y soporte minimos.

## Enlaces

- Hugging Face: https://huggingface.co/qrv0/mnsm-memnls-70m-enwik8
- Repositorio GitHub citado (triadlang/machine-learning, carpeta mnls): https://github.com/triadlang/machine-learning/tree/main/mnls
- Dataset enwik8: no disponible como enlace directo en la informacion proporcionada (referenciado como `dataset:enwik8` en los metadatos del Hub)
