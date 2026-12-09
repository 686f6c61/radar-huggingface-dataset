# tangdoou/DCMD-Bridge

## Resumen

DCMD-Bridge es un conjunto de checkpoints de tipo "bridge" (modulo puente) que acelera la decodificacion de profundidad RVQ en el modelo de voz congelado Qwen/Qwen3-Omni-30B-A3B-Instruct. Lo desarrolla el autor tangdoou en el contexto del articulo "Decoupled Dual-Consumer Manifold Distillation: Accelerating Frozen Hierarchical Speech Models". No es un modelo de lenguaje autonomo, sino un complemento que se acopla al Talker de Qwen3-Omni para reducir el numero de pasos de decodificacion RVQ necesarios para sintetizar voz.

El problema que resuelve es la latencia de la decodificacion autoregresiva por profundidad en modelos de voz jerarquicos: el modelo nativo requiere hasta 15 pasos (K=15) para generar un frame de audio completo. DCMD-Bridge permite reducir esa profundidad a K=4 o K=2 manteniendo calidad de audio cercana al original, con aceleraciones de hasta 2,23x en grafo CUDA estatico de frame completo y de hasta 2,70x-4,13x bajo vLLM-Omni fusionado.

La relevancia actual radica en que permite acelerar un modelo de 30B parametros totales (3B activos, MoE) congelado sin reentrenarlo, mediante destilacion de manifold en dos consumidores desacoplados. Los checkpoints liberados son la variante Sym-Skip (gamma=(1,1)) con K=4 y K=2, y el autor anuncia la publicacion incremental de la variante Asym-Skip y de soporte para Sesame CSM-1B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo puente sobre el Talker de Qwen3-Omni (transformer MoE con decodificacion RVQ jerarquica); grafo CUDA estatico de frame completo |
| Parametros totales | 15,56 M por checkpoint bridge (Sym-Skip); el modelo base Qwen3-Omni-30B-A3B tiene 30B totales |
| Parametros activos | 3B en el modelo base (MoE); el bridge no es MoE |
| Longitud de contexto | no disponible (benchmarks con max_seq=384) |
| Tipos de cuantizacion | no disponible (checkpoints en BF16/PyTorch) |
| Idiomas soportados | no disponible oficialmente; demos en ingles y chino |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (.pt, tensores puros, cargables con torch.load weights_only=True) |

## Arquitectura y entrenamiento

DCMD-Bridge implementa un puente de destilacion de manifold con dos consumidores desacoplados que sustituye la decodificacion RVQ profunda del Talker de Qwen3-Omni por un salto de profundidad (Sym-Skip, gamma=(1,1)). Los checkpoints usan contexto causal k=1, centering tipo "tab" y un cuello de botella de dimensiones (d_talker=256, d_c2w=512). Cada checkpoint ocupa 99,4 MiB y se ejecuta dentro de un unico grafo CUDA estatico de frame completo, sin kernels fusionados de PyTorch HF.

El entrenamiento se realiza sobre el modelo base congelado (Qwen3-Omni-30B-A3B-Instruct) mediante destilacion de manifold, sin actualizar los pesos del modelo original. La innovacion tecnica clave es la reduccion de la profundidad de decodificacion RVQ (de K=15 a K=4 o K=2) manteniendo la calidad de audio, medida con UTMOS y SIM-O en evaluacion cerrada bilingue (N=210). La variante Asym-Skip (gamma=(0,1)) reduce los parametros del puente un 33,8% (de 15,56M a 10,31M) con latencia equivalente, pero no esta incluida en esta release inicial.

## Capacidades

- Aceleracion de sintesis de voz (text-to-speech) sobre Qwen3-Omni-30B-A3B congelado.
- Reduccion de la profundidad de decodificacion RVQ de 15 a 4 o 2 pasos.
- Ejecucion dentro de un grafo CUDA estatico de frame completo (full-frame static CUDA graph).
- Compatibilidad con decodificacion oficial del Talker (T=0.9, top_k=50, rep=1.05).
- Soporte de multiples hablantes predefinidos (p. ej. speaker=ethan en los ejemplos).
- Generacion de audio a 24 kHz en formato WAV.
- Funcionamiento en ingles y chino segun las demos publicadas.
- Integracion con vLLM-Omni 0.32.0 (MRv2 Stage-1 Talker decoding) en modo fusionado.
- No es un modelo de texto, razonamiento, codigo ni vision por si mismo: hereda esas capacidades del modelo base solo en la medida en que este las expone.

## Casos de uso

- Sintesis de voz de baja latencia en produccion: el checkpoint K=4 reduce la latencia de 20,086 ms a 10,743 ms por frame en A800 con B=1, lo que permite servir TTS interactivo con menos de la mitad del coste por frame respecto al modelo nativo.
- Asistentes conversacionales en tiempo real: con K=2 la latencia baja a 9,014 ms (2,23x), adecuado para pipelines de voz donde el tiempo hasta el primer audio es critico.
- Despliegue en vLLM-Omni: bajo decodificacion fusionada MRv2 Stage-1 Talker, K=4 alcanza 2,23x-2,78x y K=2 llega a 2,70x-4,13x, lo que encaja en infraestructuras de serving ya basadas en vLLM.
- Generacion de audiolibros o contenido narrado por lotes: el uso de grafos CUDA estaticos con max_seq=384 y B=1 permite procesar textos largos con throughput predecible y calidad UTMOS de 4,195 (K=4).
- Prototipado de voces multilingues: las demos en ingles y chino con hablante ethan sirven para validar calidad percibida antes de integrar el puente en un producto.
- Investigacion en destilacion de modelos de voz: los checkpoints y el repositorio permiten reproducir los benchmarks de latencia y calidad (UTMOS, SIM-O, AVG ERR) sobre Qwen3-Omni congelado.
- Evaluacion de compromiso calidad/latencia: K=4 conserva UTMOS 4,195 y SIM-O 0,9785, mientras que K=2 baja a UTMOS 3,629 y SIM-O 0,9726, lo que permite elegir el punto de operacion segun el SLA.

