# RDWLabz/Nitro-35B-A3B-R11

## Resumen

Nitro-35B-A3B-R11 es un modelo de mezcla de expertos (MoE) desarrollado por RDW Labz, con 35.000 millones de parametros totales y 3.000 millones activos por token. Su pipeline es image-text-to-text, por lo que acepta imagenes y video junto con texto, y esta orientado a tareas de programacion, razonamiento, uso de herramientas y flujos de robotica. Se distribuye bajo la licencia propia RDW Commercial 1.0 y declara un contexto servido de hasta 262.144 tokens.

El modelo deriva de Egzakta/Kvark-Sparkle-2.0-35B-A3B y se publica en safetensors (checkpoint BF16 fusionado de 105 GB en la raiz del repositorio) y en GGUF, este ultimo con ficheros de calibracion imatrix. La model card documenta un bucle de autoaprendizaje recursivo con verificacion determinista (tests unitarios, simulacion fisica y renderizado headless) y un mecanismo de enrutado de atajos denominado Singularity v2, que restringe cada tarea a los atajos de su especialidad para reducir la interferencia entre dominios.

Resulta relevante ahora por su perfil de despliegue en el borde: con cuantizacion GGUF afirma alcanzar 420,9 tok/s de decodificacion en un acelerador de 32 GB de VRAM, y en un nodo de doble acelerador registra una media de mas de 730 tok/s con picos de 1.918 tok/s. No obstante, el repositorio solo declara soporte de ingles, la licencia no es abierta en sentido estricto y las cifras de rendimiento son mediciones internas del autor, no envios oficiales a leaderboards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer multimodal, tag `qwen4_moe` |
| Parametros totales | 35B (segun la model card; el recuento de parametros del Hub figura sin verificar) |
| Parametros activos | 3B (denominacion 35B-A3B) |
| Longitud de contexto | Hasta 262.144 tokens servidos |
| Tipos de cuantizacion | No disponible de forma detallada; se publican GGUF cuantizados con ficheros imatrix y una build NVFP4 mencionada en la model card |
| Idiomas soportados | Ingles (`en`) |
| Licencia | RDW Commercial 1.0 (`rdw-commercial-1.0`), licencia propia ajena a OSI |
| Formato de pesos | Safetensors (checkpoint BF16 fusionado de 105 GB) y GGUF |
| Tamano del repositorio | 227,4 GB |
| Modelo base | Egzakta/Kvark-Sparkle-2.0-35B-A3B |
| Modalidades | Texto, imagen y video (pipeline image-text-to-text) |
| Fecha de creacion / actualizacion | 18 de diciembre de 2026 / 29 de diciembre de 2026 |
| Descargas / likes | 10.738 descargas, 2 likes |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos multimodal con 35B de parametros totales y 3B activos, etiquetada en el Hub como `qwen4_moe`, lo que sugiere una base derivada de la familia Qwen. El checkpoint raiz en safetensors es la fusion completa de la iteracion R11 en BF16. No se detallan en la informacion disponible el numero de capas, la dimension oculta, el numero de expertos, la estrategia de enrutado, ni el volumen o composicion exactos del corpus de preentrenamiento; tampoco se especifica si hubo RLHF o DPO en la fase base.

Lo que si documenta la model card es un proceso de autoaprendizaje recursivo sobre cuatro carriles (codigo, robotica, interfaz de usuario y 3D). En cada iteracion el modelo genera soluciones, las valida con pruebas unitarias deterministas, simulacion fisica o renderizado en navegador headless, y aplica hasta dos rondas de reparacion guiadas por la retroalimentacion del verificador. Las soluciones verificadas (puntuacion igual o superior a 90 sin errores en tiempo de ejecucion) se acumulan para ajuste supervisado, las reparaciones exitosas se recogen como pares de preferencia y las reglas de ingenieria destiladas se incorporan a manuales por carril. En el corte del 28 de diciembre de 2026 el bucle llevaba 11 iteraciones, con 111 reglas (Code 26, Robotics 29, UI 43, 3D 13) y 57 ejemplos SFT mas 18 pares DPO unificados, ademas de 48 ejemplos SFT y 21 pares DPO especificos de atajos.

