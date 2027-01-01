# RIstay/e2-connected-self-forcing-mini

## Resumen

E2-connected-self-forcing-mini es un repositorio de codigo publicado por el autor RIstay en Hugging Face que reproduce a escala reducida el metodo Connected Self Forcing (CSF), presentado en el paper arXiv:2610.12156, que a su vez construye sobre Self Forcing (arXiv:2506.08009). El objetivo del metodo es entrenar modelos generativos autorregresivos (en el paper, difusion de video) cerrando la "brecha de gradiente entre bloques" (*cross-chunk gradient gap*) mediante *shortcut gradient replay*: en lugar de propagar gradientes a traves de toda la historia generada (BPTT completo y costoso), se reproducen de forma diferenciable las fases de lectura y escritura de la cache KV de bloques anteriores.

El repositorio no contiene pesos de un modelo entrenado: es una reproduccion "mini" y solo de codigo sobre un backbone TinyDiT (dim 256, profundidad 6, 4 bloques de 16 tokens) entrenado con MNIST 32x32 de forma espacialmente autorregresiva (franja a franja). El propio autor advierte que el codigo nunca se ha ejecutado ni validado (presupuesto de computo de 0 dolares), por lo que debe tratarse como un borrador cuidadosamente redactado y no como un trainer validado.

Es relevante para investigadores interesados en entrenamiento de modelos autorregresivos con memoria larga y en tecnicas de credito temporal de bajo coste, pero no es un modelo desplegable ni utilizable para inferencia en produccion tal como se distribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyDiT (DiT causal, dim 256, depth 6, 4 chunks de 16 tokens) sobre MNIST 32x32; el paper usa Wan2.1-T2V-1.3B causal DiT |
| Parametros totales | No disponible (no coincide con un modelo preentrenado; TinyDiT muy pequeno) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4 chunks x 16 tokens = 64 tokens en el juguete; ventana de historia: 1 bloque sink + 2 recientes (el paper: 3 latent frames sink + 6 recientes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el juguete trabaja con imagenes MNIST, no texto) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el script guarda checkpoints locales `.pt` en `./out/e2_csf_mini.pt`; no se publican pesos) |

## Arquitectura y entrenamiento

El metodo CSF del paper entrena un modelo de difusion de video autorregresivo con Self Forcing: se hace rollout con las propias generaciones (con cache KV, on-policy) y se supervisa toda la secuencia con una perdida DMD a nivel de video. Self Forcing, sin embargo, desacopla la historia (`detach`), de modo que los gradientes nunca fluyen desde bloques posteriores hacia como los anteriores escribieron su cache KV; CSF llama a esto la *cross-chunk gradient gap* y la cierra con *shortcut gradient replay*. En cada actualizacion del generador (Algoritmo 1 del paper) se ejecutan: (1) self-rollout desacoplado, con un paso de denoising de salida aleatorio por secuencia y un pase "writer" de tokens limpios que produce su cache KV; (2) cotangentes DMD a nivel de video, troceadas por bloque (`g_i^DMD`); (3) replay inverso por bloques en tres fases (read replay, writer replay y generation replay) y (4) mezcla `g̃_j = g_j^DMD + λ·Σ ĝ_cross[i→j]` con `λ = 1` (Eq. 7). Las actualizaciones del critico no necesitan replay y la inferencia es identica a Self Forcing.

En esta reproduccion el backbone es TinyDiT (dim 256, depth 6, 4 chunks x 16 tokens) entrenado sobre MNIST 32x32 generado franja a franja, con 4 pasos de Euler en σ ∈ {1.0, 0.75, 0.5, 0.25}, paso de salida por secuencia, real score tiny preentrenado en el propio script y congelado, fake score del mismo tamano, AdamW con β=(0, .999), wd 0.01, lr 1e-4 / 2e-5, EMA 0.99 desde el paso 200, y relacion de actualizaciones critico:generador de 1:5. Se parametriza con `--gamma` (0.0 = Self Forcing con detach; 1.0 = replay activo). En el experimento juguete del paper (1D Gaussian AR), CSF alcanza MSE en posiciones 21..124 de 0.02709 frente a 0.03088 de Self Forcing (-12.3%, mejor en las 10 semillas emparejadas), mientras que BPTT completo daria 0.02625.

## Capacidades

- No es un modelo de inferencia listo al uso: el repositorio es solo codigo de entrenamiento y no publica pesos.
- Entrenamiento de un modelo generativo autorregresivo sobre imagenes (MNIST 32x32) franja a franja.
- Implementacion de Self Forcing y del replay de gradientes CSF (fases read/writer/generation replay).
- Validacion de replay con `torch.testing.assert_close` (atol 1e-5) frente al rollout registrado.
- Modo ablation para desactivar el replay (`--gamma 0.0`) y comparar con Self Forcing puro.
- Actualizaciones del critico y EMA del generador incluidas.
- No soporta tool calling, agentes, multilingue ni vision/audio, por ser un juguete minimo sobre MNIST.

## Casos de uso

