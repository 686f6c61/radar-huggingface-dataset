# Robbyant-Research/TwinTrial-WM

## Resumen

TwinTrial-WM es una familia de modelos del mundo (world models) condicionados por acciones, desarrollada por Robbyant-Research y presentada en el artículo "Correlation Is Not Agreement: Rethinking World Models as Robot Policy Evaluators" (arXiv:2612.26425). Su propósito es predecir los 12 fotogramas siguientes de vídeo a partir de las cámaras actuales y una secuencia de acciones del robot, sirviendo como simulador neuronal para evaluar políticas robóticas en lazo abierto (reproducción de trayectorias reales) y en lazo cerrado (una política real actúa sobre los fotogramas generados).

Todos los checkpoints comparten el backbone Wan2.2-TI2V-5B de Wan-AI, un modelo de generación vídeo de 5.100 millones de parámetros, sobre el que se añade condicionamiento por acciones, estado y múltiples vistas. El modelo principal, `ego-100k`, se inicializa desde un preentrenamiento egocéntrico con vídeo humano y se postentrena con datos de robótica DROID para el robot Franka. La relevancia actual radica en su uso como evaluador de políticas: permite estimar el rendimiento de una política robótica sin desplegarla en hardware real, con la advertencia central del artículo de que la correlación de rankings no equivale a acuerdo caso por caso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (backbone de difusión de vídeo Wan2.2-TI2V-5B, transformer condicionado por acciones) |
| Parámetros totales | 5,10 mil millones (5.100B parámetros por checkpoint postentrenado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (ventana de 13 fotogramas: 1 actual + 12 futuros) |
| Tipos de cuantización | No disponible (pesos publicados en fp32, no EMA; inferencia con autocast BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors + config.json por carpeta) |

## Arquitectura y entrenamiento

La familia se construye sobre el backbone Wan2.2-TI2V-5B, al que los checkpoints postentrenados añaden condicionamiento por acción, estado y múltiples vistas. El modelo recibe las imágenes actuales de cámara y una secuencia de acciones del robot, y genera los 12 fotogramas siguientes de cada vista; los vídeos más largos se producen ventana a ventana, utilizando los fotogramas generados como memoria. Las acciones y estados se representan en un espacio unificado de 256 dimensiones con máscaras de validez, sin uso de extrínsecos de cámara, por lo que no se necesita calibración.

El preentrenamiento egocéntrico (`ego-pretrain`) usa 2,23 millones de clips de vídeo humano egocéntrico (unos 5,0k horas de clip) procedentes de Ego4D, EPIC-KITCHENS, EgoDex y EgoScale, con muestras de 13 fotogramas y acciones de mano formuladas en el marco de cámara del primer fotograma. Se entrena con el objetivo de flow matching de Wan durante 40k pasos, tamaño de lote 128 y AdamW (weight decay 0,03), con una tasa de aprendizaje de 2e-5 tras 1k pasos de warmup, constante hasta el paso 34k y decaimiento coseno hasta 2e-6 en el paso 40k. El postentrenamiento con datos DROID añade los embedders de estado con capas de salida inicializadas a cero (batch 64, lr 1e-5, 200 pasos de warmup, 3 vistas a 192×320 y 15 Hz), y el postentrenamiento entre encarnaciones (GR-1 y AgiBot) usa 1 vista a 384×512, 10 Hz y 20k pasos por robot. No se ha publicado el código de entrenamiento.

## Capacidades

- Generación de vídeo condicionada por acciones: predice 12 fotogramas futuros por ventana a 15 Hz (Franka) o 10 Hz (GR-1, AgiBot).
- Modelado multivista: 3 vistas sincronizadas (exterior 1, muñeca, exterior 2) a 192×320 para los modelos Franka.
- Condicionamiento por estado y acción mediante representación unificada de 256 dimensiones con máscaras de validez.
- Rollout en lazo abierto: renderizado de trayectorias reales de robot grabadas.
- Rollout en lazo cerrado: una política real actúa sobre los fotogramas generados, permitiendo evaluar políticas en simulación neuronal.
- Generación de secuencias largas mediante encadenamiento de ventanas con memoria de fotogramas generados.
- No disponible: soporte de tool calling, agentes, capacidades multimodales de texto o audio, ni competencias lingüísticas declaradas.

## Casos de uso

- Evaluación de políticas robóticas en lazo cerrado: el modelo actúa como entorno sintético donde una política entrenada toma decisiones sobre fotogramas generados, permitiendo estimar el rendimiento antes de desplegarla en un robot físico.
- Reproducción en lazo abierto de trayectorias grabadas: renderizado de trayectorias reales de Franka con datos DROID para comparar visualmente la fidelidad del mundo modelado frente a la grabación real.
- Filtrado previo de políticas candidatas: clasificación de múltiples políticas por su rendimiento esperado en el simulador, reduciendo el coste de pruebas en hardware.
- Análisis de comportamiento en robótica de manipulación: inspección de secuencias generadas para detectar modos de fallo (colisiones, agarres fallidos) a partir de las acciones condicionadas.
- Investigación en representaciones de acción unificadas: el espacio de 256 dimensiones con máscaras de validez permite estudiar la transferencia entre encarnaciones (GR-1, AgiBot).
- Investigación sobre validez de los world models como evaluadores: replicación de los experimentos de correlación frente a acuerdo caso por caso del artículo, con los checkpoints de ablación (`ego-20k`, `wan-init`, `ego-20k-real-rollouts`).
- Depuración de datos de entrenamiento de políticas: comparación de la respuesta del modelo ante acciones reales frente a acciones perturbadas para detectar problemas en el dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El artículo introduce un análisis de correlación entre rankings de políticas reales y simuladas, pero no se han facilitado cifras concretas de MMLU, HumanEval, GSM8K ni métricas numéricas equivalentes. Los resultados por caso están en el dataset TwinTrial-Franka419.

## Requisitos de hardware

- VRAM estimada: cada checkpoint postentrenado ocupa 20,4 GB en fp32; con autocast BF16 la inferencia requiere alrededor de 20-25 GB de VRAM, dependiendo de la resolución y las vistas.
- GPU recomendadas: el autor indica que la inferencia necesita una GPU Hopper (H100) con FlashAttention 3.
- GPU de consumo: no disponible; no se documenta soporte en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: código de referencia `infer.py` en el repositorio GitHub; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El muestreo usa el sampler flow-UniPC con 30 pasos, shift 5 y sin CFG (escala 1).
- Componentes auxiliares: el VAE, tokenizador y codificador de texto no se incluyen y provienen de Wan-AI/Wan2.2-TI2V-5B-Diffusers.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Licencia | Uso principal |
|---|---|---|---|---|
| TwinTrial-WM (`ego-100k`) | 5,10 mil millones | 13 fotogramas (1+12) | Apache-2.0 | Evaluación de políticas robóticas |
| Wan-AI/Wan2.2-TI2V-5B (modelo base) | 5 mil millones (aprox.) | No disponible | No disponible | Generación de vídeo imagen-a-vídeo |
| GR-1 (checkpoint `gr1/`) | 5,10 mil millones | 13 fotogramas a 10 Hz | Apache-2.0 | Rollout en lazo abierto de robot humanoide |
| AgiBot (checkpoint `agibot/`) | 5,10 mil millones | 13 fotogramas a 10 Hz | Apache-2.0 | Rollout en lazo abierto de robot AgiBot |

## Limitaciones y advertencias

- Correlación no es acuerdo: según el artículo, un world model puede ordenar políticas en el orden real y a la vez equivocarse en muchos veredictos individuales; debe leerse el artículo antes de usar los modelos como evaluadores.
- Los checkpoints se publicaron para respaldar el hallazgo principal del artículo, no como producto listo para producción.
- El código de entrenamiento no está disponible.
- `ego-pretrain/` no es ejecutable con `infer.py`; es solo punto de partida para postentrenamiento.
- Los modelos GR-1 y AgiBot se postentrenaron desde un preentrenamiento egocéntrico de 60k pasos que se bifurca en el paso 34k, distinto del `ego-pretrain/` publicado de 40k pasos.
- La inferencia requiere GPU Hopper con FlashAttention 3; no hay soporte documentado para GPU de consumo.
- La representación de acciones no usa extrínsecos de cámara; las convenciones de Franka coinciden con DROID, incluido el retardo de un paso entre estado y acción.
- El repositorio completo pesa 142,8 GB; se recomienda descargar solo la carpeta necesaria.
- No se documentan idiomas soportados ni sesgos conocidos; el modelo no es de texto y las advertencias de alucinación de contenido lingüístico no aplican directamente.
- Licencia Apache-2.0: permite uso comercial conforme a sus términos, pero el modelo base Wan2.2-TI2V-5B tiene su propia licencia no verificada aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Robbyant-Research/TwinTrial-WM
- Artículo: https://arxiv.org/abs/2612.26425
- Página del proyecto: https://robbyant-research.github.io/TwinTrial/
- Código: https://github.com/robbyant-research/TwinTrial
- Dataset Franka419 y resultados por caso: https://huggingface.co/datasets/Robbyant-Research/TwinTrial-Franka419
- Modelo base (componentes VAE, tokenizador, codificador de texto): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
