# Vijayendra/Anvaya-1B

## Resumen

Anvaya-1B es un modelo de lenguaje causal de tipo decoder-only, de arquitectura densa y 1.018.126.848 parámetros (aproximadamente 1B), entrenado desde inicialización aleatoria por el autor Vijayendra. El proyecto no busca una arquitectura novedosa, sino documentar y hacer trazable la ingeniería de un preentrenamiento a escala de mil millones de parámetros sobre hardware modesto: dos NVIDIA Tesla T4 de 16 GB en sesiones temporales de Kaggle. Es, por tanto, un caso de estudio de ingeniería distribuida (FSDP, checkpointing transaccional) más que un modelo listo para producción.

El repositorio publica una secuencia de revisiones etiquetadas por tokens de exposición acumulada (de 160M a 3.04B), lo que permite estudiar la evolución de la pérdida y la perplejidad durante el entrenamiento. La revisión por defecto, 3.04B, corresponde al update 23.228 y a 3.044.540.416 tokens de entrada, con una perplejidad de validación de 22.56 sobre una muestra fija de 131.072 tokens de FineWeb D1. El entrenamiento continúa hacia un objetivo declarado de 20.000 millones de tokens, por lo que a fecha de la última actualización se trata de un modelo base intermedio y claramente subentrenado.

Su relevancia práctica es doble: por un lado, ofrece pesos FP16 en Safetensors con una arquitectura convencional (29 bloques, contexto de 4096 tokens) fácil de inspeccionar; por otro, documenta con detalle un flujo completo de entrenamiento de bajo presupuesto con FineWeb y el tokenizador de Llama 3.2. No obstante, sus métricas actuales (40,44 % de precisión de siguiente token) indican que aún no ha adquirido capacidades de generación útiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (causal LM), 29 bloques, RMSNorm, RoPE half-split, MLP GELU de dos capas, embeddings de entrada/salida atados |
| Parametros totales | 1.018.126.848 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos FP16; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible (entrenado sobre FineWeb, corpus predominantemente en inglés, aunque no se declara oficialmente) |
| Licencia | other |
| Formato de pesos | Safetensors en FP16, reconstruidos desde dos rangos FSDP; requiere código Python propio del repositorio (`modeling_anvaya`) y PyTorch |
| Dimensiones internas | Hidden width 1536; 24 cabezas de atención de 64 dimensiones; FFN width 6144 |
| Vocabulario | 128.256 entradas (tokenizador familia Llama 3.2), EOS ID 128001 |
| Tokens de entrenamiento (revisión 3.04B) | 3.044.540.416 tokens de entrada (objetivo declarado: 20.000 millones) |
| Tamaño del repositorio | 34,6 GB |

## Arquitectura y entrenamiento

La arquitectura es deliberadamente convencional: 29 bloques decoder con anchura oculta de 1536, 24 cabezas de atención de 64 dimensiones, FFN de anchura 6144 con GELU, RMSNorm, RoPE con partición half-split, atención causal densa mediante PyTorch SDPA y embeddings de entrada y salida atados. La ventana de contexto es de 4096 tokens. El autor indica explícitamente que no es un checkpoint SCA.

El entrenamiento se ejecutó sobre 2× NVIDIA Tesla T4 de 16 GB con PyTorch FSDP `FULL_SHARD`, checkpointing de activaciones, precisión mixta FP16, acumulación de gradientes y 131.072 tokens de entrada por actualización de optimizador. El pico registrado del asignador de PyTorch en el rango 0 fue de aproximadamente 11,41 GiB. Los checkpoints distribuidos son transaccionales (`COMPLETE`-only) y la continuación se realiza montando el directorio padre inmutable entre sesiones temporales de Kaggle.

En cuanto a datos, la fase inicial usó el corpus FineWeb D1 con 1.485 millones de tokens de entrenamiento y 15 millones de validación; la continuación usa la porción de entrenamiento FineWeb D2O con 3.515 millones de tokens. La fuente es `HuggingFaceFW/fineweb`, revisión `v1.4.0`, configuración `CC-MAIN-2025-26`. El muestreo determinista de ventanas de 4096 tokens puede revisitar posiciones, y el registro mide tokens procesados, no cobertura única del corpus. Los pesos se inicializaron desde cero; no se documenta RLHF, DPO ni ajuste de instrucciones.

## Capacidades

