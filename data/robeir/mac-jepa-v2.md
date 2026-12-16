# Robeir/mac-jepa-v2

## Resumen

Mac-JEPA v2 es un checkpoint de investigación publicado por el usuario Robeir en Hugging Face, concebido como artefacto reproducible de un estudio controlado sobre grounding de interfaz gráfica (GUI grounding) en macOS. No es un modelo de lenguaje generativo, sino un modelo de visión-lenguaje de pequeño tamaño (12,53 millones de parámetros, 25,1 MB en FP16) que combina características visuales de SigLIP con atención cruzada sobre la pantalla completa para predecir el elemento de interfaz objetivo a partir de una instrucción en inglés.

El modelo se entrena y evalúa sobre el conjunto GUIrilla-Task (27.171 filas, 227 aplicaciones de macOS no vistas en entrenamiento, sin solapamiento de aplicación ni de pantalla). Su principal interés es metodológico: documenta un resultado negativo honesto (la atención cruzada global 12×12 no supera a una línea base sin pantalla completa de igual capacidad) junto con hallazgos positivos en recortes visuales difíciles sin texto de accesibilidad. Además, incorpora calibración de abstención selectiva con precisión selectiva del 90,14 % a una cobertura del 27,86 % y tasa de falsos positivos del 0,0 %.

Es relevante ahora porque los agentes de computer use sobre escritorio necesitan componentes de grounding fiables y con capacidad de abstención segura, y este trabajo aporta un artefacto abierto, con licencia MIT, que permite reproducir ablaciones y comparar enfoques de accesibilidad frente a visión pura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA-style con encoder visual dual-SigLIP y atención cruzada global de pantalla 12×12 (variante J2) |
| Parametros totales | 12,53 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (checkpoint de 25,1 MB); FP32 para comparación de deriva |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (mac_jepa_v2.safetensors) + config.json |
| Libreria | PyTorch |
| Tamano del repositorio | 0,0 GB (reportado por Hugging Face) |
| Dataset de entrenamiento | MacPaw/GUIrilla-Task |
| Latencia | 84,3 ms p50 (87,9 ms max) en Apple M1 Pro con MPS, bucket K=32 |

## Arquitectura y entrenamiento

Mac-JEPA v2 es un modelo de grounding de GUI basado en características visuales dual-SigLIP combinadas con atención cruzada sobre la pantalla completa de 12×12 tokens (variante J2). El modelo tiene 12,53 millones de parámetros activos, un tamaño muy reducido que lo sitúa en la categoría de modelos ligeros para inferencia local. La variante J3 añade además características GV y VR sobre la misma base visual.

El entrenamiento se realizó sobre el conjunto completo GUIrilla-Task de 27.171 filas, con una división de evaluación sin fuga de datos: 1.565 tareas de test sobre 227 aplicaciones de macOS no vistas y sin solapamiento de aplicación ni de pantalla. El estudio compara sistemáticamente líneas base sin visión (B1 léxico, B2 MiniLM sobre accesibilidad, B3 MLP de accesibilidad y léxico con 0,4 M de parámetros), líneas base con visión sin pantalla completa (B4 SetTransformer de 12,53 M) y variantes con atención global de pantalla (J2, J3).

La innovación técnica destacable no es de arquitectura sino de evaluación: el trabajo documenta que añadir atención cruzada global de pantalla (J2: 57,83 %; J3: 59,30 %) no supera a una línea base sin pantalla de igual capacidad (B4+GV+VR: 60,45 %, diferencia de -1,15 puntos porcentuales con cero parámetros activos de diferencia). Como contrapartida positiva, las características visuales dual-SigLIP elevan la precisión en Icon-Only de 18,23 % a 31,03 % (+12,8 pp) y en AX-Missing de 11,50 % a 25,62 % (+14,1 pp). El modelo incluye además una calibración de dos parámetros (T = 2,4605, null_delta = -1,6101) para abstención selectiva, con 0,0 % de deriva entre FP32 y FP16.

## Capacidades

- Grounding de elementos de interfaz en macOS a partir de instrucciones en inglés.
- Predicción Top-1 del elemento objetivo sobre pantallas de aplicaciones no vistas.
- Abstención selectiva calibrada: precisión selectiva del 90,14 % a cobertura del 27,86 % con 0,0 % de falsos positivos en Natural Miss.
- Manejo de escenarios sin texto de accesibilidad (AX-Missing) y de elementos solo icónicos (Icon-Only) mediante características visuales dual-SigLIP.
- Inferencia en Apple Silicon vía MPS con FP16 y latencia medida de 84,3 ms p50.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni planificación: el propio autor indica que grounding no equivale a planning.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación reproducible en grounding de GUI: el checkpoint permite reproducir las ablaciones del estudio (B0 a J3) sobre GUIrilla-Task y verificar los resultados negativos y positivos publicados.
- Benchmarking de componentes de grounding para agentes de escritorio: se puede integrar como módulo de localización de elementos en un pipeline mayor y medir su precisión Top-1 y su cobertura selectiva frente a alternativas basadas en accesibilidad.
- Sistemas de automatización de macOS con abstención segura: la calibración de dos parámetros permite rechazar predicciones dudosas (0,0 % de falsos positivos en Natural Miss) antes de ejecutar una acción, lo que reduce clics erróneos en producción.
- Evaluación de estrategias de fusión accesibilidad-visión: útil para equipos que deciden si invertir en características visuales o en árboles de accesibilidad, dado que el estudio cuantifica la ganancia de SigLIP en recortes sin texto AX (+14,1 pp).
- Prototipado local en Apple Silicon: con 25,1 MB en FP16 y 84,3 ms p50 en M1 Pro, es viable ejecutar pruebas de grounding en un portátil sin GPU dedicada.
- Docencia y auditoría metodológica: sirve como ejemplo documentado de resultado negativo honesto y de diseño de ablaciones sin fuga de datos (227 apps no vistas, 0 solapamiento).

