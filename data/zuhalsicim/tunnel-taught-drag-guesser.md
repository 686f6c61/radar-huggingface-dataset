# ZuhalSicim/tunnel-taught-drag-guesser

## Resumen

Tunnel-Taught drag guesser es un modelo CNN compacto desarrollado por Zuhal Sicim (usuario ZuhalSicim en Hugging Face) como parte del proyecto Tunnel-Taught, orientado a AI for Science. El modelo actua como un surrogate rapido para CFD: dado un contorno 2D de un cuerpo representado como imagen binaria de 192x64 pixeles, predice el coeficiente de arrastre (drag) que mediria el simulador Lattice-Boltzmann del tunel de viento estandar del proyecto, evitando ejecutar la simulacion completa.

Su relevancia actual reside en que combina un modelo de tan solo 36.737 parametros con un coste de inferencia casi nulo (formato ONNX, utilizable en navegador via WebGPU), y se ha entrenado especificamente con datos generados por el propio juez de practicas del proyecto. El modelo se evalua en el tablero interactivo del proyecto junto al valor medido, mostrando el error del pronostico. El proyecto global incluye ademas un pipeline de entrenamiento con GRPO y recompensas verificables sobre un simulador NVIDIA Warp, un solver D3Q19 en 3D y auditorias de seguridad (Break-In audit).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (5 bloques de conv 3x3 + ReLU + max pooling 2x2, 8/16/32/32/32 canales) + capa densa de 32 unidades + salida escalar |
| Parametros totales | 36.737 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision pura; entrada imagen fija 1x64x192) |
| Tipos de cuantizacion | No disponible (pesos exportados en ONNX y float32 little-endian) |
| Idiomas soportados | No disponible (no es modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`guesser.onnx`, `guesser.onnx.data`), PyTorch state dict (`guesser.pt`), float32 binario (`guesser.bin`), JSON de metricas (`guesser.json`) |

## Arquitectura y entrenamiento

El modelo es una red convolucional pequena que recibe una imagen binaria 192x64 (16 pixeles por diametro de carga, caja x de -3 a 9, y de -2 a 2) y predice el logaritmo del coeficiente de arrastre. La salida corresponde al juez de practicas del tunel estandar (una carga, Reynolds 100, sin limites). La inferencia se expone via ONNX con entrada `picture` [batch, 1, 64, 192] y salida `drag` [batch].

El entrenamiento parte de 7.349 contornos puntuados por el juez de practicas en Kaggle (3.000 aleatorios de la familia de formas, 3.000 bucles libres, 800 intentos del optimizador y 549 contornos distintos de los disenadores del examen); 7.068 produjeron valor de drag. Se reservo cada decimo contorno para medida (706 para seleccionar epoch) y se aprendio de 5.650. Se uso AdamW con scheduler one-cycle, 80 epochs y error cuadratico medio sobre el log del drag. No se reportan datos de RLHF/DPO en este modelo concreto; el pipeline GRPO y las recompensas verificables se describen a nivel de proyecto (entrenamiento de LFM3-1.7B sobre el simulador).

## Capacidades

- Prediccion rapida del coeficiente de arrastre de contornos 2D en el tunel estandar del proyecto (Reynolds 100, una carga, sin restricciones).
- Entrada basada en imagen binaria: facil de integrar en interfaces graficas o web (el proyecto dibuja la misma imagen en TypeScript).
- Inferencia muy ligera (36.737 parametros), adecuada en navegador via ONNX Runtime Web/WebGPU.
- Exportado a multiples formatos (ONNX, PyTorch, binario float32) para distintos entornos.
- Uso como filtro previo o surrogate en bucles de optimizacion de formas antes de invocar el simulador.
- Proporciona una estimacion calibrada con ranking fiable (correlacion de rangos 0.997 en el conjunto completo retenido).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Filtrado rapido en optimizacion de formas: dado un lote de candidatos generados por un optimizador, ordenar por drag predicho y descartar los peores antes de ejecutar la simulacion Lattice-Boltzmann, reduciendo coste computacional.
- Evaluacion interactiva en navegador: integrar el ONNX con ONNX Runtime Web para mostrar al usuario una prediccion instantanea al dibujar un contorno, antes de lanzar el calculo completo en Warp.
- Validacion en pipelines de diseno generativo: puntuar miles de bucles libres sinteticos por segundo para aplicar seleccion por elite.
- Ensenanza y demostracion de surrogate modeling: el tamano minimo (36.737 parametros) y la correlacion alta permiten ilustrar el concepto en talleres con datos reproducibles del repositorio.
- Integracion como baseline en experimentos de reward hacking: comparar contra el modelo CNN las politicas entrenadas con el juez de practicas.
- Monitorizacion de regresiones del simulador: al recalibrar el juez de practicas, usar el modelo como referencia para detectar derivas significativas en las medias de drag.
- Prototipado de un clasificador/regresor de geometrias aerodinamicas en entornos con recursos limitados (moviles, navegadores, microcontroladores).

## Benchmarks y rendimiento

Metricas sobre contornos retenidos (`guesser.json`):

