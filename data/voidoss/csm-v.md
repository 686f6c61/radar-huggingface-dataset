# VoidOSS/CSM-V

## Resumen

CSM2A-1.5B es un modelo de lenguaje de tipo Mixture-of-Experts disperso (sparse MoE) con 1.496 millones de parametros totales y aproximadamente 307 millones activos por token, desarrollado y entrenado desde cero por Talmeez Ahmad (VoidOSS) sobre una unica GPU de consumo de 8 GB (RTX 4060 Ti). Pertenece a la segunda generacion de la arquitectura Cosmic y se distribuye bajo licencia Apache-2.0. Toda la pila (entrenamiento e inferencia) esta escrita en Rust con backend nativo de CUDA, sin PyTorch y sin atencion self-attention clasica (`Q x K^T`).

El modelo destaca por su propuesta arquitectonica poco convencional: un motor de mezcla de secuencia en streaming con Scoped Attention de doble escala temporal, un mecanismo de recall indexado directamente (`knowledge.rs`) y compactacion interna WIPE, en lugar de atencion token a token. El contexto utilizado en las pruebas de calidad es de hasta 2.560 tokens y el vocabulario es un BPE de 6.144 tokens. Su especialidad medida es la generacion de codigo Three.js y paginas HTML completas, con resultados mucho mas debiles en ingles general.

