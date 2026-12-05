# TaoLiveAIGC/TaoMate-H3-FL2VA

## Resumen

TaoMate-H3-FL2VA (publicado comercialmente como Taomate-F1) es un adaptador LoRA para el modelo generativo audiovisual MiniMax-H3, desarrollado por el equipo Alibaba TaoLive AIGC. Resuelve una tarea concreta: la generacion de transiciones audiovisuales en streaming a partir de un primer fotograma, un fotograma final objetivo, un prompt y una duracion, produciendo video y audio sincronizados de forma causal por bloques.

El adaptador no es un modelo autonomo: requiere descargar por separado los pesos base de MiniMaxAI/MiniMax-H3 y aplicar el LoRA sobre la particion FL2VA (first-last-frame-to-audio-video) del modelo base. El repositorio ocupa 5,0 GB y contiene 416 tensores en FP32 con rank 128 y alpha 128.

Su relevancia actual reside en el enfoque de generacion audiovisual por trayectorias: cada imagen final proporcionada se convierte en un keyframe intermedio controlable, lo que permite encadenar secuencias largas manteniendo coherencia de movimiento y audio. La version mas reciente de los pesos se publico el 1 de diciembre de 2026, sustituyendo a la release inicial del 15 de octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre MiniMax-H3, particion FL2VA; generacion audiovisual causal por bloques |
| Parametros totales | no disponible (el adaptador contiene 416 tensores FP32, rank 128, alpha 128) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; duraciones soportadas de 5, 10, 15 y 30 segundos por bloque |
| Tipos de cuantizacion | no disponible (pesos del adaptador en FP32; el modelo base se distribuye en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license_name: minimax-h3-community) |
| Formato de pesos | safetensors (adapter_model.safetensors, config.json, adapter_config.json) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 128 y alpha 128 que se aplica sobre la particion FL2VA del modelo base MiniMax-H3. La generacion es causal y por bloques: dado un primer fotograma, un fotograma final objetivo, un prompt y una duracion, el sistema produce la transicion audiovisual completa. Para continuar la secuencia se aporta la siguiente imagen objetivo, que actua como keyframe intermedio controlable dentro de un video mas largo.

El pipeline combina generacion de video y de audio: el script de inferencia prepara el audio del modelo base como guia y como banda sonora final. El ejemplo publico utiliza tres pasos de denoising por bloque y ocho GPUs. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de video a partir de primer y ultimo fotograma (first-last-frame-to-video) con control explicito del keyframe final.
- Generacion de audio sincronizada con el video, integrada en el mismo pipeline.
- Generacion en streaming causal por bloques, lo que permite encadenar transiciones sucesivas.
- Control de duracion mediante schedules predefinidos de 5, 10, 15 y 30 segundos.
- Uso de keyframes intermedios para dirigir la trayectoria del movimiento en secuencias largas.
- Parametrizacion mediante prompt de texto junto con las imagenes de entrada.
- Personalizacion mediante ficheros de caso (case.json) para definir entradas propias.

## Casos de uso

- Transiciones entre planos en produccion audiovisual: dado el ultimo fotograma de un plano y el primero del siguiente, el modelo genera la transicion intermedia con video y audio coherentes, reduciendo el trabajo manual de montaje.
- Creacion de secuencias largas por encadenamiento: cada imagen objetivo se convierte en keyframe intermedio, de modo que un flujo de trabajo puede construir videos de varios minutos bloque a bloque manteniendo continuidad de movimiento.
- Prototipado rapido de storyboards animados: partiendo de ilustraciones clave, el modelo rellena el movimiento y el sonido entre ellas para validar una idea narrativa antes de producirla.
- Generacion de contenido para redes sociales: con schedules de 5 y 10 segundos, el sistema produce clips cortos con audio integrado listos para publicacion.
- Previsualizacion de efectos visuales: los equipos de VFX pueden definir fotogramas de entrada y salida y obtener una referencia animada del movimiento y la atmosfera sonora esperados.
- Demos interactivas y experiencias en tiempo real: la generacion causal por bloques permite alimentar progresivamente una secuencia con nuevas imagenes objetivo, util para instalaciones o aplicaciones que construyen video a medida que el usuario aporta keyframes.
- Investigacion en generacion audiovisual conjunta: el adaptador sirve como base para experimentar con control por trayectorias y sincronizacion audio-video sobre MiniMax-H3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El ejemplo oficial de inferencia utiliza ocho GPUs (CUDA_VISIBLE_DEVICES=0,1,2,3,4,5,6,7), por lo que el despliegue de referencia asume un nodo multi-GPU.
- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 5,0 GB, pero requiere cargar el modelo base MiniMax-H3 completo, cuyo tamano no se detalla en la informacion disponible.
- GPU recomendadas: no disponibles; el ejemplo publico emplea ocho GPUs sin especificar modelo (previsiblemente A100 o H100 por el caracter multi-GPU del pipeline).
- Ajuste en GPU de consumo: no disponible; el requisito de ocho GPUs del ejemplo oficial hace improbable un despliegue en una unica GPU de consumo sin optimizaciones adicionales.
- Opciones de despliegue: script de inferencia oficial (src/taomate-fl2av/infer.py) del repositorio TaoMate-H3, con descarga de pesos mediante hf download. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; se conoce que se usan tres pasos de denoising por bloque.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| TaoMate-H3-FL2VA | LoRA sobre MiniMax-H3 (FL2VA) | bloques de 5, 10, 15 y 30 s | MiniMax H3 Community License | Hugging Face (226 descargas, 29 likes) |
| MiniMaxAI/MiniMax-H3 (base) | Modelo generativo audiovisual | no disponible | MiniMax H3 Community License | Hugging Face |
| Alternativas de image-to-video de proposito general | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El adaptador no funciona de forma autonoma: exige descargar y cargar el modelo base MiniMax-H3 por separado.
- La licencia MiniMax H3 Community License Agreement impone condiciones especificas para uso comercial; es necesario revisar el fichero LICENSE antes de desplegar en produccion.
- El ejemplo oficial requiere ocho GPUs, lo que limita el acceso a equipos con infraestructura multi-GPU.
- No se han publicado datos sobre sesgos, tasas de alucinacion visual o fidelidad al prompt en la informacion disponible.
- No se especifican los idiomas soportados ni el comportamiento multilingue del pipeline.
- Las duraciones estan restringidas a los schedules predefinidos (5, 10, 15 y 30 segundos); no se documentan duraciones arbitrarias.
- El modelo esta orientado a la particion FL2VA de MiniMax-H3; su comportamiento fuera de esa particion no esta documentado.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre el impacto de reducir precision en la calidad audiovisual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TaoLiveAIGC/TaoMate-H3-FL2VA
- Pesos de la release 2026-12-01: https://huggingface.co/TaoLiveAIGC/TaoMate-H3-FL2VA/tree/5d09413ba21d958e60a8caab6e61bc69883592b4
- Pesos de la release 2026-10-15: https://huggingface.co/TaoLiveAIGC/TaoMate-H3-FL2VA/tree/e40d1f68dd14bfe32f0d1bec02433aed96c135f1
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Pagina de demos: https://gatswei.github.io/Taomate-F1-Demo/
- Paper: https://arxiv.org/abs/2611.38003
- PDF del paper: https://arxiv.org/pdf/2611.38003
- Codigo de inferencia: https://github.com/TaoLiveAIGC/TaoMate-H3/tree/main/src/taomate-fl2av
- Repositorio principal: https://github.com/TaoLiveAIGC/TaoMate-H3
- Equipo desarrollador: https://github.com/TaoLiveAIGC
