# NukeTorch/GR00T-N1.7-LIBERO-10

## Resumen
GR00T-N1.7-LIBERO-10 es un paquete de inferencia para Apple Silicon publicado por NukeTorch que combina la política robótica NVIDIA GR00T N1.7 fine-tuneada sobre el conjunto de tareas LIBERO-10 (repositorio `nvidia/gr00t17-lerobot-libero_10-640`) con los ficheros auxiliares que su runtime necesita. No modifica los pesos originales de NVIDIA: reempaqueta el checkpoint, sus preprocesadores y postprocesadores, el `model_config.json` del modelo base GR00T-N1.7-3B y el tokenizador de Qwen3-VL-2B-Instruct en un único árbol de ficheros que descarga una sola orden.

El modelo resuelve el problema de desplegar políticas de manipulación robótica (visión-lenguaje-acción) en hardware de consumo: los Mac con M4 Max o M5 Max, sin GPU NVIDIA. Los metadatos del Hub registran 3.144.016.000 parámetros en los pesos y un repositorio de 12,6 GB en formato safetensors. Es relevante ahora porque traslada a ordenadores personales la inferencia de políticas que NVIDIA publica normalmente para H100, y porque NukeTorch acompaña el paquete con mediciones reproducibles (latencia de un solo chunk de acciones y throughput con múltiples clientes concurrentes).

La licencia del modelo es la NVIDIA Open Model License, mientras que el propio runtime NukeTorch 1.0.5 exigido para ejecutarlo tiene una licencia propia con límites para entidades gubernamentales y organizaciones internacionales y un techo de 10 millones de dólares de facturación para uso gratuito en empresas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política visión-lenguaje-acción (GR00T N1.7 de NVIDIA, red neuronal de difusión/comportamiento sobre backbone multimodal; según el modelo base GR00T-N1.7-3B construido sobre NVIDIA Cosmos) |
| Parametros totales | 3.144.016.000 según metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el paquete; el benchmark incluido en la model card usa FP16 |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (modelo); licencia propia de NukeTorch para el runtime |
| Formato de pesos | safetensors (`model.safetensors`, `policy_*_step_*.safetensors`), configuraciones JSON, `tokenizer/tokenizer.json` |
| Entrada | dos cámaras de 256×256 píxeles más vector de estado e instrucción en lenguaje natural |
| Salida | chunks de acciones a través de `POST /v1/nuketorch/policy/act` |
| Tamano del repositorio | 12,6 GB |
| Modelo base | nvidia/gr00t17-lerobot-libero_10-640 (revisión 5ee08ab09fac5c5ef2388a14c882ea825ac861db) |
| Requisitos de ejecución | NukeTorch 1.0.5, macOS 27.2 o posterior, Apple M5 Max o M4 Max |

## Arquitectura y entrenamiento
El paquete contiene la política robótica GR00T N1.7 de NVIDIA fine-tuneada sobre LIBERO-10 (el repositorio de tareas de manipulación con longitud de horizonte 10 y resolución 640). Según la model card, el `model.safetensors`, `config.json`, `policy_preprocessor.json`, `policy_postprocessor.json`, los dos ficheros `policy_*_step_*.safetensors` y `train_config.json` proceden de `nvidia/gr00t17-lerobot-libero_10-640`, etiquetado como apache-2.0 por NVIDIA. El `model_config.json` es el `config.json` del modelo base `nvidia/GR00T-N1.7-3B` sin modificar un solo byte, y el tokenizador se toma de `Qwen/Qwen3-VL-2B-Instruct` (Apache-2.0). NukeTorch declara explícitamente que "nada en los pesos se cambia".

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La model card menciona únicamente que el modelo está "construido sobre NVIDIA Cosmos" y que la política se usa junto a un modelo de texto en la arquitectura de servido de NukeTorch (decodificación especulativa con un modelo borrador `DFlash2` para el modelo de texto, aunque ese detalle afecta al modelo de texto y no a la política). No hay más innovaciones técnicas descritas para la política.

