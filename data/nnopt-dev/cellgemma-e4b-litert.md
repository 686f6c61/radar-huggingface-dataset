# nnopt-dev/cellgemma-e4b-LiteRT

## Resumen

CellGemma E4B LiteRT es un port optimizado para dispositivos Android del modelo google/cellgemma-e4b, desarrollado por Google DeepMind para tareas de biología computacional de célula única. El modelo original es un Gemma de 4B de parametros efectivos especializado en predecir respuestas transcripcionales a perturbaciones farmacologicas: dado un farmaco y una celula, genera una lista de genes regulados y un vector de expresion. Este port, realizado por nnopt.dev, convierte el checkpoint original a grafos LiteRT INT8 ejecutables en GPU Adreno y NPU Hexagon de un Samsung Galaxy S26+.

La relevancia practica del port es que demuestra inferencia de un modelo biologico de 4B en un telefono con 5,6 GB de memoria pico, con tiempos de 26 segundos por ejecucion completa de lista genica y 94,6% de acuerdo con la referencia. Incluye un pipeline de dos etapas: el LM CellGemma en GPU y un ExpressionDecoder en NPU. El repositorio pesa 18,9 GB e incluye pesos, runner Android y scripts de compilacion y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma E4B, modelo base google/cellgemma-e4b) |
| Parametros totales | 4B efectivos (E4B); totales exactos no disponibles |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | 4.084 tokens en el benchmark de prefill; ventana exacta no disponible |
| Tipos de cuantizacion | INT8 (GPTQ, escalas por canal de salida), FP16 en activaciones GPU, BF16 en tablas de embedding y PLE, FP16 en ExpressionDecoder |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT (.tflite) para LM y ExpressionDecoder; safetensors BF16 del checkpoint original (descarga parcial) |

## Arquitectura y entrenamiento

El modelo base es google/cellgemma-e4b de Google DeepMind, un Gemma de 4B de parametros efectivos orientado a biologia de celula unica. No se dispone en la informacion proporcionada de detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO. La arquitectura interna del modelo base es transformer, heredada de la familia Gemma, con tablas de embedding y PLE (per-layer embeddings) en BF16.

El port LiteRT introduce optimizaciones especificas: el ultimo token del prompt se ejecuta como un paso de decodificacion en lugar de un chunk completo de 128 tokens; las capas del modelo corren en FP16 en GPU con la capa de salida separada en un grafo propio con acumulacion FP32; las capas de ventana deslizante usan caches KV en anillo de 768 slots; cada chunk del prompt hace una pasada solo-KV excepto el ultimo; y las filas de embedding del siguiente chunk se preparan mientras la GPU ejecuta. No hay decodificacion especulativa: un token por pasada. El ExpressionDecoder se compila AOT para Hexagon HTP v81 (SM8850) con fallback FP32 en GPU.

## Capacidades