- Generación de texto autoregresiva de siguiente token como modelo base, sin ajuste de instrucciones ni formato de chat documentado.
- Modelado de lenguaje a nivel de token sobre texto tipo web (corpus FineWeb).
- Ventana de contexto de 4096 tokens para condicionamiento de secuencias.
- Trazabilidad de checkpoints intermedios (160M a 3.04B) para estudiar dinámica de entrenamiento.
- Capacidad multilingüe: no disponible (corpus predominante en inglés; idiomas declarados no disponibles).
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multiturno: no disponible.
- Modo thinking, visión o audio: no disponible.
- El autor advierte que las métricas de precisión de siguiente token (40,44 % en la revisión 3.04B) no establecen capacidades posteriores de uso real.

## Casos de uso

- Estudio de dinámica de preentrenamiento: cargar distintas revisiones (`160M`, `560M`, `1.5B`, `3.04B`) y reproducir curvas de pérdida y perplejidad frente a tokens de exposición, útil para investigar leyes de escala en presupuestos pequeños.
- Docencia e investigación en entrenamiento distribuido: el repositorio documenta FSDP `FULL_SHARD`, checkpointing de activaciones y checkpoints transaccionales; sirve como referencia reproducible para practicar preentrenamiento con 2× T4 de 16 GB.
- Desarrollo de infraestructura de checkpoints: la combinación de snapshot inmutable en Kaggle y checkpoint `COMPLETE`-only es un patrón aplicable a pipelines de entrenamiento con sesiones interrumpibles.
- Evaluación de conjuntos de datos: la muestra fija de validación de 131.072 tokens de FineWeb D1 permite comparar de forma controlada el efecto de distintos corpus o hiperparámetros.
- Punto de partida para experimentos de tokenización: al usar el tokenizador de Llama 3.2 con vocabulario de 128.256 entradas, sirve para probar comparativas de eficiencia de tokenización sobre FineWeb.
- Pruebas de carga de checkpoints personalizados: el flujo `Anvaya1B.from_local_dir` con código propio (no integrado en `transformers`) y revisión fijada por commit es un caso práctico para validar pipelines de despliegue con modelos no estándar.
- Generación de texto en producción: no se recomienda con el estado actual; la precisión de siguiente token (40,44 %) y la perplejidad de 22.56 indican un modelo base intermedio, insuficiente para tareas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo proporciona métricas de lenguaje de validación sobre una muestra fija de FineWeb D1 de 131.072 tokens:

| Revision | Update | Tokens de entrada | Validation NLL | PPL | Precision de token |
|---|---:|---:|---:|---:|---:|
| 160M | 1.225 | 160.563.200 | 4.75070 | 115.67 | 25,21 % |
| 240M | 1.829 | 239.730.688 | 4.26552 | 71.20 | 30,09 % |
| 320M | 2.436 | 319.291.392 | 3.98411 | 53.74 | 32,38 % |
| 400M | 3.031 | 397.279.232 | 3.81320 | 45.30 | 33,69 % |
| 560M | 4.269 | 559.546.368 | 3.58536 | 36.07 | 35,71 % |
| 800M | 6.042 | 791.937.024 | 3.41344 | 30.37 | 37,31 % |
| 1B | 7.879 | 1.032.716.288 | 3.30334 | 27.20 | 38,32 % |
| 1.2B | 9.090 | 1.191.444.480 | 3.25586 | 25.94 | 38,92 % |
| 1.35B | 10.282 | 1.347.682.304 | 3.22915 | 25.26 | 39,13 % |
| 1.5B | 11.445 | 1.500.119.040 | 3.21237 | 24.84 | 39,36 % |
| 1.57B | 11.979 | 1.570.111.488 | 3.20340 | 24.62 | 39,45 % |
| 1.73B | 13.209 | 1.731.330.048 | 3.19028 | 24.30 | 39,63 % |
| 1.96B | 14.990 | 1.964.769.280 | 3.17405 | 23.90 | 39,76 % |
| 2.27B | 17.313 | 2.269.249.536 | 3.15485 | 23.45 | 40,03 % |
| 2.50B | 19.083 | 2.501.246.976 | 3.14254 | 23.16 | 40,08 % |
| 2.73B | 20.863 | 2.734.555.136 | 3.13160 | 22.91 | 40,18 % |
| 3.04B | 23.228 | 3.044.540.416 | 3.11608 | 22.56 | 40,44 % |