## Capacidades
- Política de manipulación robótica visión-lenguaje-acción: genera chunks de acciones a partir de dos cámaras de 256×256, un vector de estado y una instrucción de tarea.
- Consumo de instrucciones en lenguaje natural como condicionamiento de la acción.
- Inferencia concurrente: la model card reporta 192 políticas concurrentes simultáneas en cuatro M5 Max y 48 clientes por máquina en el benchmark.
- Exposición vía API HTTP (`POST /v1/nuketorch/policy/act`) a través del servidor `nuketorch-serve`.
- Ejecución en Apple Silicon (M4 Max y M5 Max) exclusivamente, sin GPU NVIDIA.
- No se documentan capacidades de tool calling, agentes, visión general fuera del condicionamiento por cámara, ni generación de texto.

## Casos de uso
- Evaluación de políticas robóticas en LIBERO-10: el paquete incluye los ficheros de política y los config de pre/post-procesado de NVIDIA, por lo que permite reproducir el comportamiento de `nvidia/gr00t17-lerobot-libero_10-640` sin depender de una GPU NVIDIA, siempre que se disponga de las observaciones de la tarea.
- Pruebas de latencia y escalabilidad en Apple Silicon: el benchmark integrado (`nuketorch-serve bench`) genera observaciones sintéticas (dos fotogramas de ruido 256×256, vector de estado e instrucción) y mide chunks de acción por segundo, lo que permite comparar M4 Max frente a M5 Max antes de invertir en hardware.
- Prototipado de control robótico en mesa de trabajo: con un MacBook Pro M5 Max, la model card reporta 53,2 chunks/s y 18,81 ms por llamada con un robot a la vez, suficiente para ciclos de control de decenas de milisegundos en un entorno de laboratorio.
- Servicio multiusuario de políticas (por ejemplo, un laboratorio con varios robots o bancos de pruebas): con 48 clientes por Mac y 192 políticas concurrentes en cuatro máquinas, el paquete permite servir políticas compartidas en una red local.
- Reutilización del tokenizador y del config base para trabajar con GR00T N1.7: al incluir `model_config.json` heredado de `nvidia/GR00T-N1.7-3B` y el tokenizador de Qwen3-VL-2B-Instruct, el árbol de ficheros sirve como referencia de las dependencias exactas del checkpoint de LIBERO-10.
- Integración en un servidor multimodal junto a un modelo de texto: NukeTorch exige que la política se sirva al lado de un modelo de texto (por ejemplo `Qwen3.6-35B-A3B-4bit-DFlash2`), así que el caso de uso natural es un asistente que interpreta instrucciones en lenguaje y emite acciones de robot desde el mismo proceso.

## Benchmarks y rendimiento
Los datos disponibles provienen del informe de NukeTorch sobre el propio servidor, no de evaluaciones de éxito en LIBERO-10. No se han publicado tasas de éxito de tareas en la información proporcionada.

| Prueba | Configuración | Resultado |
|---|---|---|
| Latencia de una petición | 1 M5 Max, 48 GB, NukeTorch 1.0.5 | 44,34 ms |
| Throughput con concurrencia | 4 MacBook Pro M5 Max, 192 políticas concurrentes, 48 clientes/Mac, FP16 | 152,07 chunks/s (medición larga: 136,83 chunks/s) |
| Throughput con concurrencia | 1 M5 Max, 16 clientes simultáneos | 37,2 chunks/s |
| Latencia mediana bajo carga | 1 M5 Max, 16 clientes | 428 ms |
| Réplica de episodio LIBERO-10 | 1 M5 Max, episodio 0, dos cámaras, 48 clientes | 38,4 chunks/s y 45,0 ms por petición |
| Comparativa con Nubotics 1.7B | 1 MacBook Pro M5 Max, un robot a la vez | 53,2 chunks/s (18,81 ms) frente a 43,7 chunks/s (22,9 ms) de NVIDIA en H100 para GR00T N1.7 en LIBERO-10 |

Advertencias declaradas por el autor: los números miden la velocidad de respuesta de la política; no se mueve ningún robot ni se ejecuta simulador. La cifra de 152,07 chunks/s se compara con el mejor resultado publicado en H100 (62,2 chunks/s) pero este último es de una petición a la vez, no de concurrencia. La velocidad junto al modelo de texto Qwen3.6-35B no se midió en esta versión.