El enrutado Singularity v2 (version del paquete de atajos 2.1-routed-mobile) suministra tres atajos universales mas los propios de la especialidad de la tarea. En una prueba A/B sobre ocho tareas retenidas, dos por carril, la variante enrutada sube la puntuacion media de la primera ronda de 43,12 a 78,12 y reduce el consumo total de tokens de finalizacion de 79.631 a 48.552 (un 39,0% menos), con una tasa de acierto perfecto a la primera del 62,5% frente al 25,0% de la base. La evaluacion continua registra ademas un limite de salida de 32.768 tokens en UI y 3D y de 16.384 tokens en codigo y robotica.

No se mencionan en la informacion disponible tecnicas como decodificacion especulativa, atencion lineal o estado recurrente.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de un contexto servido de hasta 262.144 tokens.
- Razonamiento explicito en modo think (la model card menciona agotamiento de razonamiento con hasta 100 pasos de agente en SWE-bench Verified).
- Programacion y resolucion de tareas de ingenieria de software sobre repositorios reales.
- Matematicas y resolucion de problemas cuantitativos (MATH-500, GSM8K, AIME).
- Comprension de imagen y video mediante el pipeline image-text-to-text.
- Uso de herramientas y llamadas a funciones, con flujos agente de varios pasos.
- Generacion de interfaz de usuario y escenas 3D con requisitos especificos de UX movil: viewport tactil de 390x844, objetivos tactiles de al menos 44 px, control de desbordamiento horizontal, lienzos 3D con `touch-action: none` y soporte de orbita con un dedo y zoom con dos.
- Generacion de robots y drones con exportacion a URDF y OpenUSD, asi como scripts y escenas para NVIDIA Isaac Sim 5.1.
- Generacion de codigo para videojuegos y escenas de simulacion jugables.
- Capacidad multilingue limitada al ingles: no se declara soporte de otros idiomas.

## Casos de uso

- Resolucion automatica de incidencias sobre repositorios y pipelines de CI/CD: con un 86,20% en SWE-bench Verified (431/500, evaluacion Docker, 100 pasos de agente) el modelo es apto para agentes que localizan el fallo, parchean el codigo y verifican contra la suite de pruebas. Su contexto de 262.144 tokens permite cargar el arbol del repositorio y las trazas de error en un mismo prompt.
- Asistente de atencion al cliente multimodal: el soporte de imagen-texto-texto permite recibir capturas de pantalla o fotos de producto junto con la consulta y responder en conversaciones multi-turno de contexto largo, reduciendo el cambio de herramienta en soporte de primer nivel.
- Generacion de interfaz de usuario para aplicaciones moviles: con un limite de 32.768 tokens de salida y evaluacion automatica en viewport movil de 390x844, encaja en pipelines que generan HTML/CSS y validan que no haya desbordamiento horizontal, controles recortados ni elementos tactiles por debajo de 44 px.
- Prototipado de videojuegos y escenas de simulacion: las demos publicadas (Nitro Game Forge, Nitro Instant App Forge) indican que el modelo genera juegos jugables y escenas tridimensionales, util para preproduccion o pruebas de concepto.
- Diseno y exportacion de robots y drones: la combinacion de razonamiento de codigo, salida de 16.384 tokens en robotica y exportacion a URDF y OpenUSD permite generar modelos de robot paramétricos y sus scripts de control, posteriormente importables en motores de simulacion.
- Copiloto de NVIDIA Isaac Sim 5.1: el modelo genera escenas y scripts para ese simulador, con lo que puede automatizar la creacion de entornos de entrenamiento robotico o de pruebas fisicas.
- Analisis de imagenes y video en el borde: la vocacion edge-deployable del modelo, con cuantizacion GGUF y 388-421 tok/s de decodificacion en 32 GB de VRAM, lo hace adecuado para estaciones de trabajo locales o nodos de borde con requisitos de privacidad.
- Evaluacion de matematica y razonamiento en entornos academicos: con un 97,60% en MATH-500 y un 96,97% en GSM8K, sirve como generador de soluciones paso a paso o como sistema de referencia interna en proyectos de investigacion.