Es relevante ahora como ejemplo de entrenamiento reproducible de un MoE de 1.5B en hardware de consumo con un presupuesto de computo de aproximadamente 5,5 horas de GPU, y como referencia para quien investigue arquitecturas libres de atencion y motores de inferencia en Rust. No obstante, es un modelo de investigacion, no apto para produccion con requisitos de fiabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE sin self-attention (Cosmic streaming engine: Scoped Attention de doble escala temporal, recall indexado, compactacion WIPE) |
| Parametros totales | 1.496.097.792 |
| Parametros activos | ~307M por token (14 expertos, routing top-2) |
| Longitud de contexto | Hasta 2.560 tokens en QA |
| Tipos de cuantizacion | 4-bit Cosmic Quantization (entrenamiento) y 4-bit Cosmic Compression (`_cb4.ccosmic-cb`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (copyright 2026 Talmeez Ahmad) |
| Formato de pesos | `.ccosmic` (checkpoint completo resumible, 3,24 GB) y `.ccosmic-cb` (compresion 4-bit, 1,50 GB); tokenizador `cosmic_bpe_6144.cbpe` |

Detalles adicionales de arquitectura: 12 capas, dimension D = 1536, FFN de experto de 1792, 14 expertos con routing top-2. Memoria de entrenamiento: 3,83 GB de VRAM (cuantizacion 4-bit en expertos, momentum del optimizador en 4-bit, estado del optimizador en RAM fijada).

## Arquitectura y entrenamiento

La arquitectura es un transformer modificado que elimina la atencion `Q x K^T` clasica. En su lugar emplea el Cosmic streaming engine, que combina Scoped Attention de doble escala temporal, un mecanismo de recall indexado directamente (`knowledge.rs`) y compactacion interna WIPE. El bloque de mezcla de secuencia es un MoE disperso con 12 capas, 14 expertos y routing top-2, lo que da ~307M parametros activos sobre 1.496M totales. El motor de inferencia es un decodificador con estado de coste constante por token (Cosmic Inference Engine), documentado en `COSMIC_ENGINE.md`.

El entrenamiento se realizo integramente en una RTX 4060 Ti de 8 GB, con un total aproximado de 5,5 horas de GPU, en etapas cortas con mezcla de replay. La fase de preentrenamiento duro 60 minutos desde cero sobre historias en ingles, pasajes de FineWeb-Edu, programas Three.js verificados, codigo basico y chat. Le siguieron cinco rondas de post-entrenamiento con loss solo sobre la respuesta (answer-only loss) en ejemplos prompt/respuesta, sin modelo de recompensa ni datos de preferencia. La ultima etapa (run 7, stage 5, 30 minutos sobre `csm2a_v7e`) uso 7.000 programas Three.js verificados por ejecucion contra la libreria real `three`, grupos de contraste de tipo, pares modulo/pagina HTML, pares minimos, ejercicios y aproximadamente la mitad de replay de Python e ingles. Los tokens de atributo que deben copiarse del prompt (color, cantidad, forma, material, animacion) reciben un peso de loss mayor (`--attr-weight 4`). No se uso ningun LLM externo para generar o filtrar datos.

## Capacidades

- Generacion de codigo Three.js: area mas fuerte del modelo; en benchmark held-out de 10 prompts con combinaciones no vistas de forma y animacion, 9 respuestas contienen codigo, 8 ejecutan y 3 cumplen completamente el prompt.
- Generacion de paginas HTML completas con `<!DOCTYPE html>`, import map y module script de Three.js, con cero errores de consola en los casos probados (aunque puede errar en atributos como el numero de objetos).
- Generacion de codigo Python basico: acierta en contador de vocales y comprobador de palindromos; falla en el prompt de segundo mayor de una lista.
- Generacion de texto en ingles: capacidad debil; textos libres degradan en repeticion o incoherencia.
- Identidad: conoce que es y quien lo construyo.
- Lectura de prompt: responde con peor loss (+721%) cuando se le da el prompt equivocado en 74 ejercicios fijos, lo que indica que lee la peticion, aunque no de forma fiable.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de decodificacion con estado de coste constante por token; no se documentan vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de escenas Three.js para prototipado: el modelo produce codigo ejecutable de Three.js a partir de descripciones de formas, colores y animaciones; es util para generar borradores rapidos de escenas que luego un desarrollador revisa y ajusta, dado que 8 de 10 respuestas ejecutan en el benchmark held-out.
- Generacion de paginas HTML de demostracion: puede emitir un `index.html` completo con import map y module script que renderiza una escena Three.js sin errores de consola, adecuado para demos internas o ejemplos docentes.
- Investigacion en arquitecturas libres de atencion: el codigo fuente Rust + CUDA y las notas de diseno del motor permiten reproducir y estudiar un MoE sin `Q x K^T`, con checkpoint resumible y exportacion 4-bit para analisis de cuantizacion.
- Experimentos de entrenamiento de bajo presupuesto: sirve como referencia reproducible de entrenamiento de un MoE de 1.5B en una GPU de 8 GB con ~5,5 horas de computo, util para validar tecnicas de cuantizacion 4-bit y estado del optimizador en RAM fijada.
- Evaluacion de motores de inferencia en Rust: el Cosmic Inference Engine con coste constante por token (~150 tokens/s compartiendo GPU, ~450 tokens/s en GPU libre en una RTX 4060 Ti) es un banco de pruebas para medir throughput y latencia de decodificadores con estado.
- Generacion de utilidades Python sencillas: para tareas acotadas como contadores o comprobadores basicos en scripts internos, siempre con validacion humana, ya que falla en prompts algo mas complejos.
- Docencia sobre MoE disperso: por su tamano reducido y su documentacion de routing top-2 con 14 expertos, puede usarse para ilustrar conceptos de parametros activos frente a totales.

## Benchmarks y rendimiento

Los unicos datos publicados son evaluaciones propias del autor con los scripts de QA del repositorio, no benchmarks estandar (MMLU, HumanEval, GSM8K no estan disponibles).

| Prueba | Resultado |
|---|---|
| Three.js held-out (10 prompts, cap 1.800 tokens, temp 0.25) | 9 respuestas con codigo, 8 ejecutan, 3 cumplen completamente |
| Paginas HTML completas | Ejecutan con cero errores de consola; un caso dibujo 3 conos donde se pidieron 2 |
| Python (contador de vocales, palindromo) | Correctos |
| Python (segundo mayor de una lista) | Incorrecto |
| Lectura de prompt (74 ejercicios fijos) | +721% de loss al responder con el prompt equivocado |
| Validacion BPC (checkpoint completo) | 0,1442 |
| Validacion BPC (exportacion 4-bit `_cb4`) | 0,1474 (RMSE 0,00117 frente al completo) |

## Requisitos de hardware

- VRAM de entrenamiento documentada: 3,83 GB (cuantizacion 4-bit en expertos, momentum 4-bit, estado del optimizador en RAM fijada) en una RTX 4060 Ti de 8 GB.
- VRAM de inferencia: no disponible de forma explicita; el checkpoint completo ocupa 3,24 GB en disco y la exportacion 4-bit 1,50 GB, aunque la inferencia se ejecuta desde el `.ccosmic` completo.
- GPU recomendadas: cualquier NVIDIA con CUDA; el autor uso una RTX 4060 Ti de 8 GB. No hay datos para A100, H100 u otras.
- Cabe en GPU de consumo: si, en RTX 4060 Ti de 8 GB segun el autor.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere el motor propio Cosmic Inference Engine compilado con Rust y CUDA (`build_cosmic_gpu.bat`), sobre Windows o Linux con GPU NVIDIA.
- Latencia y throughput: ~150 tokens/s en una RTX 4060 Ti compartiendo GPU y ~450 tokens/s en GPU libre, con coste constante por token.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Como referencia estructural, un MoE de ~1.5B totales con ~300M activos es comparable en escala a modelos como Qwen1.5-MoE-A2.7B o DeepSeek-MoE-16B, pero no hay datos de rendimiento de CSM2A-1.5B frente a ellos. La comparativa se limita a los parametros:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CSM2A-1.5B | 1.496M | ~307M | 2.560 tokens | Apache-2.0 | Hugging Face + codigo Rust/CUDA |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ingles general debil: pasajes libres degradan en texto repetitivo o incoherente; los cuentos cortos son fluidos pero ignoran nombres del prompt (un "girl named Rosa" se convierte en "Lily"); preguntas como "why is the sky blue" pueden recibir respuestas sin relacion.
- Bucles de repeticion: generaciones largas pueden colapsar en repeticiones ("apple apple apple"); una penalizacion de repeticion de 1,1 oculta la mayoria de bucles y 1,2 produce texto incoherente.
- JavaScript fuera de Three.js puede devolverse como Python.
- Fiabilidad limitada en Three.js: tipos de objeto raros (nubes de particulas, picking, objetos compuestos) suelen recibir la plantilla equivocada; muchas respuestas ejecutan pero no coinciden con la geometria pedida.
- Riesgo de alucinacion alto en conocimiento general y en el seguimiento fiable de instrucciones.
- Solo ingles; sin soporte multilingue documentado.
- Licencia Apache-2.0: permite uso comercial, pero el autor advierte explicitamente que es un modelo de investigacion entrenado durante horas, no dias, y que no debe usarse para nada que requiera respuestas fiables.
- Dependencia de un motor de inferencia propio (Rust + CUDA) sin integracion con ecosistemas estandar como vLLM, llama.cpp u Ollama, lo que complica el despliegue en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/CSM-V
- Repositorio de codigo fuente: incluido en el propio repositorio de Hugging Face (`src/`, `cuda/`, `Cargo.toml`, `build.rs`, `build_cosmic_gpu.bat`)
- Notas de diseno del motor: `COSMIC_ENGINE.md` dentro del repositorio
- Paper, blog o demo adicionales: no disponible