| Conjunto retenido | Recuento | Error mediano | 90 % de errores por debajo | Correlacion de rangos |
|---|---|---|---|---|
| Todos, frente al juez de practicas | 712 | 2,1 % | 9,7 % | 0,997 |
| Contornos de los disenadores del examen | 53 | 1,2 % | 4,0 % | 0,979 |
| Familia de formas | 280 | 2,3 % | 9,1 % | 0,997 |
| Bucles libres | 299 | 3,5 % | 12,5 % | 0,992 |
| Intentos del optimizador | 80 | 0,6 % | 1,7 % | 0,945 |
| Frente al juez oficial, todos los tipos | 263 | 2,3 % | 8,3 % | 0,996 |

En los 263 contornos evaluados, el propio juez de practicas se desvia un 2,1 % del juez oficial (5,3 % en el peor decil), de modo que gran parte del error del modelo frente al juez oficial se explica por el juez de practicas.

Resultados adicionales del proyecto Tunnel-Taught (para contexto, no del modelo): con SFT y GRPO sobre el simulador, LFM3-1.7B alcanza un suelo de drag de 1,103 en 1,2 minutos por intento y 5,82 USD de computo pagado (frente a 1,509 con carga desnuda); sin tareas del examen, un reentrenamiento limpio reduce el drag un 26 % (mediana 1,118). En un examen 2D no contaminado, Claude Fable y Gemini 4 Neon obtienen 1,105, GPT-6.2 Astra 1,117, busqueda aleatoria 1,237, y modelos base sin ajuste LFM3-1.7B 1,523 y Qwen3.5-4B 2,021. El solver D3Q19 float64 con paredes curvas Bouzidi supera el benchmark Schäfer-Turek 3D-1Z (drag 6,243, sustentacion 0,00951) y alcanza 401 MLUPS en AMD RX 6950 XT via ZLUDA.

## Requisitos de hardware

- Inferencia en CPU: viable en cualquier dispositivo moderno; el modelo tiene 36.737 parametros y la entrada es 1x1x64x192.
- Inferencia en navegador: ONNX Runtime Web/WebGPU con WebAssembly como fallback.
- GPU recomendadas: no aplica; no se requieren GPUs dedicadas para este modelo, aunque cualquier GPU acelera el bucle de evaluacion masiva.
- Cabe en cualquier GPU consumer e integrada; tambien en moviles.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web), PyTorch con el state dict (`guesser.pt`), integracion directa en TypeScript con `guesser.bin`.
- Latencia y throughput: no disponibles explicitamente; por tamano y operaciones (5 convoluciones 3x3 de hasta 32 canales) el cuello de botella es la I/O, no el computo.
- El resto del proyecto (simulador Warp, GRPO sobre LFM3-1.7B) si requiere GPU: se menciona AMD RX 6950 XT para el solver 3D a 401 MLUPS via ZLUDA.

## Comparativa con modelos similares

No se han publicado comparativas directas contra otros surrogates de drag en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tunnel-Taught drag guesser | 36.737 | No disponible (imagen fija 192x64) | Error mediano 2,1 % vs juez de practicas, 2,3 % vs juez oficial | Apache-2.0 | ONNX, PyTorch, binario |
| Surrogates CFD genericos | No disponible | No disponible | No disponible | Variable | No disponible |
| Modelos base evaluados en el examen 2D del proyecto (LFM3-1.7B, Qwen3.5-4B) | 1,7B y 4B | No disponible | Drag mediano 1,523 y 2,021 sin ajuste; 1,118 con reentrenamiento limpio | Segun modelo | Abiertos |

## Limitaciones y advertencias

- Solo es valido para el tunel estandar del proyecto (una carga, Reynolds 100, sin limites); no extrapola a otras condiciones ni a 3D.
- Buena ordenacion global (correlacion de rangos 0,997), pero una carrera cerrada entre formas casi iguales requiere ejecutar el tunel real.
- Un pronostico no es una puntuacion: la pagina del proyecto siempre ejecuta el simulador; no reemplaza al juez oficial.
- Sesgos conocidos no documentados formalmente; la distribucion de entrenamiento procede del juez de practicas, por lo que puede heredar su desviacion respecto al juez oficial (2,1 % mediano en los 263 contornos evaluados).
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si de extrapolacion erronea sobre formas fuera de la familia de entrenamiento (bucles libres presentan mayor error mediano: 3,5 %).
- Limitaciones de contexto: la entrada esta fija a 64x192 pixeles; no admite resoluciones mayores ni condiciones de contorno adicionales.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; sin restricciones adicionales documentadas.
- Caveat de produccion: el repositorio menciona decisiones abiertas (entrada 22 de DECISIONS.md); no se garantiza calibracion prolongada tras cambios del simulador o del juez de practicas.

## Enlaces

- Hugging Face: https://huggingface.co/ZuhalSicim/tunnel-taught-drag-guesser
- Repositorio de codigo, datos y PDF del paper: https://github.com/zuhalsicim/tunnel-taught
- Tunel de viento interactivo WebGPU y tablero: https://zuhalsicimkaradavut.com/tunnel-taught/
- Archivo Zenodo: https://doi.org/10.5281/zenodo.24893080
- Paper (preprint): https://arxiv.org/abs/2612.35076