## Benchmarks y rendimiento

Los resultados son mediciones internas de RDW Labz, no envios oficiales a leaderboards. No se dispone de comparaciones homogeneas con modelos de terceros en la informacion proporcionada.

| Benchmark | Resultado |
|---|---|
| SWE-bench Verified (500 tareas completas, evaluacion Docker, run 2 con think activado y 100 pasos de agente) | 86,20% (431/500) |
| MATH-500 | 97,60% |
| GSM8K | 96,97% |
| HumanEval | 93,90% |
| IFEval (prompt-strict / instruction-strict) | 80,22% / 86,21% |
| GPQA Diamond (greedy / majority@8) | 71,21% / 81,31% |
| MMLU-Pro | 81,20% |
| MBPP | 80,20% |
| LiveCodeBench v5 | 57,50% |
| AIME 2024 | 70,00% |
| AIME 2025 | 63,33% |
| MMMU validation | 62,44% |
| Code Shootout (`hs_poke_v1`) | 67,8% (280/413) |

Rendimiento de velocidad declarado:

| Entorno | Metrica |
|---|---|
| Acelerador de borde de 32 GB de VRAM (build GGUF cuantizada) | Mediana maxima de 420,9 tok/s; 388,13 tok/s en diez ejecuciones en caliente |
| Nodo de borde de doble acelerador | Media de mas de 730 tok/s; pico de 1.918 tok/s |

Las cifras de velocidad no se midieron sobre las builds BF16 ni NVFP4. La progresion del bucle de autoaprendizaje se presenta asi:

| Iteracion | Tareas | Media ronda 0 | Media final |
|---|---:|---:|---:|
| 9 | 12 | 48,67 | 61,83 |
| 10 | 12 | 49,50 | 64,33 |
| 11 | 12 | 60,58 | 67,25 |

## Requisitos de hardware

- VRAM para inferencia: el checkpoint BF16 fusionado ocupa 105 GB, por lo que no cabe en una sola GPU de consumo. Con cuantizacion GGUF de 4 bits de los 35B totales, la huella aproximada de pesos ronda los 18-20 GB antes de cache KV, de modo que una tarjeta de 24 GB es el minimo practico para 35B a 4 bits; la model card informa de un despliegue funcionando en un acelerador de 32 GB.
- GPU recomendadas: el autor reporta uso en aceleradores de borde de 32 GB (equivalente a RTX 5090 o a una GPU de estacion de trabajo); para BF16 completo se necesita un conjunto como 2x H100 80GB o 4x A100 80GB. Con cuantizacion de 4 bits cabe en RTX 4090 (24 GB) sin excesiva cache KV, y en RTX 3090 (24 GB) de forma ajustada.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o mas con cuantizacion de 4 bits; no cabe en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF (se publican ficheros con imatrix para calibracion); vLLM o TGI para el formato safetensors, siempre que la build de Transformers empleada reconozca la arquitectura, dado que se recomienda cargar con `trust_remote_code=True`. El modelo esta marcado como `endpoints_compatible`, lo que facilita su despliegue en Hugging Face Inference Endpoints.
- Latencia y throughput estimados: 420,9 tok/s de pico mediano en GGUF sobre 32 GB de VRAM, 388,13 tok/s en diez ejecuciones en caliente, y mas de 730 tok/s de media con picos de 1.918 tok/s en un nodo de doble acelerador. No hay datos de latencia del primer token ni cifras para BF16.
- Nota: el recuento de parametros del Hub no esta verificado y la estimacion de VRAM se deriva del tamano declarado en la model card (35B-A3B) y del peso del checkpoint (105 GB en BF16), no de un calculo verificado por el autor.

## Comparativa con modelos similares

La informacion proporcionada no incluye resultados de modelos de terceros evaluados en el mismo banco, por lo que la comparativa es estructural y no de rendimiento.

