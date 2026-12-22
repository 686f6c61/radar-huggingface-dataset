# py-model/NemoChonk-Nano-95B-A7B-DFlash2-MLX-Q4

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2-MLX-Q4 es un modelo borrador (drafter) para decodificacion especulativa, empaquetado en formato MLX con cuantizacion mixta de 4 y 8 bits. Lo publica el usuario py-model y deriva del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, al que sirve como acelerador de inferencia en Apple Silicon. No es un modelo generativo autonomo: su funcion es proponer bloques de tokens que el modelo objetivo (trunk) verifica despues de forma exacta, de modo que la salida final es identica a la del modelo grande sin perder calidad.

El paquete ocupa 633,58 MB frente a los 1.843,45 MB del borrador en BF16 (2,91 veces menor) y contiene 921,7 millones de parametros distribuidos en 5 capas. La receta de cuantizacion mantiene en 8 bits las proyecciones con valores atipicos altos (encoder de contexto, convoluciones dinamicas y codebooks del selector) y en 4 bits el resto, lo que reduce la divergencia KL del borrador un 33,7 % respecto a una cuantizacion uniforme de 4 bits.

Su relevancia actual es practica: permite ejecutar decodificacion especulativa sobre modelos NemoChonk-Nano-95B-A7B en equipos con memoria unificada de Apple, con una verificacion 100 % sin perdida por parte del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (transformer con ventana deslizante y atencion completa) |
| Parametros totales | 921,7 M (borrador) |
| Parametros activos | no disponible |
| Longitud de contexto | ventana deslizante de 4096 en 4 capas; 1 capa de atencion completa (longitud maxima no disponible) |
| Tipos de cuantizacion | MLX affine mixta: 4 bits (gs=64), 8 bits (gs=64) y BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX), 179 tensores almacenados para 81 tensores logicos |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de 5 capas con hidden_size 3072 e intermediate_size 12288, MLP con activacion SiLU con compuerta. Usa 24 cabezas de atencion, 8 cabezas KV y head_dim 128. Cuatro de las cinco capas emplean ventana deslizante de 4096 (no_rope_layers: [4]) y una capa mantiene atencion completa. El bloque de borrador tiene tamano 16 con mask_token_id 999.

Incorpora un selector de candidatos de bajo rango bilineal (selector_rank 256, selector_top_k 32) con codebooks de predecesor y sucesor, y toma lecturas de las capas [0, 10, 19, 29, 39] del modelo objetivo en modo "block_readout". El vocabulario es de 262.144 tokens y reutiliza los pesos lm_head del modelo objetivo sin atar (untied). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion se aplica por tensor: las 35 proyecciones de atencion y MLP de las 5 capas van en 4 bits affine (gs=64); el encoder de contexto, las proyecciones de kernel de convolucion dinamica y la proyeccion oculta del selector van en 8 bits (gs=64) por sus ratios max/rms elevados (hasta 30,6); los codebooks del selector tambien en 8 bits; y los pesos RMSNorm y las bases de convolucion dinamica se mantienen en BF16 exacto.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa en bloques de 16 tokens.
- Verificacion exacta por parte del modelo objetivo: greedy argmax exacto o rechazo muestreado de Leviathan min(1, p/q).
- Rerank en GPU de candidatos con el lm_head real (greedy y latticeRerank muestreado/arbol).
- Selector de candidatos de bajo rango con paridad de codebook 100/100 top-1 frente a BF16.
- Soporte de contexto mediante ventana deslizante de 4096 en 4 capas y lectura de capas intermedias del objetivo.
- Inferencia optimizada para Apple Silicon mediante MLX y mlx-serve.
- No dispone de capacidades de vision, audio, tool calling ni agentes: es un componente de aceleracion, no un asistente.

## Casos de uso

- Aceleracion de inferencia local en Mac: integrar el borrador en mlx-serve junto al modelo objetivo NemoChonk-Nano-95B-A7B para reducir la latencia por token en generacion de texto, aprovechando que el borrador ocupa solo 633,58 MB de memoria GPU residente.
- Servicios de chat en Apple Silicon: desplegar el modelo objetivo con este borrador para atender conversaciones multi-turno con contexto de hasta 4096 tokens por ventana, manteniendo salida identica a la del modelo grande gracias a la verificacion exacta.
- Generacion de codigo en pipelines locales: acelerar la produccion de codigo en estaciones de trabajo con memoria unificada, donde el borrador propone bloques y el trunk verifica, sin alterar la distribucion de salida.
- Generacion con muestreo de alta calidad: usar la variante latticeRerank (1,529 ms frente a 4,340 ms del lm_head denso mas selector en CPU) en escenarios donde se requiere diversidad controlada y verificacion exacta.
- Evaluacion comparativa de cuantizaciones: emplear este paquete frente al hermano MLX-Q8 para medir el compromiso entre memoria (633,58 MB frente a 8 bits completos) y calidad del borrador (KL 0,06086 frente a BF16).
- Despliegue en entornos con memoria limitada: sustituir el borrador BF16 de 1.843,45 MB por este paquete de 633,58 MB para liberar 1,2 GB de memoria unificada en equipos Apple con configuraciones de 32 o 64 GB.
- Investigacion en decodificacion especulativa: servir como referencia reproducible de cuantizacion mixta por tensor con auditoria de valores atipicos y metricas de paridad de selector.