## Requisitos de hardware
- VRAM/memoria unificada: no se indica un mínimo explícito; el benchmark se hizo en un M5 Max con 48 GB de memoria unificada. El repositorio ocupa 12,6 GB en disco.
- GPU recomendadas: Apple M5 Max y Apple M4 Max, según la model card, con macOS 27.2 o posterior. No soporta GPUs NVIDIA en esta versión.
- Cabe en GPU de consumo: sí, en los SoC Apple citados; no se documenta compatibilidad con RTX, A100, H100 ni otros aceleradores.
- Opciones de despliegue: exclusivamente `nuketorch-serve` (NukeTorch 1.0.5, binario macOS arm64). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Servido: la política no se sirve sola; debe arrancarse junto a un modelo de texto mediante `--policy-model` y `--model`.
- Latencia y throughput: ver la tabla de benchmarks; 44,34 ms por petición en M5 Max y 37,2 chunks/s con 16 clientes, con 428 ms de latencia mediana bajo esa carga.
- Nota de medición: el autor advierte de que hay que dejar reposar el Mac antes de medir, porque en caliente rinde menos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-LIBERO-10 (NukeTorch) | 3.144.016.000 | no disponible | 44,34 ms por petición en M5 Max; 152,07 chunks/s en 4 M5 Max con 192 políticas | NVIDIA Open Model License (pesos); licencia NukeTorch para el runtime | Hugging Face, descarga libre; runtime gratuito con condiciones |
| nvidia/gr00t17-lerobot-libero_10-640 | no disponible | no disponible | no disponible | etiquetado apache-2.0 por NVIDIA según la model card | Hugging Face |
| nvidia/GR00T-N1.7-3B | "3B" en el nombre; 3,144 mil millones según el paquete | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |
| Nubotics 1.7B | 1,7B | no disponible | 53,2 chunks/s (18,81 ms) en M5 Max | no disponible | producto de NukeTorch (no se indica si es abierto) |

## Limitaciones y advertencias
- La política no se sirve de forma aislada en esta versión: requiere un modelo de texto cargado al lado, lo que aumenta el consumo de memoria y la complejidad del despliegue.
- Compatibilidad restringida: solo Apple Silicon (M4 Max y M5 Max) con macOS 27.2 o posterior y NukeTorch 1.0.5. No hay rutas alternativas documentadas para Linux o GPUs NVIDIA.
- La licencia NVIDIA Open Model License impone condiciones adicionales que deben revisarse antes de uso comercial; el runtime NukeTorch es gratuito para particulares, escuelas y universidades y para empresas por debajo de 10 millones de dólares, pero excluye entidades gubernamentales y organizaciones internacionales.
- No se publican tasas de éxito en LIBERO-10 ni resultados de benchmarks de tarea; los números disponibles son exclusivamente de latencia y throughput, y el propio autor aclara que no implican ejecución real de robots ni simulador.
- Las cifras de throughput comparadas con H100 no son equivalentes: la medición en H100 es de una petición a la vez, mientras que la de NukeTorch es con 192 políticas concurrentes.
- No hay datos sobre sesgos, idiomas soportados, longitud de contexto, cuantizaciones disponibles ni riesgo de alucinación; al ser una política de acciones y no un modelo generativo de texto, el riesgo relevante es la ejecución de acciones incorrectas.
- La responsabilidad del uso seguro con un robot real recae en el usuario, según la model card.
- La licencia de los pesos de `nvidia/gr00t17-lerobot-libero_10-640` aparece como apache-2.0 en la tabla de la model card, mientras que la del paquete completo es la NVIDIA Open Model License; conviene verificar cuál prevalece según el uso previsto.

## Enlaces
- Hugging Face: https://huggingface.co/NukeTorch/GR00T-N1.7-LIBERO-10
- Repositorio de la política base: https://huggingface.co/nvidia/gr00t17-lerobot-libero_10-640
- Modelo base GR00T-N1.7-3B: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Tokenizador de origen: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Vídeo de demostración: https://youtu.be/A4xSc33-w7s
- Informe de benchmarks: https://nuketorch.ai/reports/groot-four-m5-max.pdf
- Instalador de NukeTorch 1.0.5: https://github.com/NukeTorch/nuketorch/releases/download/1.0.5/install.sh
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Contacto para licencia de evaluación de NukeTorch Enterprise: mailto:contact@nuketorch.ai
