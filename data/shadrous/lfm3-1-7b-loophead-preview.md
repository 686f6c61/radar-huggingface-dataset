# Shadrous/LFM3-1.7B-LoopHead-Preview

## Resumen

LFM3-1.7B-LoopHead-Preview es un adaptador de tipo Loop Head desarrollado por el usuario Shadrous sobre el modelo base LiquidAI/LFM3-1.7B. Se trata de un adaptador LoRA de rango 8 con 6,22 millones de parametros en FP16 (12,4 MB) que se inserta en las capas intermedias del backbone congelado (capas 8 a 15) para permitir un bucle iterativo de razonamiento latente en tiempo de inferencia. El objetivo es aumentar la capacidad de razonamiento de modelos pequenos sin incrementar practicamente el consumo de VRAM, a cambio de un mayor coste de computo en inferencia.

La propuesta tecnica se apoya en tres piezas: el bucle sobre capas congeladas con atencion global y ventana deslizante, modulos LoRA condicionados por el paso del bucle que solo se activan a partir de la segunda iteracion, y una compuerta selectiva inspirada en LoopUS que ancla cada iteracion al estado de la capa de preludio. El autor reporta mejoras de hasta 20 puntos en GSM8K respecto al modelo base y de 12 puntos respecto a un LoRA de tamano equivalente, con un incremento de VRAM de apenas 8,9 MB en configuracion K=2.

El modelo es relevante ahora porque explora una via poco comun para mejorar el razonamiento en modelos pequenos: en lugar de aumentar parametros o contexto, reutiliza capas existentes mediante bucles latentes con coste de memoria casi nulo. El repositorio es una preview, sin descargas ni likes en el momento de la consulta, y la model card incluye un benchmark controlado frente a un LoRA de tamano equivalente entrenado con los mismos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (adaptador Loop Head sobre LFM3-1.7B, backbone hibrido conv/atencion) |
| Parametros totales | 6,22 M (adaptador); backbone base LiquidAI/LFM3-1.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en FP16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del adaptador | 12,4 MB (6,22 M parametros, FP16) |
| Capas afectadas | 8 a 15 del backbone (bucle); preludio 0-7 y coda 16-23 congelados |
| Configuraciones de bucle | K=1 (identidad), K=2 (recomendada), K=3, K=4 (modo profundo) |
| Dataset de entrenamiento | MetaMathQA, ai2_arc, python_code_instructions_18k_alpaca, smoltalk |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B tiene 24 capas organizadas en un motivo hibrido repetido de cuatro capas: convolucion corta, atencion deslizante, convolucion corta y atencion completa. El adaptador congela todo el backbone y define un nucleo de bucle sobre las capas 8 a 15, que contienen dos capas de atencion completa, dos de atencion deslizante y cuatro de convolucion corta. En cada iteracion del bucle se aplica un LoRA de rango 8 condicionado por el paso (`step_mod[t]`) que solo se activa para t mayor o igual que 2, de modo que la configuracion K=1 es bit-exacta respecto al modelo base (diferencia maxima reportada de 0,00e+00).

La fusion residual entre iteraciones se realiza como `h_t = h_{t-1} + out_scale[t] * RMSNorm(h_core - h_{t-1})`, con una compuerta selectiva de estilo Mamba (LoopUS, arXiv:2605.11011) que ancla cada bucle al estado de la capa de preludio (`h_prelude`). El entrenamiento se hizo sobre 4.000 muestras de chat multdominio de MetaMathQA, ai2_arc, python_code_instructions_18k_alpaca y smoltalk, con semilla, orden de datos, optimizador y planificacion identicos a los del LoRA de control, y un anclaje KL de 0,05 entre la distribucion del modelo base y la del bucle para preservar la fluidez. El autor documenta ablaciones: un cabezal SwiGLU post-backbone de 6,8 M parametros redujo la entropia cruzada en modo profesor (1,66 a 0,96) pero obtuvo 0 de 32 en generacion real, lo que motivo el diseno de bucle sobre capas intermedias con atencion global.