## Benchmarks y rendimiento

Resultados de la ablación bloqueada sin fuga de datos (1.565 tareas, 227 apps de macOS no vistas):

| Modelo | Params activos | Vision | Pantalla global | Top-1 global | Icon-Only | AX-Missing | Precision selectiva @ cobertura | NatMiss FAR |
|---|---:|---|---|---:|---:|---:|---:|---:|
| B0 Random | 0 | No | No | 4,61 % | — | — | — | — |
| B2s SigLIP (0-shot) | 0 | Si | No | 22,17 % | — | — | — | — |
| B2 MiniLM AX (0-shot) | 0 | No | No | 43,90 % | — | — | — | — |
| B1 Lexical Overlap | 0 | No | No | 44,66 % | — | — | — | — |
| B3 AX+Lex MLP | 0,4 M | No | No | 58,98 % | 18,23 % | 11,50 % | — | 0,0 % |
| B4 No-Screen SetTrans | 12,53 M | Si | No | 60,06 % | 31,03 % | 25,62 % | — | 0,0 % |
| B4 + GV + VR (mejor global) | 12,53 M | Si | No | 60,45 % | 31,03 % | 25,62 % | 93,6 % @ 25 % / 83,8 % @ 50 % | 0,0 % |
| J2 Mac-JEPA + GV (este checkpoint) | 12,53 M | Si | Si | 57,83 % | — | — | 90,14 % @ 27,86 % | 0,0 % |
| J3 Mac-JEPA Full (+Screen+GV+VR) | 12,53 M | Si | Si | 59,30 % | 31,03 % | 25,62 % | 91,73 % @ 27,03 % | 0,0 % |

Latencia en Apple M1 Pro (16 GB) con MPS, bucket K=32: 84,3 ms p50 y 87,9 ms máximo, con 0,0 % de desacuerdo entre CPU FP32 y MPS FP16.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 25,1 MB en FP16, por lo que la huella de pesos es inferior a 1 GB en cualquier configuración; el consumo real depende de las características SigLIP y de los tensores de activación, no disponibles en la información proporcionada.
- GPU recomendadas: Apple Silicon con MPS (medido en M1 Pro de 16 GB); no se han publicado mediciones para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño de pesos (25,1 MB FP16); no hay datos de latencia en GPU NVIDIA.
- Opciones de despliegue: carga directa con PyTorch y safetensors (ejemplo en la model card con hf_hub_download y load_file); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 84,3 ms p50 y 87,9 ms máximo en M1 Pro MPS para K=32; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 global | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Mac-JEPA v2 (J2) | 12,53 M | no disponible | 57,83 % | MIT | Hugging Face (Robeir/mac-jepa-v2) |
| B4 + GV + VR (línea base del mismo estudio) | 12,53 M | no disponible | 60,45 % | no disponible | código en github.com/thegreatLUCY/mac-jepa |
| B3 AX+Lex MLP (mismo estudio) | 0,4 M | no disponible | 58,98 % | no disponible | código en github.com/thegreatLUCY/mac-jepa |
| B2 MiniLM AX (0-shot) | 0 | no disponible | 43,90 % | no disponible | no disponible |

No se dispone de comparación con modelos externos de grounding de GUI (por ejemplo, familia SeeClick, Ferret-UI u OmniParser) en la información proporcionada.

## Limitaciones y advertencias

- Resultado negativo documentado: la atención cruzada global de pantalla de J2 no supera a la línea base sin pantalla de igual capacidad (57,83 % frente a 60,45 %, -1,15 pp).
- No es un agente completo: el autor indica explícitamente que grounding no equivale a planificación y que no se recomienda como agente de escritorio multi-paso autónomo.
- Precisión Top-1 moderada: 57,83 % global, insuficiente para automatización sin abstención o verificación adicional.
- Cobertura selectiva baja: la calibración alcanza 90,14 % de precisión selectiva solo al 27,86 % de cobertura, es decir, se abstiene en más del 70 % de los casos.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Dominio restringido: entrenado y evaluado únicamente en macOS y en el conjunto GUIrilla-Task; no hay evidencia de generalización a Windows, Linux, web o móvil.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de predicción errónea del elemento objetivo; mitigado parcialmente por la abstención calibrada.
- Licencia MIT: permisiva para uso comercial, sin restricciones adicionales documentadas.
- Caveat de producción: el repositorio reporta 0 descargas y 0 likes, y el tamaño de repo figura como 0,0 GB; conviene verificar la integridad de los artefactos antes de desplegar.
- No se documentan requisitos de memoria para las características SigLIP ni el comportamiento con resoluciones de pantalla distintas a las del conjunto de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Robeir/mac-jepa-v2
- Repositorio de código, notebooks, benchmarks y post-mortem: https://github.com/thegreatLUCY/mac-jepa
- Dataset: https://huggingface.co/datasets/MacPaw/GUIrilla-Task