## Benchmarks y rendimiento

Resultados publicados por el autor en A800 BF16, grafo CUDA estatico de frame completo (B=1, max_seq=384, kernels PyTorch HF sin fusionar) y calidad cerrada bilingue (N=210, decodificacion oficial T=0.9, top_k=50, rep=1.05):

| Configuracion | Profundidad K | Latencia (B=1) | Aceleracion vs. CG nativo | UTMOS | SIM-O | AVG ERR (%) |
|---|---:|---:|---:|---:|---:|---:|
| Nativo K=15 (CG estatico) | 15 | 20,086 ms | 1,00x | 4,269 | 1,0000 | 3,33 |
| DCMD-Bridge K=4 (Sym-Skip) | 4 | 10,743 ms | 1,87x | 4,195 | 0,9785 | 3,80 |
| DCMD-Bridge K=2 (Sym-Skip) | 2 | 9,014 ms | 2,23x | 3,629 | 0,9726 | 3,47 |
| DCMD-Bridge K=4 (Asym-Skip) | 4 | ~10,74 ms | 1,87x | 4,197 | 0,9765 | 3,61 |
| DCMD-Bridge K=2 (Asym-Skip) | 2 | ~9,01 ms | 2,23x | 3,726 | 0,9713 | 3,79 |

Bajo vLLM-Omni 0.32.0 fusionado (MRv2 Stage-1 Talker decoding en A800), K=4 alcanza 2,23x-2,78x (2,11x-2,68x en OmniRunner E2E) y K=2 llega a 2,70x-4,13x. La variante Asym-Skip no esta incluida en esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el puente anade 99,4 MiB por checkpoint, pero requiere cargar el modelo base Qwen3-Omni-30B-A3B-Instruct completo (30B parametros, 3B activos en MoE) en BF16.
- GPU recomendadas: NVIDIA A800 (hardware usado en los benchmarks); por tamano del modelo base, se requiere una GPU de clase数据中心 con al menos 60-80 GB de VRAM en BF16.
- No cabe en GPU de consumo (RTX 4090, 24 GB) sin cuantizacion del modelo base, y no se documentan recetas de cuantizacion para el puente.
- Opciones de despliegue: runtime propio `dcmd-bridge` (scripts/generate_speech.py y benchmark_cudagraph.py) y vLLM-Omni 0.32.0 en modo fusionado. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia: 10,743 ms (K=4) y 9,014 ms (K=2) por frame con B=1, max_seq=384 en A800 BF16.
- Throughput: no disponible de forma explicita; solo se publican latencias por frame y aceleraciones relativas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DCMD-Bridge (este) | 15,56 M (bridge) sobre Qwen3-Omni-30B-A3B | no disponible (max_seq=384 en bench) | Aceleracion RVQ via destilacion de manifold | apache-2.0 | Hugging Face + GitHub |
| Qwen3-Omni-30B-A3B-Instruct nativo | 30B totales, 3B activos | no disponible en esta ficha | TTS/omni sin acelerar (K=15) | no disponible en esta ficha | Hugging Face |
| Sesame CSM-1B (soporte anunciado, no liberado) | 1B (32 codebooks) | no disponible | TTS con RVQ de 32 codebooks | no disponible | Pendiente de release |
| Asym-Skip (misma familia, no incluido) | 10,31 M (bridge) | no disponible | Variante gamma=(0,1), 33,8% menos parametros | apache-2.0 (anunciada) | Pendiente de release |

No se dispone de comparativas con otras tecnicas de aceleracion RVQ en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Qwen3-Omni-30B-A3B-Instruct y el runtime `dcmd-bridge` del repositorio GitHub.
- Solo se liberan los checkpoints Sym-Skip (gamma=(1,1)) con K=4 y K=2; Asym-Skip y Sesame CSM-1B quedan pendientes de publicacion.
- La calidad de audio se degrada al reducir K: UTMOS cae de 4,269 (K=15) a 4,195 (K=4) y a 3,629 (K=2); SIM-O baja de 1,0000 a 0,9785 y 0,9726 respectivamente.
- El error promedio (AVG ERR) aumenta ligeramente en K=4 (3,80%) frente al nativo (3,33%).
- Los benchmarks se han realizado unicamente en NVIDIA A800 con BF16 y kernels PyTorch HF sin fusionar; el rendimiento en otras GPU puede diferir.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma mas alla de las demos en ingles y chino.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una release inicial sin validacion externa.
- La licencia apache-2.0 se aplica a los checkpoints del puente; el uso del modelo base Qwen3-Omni queda sujeto a su propia licencia, no detallada en esta ficha.
- El paper aun no tiene enlace arXiv publicado ("to be added upon submission"), por lo que no hay revision por pares disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tangdoou/DCMD-Bridge
- Repositorio de codigo: https://github.com/tangdoou/DCMD-Bridge
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Paper: pendiente de enlace arXiv (no disponible)
- Demos de audio: https://huggingface.co/tangdoou/DCMD-Bridge/resolve/main/demos/k15_en.wav, k4_en.wav, k2_en.wav, k15_zh.wav, k4_zh.wav, k2_zh.wav (bajo el directorio `demos/` del repositorio)