## Capacidades

- Generacion de texto y razonamiento multi-paso con bucle latente configurable en profundidad (K=1 a K=4).
- Razonamiento matematico: mejoras medidas en GSM8K con K=2 y K=4.
- Razonamiento cientifico de opcion multiple: ARC-Easy y ARC-Challenge.
- Generacion de codigo: el adaptador se entrena con python_code_instructions_18k_alpaca.
- Conversacion multi-turno: datos de smoltalk en el entrenamiento.
- Modo de razonamiento latente que sustituye el razonamiento verbalizado extenso (etiquetas think) por iteraciones internas, con menor tiempo total en problemas de matematicas segun el autor.
- Identidad bit-exacta en K=1: el adaptador no altera el comportamiento del modelo base si no se activan bucles.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Razonamiento matematico en local: con K=2 o K=4 el adaptador mejora GSM8K de 52% a 68-72% sobre un backbone de 1,7 B, adecuado para asistentes de resolucion de problemas en entornos con VRAM limitada (por ejemplo, una T4).
- Tutoria educativa de matematicas y ciencias: el bucle latente reduce el razonamiento verbalizado y el tiempo total por problema (276 s en K=2 frente a 507 s del base en 25 problemas de GSM8K), lo que encaja en interfaces interactivas.
- Evaluacion de tecnicas de test-time compute: sirve como banco de pruebas reproducible para investigar bucles latentes frente a LoRA de tamano equivalente, con benchmark controlado incluido.
- Asistentes de codigo ligero: el entrenamiento con instrucciones de Python permite usarlo en autocompletado o explicacion de fragmentos en IDE, con el coste de memoria de un adaptador de 12,4 MB.
- Despliegue en hardware de consumo: el adaptador anade solo 8,9-10,5 MB de VRAM pico, por lo que puede acompanar al modelo base en GPUs de gama media sin cambiar el plan de memoria.
- Investigacion en arquitecturas looped: la implementacion con compuerta selectiva y anclaje KL es un punto de partida para experimentar con profundidad adaptativa en tiempo de inferencia.
- Clasificacion y respuesta a preguntas de ciencia basica: ARC-Easy alcanza 90,5% en K=4, util para filtros o cuestionarios automatizados.

## Benchmarks y rendimiento

Resultados reportados por el autor en NVIDIA T4, backbone congelado en FP16, mismos 4.000 ejemplos de entrenamiento para todos los adaptadores:

| Modelo | Parametros extra | Capas efectivas | VRAM pico (128 tok) | Latencia fwd (128 tok) | GSM8K Pass@1 (25q) | ARC-Easy (200q) | ARC-Challenge (200q) |
|---|---|---|---|---|---|---|---|
| Base LFM3-1.7B (K=1) | 0 | 24 | 3.722,7 MB | 42,3 ms (1,00x) | 52,0% | 82,0% | 64,5% |
| LoRA control r=20 (K=1) | 6,31 M | 24 | no disponible | no disponible | 60,0% | 89,5% | 71,0% |
| LoopHead-Preview (K=1) | 6,22 M | 24 | 3.722,7 MB | 42,3 ms (1,00x) | 52,0% (bit-exacto) | 82,0% (bit-exacto) | 64,5% (bit-exacto) |
| LoopHead-Preview (K=2) | 6,22 M | 32 | 3.731,6 MB (+8,9 MB) | 64,3 ms (1,52x) | 68,0% | 87,5% | 71,0% |
| LoopHead-Preview (K=3) | 6,22 M | 40 | 3.732,7 MB (+10,0 MB) | 86,1 ms (2,04x) | 64,0% | 89,5% | 68,5% |
| LoopHead-Preview (K=4) | 6,22 M | 48 | 3.733,2 MB (+10,5 MB) | 109,0 ms (2,58x) | 72,0% | 90,5% | 68,0% |

