# netprojects/Ternary-Bonsai-2-2B-mlx-1.75bit

## Resumen

Ternary-Bonsai-2-2B-mlx-1.75bit es un reempaquetado sin pérdida (lossless) del modelo cuantizado prism-ml/Ternary-Bonsai-2-2B-mlx-2bit, publicado por el usuario netprojects (Paris Michalas, NetProjects). No es un modelo nuevo ni un reentrenamiento: es una conversión del formato de almacenamiento de los pesos ternarios de 2 bits a un empaquetado de 1,75 bits por peso, pensado para Apple Silicon y para la librería mlx-ternary-pack.

La relevancia de este repositorio es logística más que algorítmica: reduce el tamaño de descarga de 1,20 GB a 1,11 GB (un 7 % menos) y encoge las capas empaquetadas un 22 %, manteniendo exactamente los mismos pesos originales (verificación bit a bit con 0 diferencias). El modelo base es multimodal (pipeline image-text-to-text), con torre de visión conservada intacta, y está bajo licencia Apache 2.0.

El modelo subyacente es un transformer ternario de aproximadamente 2 000 millones de parámetros (según el nombre del modelo base), donde cada peso empaquetado toma valores -1, 0 o +1 multiplicados por una escala por grupo en fp16. El contexto, los idiomas y los datos de entrenamiento no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (pesos -1/0/+1 con escala por grupo en fp16); multimodal con torre de visión |
| Parametros totales | Aproximadamente 2B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria empaquetada a 1,75 bits por peso (5 pesos por byte, más escala de grupo fp16); modo alternativo "fast" que descomprime a 2 bits estándar de MLX en memoria |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado MLX, librería mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer ternario: cada peso empaquetado es -1, 0 o +1 multiplicado por una escala por grupo almacenada en fp16. PrismML distribuye esos pesos como códigos de 2 bits en su build de MLX; este reempaquetado los almacena con 5 pesos por byte (1,75 bits por peso incluyendo la escala de grupo), lo que reduce el tamaño de las capas empaquetadas un 22 %. El repositorio contiene 150 capas empaquetadas y conserva sin cambios la torre de visión y las capas de normalización.

No se ha re-cuantizado nada: los pesos empaquetados son idénticos a los originales, verificados bit a bit con 0 diferencias, y los primeros 32 tokens greedy coincidieron con el modelo original en ambos modos según la comprobación del autor. Por tanto, todas las métricas de calidad del modelo original aplican sin cambios. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO.

El runtime mlx-ternary-pack ofrece dos modos sobre los mismos ficheros: `small` (por defecto), que mantiene los pesos empaquetados en memoria con menor consumo, y `fast`, que descomprime a 2 bits estándar de MLX al cargar. El repositorio incluye el runtime como `mlx_ternary_pack_model.py`, de modo que mlx-lm 0.32.2 o superior puede cargarlo con `--trust-remote-code` sin instalar el paquete.

## Capacidades

- Generación de texto conversacional (pipeline conversational).
- Entrada de imagen: pipeline image-text-to-text con torre de visión conservada; se usa con `mlx-ternary-pack vlm-generate`.
- Modo de decodificación dual: pesos empaquetados en memoria (`small`) o descomprimidos a 2 bits (`fast`).
- Servidor compatible con la API de OpenAI mediante `mlx-ternary-pack server`.
- Ejecución nativa en Apple Silicon sobre MLX.
- Capacidades multilingües: no documentadas.
- Tool calling, agentes, modo de razonamiento o audio: no documentados en la información disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo cabe holgadamente en memoria unificada (1,11 GB de pesos) y se ejecuta con mlx-lm o mlx-ternary-pack, lo que permite prototipar asistentes conversacionales sin GPU dedicada.
- Servidor local compatible con OpenAI: `mlx-ternary-pack server --port 8080` expone el modelo para integrarlo en aplicaciones existentes que ya hablan la API de OpenAI, útil para pruebas de integración en desarrollo.
- Descripción y análisis de imágenes en local: con `vlm-generate` y la torre de visión intacta, se pueden generar descripciones de fotos o extraer información de capturas sin enviar datos a la nube.
- Evaluación de cuantización ternaria: investigadores que comparan el impacto de la cuantización a 1,75 bits frente a 2 bits pueden usar este repack como referencia, ya que los pesos son idénticos y la única diferencia es el formato de almacenamiento.
- Despliegue con restricciones de ancho de banda o almacenamiento: el 7 % de reducción de descarga y el 22 % en capas empaquetadas resultan útiles en entornos con cuotas de red o almacenamiento limitado.
- Integración en pipelines de CI/CD para comprobar calidad de cuantizaciones: el fichero `trit-manifest.json` con SHA-256 por fichero y tensor permite verificar automáticamente la integridad de la descarga con `mlx-ternary-pack verify`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que todas las métricas de calidad del modelo original (prism-ml/Ternary-Bonsai-2-2B-mlx-2bit) aplican sin cambios, pero no se incluyen cifras concretas.

Datos de rendimiento medidos por el autor en una comprobación corta en un M5 Max:

| Modo | Decodificación |
|---|---|
| `small` (pesos empaquetados en memoria) | 347 tok/s |
| `fast` (descomprimido a 2 bits MLX) | 333 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 1,11 GB solo para los pesos en formato empaquetado; el consumo total en inferencia es mayor por el estado del modelo y la caché KV (no cuantificado en la información disponible).
- GPU recomendadas: Apple Silicon (el autor reporta pruebas en un M5 Max); no hay datos para GPU NVIDIA o AMD, ya que el runtime es específico de MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU de consumo NVIDIA con este runtime.
- Opciones de despliegue: mlx-ternary-pack (CLI `generate`, `chat`, `server`, `vlm-generate`, `verify`) y mlx-lm 0.32.2 o superior con `--trust-remote-code`.
- Latencia y throughput: 347 tok/s en modo `small` y 333 tok/s en modo `fast` en un M5 Max según la comprobación del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-2-2B-mlx-1.75bit | ~2B (ternario, 1,75 bits) | No disponible | 347 tok/s (small) en M5 Max | Apache 2.0 | Hugging Face, MLX |
| prism-ml/Ternary-Bonsai-2-2B-mlx-2bit | ~2B (ternario, 2 bits) | No disponible | 333 tok/s (fast) según el autor | Apache 2.0 | Hugging Face, MLX |
| Otros modelos ternarios de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio es un reempaquetado de terceros (netprojects), no el modelo oficial de PrismML; la licencia Apache 2.0 y los avisos originales se conservan, pero el soporte y las notas de runtime de PrismML no están incluidos.
- El runtime es específico de Apple Silicon y MLX; no hay soporte documentado para CUDA, llama.cpp ni vLLM.
- La cuantización ternaria a 1,75 bits implica pérdida de precisión respecto a un modelo en fp16; no hay datos publicados de benchmarks que cuantifiquen esa pérdida.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto; deben evaluarse empíricamente antes de usar en producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir de él.
- Uso comercial permitido por la licencia Apache 2.0, pero el autor del repack no ofrece garantías sobre el modelo base.
- El modo `fast` descomprime a 2 bits al cargar, por lo que el ahorro de memoria del formato 1,75 bits solo se aprovecha en modo `small`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-2-2B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Repositorio del runtime mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- Sitio del autor: https://netprojects.com
