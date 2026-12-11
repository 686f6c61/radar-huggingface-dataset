# ProCreations/nadir

## Resumen

Nadir es un modelo pequeno de vision por computador disenado para una tarea muy concreta: convertir sitios web claros en un modo oscuro legible y esteticamente cuidado, en lugar de aplicar un simple filtro de inversion. Lo desarrolla ProCreations y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que ejecuta integramente en el navegador mediante `onnxruntime-web` (WASM), sin necesidad de servidor, y se acompana de una extension de Chromium de codigo abierto.

La version 4.0.0 (10 de diciembre de 2026) escala el modelo a 13,66 millones de parametros mediante una arquitectura desacoplada: una red de grafo de pagina (`NadirNetV4`, 10,93 M) y una red de grafo de elemento de doble flujo (`ElemNetV4`, 2,73 M). El modelo opera sobre caracteristicas de imagen extraidas de capturas de la pagina y sobre recortes RGBA de elementos individuales, y decide para cada elemento entre cinco tratamientos: `keep`, `invert`, `adapt`, `remove` y `scrim`.

El modelo no es un LLM ni un modelo generativo de texto: es un clasificador de tratamiento visual por elemento. Su interes para desarrolladores e investigadores esta en el pipeline de destilacion (SigLIP-2), la cuantizacion GPTQ int8 por canal y la mineria de fallos sobre renders reales de Chromium, que lo convierten en un caso practico de destilacion de conocimiento aplicada a una tarea de accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoupled: NadirNetV4 (grafo de pagina, CNN depthwise-separable + transformer, d=320, 10 capas) + ElemNetV4 (dual-stream CNN residual + MLP, d=512) |
| Parametros totales | 13.657.092 (10,93 M NadirNetV4 + 2,73 M ElemNetV4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo visual por elemento, no secuencial); usa recortes de contexto local de 64x64x3 |
| Tipos de cuantizacion | GPTQ int8 por canal (100% cobertura); pesos fp32 e int8 |
| Idiomas soportados | no disponible (el modelo opera sobre senales visuales, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`nadir-int8.onnx`, `nadir-elem-int8.onnx`), safetensors en el repo |

## Arquitectura y entrenamiento

Nadir v4.0.0 combina dos submodelos. `NadirNetV4` (10,93 M parametros) procesa el grafo de la pagina: usa `d=320`, 10 capas, 8 cabezas, `ff=3`, una CNN depthwise-separable de miniatura de 32x32 y 52 caracteristicas de imagen (incluyendo `topL`, `centerL`, `p90L`, `satShare`, `darkTextChars`, `edgeContrast` y `hasCtxPatch`). Se entrena con supervision auxiliar `ctx_aux`, contraste multi-superficie con composicion alfa y preservacion de elevacion con signo. `ElemNetV4` (2,73 M) procesa cada elemento: dos flujos CNN residuales depthwise-separable sobre recortes de 64x64x4 (RGBA) y 64x64x3 (contexto local), con `elem_dim=256` y `ctx_dim=160`, un MLP residual de 3 bloques con `d=512`, una cabeza de tratamiento de 5 vias y una cabeza de rol de 9 vias. El flujo de contexto se entrena con 45% de dropout para que los elementos fuera de pantalla o en pestanas de fondo sigan clasificandose sin captura.

El entrenamiento usa destilacion coseno de caracteristicas de SigLIP-2 (`google/siglip2-so400m-patch16-256`) mediante un proyector solo de entrenamiento (coste cero en inferencia), con entropia cruzada suave enmascarada de 4 y 5 vias. El dataset `ds_v4.pkl` contiene 26.660 paginas de entrenamiento de 14.484 dominios (4.644 juicios de Claude Sonnet 5.5, 10.456 de DeepSeek-V4.1-Flash, 3.442 de Vega Qwen4-35B, 4.762 de Claude Haiku 5.5 y 3.356 temas oscuros nativos), mas 390 de `val_cal` y 466 de `val_eval`, sin solapamiento de dominio. Incluye 4.442 paginas de fallos priorizados (1,6x de peso), entre ellas 3.183 fallos reales de Nadir v3.0.0 minados sobre 4.464 renders de Chromium. En total, 286.335 elementos etiquetados (108.013 de 5 vias con 7.086 ejemplos de `scrim` y 178.322 juicios de 4 vias), de los cuales 118.188 incluyen recortes de contexto.

## Capacidades

- Clasificacion de tratamiento visual por elemento web en cinco clases: `keep`, `invert`, `adapt`, `remove` y `scrim`.
- Prediccion de rol de elemento en 9 vias (cabecera, texto, imagen, CTA, etc.).
- Tratamiento `scrim` para imagenes hero y videos brillantes con texto superpuesto, manteniendo legibilidad.
- Procesamiento de 52 caracteristicas de imagen por pagina y recortes de contexto local de 64x64x3.
- Funcionamiento sin captura de pantalla para elementos fuera de pantalla o en pestanas de fondo (contexto con dropout).
- Inferencia 100% en el navegador con `onnxruntime-web` (WASM).
- Extension de Chromium lista para cargar, con correcciones de fiabilidad multi-pestana (`offscreen.js`, mutex de sesion WASM, fallback de `rAF` en pestanas de fondo).
- No soporta tool calling, function calling, agentes ni generacion de texto: es un modelo visual de clasificacion.