## Benchmarks y rendimiento

Medidos en Apple M5 Max con mlx-serve (ReleaseFast, 5 calentamientos y 30 ejecuciones cronometradas, mediana en ms) usando los pesos reales del borrador y el output.weight real de NemoChonk-Nano-95B-A7B-Uncensored ([262144, 3072] BF16, M=15, K=32, RK=32):

| Variante | Carga en frio | RAM GPU residente | forwardBlock (ctx 64 / 4k / 16k) | Top-1 / Top-16 / Top-32 / KL vs BF16 | RMSE oculto vs BF16 |
|---|---:|---:|---:|---|---:|
| Dense BF16 (1.843,45 MB) | 388,7 ms | 1.843,4 MB | 4,367 / 6,299 / 7,206 ms | Referencia (100 %, KL 0) | 0,00 % |
| 4 bits uniforme + codebooks 8 bits (586,00 MB) | 132,5 ms (2,93x) | 586,0 MB (3,15x) | 2,307 / 4,330 / 5,308 ms | 66,7 % / 71,3 % / 72,5 % / KL 0,09174 | 20,12 % |
| Este paquete (high-acc, 633,58 MB) | 143,7 ms (2,70x) | 633,6 MB (2,91x) | 2,555 / 4,287 / 5,537 ms | 73,3 % / 78,3 % / 76,3 % / KL 0,06086 (-33,7 %) | 16,91 % (-16,0 %) |

Resultados adicionales:

- lm_head real mas selector (M=15, K=32): 4,340 ms en denso con selector en CPU frente a 1,540 ms (2,82x) en rerank greedy en GPU y 1,529 ms (2,84x) en latticeRerank muestreado/arbol.
- Paridad del codebook del selector en 8 bits (K=32, N=100 ensayos sobre output.weight real): 100/100 (100,0 %) de acuerdo top-1 con codebooks BF16.

## Requisitos de hardware

- VRAM/RAM GPU estimada para el borrador: 633,6 MB residentes en GPU segun la medicion en Apple M5 Max (carga en frio de 143,7 ms).
- Memoria adicional necesaria para el modelo objetivo NemoChonk-Nano-95B-A7B, no incluida en el paquete.
- GPU recomendadas: Apple Silicon (M5 Max medido); no hay datos para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo Apple con memoria unificada; no se dispone de datos para RTX 4090 u otras GPU discretas.
- Opciones de despliegue: mlx-serve (medido), libreria MLX; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: forwardBlock de 2,555 ms con ctx 64, 4,287 ms con ctx 4k y 5,537 ms con ctx 16k; rerank de 1,540 ms (greedy) y 1,529 ms (latticeRerank).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (DFlash2 MLX Q4/Q8) | 921,7 M (borrador) | 4096 por ventana en 4 capas + 1 capa completa | KL 0,06086 vs BF16; Top-1 73,3 %; 633,58 MB | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| Hermano MLX-Q8 (py-model/NemoChonk-Nano-95B-A7B-DFlash2-MLX-Q8) | no disponible | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| Dense BF16 (borrador sin cuantizar) | 921,7 M (borrador) | 4096 por ventana en 4 capas + 1 capa completa | Referencia KL 0; 1.843,45 MB | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| Uniforme 4 bits + codebooks 8 bits | 921,7 M (borrador) | 4096 por ventana en 4 capas + 1 capa completa | KL 0,09174; Top-1 66,7 %; 586,00 MB | mistral-5-ecosystem-open-weight-license | variante de cuantizacion |

No se dispone de comparativas con borradores de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo mistralai/NemoChonk-Nano-95B-A7B-Preview o derivados compatibles (vocab_size 262144, hidden_size 3072) para producir texto.
- Los benchmarks son de inferencia en Apple M5 Max con mlx-serve; no hay datos de rendimiento en otras plataformas.
- La cuantizacion introduce una divergencia KL de 0,06086 frente a BF16 y un RMSE de 16,91 % en el estado oculto, aunque la verificacion del objetivo mantiene la salida exacta.
- El alcance del recuento de parametros esta sin verificar segun la informacion de Hugging Face; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Idiomas soportados no disponibles: la ficha del borrador no documenta cobertura linguistica.
- Licencia mistral-5-ecosystem-open-weight-license: revisar LICENSE.md antes de uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- La model card indica inference: false en los metadatos; el uso previsto es como componente de un pipeline de decodificacion especulativa, no como modelo independiente.
- Sesgos y riesgo de alucinacion no documentados para el borrador; dependen del modelo objetivo.
- La ventana deslizante de 4096 en 4 de las 5 capas limita el contexto efectivo del borrador; la longitud maxima con la capa de atencion completa no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/py-model/NemoChonk-Nano-95B-A7B-DFlash2-MLX-Q4
- Modelo objetivo: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hermano MLX-Q8: https://huggingface.co/py-model/NemoChonk-Nano-95B-A7B-DFlash2-MLX-Q8
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