El autor reporta escalado monotono de profundidad en ARC-Easy: 82,0% (24 capas), 87,5% (32), 89,5% (40) y 90,5% (48). En GSM8K, K=2 y K=4 superan al LoRA de control en 8 y 12 puntos respectivamente, aunque K=3 baja a 64,0%, por lo que el escalado no es monotono en esa tarea. No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el backbone base ocupa 3.722,7 MB en FP16 a 128 tokens; el adaptador anade 8,9 MB en K=2, 10,0 MB en K=3 y 10,5 MB en K=4.
- GPU validadas por el autor: NVIDIA T4 (16 GB) para los benchmarks. Por tamano, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y GPUs profesionales A100/H100 sin problema.
- Cabe en GPU de consumo: si, con el modelo base en FP16 o cuantizado; el adaptador en si es de 12,4 MB.
- Opciones de despliegue: transformers (libreria indicada en el repo); requiere el paquete `lfm3_loop_core` para cargar el wrapper `Lfm3LoopCoreWrapper`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 42,3 ms por forward de 128 tokens en K=1, 64,3 ms en K=2, 86,1 ms en K=3 y 109,0 ms en K=4 (T4, FP16). Throughput no disponible.
- Tiempo de pared en GSM8K reportado por el autor (25 problemas): 276 s en K=2, 405 s en K=4 y 507 s en el base.

## Comparativa con modelos similares

| Modelo | Parametros adaptador | Capas efectivas | GSM8K (25q) | ARC-Easy | VRAM extra | Licencia |
|---|---|---|---|---|---|---|
| LFM3-1.7B-LoopHead-Preview (K=2) | 6,22 M | 32 | 68,0% | 87,5% | +8,9 MB | no disponible |
| LFM3-1.7B-LoopHead-Preview (K=4) | 6,22 M | 48 | 72,0% | 90,5% | +10,5 MB | no disponible |
| LoRA control r=20 (mismo autor) | 6,31 M | 24 | 60,0% | 89,5% | no disponible | no disponible |
| LiquidAI/LFM3-1.7B (base) | 0 | 24 | 52,0% | 82,0% | 0 | no disponible |

La comparativa se limita a los controles del propio autor porque no se dispone de datos de otros adaptadores de bucle latente equivalentes en la informacion proporcionada. Frente a un LoRA de igual presupuesto de parametros, el bucle ofrece mas rendimiento en GSM8K a costa de 1,52x-2,58x de latencia por forward. No hay comparacion publicada con modelos de mayor tamano o con alternativas de razonamiento explicito.

## Limitaciones y advertencias

- Es una preview: cero descargas y cero likes en el momento de la consulta, sin validacion independiente de los benchmarks.
- Los resultados proceden de una unica GPU (T4), con 25 preguntas en GSM8K y 200 en ARC, muestras pequenas que amplifican la varianza (una pregunta de GSM8K equivale a 4 puntos).
- El escalado no es monotono: K=3 empeora en GSM8K (64,0%) y ARC-Challenge (68,5%) respecto a K=2, por lo que la profundidad debe ajustarse por tarea.
- Requiere codigo externo (`lfm3_loop_core`) no incluido en el repositorio de Hugging Face para cargar el wrapper; el repo pesa 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o son muy ligeros.
- La licencia no esta declarada, lo que impide confirmar el uso comercial; conviene verificar la licencia del modelo base LiquidAI/LFM3-1.7B por separado.
- Idiomas soportados no disponibles; el entrenamiento se hizo con datasets mayoritariamente en ingles, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinacion heredado del backbone de 1,7 B; el adaptador no incorpora mecanismos de verificacion ni tool calling documentado.
- El bucle latente aumenta la latencia de 1,52x a 2,58x por forward, lo que puede ser problematico en servicios de baja latencia.
- Sesgos conocidos: no documentados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Shadrous/LFM3-1.7B-LoopHead-Preview
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Paper LoopUS (referenciado en la model card): arXiv:2605.11011
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset ai2_arc: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