## Casos de uso

- Modo oscuro automatico en navegador: la extension aplica el tratamiento por elemento sobre cada pagina visitada, usando el modelo ONNX en WASM sin enviar datos a servidores.
- Accesibilidad visual: mejora el contraste de texto sobre imagenes hero mediante `scrim`, reduciendo violaciones de contraste (-19% en `val_eval` no tocado) para usuarios con sensibilidad a la luz.
- Extensiones de productividad y lectura: integracion del modelo en extensiones que necesiten adaptar la paleta de paginas sin romper marcas, logotipos ni ilustraciones.
- Preservacion de identidad de marca: mantiene wordmarks, CTA y logotipos de clientes intactos (demostrado en fly.io, Vanta, Bubble, Atera y usembassy.gov) mientras oscurece el resto.
- Procesamiento en entornos con restricciones de privacidad: al ejecutarse en local, es apto para intranets, entornos sanitarios o financieros donde no se permite enviar capturas a la nube.
- Investigacion en destilacion visual: el pipeline SigLIP-2 + GPTQ int8 sirve como referencia para comprimir clasificadores visuales con perdida minima (99,97% de acuerdo de decision con fp32).
- Pruebas de regresion de temas oscuros: el modelo puede usarse como oraculo para detectar paginas mal adaptadas en pipelines de QA de accesibilidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo de decision int8 vs fp32 (elementos) | 99,97% sobre 3.703 elementos no tocados |
| Acuerdo 5 vias int8 vs fp32 | 100,00% (705/705) |
| `ok_int8` vs `ok_fp32` | 92,82% vs 92,79% |
| `dE_vs_fp32` (NadirNetV4) | 0,000211 |
| `dE_max` | 0,0681 |
| `ctx_max_abs` | 0,0011 |
| Calibracion `val_cal` | T = 1,101, `ece5` = 0,0205 |
| Recall / precision en heroes `scrim` no tocados | 85,3% / 81,3% |
| Violacion de contraste (val_eval) | -19% |
| Preservacion de elevacion con signo | -20% |
| Visibilidad de bordes | -45% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el payload ONNX int8 combinado es de 16,88 MB, por lo que cabe en memoria de cualquier dispositivo.
- GPU recomendadas: ninguna imprescindible; la inferencia se ejecuta por CPU via WASM en el navegador.
- Cabe en GPU de consumo: si, en cualquier GPU integrada o dedicada, e incluso en moviles y navegadores de gama baja.
- Opciones de despliegue: `onnxruntime-web` (WASM) en navegador, `onnxruntime` en Python/C++ para servidor, extension de Chromium incluida (`nadir-extension.zip`).
- Latencia y throughput: no disponibles de forma numerica; el modelo esta optimizado para ejecucion por elemento en tiempo real dentro de la extension.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nadir v4.0.0 | 13,66 M | no aplica | Modo oscuro por elemento en navegador | Apache 2.0 | ONNX + extension Chromium |
| Dark Reader | no disponible (basado en reglas) | no aplica | Modo oscuro por reglas CSS | MIT (proyecto separado) | Extension de navegador |
| Modelos de clasificacion visual genericos (p. ej. SigLIP-2) | 400 M+ | no aplica | Vision-lenguaje general | Apache 2.0 | Hugging Face |

Nadir se diferencia de Dark Reader en que usa un modelo aprendido por elemento en lugar de reglas CSS, y de clasificadores visuales genericos en que esta especializado en la tarea de tratamiento de modo oscuro con solo 13,66 M de parametros. No se dispone de comparativas cuantitativas publicadas frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no genera texto ni razona; cualquier uso fuera de la clasificacion visual de elementos web no esta soportado.
- Sesgos de dominio: entrenado sobre 14.484 dominios, mayoritariamente SaaS, AI y Framer; puede degradarse en sitios con disenos muy distintos (juegos, dashboards densos, canvas).
- Riesgo de clasificacion erronea en elementos con contexto ambiguo, especialmente sin recorte de contexto disponible.
- El tratamiento `scrim` tiene recall del 85,3% y precision del 81,3% en heroes no tocados, por lo que existen falsos negativos y positivos.
- Idiomas no documentados; el modelo opera sobre senales visuales, pero el texto renderizado puede influir en caracteristicas como `darkTextChars`.
- Licencia Apache 2.0 permite uso comercial, pero la extension y el codigo de runtime deben verificarse por separado en el repositorio de GitHub.
- La cuantizacion int8 introduce una desviacion minima (`dE_max` = 0,0681) que puede afectar a casos limite.
- Dependencia de la calidad de la captura y del renderizado del navegador; diferencias entre motores pueden alterar las caracteristicas de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/ProCreations/nadir
- Repositorio de la extension: https://github.com/SSHdotCodes/nadir
- Script de render de comparativas: https://huggingface.co/ProCreations/nadir/blob/main/training/ext_render.py
- Modelo SigLIP-2 usado para destilacion: https://huggingface.co/google/siglip2-so400m-patch16-256
- Demos de comparacion (fly.io, Vanta, Bubble, Atera, usembassy.gov): https://huggingface.co/ProCreations/nadir/tree/main/demos
