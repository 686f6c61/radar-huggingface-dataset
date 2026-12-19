# Soul-AILab/Loxi-Edit

## Resumen

Loxi-Edit es un modelo de difusion autoregresivo de 1,3 mil millones de parametros desarrollado por Soul-AILab para reemplazo de personajes en video en tiempo real guiado por una imagen de referencia. A partir de un video conductor (una persona actuando) y una unica imagen de referencia (un personaje realista, anime o animal), el modelo sustituye al interprete manteniendo su movimiento, expresiones y escena. Se presenta como V1.0 Preview en diciembre de 2026 y se distribuye en Hugging Face bajo licencia Apache 2.0.

El modelo deriva de Wan-AI/Wan2.1-T2V-1.3B (fine-tuning) y funciona en cuatro pasos de denoising, lo que permite alcanzar 41 FPS a 480x832 sobre cuatro GPU RTX PRO 6000, con una latencia en regimen estacionario de 397 ms por fotograma. Es relevante porque aborda un caso de uso exigente (edicion de video en streaming con consistencia temporal) con un modelo pequeno y eficiente, en lugar de requerir modelos de difusion de video de gran escala.

La ficha se basa en la model card publicada y en los metadatos del repositorio; los datos no presentes en esa informacion se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video autoregresiva, derivada de Wan2.1-T2V-1.3B (fine-tuning); atencion asimetrica de doble flujo (Dual-Stream Asymmetric Attention) |
| Parametros totales | 1,3B (1.3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de video; ventana temporal por chunks, sin valor numerico publicado) |
| Tipos de cuantizacion | No disponible como cuantizacion de pesos; la inferencia usa rutas FP8 (SageAttention FP8 y `--mxfp8` con lightx2v_kernel) |
| Idiomas soportados | No disponible (modelo de video; no aplica idioma de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusers); VAE en `Wan2.1_VAE.pth`; repositorio de 6,2 GB |

## Arquitectura y entrenamiento

Loxi-Edit es un modelo de difusion de video autoregresivo de 1,3B parametros y cuatro pasos, construido mediante fine-tuning sobre Wan-AI/Wan2.1-T2V-1.3B. La arquitectura incorpora Dual-Stream Asymmetric Attention para condicionar el movimiento del video conductor, Stage-Local Forcing para reutilizar historial local mas limpio y Cross-Timestep Fine-Tuning para aprender esa dependencia antes de la destilacion. El pipeline se apoya en un proceso progresivo de generacion de datos sinteticos.

El modelo se distribuye como dos submodelos (high_noise_model y low_noise_model) con sus configuraciones y pesos safetensors, junto con el VAE de Wan2.1. La inferencia documentada utiliza kernels FP8 (SageAttention v2.2.0 y la ruta `--mxfp8` con `lightx2v_kernel`) y vLLM 0.11.0 para el camino FP8 GEMM. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Reemplazo de personajes en video guiado por una unica imagen de referencia (persona realista, personaje anime o animal).
- Preservacion del movimiento, las expresiones y la escena del interprete original (video conductor).
- Consistencia temporal de la apariencia del personaje de referencia a lo largo del video.
- Edicion de video en streaming con procesamiento por chunks y modo autoregresivo.
- Salida de video comparativo: video conductor a la izquierda y video generado a la derecha, a los FPS del video de entrada.
- Inferencia en cuatro pasos de denoising con soporte de rutas FP8.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision de texto ni audio en la informacion disponible.

## Casos de uso

- Retransmisiones en directo con avatares: sustituir al presentador por un personaje de referencia manteniendo su actuacion en tiempo real, aprovechando los 41 FPS y la latencia de 397 ms por fotograma.
- Creacion de contenido para redes sociales: transformar un video de baile o actuacion en una version con un personaje anime o animal a partir de una sola imagen.
- Prototipado de efectos visuales en produccion audiovisual: evaluar rapidamente el aspecto de un personaje sobre una actuacion antes de un rodaje o de un pipeline de VFX completo.
- Anonimizacion visual de interpretes: reemplazar la identidad de la persona en el video por un personaje de referencia sin perder la expresividad de la actuacion.
- Demos interactivas en navegador: la model card incluye una demo web con inferencia por chunks, adecuada para experiencias en vivo con camara o video pregrabado.
- Investigacion en difusion de video autoregresiva: el modelo sirve como referencia reproducible (codigo, pesos y paper) para estudiar atencion asimetrica de doble flujo y destilacion en cuatro pasos.
- Generacion de datos sinteticos de video: producir clips con personajes consistentes a partir de videos conductores para entrenar o evaluar otros modelos.

