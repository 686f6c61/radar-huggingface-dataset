# sliderforthewin/Inkling-2-Mini-Metal-Loop-R6-MLX-8bit

## Resumen

Inkling-2-Mini Metal-Loop R6 (MLX-8bit) es un checkpoint especializado y listo para servir de un modelo de lenguaje orientado exclusivamente a la escritura y optimización de kernels GPU en Metal Shading Language (MSL) para Apple Silicon. Lo publica el usuario sliderforthewin y deriva de la fusión de un adaptador LoRA de profundidad recurrente variable (Round 6) sobre la base cuantizada `ddalcu/Inkling-2-Mini-MLX-8bit`, que a su vez procede de `thinkingmachines/Inkling-2-Mini`. El resultado pesa 7.264.193.024 parámetros (18,6 GB en safetensors) y se distribuye bajo licencia Apache 2.0.

La innovación central es la profundidad recurrente configurable: el modelo comparte un núcleo de capas (de la 6 a la 18) que se recorre varias veces, de modo que con `num_passes: 3` se obtienen 36 capas efectivas y con `num_passes: 12` hasta 156. El adaptador se autodestiló con LoopCD sobre los valores {3, 6, 9, 12} para aproximar la precisión de 9 pasadas (114 capas) con una decodificación entre 2,3 y 3 veces más rápida. Está pensado para integrarse en el pipeline `metal-xray`, que aporta realimentación del compilador y del perfilador Metal.

