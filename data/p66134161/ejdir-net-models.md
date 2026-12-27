# p66134161/EJDIR-Net-Models

## Resumen
El repositorio `p66134161/EJDIR-Net-Models` publica pesos en PyTorch del modelo de restauracion de imagen satelital EJDIR-Net, junto con cuatro redes de comparacion entrenadas para la misma tarea. Lo desarrolla el usuario `p66134161` y esta orientado a teledeteccion: compensa el jitter (vibracion de la plataforma) en imagen monocroma captada por sensores pushbroom, que degrada la nitidez de forma sistematica. EJDIR-Net estima incrementos de actitud en roll y pitch (radianes, un par por linea) y produce una imagen restaurada.

El repositorio ocupa 0,4 GB e incluye cinco checkpoints: `ejdir_net.pth` (epoch 7, etapa conjunta), `ijc_net.pth` (epoch 10), `restore_gan.pth` (epoch 9), `resunet_a.pth` (epoch 25) y `deepvibes.pth` (epoch 16). La entrada es un parche de 512 x 512 pixeles; la geometria y el preprocesamiento siguen el benchmark Formosat-8, con seleccion sobre el split de validacion del dataset ray_trac. No hay detalles de arquitectura, licencia ni idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision; entrada 512 x 512 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | no disponible |
| Formato de pesos | state dictionaries PyTorch (`.pth`) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura de EJDIR-Net. Por el nombre y el pipeline se trata de una red de restauracion de imagen; los checkpoints de comparacion incluyen `resunet_a.pth` (ResUNet-a) y `deepvibes.pth` (DeepVIBES), adaptados a este benchmark. EJDIR-Net produce dos salidas conjuntas: incrementos de roll y pitch en radianes y la imagen restaurada; `resunet_a.pth` solo produce imagen restaurada y `deepvibes.pth` solo incrementos.

El entrenamiento usa el dataset paired `ray_trac` (parches emparejados) y selecciona cada checkpoint por su mejor epoch en validacion: 7 (etapa conjunta) para EJDIR-Net, 10 para IJC-Net, 9 para RestoreGAN, 25 para ResUNet-a y 16 para DeepVIBES. No hay informacion sobre numero de tokens, composicion del dataset, esquema de perdida ni RLHF/DPO; tampoco sobre innovaciones tecnicas especificas.

## Capacidades
- Estimacion de jitter de linea de vista (incrementos de roll y pitch en radianes) a partir de un parche monocromo.
- Restauracion de imagen pushbroom degradada por vibracion.
- Procesamiento de parches de 512 x 512 pixeles de imagen pancromatica.
- Integrable en pipelines de Python via `inference.py` del repositorio GitHub.
- No soporta tool calling, agentes, multi-step reasoning ni capacidades multilingues.

## Casos de uso
- Restauracion de imagen Formosat-8: usar `ejdir_net.pth` para elevar la nitidez de parches pancromaticos afectados por jitter, siguiendo la geometria del benchmark.
- Estimacion de actitud compensatoria en postproceso: emplear la salida de incrementos roll/pitch para corregir la linea de vista en un pipeline de georreferenciacion.
- Benchmarking de metodos de restauracion: los cuatro checkpoints de comparacion permiten reproducir tablas de evaluacion frente a EJDIR-Net en el dataset ray_trac.
- Investigacion en teledeteccion: comparar la etapa conjunta (incrementos + imagen) frente a enfoques separados como ResUNet-a y DeepVIBES.
- Prototipado academico de compensacion de jitter: el codigo de inferencia y los pesos permiten experimentar en un entorno PyTorch sin entrenar desde cero.
- Validacion cruzada de sensores: funciona mejor con geometria Formosat-8, y puede usarse para medir degradacion al transferir a otros sensores pushbroom.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible; la model card remite a la tabla de evaluacion del repositorio GitHub.

| Modelo | Salidas | Epoch seleccionada |
|---|---|---|
| EJDIR-Net | Incrementos y imagen restaurada | 7 (conjunta) |
| IJC-Net | Incrementos y imagen restaurada | 10 |
| RestoreGAN | Incrementos y imagen restaurada | 9 |
| ResUNet-a | Imagen restaurada | 25 |
| DeepVIBES | Incrementos | 16 |

## Requisitos de hardware
- VRAM estimada: no disponible (el repo ocupa 0,4 GB, pero el consumo en inferencia depende de la arquitectura no publicada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; parches de 512 x 512 pixeles suelen caber en GPU de 8-16 GB, pero no hay datos.
- Despliegue: PyTorch nativo via `inference.py`; no se menciona soporte vLLM, llama.cpp ni Ollama (no aplica a vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EJDIR-Net | no disponible | 512 x 512 | Jitter + restauracion | no disponible | HF (p66134161/EJDIR-Net-Models) |
| ResUNet-a | no disponible | 512 x 512 | Restauracion | no disponible | Incluido en el mismo repo |
| DeepVIBES | no disponible | 512 x 512 | Estimacion de jitter | no disponible | Incluido en el mismo repo |
| RestoreGAN | no disponible | 512 x 512 | Jitter + restauracion | no disponible | Incluido en el mismo repo |

No hay modelos externos comparables con datos publicados en esta informacion.

## Limitaciones y advertencias
- Verificado solo con geometria y preprocesamiento del benchmark Formosat-8; la precision en otros sensores puede degradarse.
- Repositorio sin licencia declarada: no hay permiso explicito para uso comercial; debe contactarse con el autor antes de produccion.
- Sin documentacion de arquitectura ni parametros; dificil auditar el modelo.
- Riesgo de sobreajuste al dataset ray_trac en tamano reducido; seleccion de epoch por validacion unica.
- No apto para imagenes a color ni de mayor resolucion sin adaptar el pipeline (entrada fija 512 x 512 monocroma).
- Riesgo de artefactos de restauracion (metodos con GAN pueden alucinar texturas); sin evaluacion publicada de metricas perceptuales.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/p66134161/EJDIR-Net-Models
- Codigo GitHub: https://github.com/P66134161/EJDIR-Net
- Dataset ray_trac: https://huggingface.co/datasets/p66134161/EJDIR-Net-Dataset
