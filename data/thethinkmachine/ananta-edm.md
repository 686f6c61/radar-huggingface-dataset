# thethinkmachine/Ananta-EDM

## Resumen

Ananta-EDM es un modelo de difusion para generacion de imagenes de galaxias de 64×64 pixeles en RGB, condicionado por tipo morfologico. Lo desarrolla el usuario thethinkmachine y sigue la formulacion EDM (Elucidating the Design Space of Diffusion-Based Generative Models, Karras et al., 2022) con un denoiser U-Net entrenado desde cero. El modelo predice la imagen limpia a partir de una entrada ruidosa y un nivel de ruido sigma, y se usa con muestreo iterativo (Heun estocastico o deterministico) y classifier-free guidance.

El repositorio contiene dos ejecuciones entrenadas de la misma arquitectura: Run B (la mejor, con una puntuacion publica de 0.86373 en el leaderboard de una competicion de Kaggle sobre generacion de imagenes de galaxias) y V6 (puntuacion entre 0.83151 y 0.85404). El modelo se entreno con un 15% de etiquetas descartadas para habilitar el classifier-free guidance, y admite cinco clases de galaxia mas una etiqueta nula incondicional.

Es relevante como ejemplo de difusion condicional de dominio especifico (astronomia) entrenada con recursos modestos (2× T4) y publicada con pesos, codigo de inferencia y receta de muestreo completa. Su tamano reducido (checkpoint de 125.7 MB en Run B) permite ejecutarlo en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion con formulacion EDM (denoiser que predice la imagen limpia) |
| Parametros totales | no disponible (checkpoint de 125.7 MB en Run B; 251.4 MB en V6 con dos copias EMA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `state_dict`; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (diccionario con claves `ema`, `cfg`, `hist`, `step`, `complete` segun la ejecucion) |

## Arquitectura y entrenamiento

El denoiser es un U-Net con 96 canales base, multiplicadores de canal 1, 2, 2 y 3, dos bloques residuales por nivel, atencion en resoluciones 16 y 8, y dropout de 0.1. La entrada es una imagen ruidosa de forma (N, 3, 64, 64) y un nivel de ruido sigma; la salida es la imagen denoised en el espacio de pixeles transformado. El modelo aplica una transformacion de pixel `asinh stretch` con a = 12 y shift = -0.5704, con `sigma_data` = 0.3043, y la funcion `Stretch.dec` revierte esa transformacion a uint8.

El entrenamiento de V6 uso batch size 128, learning rate 2e-4 con 1,000 pasos de warmup, precision mixta, aumento de datos con volteos aleatorios y rotaciones de 90 grados, y un limite de 200,000 pasos o 9 horas (lo que ocurra primero) sobre 2× T4. Se aplico un 15% de descarte de etiquetas para classifier-free guidance. Las copias EMA tienen decaimientos 0.9999 (`ema`) y 0.99995 (`ema_long`). La configuracion de Run B esta en `run_b/config.json`. El repositorio incluye el script de entrenamiento DDP (`train_ddp.py`) y el log de perdida de V6 (`train_loss_final.csv`).

## Capacidades

- Generacion condicional de imagenes de galaxias de 64×64 RGB para cinco tipos: `round_smooth`, `elongated_smooth`, `edge_on`, `spiral` y `disturbed`.
- Generacion incondicional mediante la etiqueta nula (`NULL`, indice 5), usada para classifier-free guidance.
- Muestreo estocastico EDM (Algorithm 2 de Karras et al., 2022) con churn configurable y guia por clase ajustada por nivel de ruido.
- Muestreo deterministico Heun con `S_churn=0`, adecuado para pasos reducidos (por ejemplo, 18 pasos).
- No dispone de capacidades de texto, codigo, vision general, tool calling ni agentes; es un modelo de difusion de dominio especifico.

## Casos de uso

- Aumento de datos astronomicos: generar galaxias sinteticas por tipo morfologico para equilibrar clases poco representadas en conjuntos de entrenamiento de clasificadores.
- Validacion de pipelines de analisis morfologico: producir imagenes etiquetadas de forma controlada para probar detectores de espirales, galaxias edge-on o perturbadas antes de usar datos reales.
- Docencia y divulgacion: ilustrar morfologias galaxianas con ejemplos sinteticos reproducibles y controlados por clase.
- Benchmarking de metodos de difusion: el repositorio incluye dos ejecuciones (Run B y V6), configuraciones y recetas de muestreo, lo que permite reproducir y comparar variantes de sampler y guidance.
- Experimentacion con classifier-free guidance en dominios cientificos: el ajuste de guia por clase y por intervalo de ruido (por ejemplo, 2.0 para `elongated_smooth` solo entre 0.28 y 5.42) sirve como caso de estudio de calibracion.
- Prototipado rapido en GPU de consumo: el checkpoint de 125.7 MB y la resolucion 64×64 permiten iterar en una sola GPU sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son las puntuaciones de leaderboard de la competicion de Kaggle:

| Ejecucion | Sampler | Puntuacion publica |
|---|---|---|
| Run B | EDM estocastico, 128 pasos Heun, S_churn 40, guia por clase | 0.86373 |
| Run B | Sampler del notebook de entrenamiento | 0.85895 |
| V6 | no especificado | 0.83151 a 0.85404 |

Las puntuaciones privadas no estaban disponibles en la fecha de publicacion (14 de diciembre de 2026).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del checkpoint (125.7 MB en Run B) y la resolucion 64×64, cabe con holgura en cualquier GPU con al menos unos pocos GB de VRAM.
- GPU recomendadas: el entrenamiento se realizo en 2× T4; la inferencia puede ejecutarse en CPU (`device = "cuda" if torch.cuda.is_available() else "cpu"` en el ejemplo de uso) o en GPU de consumo como RTX 3060, RTX 4090 o superiores.
- Cabe en GPU de consumo: si, sin requisitos documentados especificos.
- Opciones de despliegue: PyTorch puro con `huggingface_hub` para descargar `stargen_lib.py` y los pesos; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles. El muestreo de referencia usa 128 pasos Heun con dos evaluaciones del modelo por paso (o una con `S_churn=0` y menos pasos, por ejemplo 18).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, la formulacion EDM de Karras et al. (2022) es la base metodologica del modelo, pero no se dispone de tablas comparativas con otros modelos de generacion de galaxias.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ananta-EDM (Run B) | no disponible (checkpoint 125.7 MB) | no aplica | 0.86373 (leaderboard Kaggle) | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: solo genera imagenes de galaxias de 64×64 RGB; no es un modelo de proposito general.
- Resolucion fija de 64×64; no se documenta soporte para resoluciones mayores.
- El modelo se entreno para una competicion concreta de Kaggle; las puntuaciones publicas pueden no reflejar rendimiento fuera de esa distribucion de datos.
- El muestreo de mejor calidad requiere ajustes especificos de guia por clase y por intervalo de ruido; usar los valores por defecto puede degradar la fidelidad morfologica.
- El repositorio incluye dos ejecuciones con nombres de archivo distintos (raiz para V6, `run_b/` para Run B); cargar el checkpoint equivocado con la configuracion equivocada produce errores o resultados incorrectos.
- La model card menciona un ID de repositorio distinto (`thethinkmachine/galaxy-edm-diffusion`) en el ejemplo de codigo, mientras que el ID real es `thethinkmachine/Ananta-EDM`; hay que ajustar la ruta al descargar.
- Riesgo de alucinacion en sentido figurado: las imagenes generadas son sinteticas y no deben interpretarse como observaciones astronomicas reales.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- No se documentan sesgos de datos ni composicion del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thethinkmachine/Ananta-EDM
- Paper de la formulacion EDM (Karras et al., 2022): https://arxiv.org/abs/2206.00364
- Repositorio de codigo de EDM (referencia metodologica): https://github.com/NVlabs/edm
