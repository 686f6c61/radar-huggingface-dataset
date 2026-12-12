# oliveryanzuolu/Relay-Forcing

## Resumen

Relay Forcing es un método de generación de vídeo en streaming en tiempo real presentado por el autor oliveryanzuolu, distribuido como un repositorio de checkpoints y datos de entrenamiento precodificados bajo licencia MIT. El modelo se construye como un finetune sobre dos bases distintas: Wan2.2-TI2V-5B (5 mil millones de parámetros) y LTX-2.3-22B (22 mil millones de parámetros), y su innovación central es la reducción del coste de inferencia a 1,58 NFE (evaluaciones de función por paso), lo que permite generar vídeo de forma continua y causal con control de cámara.

El problema que resuelve es la latencia en la generación de vídeo autorregresiva: los modelos de difusión de vídeo convencionales requieren decenas de pasos de denoising por fotograma, lo que impide el streaming en tiempo real. Relay Forcing aborda esto mediante un esquema de destilación (DMD, GAN) combinado con un cabezal de trayectoria (trajectory head) que lee características de los bloques del DiT y predice la evolución temporal, junto con un decodificador VAE causal agrupado para LTX-2.3-22B.

El repositorio es relevante ahora porque publica no solo los pesos finales sino también 27 checkpoints de ablación y 252 GB de datos de entrenamiento precodificados, lo que facilita la reproducibilidad y la investigación sobre destilación de modelos de vídeo. El tamaño total del repositorio es de 943,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo sobre transformer (DiT) con cabezal de trayectoria; destilación DMD + GAN; VAE causal agrupado en LTX-2.3-22B |
| Parametros totales | 5B (Wan2.2-TI2V-5B) y 22B (LTX-2.3-22B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de 229 frames Wan / 231 frames LTX a 24 fps) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vídeo, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (con `model.safetensors.index.json`) |
| NFE de inferencia | 1,58 |
| Resolución de entrenamiento | 960x544 a 24 fps |
| Tamaño del repositorio | 943,5 GB |

## Arquitectura y entrenamiento

Relay Forcing se apoya en dos arquitecturas base de difusión de vídeo: Wan2.2-TI2V-5B y LTX-2.3-22B. Sobre ellas se aplica un esquema de destilación en pocos pasos con DMD (Distribution Matching Distillation) y GAN, que reduce el número de evaluaciones de función necesarias a 1,58 NFE. El componente distintivo es el cabezal de trayectoria (trajectory head), que lee las características de los bloques del DiT y las transforma mediante atención por paso (step attention) y una convolución dinámica de dos tomas (two-tap convolution) para predecir la evolución temporal del vídeo de forma causal. Las ablaciones publicadas (último bloque solo, sin step attention, sin two-tap conv, capas lineales paralelas) permiten aislar la contribución de cada pieza.

El entrenamiento utiliza ventanas precodificadas de 10.080 muestras por base. Para Wan2.2-TI2V-5B son ventanas de 229 frames a 960x544 y 24 fps con latentes de vídeo Wan2.2, características de texto umT5 y cámaras por fotograma (126,2 GB en 26 shards). Para LTX-2.3-22B son ventanas de 231 frames con latentes en grupos de 33 frames, latentes de primera imagen, características de texto LTX-2.3 y cámaras por fotograma (126,7 GB en 26 shards). El repositorio incluye además un decodificador VAE causal agrupado específico para LTX-2.3-22B, necesario para la decodificación en streaming. Los resultados reportados se generan con los pesos EMA almacenados.

## Capacidades

