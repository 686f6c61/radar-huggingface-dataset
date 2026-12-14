# Znnz50/pixel-alpha-4M

## Resumen

Pixel Alpha 4M es un modelo de lenguaje autorregresivo causal de 3,80 millones de parametros (3.797.051 segun los metadatos del Hub), desarrollado por Znnz50 y entrenado desde cero en un Apple M5 MacBook Air utilizando el backend MPS. Es el sucesor de Pixel Alpha 7M y emplea una arquitectura hibrida personalizada con atencion lexica, segun las etiquetas del repositorio.

El modelo se entreno durante 20.000 pasos de optimizacion con un calendario Warmup-Stable-Decay (WSD), procesando aproximadamente 655,4 millones de tokens con 32.768 tokens por paso. Alcanzo una perdida de validacion final de 2,5008 y una perplejidad de 12,19. Su proposito es servir como modelo pequeno de lenguaje para generacion de texto en ingles, con una ventana de contexto de 512 tokens y un vocabulario BPE de 2.048 tokens.

Es relevante como ejemplo de entrenamiento reproducible de un modelo de lenguaje a escala reducida en hardware de consumo, con documentacion detallada de la curva de perdida y la configuracion del entrenamiento. Su utilidad practica en produccion es limitada debido al tamano minimo del modelo y del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido autorregresivo causal personalizado (etiqueta `hybrid_lexical`) |
| Parametros totales | 3.797.051 (3,80M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Vocabulario | 2.048 tokens BPE |
| Dimension del modelo | d_model=128, n_layers=2, n_heads=2 |
| Codigo requerido | `custom_code` (requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

Pixel Alpha 4M es un modelo autorregresivo causal de arquitectura hibrida personalizada, etiquetada como `hybrid_lexical` en el Hub. La configuracion es muy reducida: 2 capas, 2 cabezas de atencion y una dimension de modelo de 128, con un vocabulario BPE de 2.048 tokens. El codigo de la arquitectura es personalizado, por lo que es necesario habilitar `trust_remote_code` para cargarlo.

El entrenamiento se realizo desde cero en una GPU MPS de un Apple M5 MacBook Air, durante 20.000 pasos con 32.768 tokens por paso, lo que suma unos 655,36 millones de tokens. Se uso un calendario WSD con 100 pasos de warmup lineal, una fase estable con tasa de aprendizaje de 1,20e-03 y un decaimiento `1-sqrt` de 2.000 pasos hasta 1,20e-04. El optimizador es `ParagonLite`, descrito por el autor como basado en actualizaciones matriciales ortogonales y con Nesterov. El rendimiento de entrenamiento reportado es de aproximadamente 245k-283k tokens por segundo. La perdida de validacion final fue de 2,5008 y la perplejidad de 12,19. No se documenta el uso de RLHF, DPO ni datos de instruccion.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Modelo base sin ajuste por instrucciones: no hay evidencia de soporte de chat, preguntas y respuestas ni seguimiento de instrucciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio, modo de razonamiento ni etiquetas think.
- Ventana de contexto muy corta (512 tokens), adecuada solo para fragmentos breves.

## Casos de uso

- Experimentacion educativa y de investigacion: el modelo sirve para estudiar el ciclo completo de entrenamiento de un LM desde cero, incluyendo calendarios WSD, curvas de perdida y optimizadores personalizados, gracias a la documentacion detallada del proceso.
- Prototipado de arquitecturas hibridas: al usar una arquitectura `hybrid_lexical` con codigo personalizado, es util para validar ideas de atencion lexica en un entorno de bajo coste computacional.
- Pruebas de infraestructura de inferencia: con 3,8M de parametros y pesos safetensors, permite verificar pipelines de carga con `trust_remote_code`, cuantizacion y despliegue en entornos muy limitados.
- Generacion de texto de relleno o sintetico en ingles: puede producir continuaciones breves para pruebas de sistemas de procesamiento de texto, aunque la calidad sera baja por el tamano y la perplejidad de 12,19.
- Benchmark de referencia minima: sirve como linea base de modelos diminutos en estudios comparativos de escalado de parametros y datos.
- Demostracion de entrenamiento en hardware de consumo: documenta que es viable entrenar un LM de 3,8M en un portatil Apple M5, lo que puede orientar decisiones de presupuesto en proyectos de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion final | 2,5008 |
| Perplejidad de validacion final | 12,19 |
| Perdida inicial (paso 0) | 4,7538 |
| Perplejidad inicial (paso 0) | 116,02 |
| Tokens de entrenamiento | ~655,4M |
| Throughput de entrenamiento | ~245k-283k tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (3,8M de parametros en float32 ocupan unos 15 MB, mas el vocabulario y el codigo personalizado); cabe sobradamente en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en Apple Silicon via MPS y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.).
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna e incluso en Raspberry Pi y dispositivos moviles.
- Opciones de despliegue: carga directa con `transformers` y `trust_remote_code=True`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada probablemente impida su conversion directa a GGUF sin trabajo adicional.
- Latencia y throughput estimados: no disponibles para inferencia; el autor solo reporta throughput de entrenamiento (245k-283k tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pixel Alpha 4M | 3,80M | 512 | Ingles | No disponible | Hugging Face, safetensors, custom_code |
| Pixel Alpha 7M | ~7M (segun nombre) | No disponible | Ingles | No disponible | Hugging Face |
| Modelos tipo TinyStories (p. ej. 1M-10M) | 1M-10M | 512-2.048 | Ingles | Variable (MIT/Apache en muchos casos) | Hugging Face, GGUF disponible en algunos |
| SmolLM-135M | 135M | 2.048 | Ingles | Apache 2.0 | Hugging Face, GGUF, transformers |

La comparativa con alternativas de la misma categoria es limitada porque no hay datos de benchmarks publicados para Pixel Alpha 4M. Frente a modelos de tamano similar, destaca por su documentacion de entrenamiento detallada, pero carece de licencia explicita y de soporte de herramientas de despliegue estandar.

## Limitaciones y advertencias

- Tamano muy reducido (3,8M de parametros) y vocabulario de solo 2.048 tokens: la calidad del texto generado sera baja y con frecuentes errores gramaticales y de coherencia.
- Ventana de contexto de 512 tokens: no apta para tareas que requieran contexto largo.
- Solo ingles; no hay soporte multilingue.
- Modelo base sin ajuste por instrucciones: no responde a prompts conversacionales de forma fiable.
- Riesgo alto de alucinacion y de generacion de texto sin sentido por la perplejidad elevada (12,19) y el limitado corpus de entrenamiento (~655M de tokens).
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Requiere `trust_remote_code=True` por el codigo personalizado, lo que implica ejecutar codigo de terceros y un riesgo de seguridad en produccion.
- No se documentan sesgos especificos, pero el entrenamiento en un corpus no descrito y en ingles puede introducir sesgos no evaluados.
- No hay soporte documentado en motores de inferencia estandar (vLLM, llama.cpp, Ollama), lo que dificulta su despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Znnz50/pixel-alpha-4M
- Modelo predecesor (Pixel Alpha 7M): https://huggingface.co/Znnz50/pixel-alpha-7M
- Repositorio de codigo, paper o blog: no disponible en la informacion proporcionada.