## Benchmarks y rendimiento

| Metrica | Loxi-Edit | Runner-up (XMax) | Diferencia |
|---|---|---|---|
| MLLM-Score, benchmark de video corto (100 casos, sobre 5) | 4,397 | No disponible | +0,097 |
| MLLM-Score, benchmark de video largo (100 casos, sobre 5) | 4,372 | No disponible | +0,167 |
| Estudio ciego (30 clips, cuota de primera eleccion entre 3 metodos de streaming) | 64,4 % | No disponible | No disponible |
| Rendimiento en tiempo real | 41 FPS a 480x832 en 4x RTX PRO 6000 | No disponible | No disponible |
| Latencia en regimen estacionario | 397 ms por fotograma | No disponible | No disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 6,2 GB y el modelo tiene 1,3B parametros, pero la model card no publica una cifra de VRAM.
- GPU recomendadas: la configuracion de referencia son cuatro RTX PRO 6000 para alcanzar 41 FPS a 480x832.
- Compatibilidad con GPU de consumo: no se documenta; la inferencia requiere CUDA, SageAttention v2.2.0, vLLM 0.11.0 y, para `--mxfp8`, `lightx2v_kernel` con `cutlass_scaled_mxfp8_mm` y `scaled_mxfp8_quant`, lo que condiciona el hardware soportado.
- Opciones de despliegue: script `eval_loxi_edit.py` (inferencia por fichero), demo web en navegador con inferencia por chunks, y dependencias de vLLM y SageAttention. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: 397 ms por fotograma en regimen estacionario y 41 FPS a 480x832 con cuatro RTX PRO 6000; la primera ejecucion incluye compilacion y calentamiento de kernels.
- Resolucion documentada: 480x832 por panel; la salida combinada (conductor + generado) es de 960x832.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loxi-Edit | 1,3B | No disponible (procesamiento por chunks) | MLLM-Score 4,397 / 4,372; 41 FPS en 4x RTX PRO 6000 | Apache 2.0 | Hugging Face, GitHub, demo web |
| XMax (runner-up citado) | No disponible | No disponible | Inferior en 0,097 / 0,167 en MLLM-Score | No disponible | No disponible |
| Wan-AI/Wan2.1-T2V-1.3B (modelo base) | 1,3B | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face |

La model card solo identifica a XMax como runner-up en los benchmarks de MLLM-Score y a Wan2.1-T2V-1.3B como modelo base; no se aportan datos suficientes para comparar parametros, contexto o licencia de los alternativas.

## Limitaciones y advertencias

- Es una version V1.0 Preview (diciembre de 2026); la estabilidad y el soporte a largo plazo no estan garantizados.
- No se documentan sesgos conocidos del modelo en la informacion disponible.
- Riesgo de alucinacion visual: como modelo generativo de difusion, puede introducir artefactos o desviaciones de la apariencia de referencia; no se cuantifica en la model card.
- La consistencia temporal se evalua en benchmarks de video corto y largo, pero no se detallan limites de duracion maxima del stream.
- La inferencia depende de kernels y versiones concretas (SageAttention v2.2.0, vLLM 0.11.0, `lightx2v_kernel`, FFmpeg con libx264), lo que puede complicar el despliegue en entornos distintos a la configuracion de referencia.
- El rendimiento de 41 FPS se mide con cuatro RTX PRO 6000; no hay datos de rendimiento en GPU de consumo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Wan2.1-T2V-1.3B tiene su propia licencia que conviene verificar antes de produccion.
- El repositorio incluye `replace.npz` con un tensor de contexto precargado mediante ruta relativa; mover o renombrar ficheros puede romper la inferencia.
- El script de inferencia escribe en la misma ruta de salida en ejecuciones repetidas si no se usa `--once`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soul-AILab/Loxi-Edit
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.12697
- Pagina del proyecto: https://soul-ailab.github.io/loxi-edit/
- Codigo en GitHub: https://github.com/Soul-AILab/Loxi-Edit
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- SageAttention: https://github.com/thu-ml/SageAttention
