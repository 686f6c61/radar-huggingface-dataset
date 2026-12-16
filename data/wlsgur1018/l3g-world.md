# wlsgur1018/L3G-World

## Resumen

L3G-World es un modelo generativo de mundos (world model) desarrollado por el laboratorio CVLab de KAIST AI, en colaboración con la Ewha Womans University y el KAIST Urban AI Institute. Su objetivo es la generación infinita y en tiempo real de vídeo condicionado por cámara, manteniendo coherencia espacio-temporal a largo plazo mediante una memoria 3D Gaussiana latente persistente. El modelo se presenta como un sistema de dos componentes acoplados: L3G-Mem, que actualiza la memoria 3D Gaussiana a partir de nuevos fragmentos de vídeo, y L3G-Gen, un adaptador de difusión vídeo DiT que genera los siguientes fragmentos condicionados por esa memoria.

La relevancia de L3G-World radica en su enfoque de renderizado latente directo: cada Gaussiana almacena latentes del VAE que se renderizan directamente en el espacio latente del modelo de difusión, evitando el coste de renderizar en RGB y volver a codificar con el VAE. Esto permite generación en tiempo real con un modelo de difusión de vídeo de pocos pasos. El modelo se construye sobre Cosmos-Predict2.5-2B de NVIDIA (como base de generación de vídeo) y sobre zipsplat de veichta (como base para la representación Gaussiana), y se distribuye con pesos en formato PyTorch (.pt) junto con ficheros de configuración YAML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema acoplado: L3G-Mem (actualizador de memoria 3D Gaussiana latente) + L3G-Gen (adaptador DiT de difusión de vídeo sobre Cosmos-Predict2.5-2B, con LoRA, UCPE de condicionamiento de cámara y proyección de entrada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de ventana de tokens; el horizonte es la trayectoria de cámara) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | other (l3g-world-checkpoint-licenses; fichero LICENSE en el repo) |
| Formato de pesos | PyTorch (.pt) + configuración YAML (L3G-Mem.pt, L3G-Mem.yaml, L3G-Gen.pt, L3G-Gen.yaml) |

## Arquitectura y entrenamiento

L3G-World es un sistema híbrido compuesto por dos módulos. L3G-Mem es un actualizador de memoria 3D Gaussiana que, a partir de nuevos fragmentos de vídeo, genera Gaussianas en regiones recién observadas y refina las existentes, reduciendo la acumulación redundante y corrigiendo errores geométricos. Cada Gaussiana almacena latentes del VAE que se renderizan directamente en el espacio latente del modelo de difusión, evitando el renderizado RGB seguido de recodificación VAE. L3G-Gen es un adaptador de difusión vídeo DiT construido sobre Cosmos-Predict2.5-2B de NVIDIA e incluye pesos LoRA entrenados, condicionamiento de cámara UCPE y pesos de proyección de entrada. El sistema alterna de forma autorregresiva la generación de fragmentos de vídeo y la actualización de la memoria 3D, condicionando cada fragmento en la memoria actualizada para mantener coherencia a largo plazo.