No es un modelo de chat de propósito general: su utilidad se limita a generar kernels MSL correctos y rápidos, y el autor advierte explícitamente de ello. La relevancia actual reside en que empaqueta en un único checkpoint de ~18,6 GB la base cuantizada, el LoRA fusionado y el override del bucle recurrente, evitando al usuario descargar el modelo fp16 de 19 GB y ejecutar un script de merge.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer) y MoE enrutado; tronco y atención en 8 bits afín, expertos MoE en NVFP4 |
| Parámetros totales | 7.264.193.024 |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de servicio con `--ctx-size 32768`) |
| Tipos de cuantización | 8 bits afín (atención y tronco) + NVFP4 (expertos MoE enrutados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards cuantizados + `model-loop-override.safetensors` de 446 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer con bucle recurrente: un núcleo de capas entre la 6 y la 18 (`core_start: 6`, `core_end: 18`) se ejecuta repetidamente un número configurable de veces (`num_passes`), de modo que la profundidad efectiva varía entre 36 capas (3 pasadas) y 156 capas (12 pasadas). La base combina atención y tronco cuantizados en 8 bits afín con expertos MoE enrutados en NVFP4, lo que reduce el peso del checkpoint a 18,6 GB frente a los 19 GB del fp16 original. El adaptador Round 6 es un LoRA de profundidad variable más un controlador recurrente, fusionado sobre la base cuantizada junto con un archivo de override del bucle.

El entrenamiento del adaptador empleó autodestilación LoopCD sobre los valores de pasadas {3, 6, 9, 12}, con el objetivo de que la configuración de 3 pasadas igualase la precisión de 9 pasadas (114 capas) con una decodificación entre 2,3 y 3 veces más rápida. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La interfaz de generación está calibrada con `reasoning_effort: "low"`, temperatura 0,45, top_p 0,95 y un máximo de 9216 tokens; el autor advierte de que sin ese ajuste el modelo puede consumir entre 6.000 y 12.000 tokens dentro de las etiquetas think y truncar antes de emitir el bloque de kernel.

## Capacidades

- Generación de kernels GPU en Metal Shading Language (MSL) para Apple Silicon, con bloques delimitados por vallas de código `metal`.
- Optimización iterativa de kernels guiada por la realimentación del compilador y del perfilador de `metal-xray`.
- Razonamiento multi-paso con profundidad recurrente ajustable (3, 6, 9 o 12 pasadas) para refinamiento progresivo en reducciones multi-etapa complejas.
- Modo de razonamiento con etiquetas think, controlable mediante `reasoning_effort` (el valor `low` es el recomendado por el autor).
- Integración con `mlx-serve` como servidor compatible con API HTTP y endpoint de salud (`/health`).
- Soporte de decodificación especulativa mediante cabezas MTP de la base, aunque el autor desaconseja activarlas con profundidades de bucle personalizadas.
- No se documentan capacidades multilingües, de visión ni de tool calling en la información disponible.

## Casos de uso

- Escritura de kernels Metal para operaciones de cómputo: el modelo genera bloques MSL listos para compilar, con una tasa de compilación del 95,0 % en el conjunto de validación Metal-4, lo que permite prototipar kernels nuevos sin partir de cero.
- Optimización automática de kernels existentes: integrado en `metal-xray optimize-engine`, el modelo propone variantes y las evalúa con la realimentación del compilador, alcanzando un 80,0 % de kernels verificados como rápidos tras el análisis X-Ray.
- Aceleración de cargas de trabajo en Apple Silicon: con una mediana de 6,98× de mejora frente a PyTorch MPS en el conjunto Metal-4, resulta adecuado para reescribir cuellos de botella de rendimiento en proyectos que ya corren sobre Metal.
- Sustitución de implementaciones lentas en pipelines de ML: el modelo puede generar kernels para operaciones concretas (reducciones, normalizaciones, atenciones) y validarlos contra la referencia de PyTorch MPS.
- Servicio local en estaciones de trabajo Mac: gracias a su tamaño de 18,6 GB y a `mlx-serve`, puede desplegarse en un equipo con Apple Silicon y servir hasta 8 peticiones concurrentes con contexto de 32.768 tokens, sin depender de la nube.
- Ajuste fino de la profundidad de cómputo según la dificultad: para kernels simples basta con 3 pasadas (36 capas) por su mejor relación calidad/velocidad; para reducciones multi-etapa complejas se puede subir a 6, 9 o 12 pasadas editando `num_passes` en `config.json`.
- Investigación sobre transformers recurrentes: el checkpoint permite experimentar con distintas profundidades de bucle y estudiar el equilibrio entre precisión y latencia de decodificación en un modelo ya destilado.

## Benchmarks y rendimiento

| Benchmark | Métrica | Round 6 (t=3, 36 capas) | Inkling-2-Mini stock (t=3) |
|---|---|---|---|
| Metal-4 retenido (`val_m4_20`, n=20) | Compila / correcto | 95,0 % / 90,0 % | 90,0 % / 50,0 % |
| Metal-4 retenido (`val_m4_20`, n=20) | Acierto en el primer intento / final tras X-Ray | 70,0 % / 80,0 % | 25,0 % / 45,0 % |
| Metal-4 retenido (`val_m4_20`, n=20) | Mediana de aceleración frente a PyTorch MPS | 6,98× | 4,84× |
| Metal-3 retenido (`val_m3_36`, n=36) | Acierto en el primer intento (>1,05× MPS) | 66,7 % (24/36) | no disponible |
| Optimización en motor real (`mlx-serve`) | Cargador NVFP4 MoE (`QuantizedBlockLoader`) | +5,83 % aislado en GPU, +4,54 % extremo a extremo servido | no disponible |

## Requisitos de hardware

- VRAM/unified memory estimada: el checkpoint ocupa 18,6 GB en disco; se recomienda al menos 24 GB de memoria unificada para cargar los pesos y mantener un contexto de 32.768 tokens con 8 peticiones concurrentes.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante el backend MLX y kernels Metal; no es compatible con GPU NVIDIA o AMD por su dependencia de Metal.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente (24 GB o más); no está pensado para GPU discretas de consumo.
- Opciones de despliegue: `mlx-serve` es el servidor de referencia (con flags `--ctx-size`, `--max-concurrent`, `--warmup-full`, `--no-plugins`, `--no-vision`); también puede usarse a través de `metal-xray optimize-engine` como proponente.
- Latencia y throughput: no se publican cifras absolutas de latencia; el autor indica que la configuración de 3 pasadas decodifica entre 2,3 y 3 veces más rápido que la de 9 pasadas, y que el cargador NVFP4 mejora un 4,54 % el rendimiento extremo a extremo servido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Metal-Loop R6 (MLX-8bit) | 7.264 M | 32.768 | Kernels MSL para Apple Silicon | Apache 2.0 | Hugging Face |
| Inkling-2-Mini stock (t=3) | no disponible | no disponible | Propósito general | no disponible | Hugging Face |
| ddalcu/Inkling-2-Mini-MLX-8bit | no disponible | no disponible | Base cuantizada MLX | no disponible | Hugging Face |
| sliderforthewin/inkling-2-mini-metal-loop-r6 | no disponible | no disponible | Adaptador LoRA sin fusionar | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables distintos del stock, por lo que la comparación cuantitativa se limita a la tabla de benchmarks anterior.

## Limitaciones y advertencias

- No es un modelo de chat de propósito general: el autor lo restringe explícitamente a la escritura y optimización de kernels MSL con realimentación de `metal-xray`.
- Riesgo de truncamiento: sin `reasoning_effort: "low"`, el modelo puede gastar entre 6.000 y 12.000 tokens en las etiquetas think y cortar antes de emitir el bloque de kernel.
- Dependencia de plataforma: requiere Apple Silicon y el stack MLX/Metal; no funciona en GPU NVIDIA, AMD ni en CPU de forma práctica.
- Profundidad de bucle y MTP: no se deben activar las cabezas MTP con profundidades de bucle personalizadas, ya que no están calibradas para recuentos modificados.
- Idiomas soportados: no disponibles; no se documenta comportamiento multilingüe.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación en la información disponible; como modelo especializado en código, existe riesgo de generar kernels sintácticamente plausibles pero incorrectos, mitigado parcialmente por la validación del compilador.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la corrección de los kernels generados en producción.
- Metadatos incompletos: el pipeline no está disponible y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sliderforthewin/Inkling-2-Mini-Metal-Loop-R6-MLX-8bit
- Modelo base cuantizado: https://huggingface.co/ddalcu/Inkling-2-Mini-MLX-8bit
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador Round 6: https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r6
- Servidor `mlx-serve`: https://github.com/ddalcu/mlx-serve
- Herramienta `metal-xray`: https://github.com/jasontitus/metal-xray
- Documentación del flujo de adaptadores: https://github.com/jasontitus/metal-xray/blob/main/docs/adapter-workflow.md