Los siete tramos finales de continuación proceden de guardados reanudados, evaluados antes de la exportación a FP16. No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks en castellano.

## Requisitos de hardware

- VRAM para inferencia en FP16: aproximadamente 2 GB de pesos (1,018 × 10⁹ parámetros × 2 bytes) más overhead de activaciones y caché KV para 4096 tokens; el entrenamiento reportó un pico de 11,41 GiB con FSDP y checkpointing sobre T4 de 16 GB.
- GPU recomendadas: una única GPU con 8 GB o más basta para inferencia en FP16; durante el entrenamiento documentado se usaron 2× Tesla T4 de 16 GB.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 8 GB o superior (RTX 3060 Ti, RTX 4070, RTX 4090), y probablemente en GPU de 6 GB con cuantización agresiva (aunque no se publican pesos cuantizados).
- Opciones de despliegue: carga con PyTorch + `transformers` + `huggingface_hub` usando el código propio del repositorio (`modeling_anvaya`). No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI; no se publican GGUF ni versiones cuantizadas. El código se importa añadiendo el directorio del snapshot al `sys.path`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anvaya-1B (3.04B) | 1,018 B | 4096 | PPL 22.56 en FineWeb D1 (modelo base subentrenado) | other | Hugging Face; requiere código propio |
| Llama 3.2 1B | 1,24 B | 128.000 | Muy superior en benchmarks (ampliamente documentado) | Llama 3.2 Community License | `transformers` estándar |
| Gemma 2 2B | 2,61 B | 8192 | Muy superior en benchmarks | Gemma Terms of Use | `transformers` estándar |
| Qwen2.5 1.5B | 1,54 B | 32.768 | Muy superior en benchmarks | Apache-2.0 | `transformers` estándar |

La comparación es orientativa: no hay datos de benchmarks de Anvaya-1B frente a estos modelos, y las diferencias en presupuesto de tokens (3.000 millones frente a trillones en los casos de referencia) y en arquitectura de despliegue son determinantes.

## Limitaciones y advertencias

- Modelo base intermedio: el propio autor indica que el entrenamiento continúa hacia 20.000 millones de tokens; no es un modelo ajustado a instrucciones ni para chat.
- Calidad insuficiente: 40,44 % de precisión de siguiente token y PPL 22.56 en FineWeb D1 implican generaciones poco coherentes.
- Riesgo elevado de alucinación: al ser un modelo base subentrenado y sin alineación, la probabilidad de texto incoherente o incorrecto es alta.
- Sesgos: entrenado sobre FineWeb (crawling web en inglés), por lo que hereda sesgos de ese corpus; no se documentan análisis de sesgo.
- Idiomas: corpus predominantemente en inglés; no hay datos de evaluación multilingüe ni de castellano.
- Licencia `other`: no se especifican condiciones de uso comercial en la información disponible; es necesario consultar el texto completo de la licencia en el repositorio antes de cualquier uso.
- Código no estándar: la carga precisa código Python del repositorio (`modeling_anvaya`) importado desde el snapshot; el autor recomienda revisar esos ficheros antes de ejecutarlos y usar un intérprete limpio al cambiar de revisión.
- Repositorio pesado: 34,6 GB para un modelo de 1B, lo que supone un coste de descarga elevado (probablemente por el historial de revisiones).
- Cobertura del corpus: el muestreo determinista de ventanas de 4096 tokens puede repetir posiciones, y el recuento mide tokens procesados, no cobertura única; el número efectivo de tokens únicos sería menor.
- Reproducibilidad de despliegue: no hay GGUF, no hay integración con motores de inferencia estándar y no se publican métricas de rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vijayendra/Anvaya-1B
- Revisiones de checkpoints: https://huggingface.co/Vijayendra/Anvaya-1B/tree/3.04B (y análogamente para `160M`, `240M`, `320M`, `400M`, `560M`, `800M`, `1B`, `1.2B`, `1.35B`, `1.5B`, `1.57B`, `1.73B`, `1.96B`, `2.27B`, `2.50B`, `2.73B`)
- Corpus de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb (revisión `v1.4.0`, configuración `CC-MAIN-2025-26`)
- Tokenizador de referencia: familia Llama 3.2, con vocabulario de 128.256 entradas y EOS ID 128001

No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
