# observer-labs/bulldog-nano-v1-GGUF

## Resumen

Bulldog Nano v1 es un modelo de razonamiento orientado a blue team (defensa y analisis de seguridad) derivado de `LISNlab/Triolet-1.7B`, que a su vez es una destilacion ternaria de `LiquidAI/LFM3-1.7B`. Lo publica Observer Labs (Observer.to) y se distribuye unicamente como GGUF Q2_0 para llama.cpp, con un unico archivo de 496.578.304 bytes (473,6 MiB). Su particularidad es que las 142 matrices de proyeccion conservan pesos ternarios en la base de trits `{-1, 0, +1}` con escalas FP16 por cada 128 pesos de entrada, y el ajuste fino se realizo manteniendo ese espacio ternario en lugar de entrenar en float y recuantizar al final.

El modelo resuelve un problema concreto de ingenieria: como aplicar SFT sobre un modelo ya cuantizado a 1,58 bits sin destruir la actualizacion aprendida. El autor documenta un experimento donde un LoRA r16 en float sobre el modelo denso reducia la NLL objetivo de 7,7235 a 0,0026, pero tras recuantizar solo sobrevivia aproximadamente el 4 % de la mejora (NLL 7,4172). La solucion adoptada entrena un LoRA rank 16 directamente en el espacio de proyecciones plegadas por Hadamard, con estimador straight-through para los gradientes.

El modelo tiene 1.728.801.600 parametros totales, ventana de contexto de 4096 tokens durante el entrenamiento y esta especializado en trazas de reconocimiento wireless y diagnosticos/CCTV. Su relevancia actual es doble: demuestra que el QAT ternario sobre modelos ya ternarios es viable con hardware muy modesto (una Kaggle T4, 8,32 GiB de pico), y ofrece un caso real de modelo de seguridad de 1,7B ejecutable en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de LFM3-1.7B (Triolet 1.7B): proyecciones plegadas por Hadamard con pesos ternarios; incluye short-conv kernels y attention gates |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE); 16.105.472 parametros entrenables en el adaptador (0,931 %) |
| Longitud de contexto | 4096 tokens (max_seq de entrenamiento) |
| Tipos de cuantizacion | Q2_0 (ternario 1,58 bits) con escalas FP16 por cada 128 pesos; trits en `{-1, 0, +1}` |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | lfm-open-license-v1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp), archivo unico `bulldog-nano-v1-Q2_0.gguf`, 496.578.304 bytes |

## Arquitectura y entrenamiento

La arquitectura hereda de LFM3-1.7B via Triolet 1.7B: 142 matrices de proyeccion descompuestas en grupos de 128 canales de entrada en la base de Hadamard por bloques con signo, mediante `R = (W_f * D) @ H128`, con umbral por grupo de `0,5 * mean(abs(R))` y una escala FP16 por cada 128 pesos. Los trits y escalas base estan congelados. Sobre esa representacion latente se anade un adaptador LoRA de rank 16 y alpha 32 en las 142 proyecciones; en cada paso forward se calcula el delta rotado `delta_rot = (delta_f * D) @ H128`, se suma a los trits base congelados y se recuantiza el combinado en `{0, ±scale}` por grupo de 128 canales. El peso efectivo se reconstruye como `W_eff = (R_q @ H128) * D`. Los gradientes atraviesan el cuantizador mediante straight-through estimator hacia los parametros LoRA; permanecen congelados los trits y escalas base, el token embedding, las normas, los kernels short-conv y las attention gates.

El entrenamiento uso el corpus unificado v3 de Observer Labs: 757 filas (720 trazas de reconocimiento wireless en 18 escenarios x 40, basadas en un drive real de WiGLE en Seattle con hallazgos sinteticos, mas 60 prompts de diagnostico/CCTV), divididas en 661 de entrenamiento y 96 de validacion, con 2.437.243 tokens de entrenamiento y max_seq 4096. Se descartaron 23 prompts de las 780 filas renderizadas (18 citaban una MAC ausente del registro, 5 excedian 4096 tokens). La receta fue de 3 epocas, 83 pasos de optimizador por epoca, 249 pasos totales, lr 1e-4, warmup 10, batch 1 con grad-accum 8, fp16, paged AdamW 8-bit, gradient checkpointing y pesos maestros en fp32 para compatibilidad con AMP GradScaler. El computo se realizo en una unica Kaggle T4, con 325,8 minutos de entrenamiento (343,2 minutos de reloj) y un pico de 8,32 GiB de GPU. La perdida final fue de 2,2830 en entrenamiento y 1,4906 en validacion (epoca 3).

Tras el entrenamiento, el delta LoRA se fusiona en la base de trits y se recuantiza con la misma receta, escribiendo los tensores resultantes en una copia del GGUF Q2_0 base de Triolet en los offsets exactos de bloque Q2_0. El embedding de tokens ligado (128.000 filas) y los metadatos `prism.hadamard` con sus vectores de signo se heredan sin cambios. El archivo desplegado contiene unicamente pesos ternarios entrenados y escalas: no hay rama LoRA en float ni copia densa oculta.

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Razonamiento de tipo blue team sobre trazas de reconocimiento wireless: los 720 ejemplos de entrenamiento cubren 18 escenarios de survey.
- Diagnostico de seguridad en categorias concretas: recon, MITM/spoofing, packet sniffing, credenciales, web, C2/persistencia, movimiento lateral/cloud, data exfil, falsos positivos benignos o de mala configuracion, y 10 casos de defensa en video en red / CCTV.
- Modo de razonamiento controlable mediante el flag `--reasoning off` en llama.cpp.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes o razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni thinking mode extendido mas alla del flag de razonamiento.