| Modelo | Parametros | Activos | Contexto | Modalidades | Licencia | Estado |
|---|---|---|---|---|---|---|
| Nitro-35B-A3B-R11 | 35B (declarados) | 3B | 262.144 tokens | Texto, imagen, video | RDW Commercial 1.0 (propia, no OSI) | Publicado en safetensors y GGUF |
| Egzakta/Kvark-Sparkle-2.0-35B-A3B (base) | 35B | 3B | No disponible | No disponible | No disponible | Modelo base del que deriva |
| Alternativas MoE 30-35B con 3B activos | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de comparacion directa con alternativas como Qwen3 30B-A3B o DeepSeek-V3-lite en esta informacion; cualquier comparacion numerica seria especulativa y no se incluye.

## Limitaciones y advertencias

- Licencia propietaria: RDW Commercial 1.0 es una licencia propia con texto en el repositorio. No es una licencia abierta OSI y sus terminos de uso comercial, redistribucion o reentrenamiento deben revisarse antes de desplegar. No se detallan aqui las clausulas por no estar disponibles en la informacion suministrada.
- Solo ingles declarado: el modelo no anuncia soporte de castellano ni de otros idiomas, por lo que su calidad fuera del ingles no esta garantizada.
- Cifras no verificadas de forma independiente: todos los benchmarks son mediciones internas de RDW Labz. El resultado de 86,20% en SWE-bench Verified se obtuvo con think activado y hasta 100 pasos de agente, una configuracion de evaluacion exigente y no equivalente a inferencia de una sola pasada; el 67,8% de Code Shootout corresponde a un conjunto interno (`hs_poke_v1`).
- Recuento de parametros sin verificar en el Hub: no deben inferirse requisitos exactos de pesos o VRAM a partir de ese recuento; las estimaciones de hardware parten del tamano declarado en la model card.
- Riesgo de alucinacion en tareas abiertas: los porcentajes de LiveCodeBench v5 (57,50%) y AIME 2025 (63,33%) indican margen sustancial de error en codigo competitivo y razonamiento matematico de mayor dificultad; conviene validar con pruebas automatizadas.
- Modo de razonamiento: parte de las puntuaciones dependen del modo think y del numero de pasos de agente, lo que eleva la latencia y el consumo de tokens en produccion; el ahorro del enrutado Singularity v2 se midio antes de introducir la evaluacion movil nativa y los limites de 32k tokens de salida.
- Requisitos de memoria elevados: el checkpoint BF16 ocupa 105 GB y el repositorio 227,4 GB, lo que implica descargas largas y almacenamiento considerable; el despliegue en una sola GPU exige cuantizacion.
- Dependencias de codigo remoto: la carga con `trust_remote_code=True` implica ejecutar codigo del autor del modelo, un riesgo de cadena de suministro a evaluar antes de usarlo en entornos de produccion.
- Caveat de fecha y madurez: la documentacion se ha actualizado el 29 de diciembre de 2026, pero los resultados del bucle de autoaprendizaje corresponden a la iteracion 11 sobre conjuntos pequenos (12 tareas por iteracion, 57+48 ejemplos SFT y 18+21 pares DPO), por lo que la generalizacion fuera de los carriles evaluados no esta demostrada.
- Evaluacion de interfaz movil: el modelo se evalua con un viewport de 390x844; la model card indica que un HTML sin etiqueta de cierre de `</html>` o con elementos script sin cerrar pierde 30 puntos, lo que refleja fragilidad en salidas HTML largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RDWLabz/Nitro-35B-A3B-R11
- Licencia (texto completo): https://huggingface.co/RDWLabz/Nitro-35B-A3B-R11/blob/main/LICENSE
- Space de demostracion (chat): https://huggingface.co/spaces/RDWLabz/Nitro-35B-A3B-Demo
- Space Nitro Instant App Forge: https://huggingface.co/spaces/RDWLabz/Nitro-Instant-App-Forge
- Space Nitro Robot Studio: https://huggingface.co/spaces/RDWLabz/Nitro-Robot-Studio
- Space Nitro Isaac Sim Copilot: https://huggingface.co/spaces/RDWLabz/Nitro-Isaac-Sim-Copilot
- Space Nitro Game Forge: https://huggingface.co/spaces/RDWLabz/Nitro-Game-Forge
- Modelo base: Egzakta/Kvark-Sparkle-2.0-35B-A3B (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Paper, blog tecnico o repositorio de codigo adicional: no disponible.
