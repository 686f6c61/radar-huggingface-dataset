# Qun1023/Qwen3-TTS-12Hz-1.7B-RVQ-offsets

## Resumen

Qwen3-TTS-12Hz-1.7B-RVQ-offsets es un conjunto de pesos drafter para decodificación especulativa del bucle interno `CodePredictor` del modelo de texto a voz Qwen/Qwen3-TTS-12Hz-1.7B-Base. Lo publica el usuario Qun1023 y sigue el articulo arXiv 2609.37007 (RVQ Position Aware Speculative Decoding for On Device Text to Speech, Argmax Inc.). El objetivo es acelerar la generacion de tokens de codec RVQ en TTS sobre dispositivo, manteniendo intacta la distribucion de salida.

La relevancia del repositorio no esta en los pesos en si, sino en las mediciones que lo acompanan. El autor documenta que los drafters por si solos aportan un +6.4% sobre una linea base sin entrenamiento, y que el metodo depende criticamente de la estructura de arbol disperso y de que la ronda especulativa completa quepa en un grafo CUDA. La model card incluye una correccion posterior (2026-11-20) que reconoce que las cifras de arbol originales eran con perdida y publica nuevas mediciones exactas.

El resultado final es negativo desde el punto de vista de despliegue: la cascada exacta capturada en grafo CUDA mide 0.39x respecto a la linea base grafica, es decir, es mas lenta. El techo aritmetico con todas las fusiones aplicadas queda en 1.0-1.1x (breakeven), bloqueado por el coste estructural del token residual en aproximadamente el 83% de las rondas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafters sobre CodePredictor de Qwen3-TTS (transformer TTS con codec RVQ); cabezas LM congeladas mas offsets entrenados |
| Parametros totales | 3.072 (receta paper y shared bias) / 199.680 (low-rank r=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (.pt) mas JSON de arboles y parche Triton (.patch) |

## Arquitectura y entrenamiento

Los drafters se aplican como `lm_head[i+j](f(H_i))`, donde `H_i` es el hidden post-final-norm del CodePredictor que alimenta `lm_head[i]`. El backbone, las 15 tablas de embedding por posicion y las 15 cabezas LM permanecen congelados; solo se entrenan los offsets. Se publican tres variantes: `offsets_b1_paper_recipe.pt` (3.072 parametros, bias compartido por profundidad, objetivo de entropia cruzada, K=3), `offsets_c1_shared_bias.pt` (misma forma, objetivo de aceptacion) y `offsets_c3_lowrank_r32.pt` (199.680 parametros, `A_j·H + b_j` con `A_j` de rango bajo 32, la mejor variante).

La verificacion usa una regla de cascada exacta: candidatos deterministas ordenados con remuestreo residual, lo que preserva la distribucion objetivo. Se valido el convenio de indices antes del entrenamiento: `argmax(lm_head[i](H_i)) == c_{i+1}` con cero discrepancias sobre 2x95 frames x 15 cabezas, y reconstruccion teacher-forced del input de 16 tokens con coseno ≥ 0.9994. Se incluyen arboles dispersos greedy en presupuestos de 7/14/20/31/47/63 nodos y una mascara de atencion Triton para la ruta del predictor de SGLang-Omni.

## Capacidades

- Decodificacion especulativa del bucle CodePredictor de Qwen3-TTS 12Hz 1.7B, con arboles dispersos de 7 a 63 nodos.
- Generacion de tokens de codec RVQ por posicion (16 codigos por frame) con distribucion de salida identica a la del modelo base.
- Verificacion exacta mediante cascada determinista con remuestreo residual.
- Integracion con SGLang-Omni mediante parche de mascara de atencion dispersa en Triton.
- Captura en grafo CUDA de la ronda especulativa completa.
- No soporta tool calling, agentes, vision ni audio de entrada; es un componente auxiliar de inferencia, no un modelo autonomo.

## Casos de uso

- Aceleracion de TTS en dispositivo: el drafter se acoplaria al CodePredictor de Qwen3-TTS para reducir el numero de pasos por frame en hardware con grafo CUDA disponible, aunque las mediciones actuales indican que no compensa a la fuerza del drafter actual.
- Investigacion en decodificacion especulativa: el repositorio sirve como banco de pruebas reproducible para comparar esquemas con perdida frente a esquemas exactos sobre codecs RVQ.
- Estudio de reglas de verificacion: la cascada determinista con remuestreo residual es un ejemplo implementado y verificado (200 marginales aleatorias, 8000 comprobaciones de emision frente a q) que puede reutilizarse en otros modelos autorregresivos.
- Evaluacion de arboles dispersos: los JSON de arboles en varios presupuestos de nodos permiten medir aceptacion por nivel y longitud aceptada por paso en cargas reales.
- Optimizacion de kernels: el parche Triton de mascara de atencion dispersa se puede integrar en SGLang-Omni para experimentar con atencion sobre arboles.
- Analisis de coste estructural: util para cuantificar cuando el token residual de una verificacion sin perdida hace inviable la aceleracion en produccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mejor longitud aceptada con perdida (arbol, limite superior) | 3.041 toks/step (sustituida) |
| Mejor longitud aceptada exacta sin perdida | 2.461 toks/step (N=31) / 2.332 (N=14) |
| Exacto a nivel de frame en modo eager | 2.504 (N=31) / 2.439 (N=14), 16 codigos/frame |
| Cadena sin arbol (m=1) | 1.861 toks/step, exacta pero no viable |
| Linea base sin entrenamiento (reuso ingenuo de cabezas) | 2.940 toks/step en N=31 (con perdida); el entrenamiento aporta ~6.4% |
| Medicion final con grafo CUDA (cascada exacta) | 0.39x frente a linea base grafica (0.397 / 0.391 / 0.390) |
| Techo aritmetico totalmente fusionado (exacto) | ~1.0-1.1x (breakeven) |
| Inflacion de la cascada exacta frente a la esquema con perdida | +2% (N=7), +13% (N=14), +17% (N=20), +19% (N=31) |
| Linea base grafica | ~2.37 ms/frame |
| Bloqueo | forward del token residual en ~83% de las rondas |

## Requisitos de hardware

- VRAM estimada: no disponible; los drafters anaden menos de 0.2M parametros al modelo base de 1.7B.
- GPU recomendadas: el metodo requiere captura en grafo CUDA y kernels Triton, por lo que se orienta a GPU NVIDIA (A100, H100 y familia RTX con soporte CUDA moderno); no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; el articulo se orienta a dispositivo, pero la medicion publicada es negativa en rendimiento.
- Despliegue: SGLang-Omni con el parche `tree_mask.patch`; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia: linea base grafica ~2.37 ms/frame; la cascada exacta mide 0.39x (mas lenta). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-RVQ-offsets | 3.072 / 199.680 (drafters) | no disponible | Decodificacion especulativa sobre CodePredictor | apache-2.0 | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1.7B | no disponible | TTS autorregresivo con codec RVQ | no disponible | Hugging Face |
| Esquema SpecInfer estocastico multi-draw | no disponible | no disponible | Verificacion estocastica multi-candidato | no disponible | Referencia en la model card (2.13-2.36 toks/step, peor) |

## Limitaciones y advertencias

- Las cifras de aceptacion con arbol originales eran con perdida y no reproducen la distribucion objetivo; solo la cadena (m=1) y la cascada exacta son sin perdida.
- El rendimiento final es peor que la linea base: 0.39x con grafo CUDA, con techo de breakeven en 1.0-1.1x; el autor recomienda no desplegar (No-Go) con la fuerza actual del drafter.
- El token residual requiere un forward propio en aproximadamente el 83% de las rondas, coste estructural de la verificacion sin perdida.
- Requiere captura en grafo CUDA y kernels Triton especificos; no es portable a otros runtimes sin trabajo adicional.
- No es un modelo de TTS autonomo: necesita el modelo base Qwen3-TTS 12Hz 1.7B y su CodePredictor.
- Idiomas soportados no documentados; hereda los del modelo base, no verificados aqui.
- Sin datos de sesgos ni de tasas de alucinacion; al ser un componente de decodificacion, el riesgo recae en el modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Qun1023/Qwen3-TTS-12Hz-1.7B-RVQ-offsets
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Paper: arXiv 2609.37007 (RVQ Position Aware Speculative Decoding for On Device Text to Speech, Argmax Inc.)
- SGLang-Omni: no disponible (enlace no incluido en la informacion proporcionada)