## Casos de uso

- Analisis de survey WiFi: el modelo recibe una traza de reconocimiento (escenarios con BSSID, canales, cifrado) y genera un diagnostico estructurado con notas de trabajo, aprovechando que el corpus de entrenamiento son 720 trazas reales de WiGLE Seattle con hallazgos sinteticos.
- Triaje de alertas de seguridad wireless: clasificacion de eventos como MITM o spoofing frente a falsos positivos benignos o de mala configuracion, una de las categorias explicitamente cubiertas en el corpus de 60 prompts de diagnostico.
- Defensa de CCTV y video en red: los 10 casos de networked-video/CCTV del corpus permiten generar recomendaciones de endurecimiento sobre camaras IP y segmentacion de red.
- Despliegue en entornos con CPU: con 473,6 MiB en disco y aproximadamente 34 tok/s en un Apple M1 con 4 hilos de CPU, es viable en portatiles y estaciones sin GPU para analisis offline de capturas.
- Asistente de documentacion de hallazgos: generacion de informes de reconocimiento con notas de trabajo (WORK notes) a partir de registros de survey, util en flujos de pentest interno donde no se puede enviar telemetria a la nube.
- Educacion y formacion en seguridad: modelo pequeno y local para practicas de analisis de trazas sin coste de API ni dependencia de servicios externos.
- Investigacion sobre QAT ternario: el propio metodo de entrenamiento (LoRA en base de trits con straight-through estimator) es reproducible y sirve de referencia para ajustar modelos de 1,58 bits sin perder la actualizacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Train loss | 2,2830 |
| Valid eval loss (epoca 3) | 1,4906 |
| Throughput en Apple M1 (4 hilos CPU) | ~34 tok/s |
| Pico de VRAM en entrenamiento (Kaggle T4) | 8,32 GiB |
| Tiempo de entrenamiento | 325,8 min (343,2 min de reloj) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que no se ha ejecutado un benchmark de tarea completo para Bulldog Nano v1 (metricas Verdict / Confidence / Actor class sobre el holdout de 96 filas) y advierte de que no debe compararse su precision de tarea directamente con watchdog v1 ni con las etiquetas de Triolet 1.7B.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 473,6 MiB, por lo que la inferencia completa cabe en menos de 1 GiB de memoria; con `-ngl 0` se ejecuta integramente en CPU.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GiB libre es suficiente; el entrenamiento se valido en una Kaggle T4 con pico de 8,32 GiB.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, etc.), aunque el modelo esta pensado para ejecucion en CPU.
- Opciones de despliegue: llama.cpp stock b12887 o posterior (soporte de `prism.hadamard` de LFM3, fusionado en ggml-org/llama.cpp#33387). Ejemplo de invocacion: `llama-cli -m bulldog-nano-v1-Q2_0.gguf -ngl 0 -t 4 -c 4096 -st --temp 0 --reasoning off -n 256 -p "..."`. No se documentan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: aproximadamente 34 tok/s de generacion en un Apple M1 con 4 hilos de CPU, en la ejecucion usada para el lanzamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bulldog Nano v1 | 1.728.801.600 | 4096 | Q2_0 ternario (1,58 bits) | lfm-open-license-v1.0 | GGUF en Hugging Face |
| LISNlab/Triolet-1.7B (base) | 1,7B | no disponible | ternario (origen) | no disponible | Hugging Face |
| LiquidAI/LFM3-1.7B (base del base) | 1,7B | no disponible | no disponible | lfm-open-license-v1.0 | Hugging Face |
| watchdog v1 (mencionado por el autor) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; el autor advierte explicitamente contra comparar la precision de tarea de Bulldog Nano v1 con watchdog v1 o con las etiquetas de Triolet 1.7B.

## Limitaciones y advertencias

- No existe benchmark de tarea completo: las metricas Verdict / Confidence / Actor class sobre el holdout de 96 filas no se han ejecutado, por lo que la calidad real en tareas de seguridad no esta cuantificada.
- Las dos muestras de generacion registradas por el kernel de entrenamiento usaron un limite de 400 tokens nuevos y se cortaron aun dentro de las notas WORK; no son evidencia de informes completos. Un informe completo requiere un presupuesto de generacion mayor.
- Corpus de entrenamiento muy pequeno (2.437.243 tokens, 661 filas de entrenamiento) y sintetico en parte: los hallazgos de las trazas WiGLE son sinteticos, lo que limita la generalizacion fuera de los escenarios cubiertos.
- Dominio estrecho: wireless survey y diagnostico/CCTV; el comportamiento fuera de esas categorias no esta evaluado.
- Solo ingles y frances; no hay soporte documentado de otros idiomas.
- Riesgo de alucinacion en la generacion de informes: el autor senala que las muestras registradas quedaron incompletas, lo que sugiere que el modelo puede no cerrar informes de forma fiable con presupuestos cortos.
- Restricciones de licencia: lfm-open-license-v1.0 (etiquetada como `other` en el Hub); es necesario revisar los terminos del enlace de licencia antes de uso comercial.
- Requiere llama.cpp b12887 o posterior por el soporte de `prism.hadamard`; versiones anteriores no cargaran correctamente el modelo.
- El modelo base Triolet 1.7B es una destilacion ternaria de LFM3-1.7B, por lo que hereda los sesgos y limitaciones del modelo original, no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/observer-labs/bulldog-nano-v1-GGUF
- Modelo base: https://huggingface.co/LISNlab/Triolet-1.7B
- Modelo original: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Organizacion: https://huggingface.co/observer-labs
- Sitio del autor: https://observer.to
- PR de llama.cpp con soporte `prism.hadamard`: ggml-org/llama.cpp#33387