- Generacion de texto especializada en biologia de celula unica: prediccion de genes regulados y vectores de expresion a partir de perturbaciones.
- Pipeline de dos etapas: lista de genes rankeada (etapa 1, LM) y vectores de expresion y log-fold-change (etapa 2, ExpressionDecoder).
- Ejecucion on-device en Android con aceleracion GPU (OpenCL sobre Adreno 840) y NPU (Hexagon HTP v81 via QNN 2.50.0).
- Soporte de cuantizacion INT8 con escalas por canal de salida.
- No se indica soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prediccion de respuesta transcripcional a farmacos en movil: dado un compuesto y una celula (por ejemplo, Panobinostat 0,5 uM sobre celula control Tahoe-100M), el modelo genera una lista rankeada de genes regulados en 26 segundos en un Galaxy S26+, util para cribado rapido sin servidor.
- Analisis de celula unica en laboratorio de campo: el modelo puede ejecutarse en un telefono o dispositivo Android para obtener vectores de expresion y log-fold-change sin conexion a infraestructura cloud.
- Validacion de hipotesis biologicas en tiempo real: un investigador puede introducir una perturbacion y obtener los genes esperados para contrastar con datos experimentales antes de lanzar un ensayo.
- Integracion en pipelines de investigacion reproducibles: el runner Android y los scripts fetch.sh, build.sh y deploy.sh permiten desplegar el modelo en dispositivos concretos con verificacion automatica contra la referencia (94,6% de acuerdo).
- Prototipado de aplicaciones moviles de biologia: el formato LiteRT y el runtime LiteRT 2.3.1 facilitan integrar el modelo en apps Android que requieran inferencia local con 5,6 GB de memoria pico.
- Evaluacion comparativa de hardware: el repositorio incluye metricas de latencia (decode 7,83 tokens/s, prefill 264 tokens/s, TTFT 15,5 s con prompt de 4.084 tokens) utiles para decidir entre GPU y NPU en distintos SoCs Snapdragon.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Ejecucion completa de lista genica | 26,1 s (optimizado) frente a 34,1 s (version inicial) |
| Time to first token | 14,4 s (optimizado) frente a 23,3 s (inicial) |
| Tiempo de carga | 9,0 s (optimizado) frente a 6,4 s (inicial) |
| Acuerdo de siguiente token con referencia | 94,6% (optimizado) frente a 98,5% (inicial) |
| Decode | 7,83 tokens/s |
| Prefill | 264 tokens/s |
| TTFT en benchmark (prompt 4.084 tokens) | 15,5 s |
| Memoria pico | 5.630 MB |
| Etapa 2 (ExpressionDecoder) | 79 ms por peticion; coseno 0,99999, error relativo 0,56% |
| Rendimiento tras 11 min de uso continuo | 103% de la velocidad inicial |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 5.630 MB de memoria pico en el dispositivo de referencia (Samsung Galaxy S26+, Snapdragon 8 Elite Gen 5, SM8850).
- GPU recomendadas: Adreno 840 (probado); no se indica compatibilidad con otras GPU.
- NPU: Hexagon HTP v81 (SM8850) para el ExpressionDecoder; fallback FP32 en GPU incluido.
- No cabe en GPU de consumo convencional (PC); el despliegue esta orientado a Android con LiteRT 2.3.1.
- Opciones de despliegue: LiteRT 2.3.1 (GPU OpenCL + QNN 2.50.0 para NPU), runner Android propio compilado con NDK r27d, despliegue via adb con deploy.sh.
- Latencia y throughput: decode 7,83 tokens/s, prefill 264 tokens/s, TTFT 15,5 s en benchmark, etapa 2 en 79 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nnopt-dev/cellgemma-e4b-LiteRT | 4B efectivos | 4.084 tokens en benchmark | Apache 2.0 | LiteRT Android (GPU/NPU) | Port on-device del modelo biologico |
| google/cellgemma-e4b | 4B efectivos | no disponible | Apache 2.0 | safetensors BF16 | Modelo base original, sin port movil |
| Gemma E4B generico | 4B efectivos | no disponible | Apache 2.0 | multiples | Modelo generalista, no especializado en biologia |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta orientado a biologia de celula unica; su uso fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en predicciones biologicas: los genes generados deben validarse experimentalmente; el acuerdo del 94,6% con la referencia es una comprobacion de implementacion, no de validez cientifica.
- Dependencia de hardware concreto: los grafos AOT del ExpressionDecoder estan compilados para SM8850 (Hexagon HTP v81); otros dispositivos requieren recompilacion o usan el fallback FP32 en GPU.
- Contexto limitado: el benchmark usa prompts de 4.084 tokens; no se documenta la ventana maxima.
- Sin decodificacion especulativa: un token por pasada, lo que limita el throughput.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de Google DeepMind y el port es obra de nnopt.dev; revisar atribuciones.
- El repositorio requiere descargar 11 GB adicionales de safetensors originales para reconstruir tablas BF16, ademas de los 9,31 GB de grafos INT8 incluidos.
- No se documentan sesgos ni comportamiento multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/nnopt-dev/cellgemma-e4b-LiteRT
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Carpeta del port: https://huggingface.co/nnopt-dev/cellgemma-e4b-LiteRT/tree/main/sm8850-gpu-int8
- Autor del port: https://nnopt.dev