El modelo base de generación es Cosmos-Predict2.5-2B (un DiT de difusión de vídeo de 2B parámetros de NVIDIA) y el modelo base de representación es zipsplat de veichta. La memoria crece con la extensión de la escena explorada y el renderizado latente directo permite generación en tiempo real con un modelo de difusión de pocos pasos. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de vídeo condicionada por una imagen inicial, un prompt de texto y una trayectoria de cámara (image-to-video con control de cámara).
- Generación de mundos de forma autorregresiva y con horizonte infinito, manteniendo coherencia mediante la memoria 3D Gaussiana latente.
- Reconstrucción 3D online a partir de vídeo, con creación y refinamiento adaptativo de Gaussianas en regiones nuevas.
- Renderizado latente directo de Gaussianas al espacio latente del modelo de difusión, sin paso intermedio RGB + VAE.
- Control de cámara mediante condicionamiento UCPE.
- Generación en tiempo real con modelo de difusión de vídeo de pocos pasos.
- Soporte de estimación de profundidad métrica opcional mediante Depth Anything 3 (DA3NESTED-GIANT-LARGE-1.1) para datos propios.
- Capacidades multilingües: no disponible (el modelo está etiquetado únicamente para inglés).
- Tool calling, function calling y agentes: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Generación de vídeo explorable con control de cámara: dado un frame inicial, un prompt y una trayectoria, el modelo genera un vídeo coherente a lo largo de la trayectoria; es adecuado porque la memoria 3D Gaussiana latente mantiene la consistencia geométrica y de apariencia entre fragmentos.
- Reconstrucción 3D online desde vídeo: L3G-Mem puede ejecutarse de forma independiente (perfil "memory") para crear y refinar Gaussianas a partir de un vídeo; es adecuado porque actualiza la memoria de forma adaptativa sin acumulación redundante.
- Creación de entornos virtuales para simulación o robótica: el modelo permite explorar escenas generadas con trayectorias de cámara arbitrarias, útil para generar datos sintéticos de navegación.
- Prototipado de experiencias interactivas en tiempo real: el renderizado latente directo y la difusión de pocos pasos permiten generación en tiempo real, adecuado para visores interactivos de trayectoria (el repo incluye un visor GUI de trayectorias).
- Investigación en world models y generación de vídeo condicionada por cámara: el sistema acopla memoria 3D y difusión de vídeo, sirviendo como base reproducible para experimentos de coherencia a largo plazo.
- Generación de vídeo a partir de una sola imagen con cámara controlada: el pipeline image-to-video con condicionamiento UCPE permite producir clips con movimiento de cámara especificado, útil para previsualización de escenas.
- Reconstrucción 3D con profundidad métrica: con la dependencia opcional Depth Anything 3, el sistema puede operar sobre datos propios con escala métrica, adecuado para aplicaciones que requieren geometría a escala real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entorno probado por el autor: Linux, Python 3.10, PyTorch 2.7.0, CUDA 12.8, NVIDIA A100 GPU (80 GB).
- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que ha sido probado en A100 de 80 GB. El tamaño del repo es de 7,2 GB, pero la inferencia requiere además el checkpoint original de Cosmos-Predict2.5-2B y, opcionalmente, el checkpoint de Depth Anything 3 (DA3NESTED-GIANT-LARGE-1.1).
- GPU recomendadas: NVIDIA A100 (80 GB) es la configuración de referencia del autor. No se proporciona información sobre otras GPU.
- ¿Cabe en GPU de consumo? no disponible; no se ha documentado ejecución en GPU consumer.
- Opciones de despliegue: inferencia mediante el repositorio oficial (scripts de descarga e inferencia, entorno Conda o uv); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusión de vídeo de este tipo).
- Latencia y throughput estimados: no disponible; el autor afirma generación en tiempo real con un modelo de difusión de pocos pasos, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L3G-World | World model acoplado (memoria 3D Gaussiana + adaptador DiT de vídeo sobre Cosmos-Predict2.5-2B) | no disponible (base de 2B en Cosmos-Predict2.5-2B) | Horizonte infinito autorregresivo con memoria 3D | other (l3g-world-checkpoint-licenses) | Hugging Face (wlsgur1018/L3G-World), código en GitHub |
| Cosmos-Predict2.5-2B (NVIDIA) | Modelo de difusión de vídeo DiT | 2B | no disponible | requiere aceptar términos de acceso en Hugging Face | Hugging Face (nvidia/Cosmos-Predict2.5-2B) |
| zipsplat (veichta) | Representación 3D Gaussiana | no disponible | no disponible | no disponible | Hugging Face (veichta/zipsplat) |

No se dispone de datos de benchmarks ni de comparativas de rendimiento con otros world models en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other" (l3g-world-checkpoint-licenses): es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial; no se detallan los términos en la información disponible.
- El modelo depende de Cosmos-Predict2.5-2B de NVIDIA, cuyos términos de acceso deben aceptarse en Hugging Face antes de descargar los checkpoints; esto condiciona el uso y la redistribución.
- El modelo está etiquetado únicamente para inglés; no hay información sobre soporte multilingüe.
- Riesgo de alucinación y errores geométricos: aunque L3G-Mem corrige errores geométricos de forma adaptativa, no se documentan métricas de fidelidad geométrica ni tasas de error.
- La memoria 3D Gaussiana crece con la extensión de la escena explorada; no se documentan límites máximos de memoria ni comportamiento en escenas muy largas.
- Requiere hardware de gama alta (probado en A100 de 80 GB); no hay información sobre viabilidad en GPU de consumo.
- No se han publicado resultados de benchmarks, por lo que no es posible evaluar el rendimiento de forma cuantitativa frente a alternativas.
- El pipeline está orientado a generación de vídeo y reconstrucción 3D; no es un modelo de lenguaje y no soporta tool calling, agentes ni razonamiento textual.
- Dependencia opcional de Depth Anything 3 para profundidad métrica en datos propios; sin ella, el uso sobre datos propios puede verse limitado.

## Enlaces

- Hugging Face: https://huggingface.co/wlsgur1018/L3G-World
- Página del proyecto: https://cvlab-kaist.github.io/L3G-World/
- Paper (arXiv): https://arxiv.org/abs/2610.40614
- Código (GitHub): https://github.com/cvlab-kaist/L3G-World
- Modelo base de vídeo (NVIDIA Cosmos-Predict2.5-2B): https://huggingface.co/nvidia/Cosmos-Predict2.5-2B
- Repositorio Cosmos-Predict2.5: https://github.com/nvidia-cosmos/cosmos-predict2.5
- Modelo base zipsplat: https://huggingface.co/veichta/zipsplat
- Depth Anything 3 (dependencia opcional): https://github.com/bytedance-seed/depth-anything-3
- Checkpoint Depth Anything 3: https://huggingface.co/depth-anything/DA3NESTED-GIANT-LARGE-1.1
