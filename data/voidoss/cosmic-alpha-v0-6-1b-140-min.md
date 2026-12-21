# VoidOSS/Cosmic-Alpha-v0.6-1B-140-min

## Resumen

Cosmic Alpha v0.6 (checkpoint `140-min`) es un modelo de lenguaje de tipo Sparse Mixture-of-Experts (MoE) de aproximadamente 980,63 millones de parametros totales, desarrollado por VoidOSS (autor: Talmeez Ahmad) y publicado bajo licencia Apache 2.0. Se trata de un modelo entrenado desde cero en Rust puro y CUDA nativo, sin usar PyTorch ni destilacion, con un presupuesto de entrenamiento de 140 minutos sobre una unica GPU de consumo RTX 4060 Ti de 8 GB.

Su principal singularidad es la arquitectura `Cosmic v0.6`, que sustituye la atencion transformer clasica (`Q × K^T`) por un esquema de atencion con ambito dual y un contexto de rejilla 2D aprendido, junto con un modulo de recuperacion denominado `knowledge.rs`. El modelo activa 320,03 millones de parametros por token (Top-2 sobre 8 expertos SwiGLU por capa) y emplea un tokenizador BPE propio de 6.144 entradas.

Es relevante por su enfoque de entrenamiento de bajo coste (0 USD en cloud, 4,78 GB de VRAM en entrenamiento) y por su compresion sin perdida a 4 bits (935,20 MB frente a 1.870,41 MB en BF16). El checkpoint se distribuye como codigo fuente Rust/CUDA y pesos en formato propietario `CSM6`/`ccosmic-cb`, no como safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmic v0.6 (Sparse MoE 8E/Top-2, L=16, D=1280, F_exp=1792, KN_D=128) |
| Parametros totales | 980.631.040 (980,63M, aprox. 1B) |
| Parametros activos | 320,03M por token (Top-2 de 8 expertos SwiGLU por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresion propietaria 4-bit Block-64 (Cosmic Compression); pesos BF16 en checkpoint completo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario: `.ccosmic-cb` (4-bit comprimido, 935,20 MB) y `.ccosmic` (checkpoint CSM6 BF16, 2,86 GB); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo implementa la arquitectura `Cosmic v0.6`, descrita por el autor como una arquitectura de secuencia en streaming con atencion de ambito dual (`Scoped Attention`), un contexto de rejilla 2D aprendido y un bus de recuperacion (`knowledge.rs`). No utiliza atencion transformer clasica `Q × K^T`. Cada capa contiene 8 expertos SwiGLU de los que se activan los 2 mas relevantes por token. La causalidad estricta se verifica con `past_diff = 0,00e+00` (sin fuga de tokens futuros a nivel de bit). El tokenizador es un BPE propio de Rust con 6.144 entradas (`cosmic_bpe_6144.cbpe`).

El entrenamiento se realizo desde cero durante 140 minutos (2h 20m) en una RTX 4060 Ti de 8 GB, con 2.348 pasos acumulados y aproximadamente 38,5 millones de tokens BPE, sin destilacion ni uso de FineWeb-Edu. El optimizador es `Cosmic Optimizer v4` con acumulacion de gradientes de VRAM cero. El BPC de validacion final es 0,6348, sin picos en las fases 2, 3A y 3B. La compresion 4-bit propietaria reduce el checkpoint a 935,20 MB (2,00x menor que BF16), con RMSE de 0,00135 y un BPC en recarga en vivo de 0,6372 (delta de +0,0024).

## Capacidades

- Generacion de texto en ingles con identidad integrada: se presenta como Cosmic Alpha v0.6.
- Generacion de codigo Python y JavaScript funcional (por ejemplo, `reverse_string`, `is_palindrome`, `remove_duplicates`, `sumArray`, `removeEvens`).
- Razonamiento explicito mediante etiquetas think en las respuestas de codigo.
- Generacion de graficos 3D con Three.js: respeta formas y colores hexadecimales exactos (`BoxGeometry(1.5, 1.5, 1.5)`, cian `0x00e5ff`, `OrbitControls`, `PCFSoftShadowMap`, imports de modulo ES).
- Depuracion de iluminacion PBR y correccion de errores en codigo Three.js.
- Razonamiento logico con ordenaciones transitivas multi-entidad (por ejemplo, `Noah > Kate > Sam` implica `Noah is the tallest`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de codigo Python y JavaScript en entornos educativos o prototipos: el modelo produce funciones tipadas y ejecutables con razonamiento think, adecuado para asistencia de programacion basica en ingles.
- Creacion de escenas Three.js y depuracion de iluminacion PBR: el modelo respeta parametros geometricos y colores exactos, util para generar demos web 3D y corregir errores de renderizado.
- Razonamiento logico estructurado en tareas de comparacion transitiva: util para validar cadenas de ordenaciones o jerarquias simples en pipelines de datos.
- Experimentacion en investigacion sobre arquitecturas sin atencion clasica: el codigo Rust/CUDA completo permite reproducir y modificar el entrenamiento en una GPU de consumo de 8 GB.
- Despliegue en entornos de muy baja VRAM: el checkpoint 4-bit de 935,20 MB cabe en GPUs de consumo modestas, adecuado para pruebas locales de inferencia en Windows con CUDA.
- Evaluacion de tecnicas de compresion de pesos: la compresion 4-bit Block-64 con delta de BPC de +0,0024 sirve como referencia para estudiar cuantizacion sin perdida en modelos MoE pequenos.
- Prototipado de asistentes de codigo en ingles para tareas acotadas (funciones de utilidad, scripts de arrays), siempre con supervision humana por las limitaciones aritmeticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento proporcionados por el autor son:

| Metrica | Valor |
|---|---|
| BPC de validacion final | 0,6348 |
| BPC tras recarga 4-bit | 0,6372 (delta +0,0024) |
| Throughput de entrenamiento | 4.656 tok/s (10.091 chars/s) |
| VRAM de entrenamiento | 4,78 GB (4.898,5 MB) en RTX 4060 Ti 8 GB |
| Tokens BPE vistos | aprox. 38,5M |
| Pasos acumulados | 2.348 |

## Requisitos de hardware

- VRAM de entrenamiento verificada: 4,78 GB en una RTX 4060 Ti de 8 GB, sin offload a CPU.
- VRAM de inferencia estimada: no disponible de forma explicita; el checkpoint 4-bit ocupa 935,20 MB en disco y el checkpoint BF16 completo 2,86 GB, por lo que la inferencia cabe previsiblemente en GPUs de consumo de 8 GB o menos.
- GPU recomendadas: RTX 4060 Ti 8 GB (verificada para entrenamiento); no se especifican otras.
- Cabe en GPU de consumo: si, segun los datos del autor (RTX 4060 Ti 8 GB).
- Opciones de despliegue: binario Rust propio (`cosmic.exe`) con flags `--gpu --bpe --vocab 6144 --preset 300m --experts 8 --top-k 2 --resume`; compilacion con `build_cosmic_gpu.bat` y `cargo build --release --features gpu`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponibles (solo se reporta throughput de entrenamiento de 4.656 tok/s).
- Plataforma: Windows + CUDA.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se incluye una comparativa basica con modelos MoE de tamano similar, marcando los campos no disponibles:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Cosmic Alpha v0.6 1B (140-min) | 980,63M | 320,03M | no disponible | Apache 2.0 | `.ccosmic-cb` / `.ccosmic` |
| Alternativas MoE de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Limitaciones y advertencias

- Entrenado con solo aproximadamente 38,5 millones de tokens BPE, muy por debajo de los modelos de produccion; el propio autor reconoce que la aritmetica multi-digito no vista puede derivar.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Longitud de contexto no especificada, lo que impide planificar tareas de contexto largo.
- Formato de pesos propietario (`.ccosmic` / `.ccosmic-cb`): no es compatible con ecosistemas estandar como safetensors, GGUF, vLLM o llama.cpp, lo que limita su integracion en produccion.
- Requiere compilacion propia en Rust + CUDA y plataforma Windows; no hay paquetes de despliegue estandar.
- Modelo en estado alpha (v0.6) y checkpoint etiquetado como Legacy; el autor lo presenta como limitacion honesta de alpha.
- Riesgo de alucinacion en tareas fuera del dominio de codigo y logica simple, dado el bajo volumen de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de contexto documentado desaconseja su uso en produccion sin evaluacion previa.
- No hay datos de sesgos conocidos publicados.
- Soporte de tool calling, agentes y razonamiento multi-paso no documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B-140-min
- Checkpoint anterior de 90 minutos: https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B
- Repositorio GitHub: https://github.com/TerminalDev-1/Cosmic