- Investigacion sobre credito temporal en modelos autorregresivos: usar `train.py` para reproducir el experimento de MNIST franja a franja y comparar `--gamma 0.0` (Self Forcing) frente a `--gamma 1.0` (CSF) en la trayectoria de perdida del fake score y en la coherencia entre franjas. Es adecuado porque el script implementa el replay con assert-close contra el rollout.
- Prototipado de tecnicas de replay para difusion de video: portar el codigo a un backbone Wan2.1-T2V-1.3B o similar a partir de la tabla de paralelismos del README; el repo mapea cada fase al Algoritmo 1 del paper.
- Estudio de la *cross-chunk gradient gap*: usar el modo ablation para medir el efecto del replay sobre la coherencia entre bloques generados, analizando cualitativamente las muestras y cuantitativamente la perdida del fake score.
- Base para experimentos en dominios distintos de MNIST: sustituir el dataloader de MNIST por otro dataset de imagenes pequenas (p. ej. ``FashionMNIST``) manteniendo la estructura de bloques y el mecanismo de replay.
- Formacion tecnica: leer `shortcut_replay()` junto a `csf/replay/tape.py` del repo oficial para entender el mapeo entre fases antes de implementar un version mas ambiciosa.
- Pruebas de humo de infraestructura de entrenamiento: `python train.py --smoke` (3 iteraciones, batch 2) como punto de partida para validar que el entorno (torch y torchvision) funciona.
- Comparacion de bajo coste de optimizadores y progresion: usar los hiperparametros escalados (lr 1e-4 / 2e-5, beta2 0.999, EMA 0.99) como plantilla para estudios ablativos en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico del paper citado es el experimento juguete 1D Gaussian AR: CSF MSE 0.02709 vs Self Forcing 0.03088 en posiciones 21..124 (10 semillas emparejadas), con BPTT completo en 0.02625. No hay resultados del modelo concreto de este repositorio porque el codigo nunca se ha ejecutado.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no hay pesos ni pipeline de inferencia publicados); para entrenamiento del juguete TinyDiT (dim 256, depth 6) se puede ejecutar en CPU o en GPU consumer sencilla.
- GPU recomendadas: no disponible; por tamano del juguete, cualquier GPU con ~8 GB (RTX 3060/4070) deberia bastar para el entrenamiento; el backbone del paper (Wan2.1-T2V-1.3B, dim y contexto descritos en la tabla) requeriria hardware mucho mayor, no especificado en la informacion.
- Cabe en consumer GPU: si (por el tamano TinyDiT; el entorno debe tener torch y torchvision).
- Opciones de despliegue: no aplica despliegue (solo `python train.py --smoke` o `python train.py`); no hay exportacion a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el coste de entreneamiento incluye el replay de 3 fases y el number of iterations del paper (1200) que el script declara como opcion por defecto.

## Comparativa con modelos similares

| Aspecto | CSF mini (este repo) | Self Forcing | Wan2.1-T2V-1.3B (paper) |
|---|---|---|---|
| Parametros | TinyDiT, dim 256, depth 6 (no disponible el conteo exacto) | No disponible | 1.3B |
| Longitud de contexto | 4 chunks x 16 tokens; ventana 1 sink + 2 recientes | 7 chunks x 3 latent frames; ventana 3 sink + 6 recientes | 7 chunks x 3 latent frames |
| Dato | MNIST 32x32 (spatial AR) | VidProM prompts (DMD data-free) | VidProM prompts (DMD data-free) |
| Aprendizaje | CSF con replay (`--gamma 1.0`) y ablacion `--gamma 0.0` | Self Forcing con detach | CSF descrito en el paper |
| Licencia | No disponible | No disponible | No disponible (pero el backbone Wan2.1 tiene terminos propios, no indicados) |
| Disponibilidad | Codigo en HF (sin pesos) | Codigo oficial referenciado | Modelo en el paper; no se distribuye aqui |

## Limitaciones y advertencias

- Aviso del autor: el codigo nunca se ha ejecutado, ejecutado bajo presupuesto 0; no hay smoke test, ni unit check, ni paso de entrenamiento verificado. Tratarlo como borrador y esperar arreglar detalles.
- No es un modelo: no hay pesos publicados ni pipeline; no se puede usar para inferencia.
- Entrenamiento con MNIST (imagenes, no texto): no hay capacidades linguisticas, multilingues ni de tool calling.
- El resultado juguete no valida el metodo a escala de video; las cifras del paper (MSE -12.3%) corresponden a 1D Gaussian y no a este repo.
- Licencia no indicada: no se puede asumir uso comercial ni redistribucion.
- Sesgos: no evaluados; el entrenamiento con MNIST hereda los sesgos del dataset, aunque su impacto es minimo dado el proposito metodologico.
- Riesgo de alucinacion: no aplica a un modelo de imagen; en el codigo, los valores podrian no converger si hay errores no detectados por la falta de ejecucion.
- Alucinacion de las cifras: el paper declara 1200 iteraciones en el script; con presupuesto 0 no se ha comprobado que esa configuracion funcione en un equipo.
- El hiperparametro `lambda=1` y la relacion critico:generador 1:5 son del paper; el script los reproduce, pero no estan validados en el juguete.
- La validacion `assert_close` (atol 1e-5) es la unica garantia mecanica del replay y solo funciona si se ejecuta; se puede desactivar con `--no-validate-replay`, lo que elimina esa comprobacion.

## Enlaces

- Hugging Face (repositorio): https://huggingface.co/RIstay/e2-connected-self-forcing-mini
- Paper CSF (arXiv:2610.12156): https://arxiv.org/abs/2610.12156
- Paper Self Forcing (arXiv:2506.08009): https://arxiv.org/abs/2506.08009
- Codigo oficial CSF: https://github.com/EastbeanZhang/Connected-Self-Forcing
- Chat de Hugging Face (referencia en README): https://hf.co/chat?mode=ml-intern