- Generación de vídeo en streaming en tiempo real con 1,58 NFE por paso.
- Generación de vídeo autorregresiva y causal (streaming video generation).
- Control de cámara por fotograma (camera control) integrado en el entrenamiento.
- Modelo del mundo (world-model): predicción de evolución visual consistente en el tiempo.
- Generación texto-a-vídeo e imagen-a-vídeo (TI2V en Wan2.2-TI2V-5B).
- Decodificación latente causal agrupada para LTX-2.3-22B.
- Soporte de tool calling / function calling: no disponible (modelo de vídeo).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Streaming de vídeo en tiempo real: el modelo genera fotogramas de forma causal con 1,58 NFE, lo que permite alimentar una salida de vídeo continua con latencia baja en aplicaciones de retransmisión o videollamada sintética.
- Control de cámara virtual en producción audiovisual: al estar entrenado con cámaras por fotograma, permite dirigir movimientos de cámara (paneo, zoom, órbita) en la generación, útil para previsualización de planos (previz) en cine y publicidad.
- Modelos del mundo para robótica y simulación: la generación causal de vídeo consistente permite simular entornos y predecir la evolución visual de una escena ante acciones, como banco de pruebas para políticas de control.
- Investigación en destilación de modelos de difusión: los 27 checkpoints de ablación (DMD, GAN, cabezal de trayectoria, escalado de capas) permiten reproducir y extender estudios sobre reducción de NFE en vídeo.
- Prototipado rápido de vídeo generativo en local: la variante Wan2.2-TI2V-5B (5B) es la más ligera del repositorio y sirve para experimentar con streaming antes de escalar a la variante de 22B.
- Generación de vídeo de alta fidelidad con LTX-2.3-22B: para producciones que priorizan calidad sobre latencia, el checkpoint de 22B con su VAE causal ofrece mayor capacidad de modelado manteniendo el esquema de 1,58 NFE.
- Reproducción de experimentos académicos: los datos precodificados (252 GB) y los manifiestos con SHA-256 permiten reentrenar y verificar resultados sin depender de la codificación original.

## Benchmarks y rendimiento

La model card referencia tablas y figuras (Table 1, Table 2, Table 3, Table 4, Table 5, Table 6, Figure 4, Figure 5, Figure 6, Figure 7) asociadas a los checkpoints, pero no incluye en la información proporcionada los valores numéricos de dichas tablas. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de difusión de vídeo de 5B en safetensors requiere del orden de decenas de GB en precisión completa; la variante de 22B exige sustancialmente más. No se confirma ninguna cifra concreta.
- GPU recomendadas: no disponible. Por el tamaño de los checkpoints (5B y 22B) se intuye necesidad de GPU de datacenter (A100, H100) para la variante de 22B, pero no se aporta dato confirmado.
- ¿Cabe en GPU de consumo? no disponible. La variante de 5B podría ser candidata en GPUs de gama alta con cuantización, pero no se confirma en la información proporcionada.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de difusión de vídeo, el ecosistema de despliegue es distinto).
- Latencia y throughput estimados: el dato clave es 1,58 NFE, que el autor presenta como generación en tiempo real, pero no se aportan medidas de latencia en milisegundos ni de fotogramas por segundo medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | NFE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Relay Forcing (Wan2.2-TI2V-5B) | 5B | 229 frames a 960x544, 24 fps | 1,58 | MIT | Hugging Face |
| Relay Forcing (LTX-2.3-22B) | 22B | 231 frames a 960x544, 24 fps | 1,58 | MIT | Hugging Face |
| Wan2.2-TI2V-5B (base) | 5B | no disponible | no disponible | no disponible en esta ficha | Hugging Face (Wan-AI) |
| LTX-2.3-22B (base) | 22B | no disponible | no disponible | no disponible en esta ficha | Hugging Face (Lightricks) |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al ser un modelo de vídeo, puede heredar sesgos visuales y demográficos de los datos de entrenamiento de las bases Wan2.2 y LTX-2.3.
- Riesgo de alucinación visual: como modelo generativo, puede producir contenido visual inconsistente o no fiel a la entrada, especialmente en escenas complejas o con movimientos de cámara extremos.
- Limitaciones de contexto: las ventanas de entrenamiento son de 229-231 frames a 24 fps (aproximadamente 9,5-9,6 segundos); no se documenta soporte para secuencias más largas ni mecanismos de extensión.
- Limitaciones de idioma: no aplica directamente (modelo de vídeo), pero las características de texto umT5 y LTX-2.3 condicionan la comprensión de prompts; no se detalla cobertura multilingüe.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; deben respetarse además las licencias de los modelos base (Wan2.2-TI2V-5B y Lightricks/LTX-2.3), no detalladas en esta ficha.
- Caveat para producción: el repositorio pesa 943,5 GB e incluye datos de entrenamiento; el despliegue en producción requiere descargar y gestionar checkpoints grandes y un VAE causal específico para LTX-2.3-22B, lo que añade complejidad de infraestructura.
- El modelo se distribuye con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria externa.
- No se aportan métricas de latencia reales ni de calidad objetiva (FVD, CLIP score, etc.) en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oliveryanzuolu/Relay-Forcing
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Modelo base LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Paper, blog, repositorio de código y demos: no disponible en la información proporcionada.
